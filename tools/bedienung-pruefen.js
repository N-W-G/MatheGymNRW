const w=n=>new Promise(r=>setTimeout(r,n)),o={};const zu=()=>[...document.querySelectorAll('.lp-etappe')].map(e=>e.classList.contains('lp-zu')?'zu':'auf').join(' ');
o.start=zu();
document.querySelectorAll('.lp-etappe > h2')[1].click();o.nachKlick=zu();
const toc=[...document.querySelectorAll('#TOC a')].find(a=>/^4/.test(a.textContent.trim()));toc.click();await w(800);o.nachVerzeichnis=zu();
o.sichtbar=Math.round(document.querySelectorAll('.lp-etappe')[3].getBoundingClientRect().top);
const c=document.querySelector('.lp-aufgabe .math-exercise-cell'),i=c.querySelector('input[data-answer]');i.value=i.dataset.answer;i.dispatchEvent(new Event('input',{bubbles:true}));c.querySelector('.lp-quick-check').click();
for(let k=0;k<600&&!c.classList.contains('lp-solved');k++)await w(50);
o.geloest=c.classList.contains('lp-solved');o.stand=document.querySelector('.lp-etappe-stand').textContent;
// „Neue Zahlen“ fragt bei eingetragener Antwort nach (confirm); das würde den Testbrowser anhalten
o.rueckfrage=[];window.confirm=m=>{o.rueckfrage.push(m);return true};
const z=c.querySelector('.math-exercise-question').textContent;c.querySelector('.math-pool-reload').click();await w(700);o.neueZahlen=z!==c.querySelector('.math-exercise-question').textContent;o.knopfNochDa=!!c.querySelector('.lp-quick-check');
const hg=()=>getComputedStyle(document.body).backgroundColor;const h1=hg();document.querySelector('a[href$="#hell-dunkel"]').click();await w(800);o.dunkel=[h1,hg()];
o.menue=[...document.querySelectorAll('.lp-menu .dropdown-text')].map(e=>e.textContent).slice(-4);
return o;
