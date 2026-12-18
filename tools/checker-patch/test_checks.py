import sys; sys.path.insert(0,sys.argv[1])
from ctm_checkers.math_exercise.checks import check
def req(student,correct,**kw):
    r=dict(student=student,correct=correct,mode='equivalent',vars='x y',decplaces='',sigfigs='',tolerance='',form='',reject='',partial_credit=False,form_credit=0.5)
    r.update(kw); return r
tests=[
 ('4*(x+7)','4*x+28',dict(form='expanded'),'not_form'),
 ('4*x+28','4*x+28',dict(form='expanded'),'correct'),
 ('4x+28','4*x+28',dict(form='expanded'),'correct'),
 ('3*x+2*x','5*x',dict(form='simplified'),'not_form'),
 ('5x','5*x',dict(form='simplified'),'correct'),
 ('6*x*4','24*x',dict(form='simplified'),'not_form'),
 ('x*x','x^2',dict(form='simplified'),'not_form'),
 ('x^2+6x+9','x^2+6*x+9',dict(form='expanded'),'correct'),
 ('(x+3)^2','x^2+6*x+9',dict(form='expanded'),'not_form'),
 ('x^2-4','x^2-4',dict(form='expanded'),'correct'),
 ('-3x+5','-3*x+5',dict(form='simplified'),'correct'),
 ('x/2+1/2','x/2+1/2',dict(form='simplified'),'correct'),
 ('(1/2)*x','x/2',dict(form='simplified'),'correct'),
 ('2*x-3+5','2*x+2',dict(form='simplified'),'not_form'),
 ('x^2+2x*3','x^2+6*x',dict(form='expanded'),'not_form'),
 ('25%','25',dict(mode='numeric'),'correct'),
 ('25 %','1/4',dict(),'correct'),
 ('25%','0.25',dict(mode='numeric'),'correct'),
 ('12,5%','1/8',dict(),'correct'),
 ('12.5%','1/8',dict(mode='exact'),'correct'),
 ('30%','1/4',dict(),'wrong'),
 ('50%','1/2',dict(mode='exact'),'correct'),
 ('50%','0.5',dict(mode='numeric',tolerance='1%'),'correct'),
]
bad=0
for s,c,kw,want in tests:
    got=check(req(s,c,**kw))
    got=got['status'] if got['status']!='error' else 'error:'+got['message'][:60]
    flag='' if got==want else '  <<<<<'
    bad+= bool(flag)
    print(f"{s!r:14} vs {c!r:12} {kw} -> {got}{flag}")
print('FEHLER',bad)
