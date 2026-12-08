"""Generate src/template.html (ENG1005-style layout: top bar, collapsible week sidebar, home cards).

Run once after editing:  python3 src/layout.py
Component CSS (cards, steps, SVG classes) is kept from the previous template in src/components.css.
"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
comp = open(os.path.join(HERE, "components.css"), encoding="utf-8").read()

TOKENS = """:root{--paper:#eef1ec;--card:#fbfcfa;--ink:#26302a;--dim:#5e6b62;--line:#d3dbd3;--accent:#4f7a62;--on:#fff;--soft:#dfeae2;--load:#a0602c;--bad:#b0413e;color-scheme:light}
@media(prefers-color-scheme:dark){:root:not([data-theme=light]){--paper:#141b17;--card:#1b241f;--ink:#e2eae4;--dim:#9aaba0;--line:#2e3b33;--accent:#86bd9c;--on:#102018;--soft:#233329;--load:#e0a672;--bad:#e8928c;color-scheme:dark}}
:root[data-theme=dark]{--paper:#141b17;--card:#1b241f;--ink:#e2eae4;--dim:#9aaba0;--line:#2e3b33;--accent:#86bd9c;--on:#102018;--soft:#233329;--load:#e0a672;--bad:#e8928c;color-scheme:dark}
"""

LAYOUT = """*{box-sizing:border-box}html{scroll-padding-top:80px}body{margin:0;background:var(--paper);color:var(--ink);font:16px/1.6 'IBM Plex Sans',system-ui,sans-serif}
button,input,select{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:3px solid var(--accent);outline-offset:2px}
a{color:var(--accent)}
.top{position:sticky;top:0;z-index:20;height:64px;display:grid;grid-template-columns:300px minmax(0,1fr) auto;align-items:center;gap:16px;padding:0 20px;background:var(--paper);border-bottom:1px solid var(--line)}
.brand{display:flex;flex-direction:column;line-height:1.15;text-decoration:none;min-width:0}
.brand b{font-size:1.45rem;font-weight:600;color:var(--accent);white-space:nowrap}
.brand span{font-size:.72rem;color:var(--dim)}
.search{position:relative;max-width:470px;width:100%;justify-self:center}
.search input{width:100%;background:var(--card);border:1px solid var(--line);border-radius:6px;padding:8px 52px 8px 36px}
.search svg.ico{position:absolute;left:11px;top:50%;transform:translateY(-50%);width:16px;height:16px;border:0;background:none;stroke:var(--dim);fill:none;stroke-width:2}
.search kbd{position:absolute;right:9px;top:50%;transform:translateY(-50%);font:.72rem 'IBM Plex Mono',monospace;color:var(--dim);border:1px solid var(--line);border-radius:4px;padding:1px 5px}
#results{position:absolute;left:0;right:0;top:calc(100% + 4px);background:var(--card);border:1px solid var(--line);border-radius:6px;max-height:60vh;overflow:auto;box-shadow:0 8px 24px rgba(0,0,0,.18)}
#results a{display:block;padding:8px 12px;text-decoration:none;color:var(--ink);border-bottom:1px solid var(--line)}
#results a small{display:block;color:var(--dim);font-size:.76rem}#results a[aria-selected=true],#results a:hover{background:var(--soft)}
#results p{margin:0;padding:10px 12px;color:var(--dim)}
.tools{display:flex;gap:8px;align-items:center}
.theme{display:flex;align-items:center;gap:6px;border-left:1px solid var(--line);padding-left:14px}
.theme select{background:var(--paper);border:0;padding:4px 2px;cursor:pointer}
.menu{display:none;background:none;border:1px solid var(--line);border-radius:6px;padding:5px 10px}
.shell{display:grid;grid-template-columns:300px minmax(0,1fr)}
#side{position:sticky;top:64px;height:calc(100vh - 64px);overflow:auto;border-right:1px solid var(--line);padding:16px 14px 40px}
#side details{margin:0 0 8px}#side summary{list-style:none;display:flex;justify-content:space-between;gap:8px;align-items:flex-start;font-weight:600;font-size:1.02rem;line-height:1.35;padding:6px 6px;border-radius:4px;color:var(--ink)}
#side summary::-webkit-details-marker{display:none}#side summary::after{content:'';flex:none;width:7px;height:7px;margin:7px 4px 0 0;border:solid var(--dim);border-width:0 2px 2px 0;transform:rotate(45deg);transition:transform .15s}
#side details:not([open])>summary::after{transform:rotate(-45deg)}
#side ul{list-style:none;margin:2px 0 6px 8px;padding:0 0 0 10px;border-left:1px solid var(--line)}
#side li a{display:block;padding:4px 8px;border-radius:4px;color:var(--ink);text-decoration:none;font-size:.93rem;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#side li a:hover{background:var(--soft)}#side li a[aria-current]{color:var(--accent);background:var(--soft);font-weight:600}
#side li a.none{color:var(--dim);font-style:italic}
#side .solo{display:block;font-weight:600;padding:6px;border-radius:4px;color:var(--ink);text-decoration:none}#side .solo[aria-current]{color:var(--accent);background:var(--soft)}
main{min-width:0;padding:0 0 60px}
.hero{border-bottom:1px solid var(--line);padding:40px 32px 22px}
.hero h1{max-width:880px;margin:0 auto;font-size:2.6rem;line-height:1.15;font-weight:600}
.body{max-width:880px;margin:0 auto;padding:24px 32px 0}
.lead{color:var(--dim);margin:0 0 22px;font-size:1.06rem}
.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px}
.wcard{display:block;position:relative;background:var(--card);border:1px solid var(--line);border-radius:6px;padding:20px 48px 22px 22px;text-decoration:none;color:var(--ink)}
.wcard:hover{border-color:var(--accent)}.wcard b{display:block;font-size:1.18rem;font-weight:600;line-height:1.3}
.wcard span{display:block;color:var(--dim);margin-top:8px}.wcard i{position:absolute;right:20px;top:20px;font-style:normal;color:var(--dim)}
.wcard em{display:inline-block;margin-top:10px;font:normal .74rem 'IBM Plex Mono',monospace;color:var(--accent)}
.note{margin-top:28px;border:1px solid var(--line);border-left:4px solid var(--accent);border-radius:6px;padding:14px 18px;background:var(--card);color:var(--dim);font-size:.92rem}
.note b{color:var(--ink)}
footer.foot{margin-top:34px;border-top:1px solid var(--line);padding-top:12px;font-size:.8rem;color:var(--dim);text-align:center}
.pager{display:flex;justify-content:space-between;gap:12px;margin-top:26px}.pager a{flex:1;border:1px solid var(--line);border-radius:6px;padding:10px 14px;text-decoration:none;color:var(--ink);background:var(--card)}
.pager a small{display:block;color:var(--dim);font-size:.78rem}.pager a.next{text-align:right}.pager a:hover{border-color:var(--accent)}
h2.sec{font-size:1.55rem;font-weight:600;margin:30px 0 12px;padding-top:4px}.body>h2.sec:first-child{margin-top:4px}.card ul,.card ol{margin:6px 0 8px;padding-left:22px}.card li{margin:3px 0}.cite.from{margin-top:10px}.label{font-size:.76rem;text-transform:uppercase;letter-spacing:.06em;color:var(--dim);margin:14px 0 4px}
.vid{max-width:560px;margin:14px 0 6px}.vid.on{max-width:none}.vid iframe{display:block;width:100%;aspect-ratio:16/9;border:1px solid var(--line);border-radius:6px;margin-bottom:6px}
.play{display:flex;align-items:center;gap:14px;width:100%;text-align:left;background:var(--soft);border:1px solid var(--line);border-radius:6px;padding:14px 16px;margin-bottom:6px;line-height:1.35}.play:hover{border-color:var(--accent)}
.play i{flex:none;display:grid;place-items:center;width:44px;height:44px;border-radius:50%;background:var(--accent);color:var(--on);font-style:normal;padding-left:3px}.play b,.play small{display:block}.play small{color:var(--dim)}
.why p{margin:6px 0}.why ul{margin:4px 0 6px;padding-left:20px}
#side .grp{margin:0}#side .grp>summary{font-weight:500;font-size:.93rem;padding:4px 6px;color:var(--ink)}#side .grp>ul{margin-left:4px}.n{font-size:.78rem;font-weight:400;color:var(--dim)}
.try{margin:16px 0 6px;padding:12px 14px;border:1px solid var(--line);border-radius:6px;background:var(--paper)}.try .label{margin-top:0}.try label{display:flex;align-items:center;gap:8px;margin:6px 0;flex-wrap:wrap}.try label span{min-width:7.5em;font:.9rem 'IBM Plex Mono',monospace}.try input{width:9em;max-width:100%;padding:5px 8px;border:1px solid var(--line);border-radius:4px;background:var(--card)}.try input.ok{border-color:var(--accent)}.try input.bad{border-color:var(--bad)}.try em{font-style:normal;color:var(--dim);font-size:.9rem}.try b{font-weight:600}.try b.ok{color:var(--accent)}.try b.bad{color:var(--bad)}.try .res{margin-left:10px}@media(max-width:520px){.try label{gap:2px 8px}.try label span{flex-basis:100%}}
.qgrp{margin:28px 0 0}.qgrp>summary{list-style:none;cursor:pointer;display:flex;align-items:center;gap:12px;border-bottom:1px solid var(--line);margin-bottom:16px;padding-bottom:6px}.qgrp>summary::-webkit-details-marker{display:none}.qgrp>summary h2.sec{margin:0}.qgrp>summary::after{content:'';margin-left:auto;width:9px;height:9px;border:solid var(--dim);border-width:0 2px 2px 0;transform:rotate(45deg);transition:transform .15s}.qgrp:not([open])>summary::after{transform:rotate(-45deg)}
@media(max-width:900px){.top{grid-template-columns:minmax(0,1fr) auto;grid-template-areas:'b t' 's s';height:auto;row-gap:8px;padding:10px 12px}.brand{grid-area:b}.tools{grid-area:t}.search{grid-area:s;max-width:none}html{scroll-padding-top:120px}.brand span{display:none}.brand b{font-size:1.1rem}
 .shell{grid-template-columns:minmax(0,1fr)}.menu{display:block}.theme{border:0;padding:0}
 #side{display:none;position:fixed;left:0;right:0;top:var(--hh,108px);bottom:0;height:auto;z-index:15;background:var(--paper);border-right:0;padding:16px}body.open #side{display:block}
 .hero{padding:26px 16px 16px}.hero h1{font-size:1.9rem}.body{padding:18px 16px 0}.grid{grid-template-columns:minmax(0,1fr)}}
@media(max-width:560px){.search kbd{display:none}.search input{padding-right:10px}.theme select{max-width:74px}}
@media print{.top,#side,.btn,.pager{display:none}.shell{display:block}}
"""

BODY = """<header class="top">
 <a class="brand" href="#home"><b>Physics Study Guide</b><span>Unofficial student notes</span></a>
 <div class="search" role="search"><svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>
  <input id="q" type="search" placeholder="Search" aria-label="Search questions and formulas" autocomplete="off"><kbd>⌘ K</kbd><div id="results" hidden></div></div>
 <div class="tools"><button class="menu" id="menu" aria-expanded="false" aria-controls="side">Menu</button>
  <label class="theme"><svg class="ico" viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" style="border:0;background:none;stroke:currentColor;fill:none;stroke-width:2;width:16px"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/></svg>
   <select id="theme" aria-label="Theme"><option value="auto">Auto</option><option value="light">Light</option><option value="dark">Dark</option></select></label></div>
</header>
<div class="shell"><nav id="side" aria-label="Weeks"></nav><main id="main"></main></div>
"""

JS = r"""const $=s=>document.querySelector(s),esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/"/g,'&quot;');
const FM=Object.fromEntries(D.F.map(f=>[f[0],f]));
const QI=D.Q.map((q,i)=>[q,i]);
const weekQs=n=>QI.filter(([q])=>q.w===n);
const ref=id=>`<a class="ref" href="#f-${id}" data-f="${id}" title="${esc(FM[id][3])}"><b>${id}</b> ${esc(FM[id][1])} · ${esc(FM[id][3])}</a>`;
const step=(s,i)=>`<div class="step"><strong>Step ${i+1}: ${esc(s[0])}</strong>${s[4]?`<div class="why">${md(s[4])}</div>`:''}<div class="eq">${esc(s[1])}</div>${s[2].map(ref).join('')}${s[3]?`<div class="cite from">Source: ${esc(s[3])}</div>`:''}</div>`;
const formulas=list=>list.map(f=>`<section class="card" id="f-${f[0]}"><span class="src">${f[0]}</span><h3>${esc(f[1])}</h3><div class="eq">${esc(f[2])}</div><div class="small">Reference: ${esc(f[3])} · Week ${f[4]}</div></section>`).join('');
const tryit=(q,i)=>`<form class="try" data-try="${i}" novalidate><div class="label">Try it: enter your answer${q.chk.length>1?'s':''}</div>${q.chk.map((p,j)=>`<label><span>${esc(p[0])}</span><input inputmode="decimal" autocomplete="off" spellcheck="false" aria-label="${esc(p[0])}${p[2]?' in '+esc(p[2]):''}"><em>${esc(p[2])}</em><b aria-live="polite"></b></label>`).join('')}<button class="btn">Check</button><span class="small res" aria-live="polite"></span></form>`;
const card=(q,i)=>`<section class="card" id="q${i}"><span class="src">${esc(q.src)}</span><h3>${esc(q.title)}</h3>${q.text.split('\n').map(t=>`<p>${esc(t)}</p>`).join('')}${q.fig}${q.chk&&q.chk.length?tryit(q,i):''}<div class="steps"></div><button class="btn" data-step="${i}">Show step 1 of ${q.steps.length}</button><button class="btn alt" data-all="${i}">Show all</button><details><summary>Answer</summary><div class="eq">${esc(q.ans)}</div><p class="small">${esc(q.check)}</p></details></section>`;
const foot=`<footer class="foot">Unofficial student notes. Not affiliated with or endorsed by Monash University.</footer>`;
const page_=(title,inner)=>`<div class="hero"><h1>${esc(title)}</h1></div><div class="body">${inner}${foot}</div>`;
function pager(n){const p=D.W[n-2],x=D.W[n];return `<nav class="pager" aria-label="Weeks">${p?`<a href="#w${p[0]}"><small>Previous</small>Week ${p[0]}: ${esc(p[1])}</a>`:'<span></span>'}${x?`<a class="next" href="#w${x[0]}"><small>Next</small>Week ${x[0]}: ${esc(x[1])}</a>`:`<a class="next" href="#formulas"><small>Next</small>Formula references</a>`}</nav>`}
function home(){
 const cards=D.W.map(w=>{const c=weekQs(w[0]).length;return `<a class="wcard" href="#w${w[0]}"><i aria-hidden="true">→</i><b>Week ${w[0]}: ${esc(w[1])}</b><span>${esc(w[4]||'')}</span><em>${c?c+' worked questions':'Not written yet'}</em></a>`}).join('')+
 `<a class="wcard" href="#formulas"><i aria-hidden="true">→</i><b>Formula references</b><span>Every formula used in the steps, with its ID and where it comes from.</span><em>${D.F.length} formulas</em></a>`;
 const H=D.H||{};
 return page_('Physics Study Guide',`<p class="lead">Unofficial student notes for Engineering Methods, organised by week. Each week opens with an introduction and explanation of the topic, then the workshop and practice questions reworded with redrawn diagrams, step-by-step solutions you reveal one at a time, and the final answer checked against the unit's sheets.</p>${H.about?`<h2 class="sec">Introduction</h2><section class="card"><h3>How the unit fits together</h3>${md(H.about)}</section><section class="card"><h3>How to use these notes</h3><ol>${H.use.map(x=>`<li>${esc(x)}</li>`).join('')}</ol></section><h2 class="sec">Weeks</h2>`:''}<div class="grid">${cards}</div><div class="note"><b>Unofficial student notes.</b> Not affiliated with or endorsed by Monash University. Built from the optional workshop and practice questions only; quizzes, tests and project work are not included.</div>`);
}
// Workshop and practice questions are grouped by the prefix of their source tag.
const GROUPS=[['Workshop','Workshop questions'],['Practice','Practice questions']];
function groups(qs){return GROUPS.map(([k,l])=>[k,l,qs.filter(([q])=>q.src.startsWith(k))]).filter(g=>g[2].length)}
function md(t){let o='',ul=[],eq=[];const flush=()=>{if(ul.length){o+='<ul>'+ul.map(x=>`<li>${esc(x)}</li>`).join('')+'</ul>';ul=[]}if(eq.length){o+=`<div class="eq">${esc(eq.join('\n'))}</div>`;eq=[]}};
 for(const l of t.split('\n')){if(l.startsWith('- ')){if(eq.length)flush();ul.push(l.slice(2))}else if(l.startsWith('> ')){if(ul.length)flush();eq.push(l.slice(2))}else{flush();if(l.trim())o+=`<p>${esc(l)}</p>`}}flush();return o}
function notes(n){const N=(D.N||{})[n];if(!N)return '';
 return `<h2 class="sec" id="w${n}-intro">Introduction and explanation</h2><section class="card"><h3>What this week is about</h3>${md(N.intro)}${N.outcomes?`<p class="label">By the end of the week you should be able to</p><ul>${N.outcomes.map(x=>`<li>${esc(x)}</li>`).join('')}</ul>`:''}</section>`+
  N.sections.map(s=>`<section class="card"><h3>${esc(s[0])}</h3>${md(s[1])}${(s[2]||[]).filter(id=>FM[id]).map(ref).join('')}${(s[4]||[]).map(video).join('')}${s[3]?`<div class="cite from">Source: ${esc(s[3])}</div>`:''}</section>`).join('')}
// The player is only created on click, so opening a page sends nothing to YouTube.
const ytLink=v=>`https://www.youtube.com/watch?v=${v[0]}${v[3]?'&amp;t='+v[3]+'s':''}`;
const video=v=>`<div class="vid"><p class="label">Watch</p><button class="play" data-vid="${v[0]}" data-start="${v[3]}" data-title="${esc(v[1])}"><i aria-hidden="true">▶</i><span><b>${esc(v[1])}</b><small>${esc(v[2])} · plays from YouTube</small></span></button><a class="small" href="${ytLink(v)}" target="_blank" rel="noopener">Open on YouTube</a></div>`;
function play(b){const d=b.dataset,f=document.createElement('iframe');f.src=`https://www.youtube-nocookie.com/embed/${d.vid}?autoplay=1&controls=1&fs=1&rel=0&playsinline=1&start=${d.start}`;f.title=d.title;f.allow='autoplay; encrypted-media; fullscreen; picture-in-picture; clipboard-write; web-share; accelerometer; gyroscope';f.allowFullscreen=true;f.referrerPolicy='strict-origin-when-cross-origin';b.parentNode.classList.add('on');b.replaceWith(f);f.focus()}
function view(p){
 if(p==='home')return home();
 if(p==='formulas')return page_('Formula references','<p class="lead">Every formula has an ID. Worked steps link back here.</p>'+formulas(D.F)+pager(12));
 const n=+p.slice(1),w=D.W[n-1],qs=weekQs(n);
 if(!qs.length)return page_(`Week ${n}: ${w[1]}`,notes(n)+`<p class="lead">Worked solutions for this week are not written yet.</p><section class="card"><h3>Source questions</h3><p>${esc(w[2])}</p></section>`+pager(n));
 return page_(`Week ${n}: ${w[1]}`,notes(n)+`<div id="w${n}-questions"></div><p class="lead">${esc(w[3]||'')}</p>`+groups(qs).map(([k,l,g])=>`<details class="qgrp" open id="w${n}-${k.toLowerCase()}"><summary><h2 class="sec">${l}</h2><span class="n">${g.length} questions</span></summary>${g.map(([q,i])=>card(q,i)).join('')}</details>`).join('')+pager(n));
}
function side(){
 const cur=location.hash.slice(1);
 $('#side').innerHTML=`<a class="solo" href="#home" ${page==='home'?'aria-current="page"':''}>Home</a>`+D.W.map(w=>{const qs=weekQs(w[0]),on=page==='w'+w[0];
  return `<details ${on?'open':''}><summary>Week ${w[0]}: ${esc(w[1])}</summary><ul>${(D.N||{})[w[0]]?`<li><a href="#w${w[0]}-intro" ${cur==='w'+w[0]+'-intro'?'aria-current="true"':''}>Introduction and explanation</a></li>`:''}${qs.length?groups(qs).map(([k,l,g])=>`<li><details class="grp" ${g.some(([q,i])=>cur==='q'+i)?'open':''}><summary><span>${l} <span class="n">${g.length}</span></span></summary><ul>${g.map(([q,i])=>`<li><a href="#q${i}" title="${esc(q.src+' · '+q.title)}" ${cur==='q'+i?'aria-current="true"':''}>${esc(q.src.replace(k+' ',''))}: ${esc(q.title)}</a></li>`).join('')}</ul></details></li>`).join(''):`<li><a class="none" href="#w${w[0]}">Not written yet</a></li>`}</ul></details>`}).join('')+
  `<a class="solo" href="#formulas" ${page==='formulas'?'aria-current="page"':''}>Formula references</a>`;
}
let page='';
function route(){
 let h=location.hash.slice(1)||'home',target=null;
 if(/^q\d+$/.test(h)&&D.Q[+h.slice(1)]){target=h;h='w'+D.Q[+h.slice(1)].w}
 else if(/^w\d+-(intro|questions)$/.test(h)){target=h;h=h.split('-')[0]}
 else if(/^f-/.test(h)&&FM[h.slice(2)]){target=h;h='formulas'}
 if(!/^(home|w([1-9]|1[01])|formulas)$/.test(h))h='home';
 if(h!==page){page=h;$('#main').innerHTML=view(h);document.title=(h==='home'?'':(h==='formulas'?'Formula references':`Week ${h.slice(1)}`)+' · ')+'Physics Study Guide'}
 side();document.body.classList.remove('open');$('#menu').setAttribute('aria-expanded','false');
 if(target){const el=document.getElementById(target);if(el){const g=el.closest('details');if(g)g.open=true;el.scrollIntoView({block:'start'});if(target.startsWith('f-')){el.classList.add('flash');setTimeout(()=>el.classList.remove('flash'),1600)}}}
 else scrollTo(0,0);
}
new ResizeObserver(()=>document.documentElement.style.setProperty('--hh',$('.top').offsetHeight+'px')).observe($('.top'));
function show(p){location.hash=p;route()}
function theme(t){const r=document.documentElement;t==='auto'?r.removeAttribute('data-theme'):r.dataset.theme=t;$('#theme').value=t;try{localStorage.setItem('physics-guide-theme',t)}catch(_){}}
function more(i,all){const q=D.Q[i],c=$('#q'+i),box=c.querySelector('.steps'),b=c.querySelector('[data-step]');do{const n=box.children.length;if(n<q.steps.length)box.insertAdjacentHTML('beforeend',step(q.steps[n],n))}while(all&&box.children.length<q.steps.length);const n=box.children.length;b.disabled=n===q.steps.length;c.querySelector('[data-all]').hidden=b.disabled;b.textContent=b.disabled?'All steps shown':`Show step ${n+1} of ${q.steps.length}`}
// Answer checking for practice questions. num() reads what was typed: 3 439.2, 3,439.2, -10, −10, 2.4e3, 36.9×10^6.
// Exact forms work too: 3√2, 3sqrt2, 490/3, 100π, 100pi, (√3/2)*4.
function num(s){s=s.replace(/[−–]/g,'-').replace(/[\s,]/g,'').replace(/×10\^?/,'e').replace(/sqrt/gi,'√').replace(/pi/gi,'π');if(s&&isFinite(s))return +s;
 if(!s||!/^[\d.eE+\-*/()√π]+$/.test(s))return NaN;
 const t=s.replace(/([\d.)π])(?=[√π(])/g,'$1*').replace(/π(?=[\d.])/g,'π*').replace(/√(\d*\.?\d+)/g,'Math.sqrt($1)').replace(/√\(/g,'Math.sqrt(').replace(/π/g,'Math.PI');
 try{const v=Function('"use strict";return('+t+')')();return typeof v==='number'&&isFinite(v)?v:NaN}catch(e){return NaN}}
function close(typed,want){
  // Within 1% (forgives 3-sig-fig rounding), or 0.01 when the answer is 0.
  // The size is what's checked: many answers give the direction as a word, e.g. "250 N (left)".
  const a=Math.abs(typed),b=Math.abs(want);
  return b===0?a<=0.01:Math.abs(a-b)<=0.01*b;
}
document.addEventListener('submit',e=>{const f=e.target.closest('form.try');if(!f)return;e.preventDefault();const q=D.Q[+f.dataset.try];let ok=0,done=0;
 f.querySelectorAll('input').forEach((el,j)=>{const x=num(el.value),m=el.parentNode.querySelector('b');el.className='';m.className='';m.textContent='';if(!el.value.trim())return;done++;if(isNaN(x)){m.textContent='not a number';m.className='bad';el.className='bad';return}const g=close(x,q.chk[j][1]);ok+=g;el.className=m.className=g?'ok':'bad';m.textContent=g?'✓':'✗'});
 f.querySelector('.res').textContent=done?`${ok} of ${q.chk.length} correct`+(ok===q.chk.length?'. Nice.':''):'Type an answer first.'});
document.addEventListener('click',e=>{const b=e.target.closest('button');if(!b||b.closest('form.try'))return;const d=b.dataset;
 if(d.step!==undefined)more(+d.step);else if(d.all!==undefined)more(+d.all,true);else if(d.vid)play(b);
 else if(b.id==='menu'){const o=document.body.classList.toggle('open');b.setAttribute('aria-expanded',o)}});
// search
const IDX=[...QI.map(([q,i])=>({h:'#q'+i,t:`${q.src}: ${q.title}`,s:`Week ${q.w}`,k:(q.src+' '+q.title+' '+q.text+' week '+q.w).toLowerCase()})),
 ...D.F.map(f=>({h:'#f-'+f[0],t:`${f[0]} ${f[1]}`,s:'Formula · '+f[2],k:(f.join(' ')).toLowerCase()})),
 ...D.W.map(w=>({h:'#w'+w[0],t:`Week ${w[0]}: ${w[1]}`,s:w[4]||'',k:('week '+w[0]+' '+w[1]+' '+(w[4]||'')).toLowerCase()}))];
let sel=0;
function find(v){const terms=v.toLowerCase().split(/\s+/).filter(Boolean),R=$('#results');if(!terms.length){R.hidden=true;return}
 const hits=IDX.filter(x=>terms.every(t=>x.k.includes(t))).slice(0,12);sel=0;
 R.innerHTML=hits.length?hits.map((x,j)=>`<a href="${x.h}" ${j?'':'aria-selected="true"'}>${esc(x.t)}<small>${esc(x.s)}</small></a>`).join(''):'<p>No matches.</p>';R.hidden=false}
const Q=$('#q');Q.value='';Q.addEventListener('input',()=>find(Q.value));
Q.addEventListener('keydown',e=>{const as=[...$('#results').querySelectorAll('a')];
 if(e.key==='ArrowDown'||e.key==='ArrowUp'){e.preventDefault();if(!as.length)return;sel=(sel+(e.key==='ArrowDown'?1:-1)+as.length)%as.length;as.forEach((a,j)=>a.setAttribute('aria-selected',j===sel))}
 else if(e.key==='Enter'&&as[sel]){location.hash=as[sel].getAttribute('href').slice(1);Q.blur();$('#results').hidden=true}
 else if(e.key==='Escape'){$('#results').hidden=true;Q.blur()}});
document.addEventListener('click',e=>{if(!e.target.closest('.search'))$('#results').hidden=true;else if(e.target.closest('#results a')){$('#results').hidden=true;Q.value=''}});
document.addEventListener('keydown',e=>{if((e.metaKey||e.ctrlKey)&&e.key.toLowerCase()==='k'){e.preventDefault();Q.focus();Q.select()}});
$('#theme').addEventListener('change',e=>theme(e.target.value));
let saved='auto';try{saved=localStorage.getItem('physics-guide-theme')||'auto'}catch(_){}
theme(saved);addEventListener('hashchange',route);route();
"""

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>Physics Study Guide</title>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<style>
{TOKENS}{LAYOUT}{comp}</style>
</head>
<body>
{BODY}<script>
const D=/*DATA*/;
{JS}</script>
</body>
</html>
"""
open(os.path.join(HERE, "template.html"), "w", encoding="utf-8").write(html)
print("template.html written", len(html))
