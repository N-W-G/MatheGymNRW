"""math-exercise's checks of typed answers: string, set, numeric,
equivalent and exact modes, forms and the reject rule (moved verbatim from
math-exercise 0.10.0's _math_check; the request's fields replace the
_math_* globals that the page set)."""
import re
from fractions import Fraction

from sympy import Add, cancel, expand, factor, simplify, together

from .numeric import exact_within_tolerance, round_places, sigfigs_round, within_tolerance
from .parsing import TRANSFORMATIONS, build_locals, numeric_not_reduced, parse_expr, split_top


def canon_form(expr, form):
    if form == "factored":        return factor(expr)
    if form == "expanded":        return expand(expr)
    if form == "single_fraction": return together(expr)
    if form == "lowest_terms":    return cancel(expr)
    return expr


def num_equal(sv, cv, request, exact=None):
    if request["decplaces"].strip():
        n = int(request["decplaces"])
        return round_places(sv, n) == round_places(cv, n)
    if request["sigfigs"].strip():
        n = int(request["sigfigs"])
        return sigfigs_round(sv, n) == sigfigs_round(cv, n)
    if request["tolerance"].strip():
        decided = exact() if exact else None
        return within_tolerance(sv, cv, request["tolerance"]) if decided is None else decided
    return abs(sv - cv) <= 1e-8 * max(1.0, abs(cv))


def _check_one(request):
    if request.get("generated") is True:
        from .generated import admit_generated_check
        admit_generated_check(request)
    try:
        mode = request["mode"]
        if mode in ("string", "string_ci"):
            s, c = request["student"], request["correct"]
            if mode == "string_ci": s, c = s.lower(), c.lower()
            ok = s == c
            return {"status": "correct" if ok else "wrong", "score": 1.0 if ok else 0.0}

        _local = build_locals(request["vars"])

        if mode == "set":
            s_items = [parse_expr(p, local_dict=_local, transformations=TRANSFORMATIONS) for p in split_top(request["student"])]
            c_items = [parse_expr(p, local_dict=_local, transformations=TRANSFORMATIONS) for p in split_top(request["correct"])]
            unmatched = list(c_items)
            matched = 0
            for si in s_items:
                found = None
                for ci in unmatched:
                    d = simplify(si - ci)
                    if d == 0 or (d.is_number and abs(complex(d.evalf())) < 1e-8):
                        found = ci
                        break
                if found is not None:
                    unmatched.remove(found)
                    matched += 1
            exact = matched == len(c_items) == len(s_items)
            if exact:
                return {"status": "correct", "score": 1.0}
            extra = len(s_items) - matched
            score = (max(0.0, matched - extra) / len(c_items)) if (request["partial_credit"] and c_items) else 0.0
            return {"status": "partial" if score > 0 else "wrong", "score": score}

        _ms = parse_expr(request["student"], local_dict=_local, transformations=TRANSFORMATIONS)
        _mc = parse_expr(request["correct"],  local_dict=_local, transformations=TRANSFORMATIONS)

        if mode == "numeric":
            sv, cv = complex(_ms.evalf()), complex(_mc.evalf())
            if abs(sv.imag) > 1e-9 or abs(cv.imag) > 1e-9:
                return {"status": "wrong", "score": 0.0}
            ok = num_equal(sv.real, cv.real, request, exact=lambda: exact_within_tolerance(
                request["student"], request["correct"], request["tolerance"], _local))
            return {"status": "correct" if ok else "wrong", "score": 1.0 if ok else 0.0}

        _d  = simplify(_ms - _mc)
        _eq = (_d == 0) or (_d.is_number and abs(complex(_d.evalf())) < 1e-10)
        if not _eq:
            return {"status": "wrong", "score": 0.0}
        if mode == "exact":
            if str(_ms) != str(_mc):
                return {"status": "not_exact", "score": request["form_credit"] if request["partial_credit"] else 0.0}
            # SymPy auto-reduces Rationals on parse, so an un-reduced
            # numeric fraction (e.g. "2/4" inside "1/4 + 2/4") is
            # invisible to the string check above; "exact" is meant to
            # be the strictest mode, so catch it on the raw text too.
            if not _ms.free_symbols and numeric_not_reduced(request["student"]):
                return {"status": "not_exact", "score": request["form_credit"] if request["partial_credit"] else 0.0}
        if request["form"].strip():
            if request["form"] == "lowest_terms" and not _ms.free_symbols:
                if numeric_not_reduced(request["student"]):
                    return {"status": "not_form", "score": request["form_credit"] if request["partial_credit"] else 0.0}
            elif _ms != canon_form(_ms, request["form"]):
                return {"status": "not_form", "score": request["form_credit"] if request["partial_credit"] else 0.0}
            elif request["form"] in ("expanded", "simplified") and raw_not_simplified(request["student"], _ms):
                # SymPy rechnet "4*(x+7)" oder "3x+2x" beim Parsen sofort aus; ob die Eingabe
                # selbst ausmultipliziert/zusammengefasst ist, sieht nur der Rohtext.
                return {"status": "not_form", "score": request["form_credit"] if request["partial_credit"] else 0.0}
        if request["reject"].strip():
            _mr  = parse_expr(request["reject"], local_dict=_local, transformations=TRANSFORMATIONS)
            if str(_ms) == str(_mr):
                return {"status": "rejected", "score": 0.0}
        return {"status": "correct", "score": 1.0}
    except Exception as _me:
        return {"status": "error", "message": str(_me)}


# --- Rohtext-Prüfung für form: expanded | simplified -------------------------------------------
_TOKEN = re.compile(r"\d+(?:\.\d+)?|[A-Za-z_]\w*|\*\*|\S")


def _tokens(raw):
    return _TOKEN.findall(raw.replace(",", "."))


def _group_end(tokens, i):
    """Index der zu tokens[i] == '(' gehörenden ')' (oder len(tokens))."""
    depth = 0
    for j in range(i, len(tokens)):
        if tokens[j] in "([{":
            depth += 1
        elif tokens[j] in ")]}":
            depth -= 1
            if depth == 0:
                return j
    return len(tokens)


def _has_letter(tokens):
    return any(re.match(r"[A-Za-z_]", t) for t in tokens)


def _split_terms(tokens):
    """Summanden auf oberster Ebene (Vorzeichen vor ^, **, (, * und / gehören nicht zum Trennen)."""
    terms, cur, depth = [], [], 0
    for k, t in enumerate(tokens):
        if t in "([{":
            depth += 1
        elif t in ")]}":
            depth -= 1
        if depth == 0 and t in ("+", "-") and cur and cur[-1] not in ("^", "**", "*", "/", "(", "+", "-"):
            terms.append(cur)
            cur = [t]
        else:
            cur.append(t)
    if cur:
        terms.append(cur)
    return terms


def raw_not_simplified(raw, parsed):
    """True, wenn der eingegebene Text selbst nicht ausmultipliziert/zusammengefasst ist:
    Klammer mit Variable (keine Funktionsklammer), mehr Summanden als im ausmultiplizierten Term,
    zwei Zahlenfaktoren oder zweimal dieselbe Variable als Faktor in einem Summanden."""
    tokens = _tokens(raw)
    # 1. Klammern, in denen eine Variable steht (außer Funktionsaufrufe wie sqrt(x))
    i = 0
    while i < len(tokens):
        if tokens[i] == "(":
            j = _group_end(tokens, i)
            is_call = i > 0 and re.match(r"[A-Za-z_]\w*$", tokens[i - 1]) and tokens[i - 1] not in ()
            if _has_letter(tokens[i + 1:j]) and not is_call:
                return True
        i += 1
    # 2. mehr Summanden als im ausmultiplizierten Ergebnis
    terms = _split_terms(tokens)
    try:
        wanted = len(Add.make_args(expand(parsed)))
    except Exception:
        wanted = len(terms)
    if len(terms) > wanted:
        return True
    # 3. je Summand: höchstens ein Zahlenfaktor, jede Variable höchstens einmal als Faktor
    for term in terms:
        nums, names, below = 0, {}, set()
        i, prev = 0, None
        while i < len(term):
            t = term[i]
            if t in ("^", "**"):
                nxt = i + 1
                if nxt < len(term) and term[nxt] in ("-", "+"):
                    nxt += 1
                if nxt < len(term) and term[nxt] == "(":
                    nxt = _group_end(term, nxt)
                i = nxt + 1
                prev = "^"
                continue
            if t == "(":
                j = _group_end(term, i)
                inner = term[i + 1:j]
                if prev != "/" and not _has_letter(inner):
                    nums += 1
                i = j + 1
                prev = ")"
                continue
            if re.match(r"\d", t):
                if prev != "/":
                    nums += 1
            elif re.match(r"[A-Za-z_]", t):
                if prev != "/":
                    names[t] = names.get(t, 0) + 1
                else:
                    below.add(t)
            prev = t
            i += 1
        if nums > 1 or any(v > 1 for v in names.values()) or below & set(names):
            return True
    return False


# --- Prozentzeichen in Antworten ---------------------------------------------------------------
_PERCENT_NUM = re.compile(r"(\d+(?:[.,]\d+)?)\s*%")


def _as_fraction_text(match):
    f = Fraction(match.group(1).replace(",", ".")) / 100
    return "(Rational(%d,%d))" % (f.numerator, f.denominator)


# --- Abtipp-Schutz: eine Zahl als Lösung muss ausgerechnet eingegeben werden ---------------------
_NUM = r"(?:\d+(?:[.,]\d*)?|[.,]\d+)"
_PLAIN = re.compile(r"[+-]?%s(?:/[+-]?%s)?\Z" % (_NUM, _NUM))
# als Eingabe zählt ein Bruch nur mit ganzem Zähler und Nenner („7,4/2“ ist eine Rechnung)
_VALUE = re.compile(r"[+-]?(?:%s|\d+/[+-]?\d+)\Z" % _NUM)
_MIXED = re.compile(r"(-?)\+?(\d+)([+-])(\d+)/(\d+)\Z")
_PARENS = re.compile(r"(?<![\w.,)])\(([+-]?%s(?:/[+-]?%s)?)\)(?![\w.,(])" % (_NUM, _NUM))


def _strip_literal(text):
    s = text.strip().replace("\u2212", "-")
    s = s.rstrip("%").strip()
    s = re.sub(r"\s*([+\-/()])\s*", r"\1", s)
    while True:
        t = _PARENS.sub(r"\1", s)
        if t == s:
            return s
        s = t


def is_computed(student, correct):
    """True, wenn die Eingabe eine fertig ausgerechnete Zahl ist: Ganz- oder Dezimalzahl, Bruch
    oder gemischte Zahl (1+1/2), auch eingeklammert oder mit %. Ist die Lösung eine ganze Zahl,
    zählt kein Bruch („12/4“ für 3 ist nur die Aufgabe abgetippt)."""
    s = _strip_literal(student)
    whole = re.match(r"[+-]?\d+\Z", _strip_literal(correct))
    if _VALUE.match(s):
        return not (whole and "/" in s)
    m = _MIXED.match(s)
    if m and not whole:
        sign, _, op, num, den = m.groups()
        return op == ("-" if sign else "+") and int(num) < int(den)
    return False


def _uncomputed(request):
    """True, wenn alle Lösungen reine Zahlen sind, die Eingabe aber noch ein Rechenausdruck ist."""
    mode, student, correct = request.get("mode"), request.get("student"), request.get("correct")
    if mode in ("string", "string_ci") or not isinstance(student, str) or not isinstance(correct, str):
        return False
    if mode == "set":
        wanted, given = split_top(correct), split_top(student)
    else:
        wanted, given = [correct], [student]
    if not all(_PLAIN.match(_strip_literal(c)) for c in wanted):
        return False
    return not all(any(is_computed(g, c) for c in wanted) for g in given)


def check(request):
    """Wie _check_percent; ist die Lösung eine Zahl, wird eine richtige, aber nicht ausgerechnete
    Eingabe (z. B. die abgetippte Aufgabe „3^4“ für 81) als „rejected“ zurückgewiesen."""
    result = _check_percent(request)
    if result.get("status") in ("correct", "partial", "not_exact", "not_form"):
        if _uncomputed(request):
            return {"status": "rejected", "score": 0.0}
        if result["status"] == "correct" and _wrong_notation(request):
            score = request["form_credit"] if request["partial_credit"] else 0.0
            return {"status": "not_form", "score": score}
    return result


def _wrong_notation(request):
    """Eigene Formen dieser Seite für Umwandel-Aufgaben. Sie gelten nur für Felder, zu deren
    Lösung sie passen, sodass eine Aufgabe auch gemischte Felder haben kann.
    dezimal: Lösung ist keine Bruchzahl -> kein Bruch eintippen.
    unecht: Lösung ist ein Bruch -> keine gemischte Zahl.
    erweitert: Lösung ist ein Bruch -> genau mit diesem Zähler und Nenner."""
    form, student, correct = request.get("form"), request.get("student"), request.get("correct")
    if form not in ("dezimal", "unecht", "erweitert"):
        return False
    given, wanted = _strip_literal(student), _strip_literal(correct)
    if form == "dezimal":
        return "/" not in wanted and "/" in given
    if "/" not in wanted:
        return False
    if form == "unecht":
        return bool(_MIXED.match(given))
    return given != wanted


def _check_percent(request):
    """Wie _check_one; ein Prozentzeichen in der Antwort zählt wahlweise als Einheit
    („25 %“ = 25) oder als Hundertstel („25 %“ = 0,25 = 1/4). Es gilt die erste richtige Deutung."""
    student = request.get("student")
    if (not isinstance(student, str) or "%" not in student
            or request.get("mode") in ("string", "string_ci")):
        return _check_one(request)
    candidates = (
        _PERCENT_NUM.sub(_as_fraction_text, student).replace("%", ""),
        student.replace("%", ""),
    )
    best = None
    for text in candidates:
        result = _check_one({**request, "student": text})
        if result.get("status") == "correct":
            return result
        if best is None or (best.get("status") == "error" and result.get("status") != "error") \
                or (result.get("score", 0) > best.get("score", 0)):
            best = result
    return best
