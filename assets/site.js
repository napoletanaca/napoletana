{
const $=id=>document.getElementById(id);
const lang=document.documentElement.lang==='en'?'en':'fr';
const esc=v=>String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));

/* Remember the language chosen with the FR/EN switch */
for(const a of document.querySelectorAll('[data-setlang]'))a.addEventListener('click',()=>{try{localStorage.setItem('np-lang',a.dataset.setlang)}catch(e){}});
try{localStorage.setItem('np-lang',lang)}catch(e){}

/* Pizza drawing, seeded so it is the same on every visit */
const svg=$('pizza');
if(svg){
  let seed=7;const rnd=()=>(seed=seed*16807%2147483647)/2147483647;
  let g='<defs><radialGradient id="cr" cx="45%" cy="40%" r="60%"><stop offset="70%" stop-color="#f2c27c"/><stop offset="100%" stop-color="#c98a3e"/></radialGradient><radialGradient id="sa" cx="42%" cy="38%" r="70%"><stop offset="0" stop-color="#d9452c"/><stop offset="1" stop-color="#a82a18"/></radialGradient></defs>';
  g+='<ellipse cx="318" cy="322" rx="286" ry="286" fill="#000" opacity=".22"/><g class="spin"><circle cx="300" cy="300" r="282" fill="url(#cr)"/>';
  for(let i=0;i<90;i++){const a=rnd()*6.283,r=248+rnd()*30,s=3+rnd()*9,x=(300+Math.cos(a)*r).toFixed(1),y=(300+Math.sin(a)*r).toFixed(1);g+=`<ellipse cx="${x}" cy="${y}" rx="${s.toFixed(1)}" ry="${(s*.7).toFixed(1)}" transform="rotate(${(a*57).toFixed(0)} ${x} ${y})" fill="#3b2216" opacity="${(.45+rnd()*.45).toFixed(2)}"/>`}
  g+='<circle cx="300" cy="300" r="236" fill="url(#sa)"/>';
  for(let i=0;i<60;i++){const a=rnd()*6.283,r=rnd()*226;g+=`<circle cx="${(300+Math.cos(a)*r).toFixed(1)}" cy="${(300+Math.sin(a)*r).toFixed(1)}" r="${(2+rnd()*5).toFixed(1)}" fill="#8f1f10" opacity=".35"/>`}
  const blobs=[[210,190],[350,170],[440,280],[300,300],[180,330],[390,410],[260,440],[150,240],[330,390]];
  for(const[x,y]of blobs)for(let k=0;k<5;k++){const dx=(rnd()-.5)*46,dy=(rnd()-.5)*40,r=18+rnd()*16;g+=`<circle cx="${(x+dx+2).toFixed(1)}" cy="${(y+dy+4).toFixed(1)}" r="${r.toFixed(1)}" fill="#e9cfa8"/>`}
  for(const[x,y]of blobs){for(let k=0;k<5;k++){const dx=(rnd()-.5)*46,dy=(rnd()-.5)*40,r=17+rnd()*15;g+=`<circle cx="${(x+dx).toFixed(1)}" cy="${(y+dy).toFixed(1)}" r="${r.toFixed(1)}" fill="#fbf4e6"/>`}g+=`<circle cx="${x+6}" cy="${y-8}" r="5" fill="#c67a2c" opacity=".55"/>`}
  for(const[x,y,r]of[[260,240,20],[410,220,-40],[230,390,70],[350,350,130],[460,360,-10],[300,180,95]])g+=`<g transform="translate(${x} ${y}) rotate(${r})"><path d="M0,-34 C22,-20 22,18 0,34 C-22,18 -22,-20 0,-34Z" fill="#256b2a"/><path d="M0,-34 C22,-20 22,18 0,34Z" fill="#2f8a34"/><path d="M0,-28 L0,30" stroke="#6fb872" stroke-width="2"/></g>`;
  for(let i=0;i<8;i++){const a=rnd()*6.283,r=rnd()*200;g+=`<ellipse cx="${(300+Math.cos(a)*r).toFixed(1)}" cy="${(300+Math.sin(a)*r).toFixed(1)}" rx="${(6+rnd()*8).toFixed(1)}" ry="3" fill="#fff6c8" opacity=".35"/>`}
  svg.innerHTML=g+'</g>';
}

/* News filter: items are already in the page, the chips only hide and show them */
const chips=$('chips');
if(chips)chips.addEventListener('click',e=>{
  const b=e.target.closest('[data-t]');if(!b)return;
  const t=b.dataset.t;
  for(const c of chips.querySelectorAll('[data-t]'))c.setAttribute('aria-pressed',String(c===b));
  for(const it of document.querySelectorAll('#newsList .item'))it.hidden=!(t==='*'||it.dataset.tag===t);
});

/* Dough calculator */
if($('n')){
  const S={fr:{balls:(n,w,t)=>`${n} pâton${n>1?'s':''} de ${w} g, soit ${t} g de pâte`,F:'Farine',W:'Eau',Sa:'Sel',Y:'Levure',loc:'fr-CA'},
           en:{balls:(n,w,t)=>`${n} dough ball${n>1?'s':''} of ${w} g, ${t} g of dough in total`,F:'Flour',W:'Water',Sa:'Salt',Y:'Yeast',loc:'en-CA'}}[lang];
  const presets=[{n:6,w:270,h:65,s:2.8,f:'0.12'},{n:3,w:450,h:62,s:2.2,f:'0.12'},{n:1,w:620,h:73,s:2.3,f:'0.15'},{n:1,w:930,h:80,s:2.6,f:'0.2'}];
  const ids=['n','w','h','s','y','f'];
  let saved={};try{saved=JSON.parse(localStorage.getItem('pd-calc')||'{}')}catch(e){}
  const st=Object.assign({},presets[0],{y:'1'},saved);
  for(const k of ids)if(st[k]!==undefined)$(k).value=st[k];
  const g1=v=>v<10?v.toLocaleString(S.loc,{minimumFractionDigits:1,maximumFractionDigits:1}):Math.round(v).toLocaleString(S.loc);
  const calc=()=>{
    const n=Math.max(1,+$('n').value||1),w=Math.max(50,+$('w').value||250),hp=+$('h').value,h=hp/100,s=(+$('s').value||2.5)/100,yr=+$('f').value/100*(+$('y').value);
    const total=n*w,flour=total/(1+h+s+yr);
    $('hv').textContent=hp+' %';
    $('total').textContent=S.balls(n,w,g1(total));
    const rows=[[S.F,flour],[S.W,flour*h],[S.Sa,flour*s],[S.Y+' '+$('y').selectedOptions[0].textContent.toLowerCase(),flour*yr]];
    $('rows').innerHTML=rows.map(([k,v])=>`<div class="row"><span>${esc(k)}</span><b>${g1(v)} g</b></div>`).join('');
    for(const b of document.querySelectorAll('#presets [data-p]')){const p=presets[+b.dataset.p];b.setAttribute('aria-pressed',String(p.n==n&&p.w==w&&p.h==hp&&p.s==+$('s').value&&p.f==$('f').value))}
    try{const o={};for(const k of ids)o[k]=$(k).value;localStorage.setItem('pd-calc',JSON.stringify(o))}catch(e){}
  };
  $('presets').addEventListener('click',e=>{const b=e.target.closest('[data-p]');if(!b)return;const p=presets[+b.dataset.p];for(const k of['n','w','h','s','f'])$(k).value=p[k];calc()});
  for(const k of ids)$(k).addEventListener('input',calc);
  calc();
}

/* Search: the index is a small JSON file generated by build.py, loaded on first use */
const panel=$('spanel'),sbtn=$('sbtn');
if(panel&&sbtn){
  const q=$('sq'),res=$('sres'),hint=$('shint');
  const norm=v=>String(v||'').normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase();
  let idx=null,loading=null;
  const load=()=>loading||(loading=fetch(panel.dataset.index).then(r=>r.json()).then(d=>{idx=d.map(o=>({...o,nt:norm(o.t),nx:norm(o.x)}));}).catch(()=>{idx=[]}));
  const snip=(x,words)=>{const n=norm(x);let i=-1;for(const w of words){i=n.indexOf(w);if(i>=0)break}const a=Math.max(0,i-50);return(a>0?'…':'')+x.slice(a,a+150)+(x.length>a+150?'…':'')};
  const run=()=>{
    const words=norm(q.value).split(/\s+/).filter(w=>w.length>1);
    if(!words.length){res.innerHTML='';hint.textContent=q.value.trim()?panel.dataset.hint:'';return}
    if(!idx){load().then(run);return}
    const hits=[];
    for(const o of idx){
      let score=0,ok=true;
      for(const w of words){const inT=o.nt.includes(w),inX=o.nx.includes(w);if(!inT&&!inX){ok=false;break}score+=inT?3:1}
      if(ok)hits.push([score,o]);
    }
    hits.sort((a,b)=>b[0]-a[0]);
    hint.textContent=hits.length?'':panel.dataset.none;
    res.innerHTML=hits.slice(0,25).map(([,o])=>`<li><a href="${esc(o.u)}"${o.e?' target="_blank" rel="noopener"':''}><span class="sk">${esc(o.k)}</span><b>${esc(o.t)}</b><span class="sx">${esc(snip(o.x,words))}</span></a></li>`).join('');
  };
  const open=()=>{panel.hidden=false;sbtn.setAttribute('aria-expanded','true');load();q.focus();q.select()};
  const close=()=>{panel.hidden=true;sbtn.setAttribute('aria-expanded','false');sbtn.focus()};
  sbtn.addEventListener('click',()=>panel.hidden?open():close());
  $('sclose').addEventListener('click',close);
  q.addEventListener('input',run);
  res.addEventListener('click',e=>{if(e.target.closest('a'))panel.hidden=true});
  document.addEventListener('keydown',e=>{
    if(e.key==='Escape'&&!panel.hidden){close()}
    else if(e.key==='/'&&panel.hidden&&!/input|textarea|select/i.test(document.activeElement.tagName)){e.preventDefault();open()}
  });
}

/* Home hero scene: a pizzaiolo tossing dough in front of a wood-fired oven, drawn in the band's reds */
const scene=$('scene');
if(scene){
  let seed=11;const rnd=()=>(seed=seed*16807%2147483647)/2147483647;
  let g=`<defs>
<radialGradient id="fadeg" cx="64%" cy="80%" r="78%"><stop offset=".55" stop-color="#fff"/><stop offset="1" stop-color="#000"/></radialGradient>
<mask id="fade"><rect width="600" height="560" fill="url(#fadeg)"/></mask>
<linearGradient id="fadelg"><stop offset="0" stop-color="#000"/><stop offset=".22" stop-color="#fff"/></linearGradient>
<mask id="fadel"><rect x="0" y="0" width="600" height="600" fill="url(#fadelg)"/></mask>
<radialGradient id="glowg"><stop offset="0" stop-color="#ffb347" stop-opacity=".75"/><stop offset=".45" stop-color="#ff7a2a" stop-opacity=".35"/><stop offset="1" stop-color="#c8281e" stop-opacity="0"/></radialGradient>
<linearGradient id="shirt" x1="0" x2="1"><stop offset=".55" stop-color="#fff8f2"/><stop offset="1" stop-color="#ffd2a8"/></linearGradient>
<linearGradient id="slab" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#f6ede2"/><stop offset="1" stop-color="#dccbbb"/></linearGradient>
</defs>`;
  /* wall: faint tiles, a darker dado, a shelf of bottles, all fading into the red */
  g+='<g mask="url(#fadel)"><g mask="url(#fade)">';
  for(let x=0;x<=600;x+=38)g+=`<path d="M${x} 0V318" stroke="#b5231a" stroke-width="1.5"/>`;
  for(let y=0;y<=318;y+=38)g+=`<path d="M0 ${y}H600" stroke="#b5231a" stroke-width="1.5"/>`;

  g+='<rect x="40" y="150" width="190" height="9" rx="2" fill="#8c1a12"/>';
  [[52,92,14,'#2f6b3a'],[72,104,16,'#7d1712'],[94,84,13,'#1f5a30'],[116,110,12,'#9a1e15'],[136,96,15,'#3b7d45'],[160,118,12,'#8c1a12'],[180,100,14,'#2f6b3a'],[202,112,13,'#7d1712']].forEach(([x,y,w,c])=>{g+=`<path d="M${x} 150V${y+20}q0-8 ${w*.3}-12V${y}h${w*.4}v${8}q${w*.3} 4 ${w*.3}12V150Z" fill="${c}"/><path d="M${x+3} 146V${y+24}" stroke="#d9473a" stroke-width="1.5" opacity=".5"/>`});
  g+='</g></g>';
  /* green majolica tiles: run across the whole band, behind the text column too */
  g+='<rect x="-1600" y="318" width="2300" height="134" fill="#1f6b3a"/>';
  for(let x=-1598;x<=640;x+=34)for(let y=322;y<452;y+=34){g+=`<rect x="${x}" y="${y}" width="30" height="30" rx="2" fill="#24794a"/><path d="M${x+15} ${y+5}l10 10-10 10-10-10Z" fill="#2f8a57"/>`}
  g+='<rect x="-1600" y="312" width="2300" height="8" fill="#e9e0cf"/><rect x="-1600" y="320" width="2300" height="3" fill="#174f2b"/><rect x="-1600" y="450" width="2300" height="4" fill="#174f2b"/>';
  /* floor */
  g+='<rect x="0" y="452" width="620" height="160" fill="#ad2219" mask="url(#fadel)"/>';
  /* oven */
  g+='<path d="M300 440V300A172 150 0 0 1 644 300V440Z" fill="#8f1b13"/>';
  g+='<path d="M306 300A166 144 0 0 1 638 300" fill="none" stroke="#a8261b" stroke-width="6" opacity=".7"/>';
  for(let i=0;i<14;i++){const x=318+rnd()*270,y=210+rnd()*200;g+=`<rect x="${x.toFixed(0)}" y="${y.toFixed(0)}" width="30" height="11" rx="2" fill="#7f170f" opacity=".7"/>`}
  g+='<path d="M404 440V378A66 58 0 0 1 536 378V440Z" fill="#7a160f"/><path d="M414 440V380A56 50 0 0 1 526 380V440Z" fill="#2a0d08"/>';
  g+='<ellipse class="sc-glow" cx="470" cy="410" rx="230" ry="150" fill="url(#glowg)"/>';
  g+='<path class="sc-f1" d="M438 440C432 414 448 404 446 380C462 400 466 414 462 440Z" fill="#f6a23a"/>';
  g+='<path class="sc-f2" d="M458 440C455 406 474 394 472 362C492 396 494 414 488 440Z" fill="#ff7f2a"/>';
  g+='<path class="sc-f1" d="M480 440C480 420 492 412 492 394C504 414 504 428 500 440Z" fill="#ffd36b"/>';
  g+='<g fill="#5a120c"><rect x="432" y="432" width="56" height="9" rx="4"/><rect x="462" y="426" width="50" height="9" rx="4" transform="rotate(-9 487 430)"/></g>';
  g+='<rect x="296" y="438" width="320" height="16" fill="#7a160f"/>';
  /* logs on the floor */
  g+='<g>'+[[520,506],[548,506],[576,506],[534,484],[562,484]].map(([x,y])=>`<rect x="${x-14}" y="${y-12}" width="70" height="24" rx="11" fill="#5a120c"/><circle cx="${x-12}" cy="${y}" r="11" fill="#b5552f"/><circle cx="${x-12}" cy="${y}" r="5" fill="#8a3a1f"/>`).join('')+'</g>';
  /* peel leaning on the oven */
  g+='<path d="M372 446L344 262" stroke="#6b3a22" stroke-width="7" stroke-linecap="round"/><ellipse cx="340" cy="240" rx="22" ry="30" fill="#8a5232" transform="rotate(-9 340 240)"/>';
  /* pizzaiolo */
  g+='<g>';
  g+='<path d="M178 452C176 372 206 350 245 350C284 350 314 372 312 452Z" fill="url(#shirt)"/>';
  g+='<path d="M206 392H284L280 452H210Z" fill="#fff" opacity=".92"/><path d="M206 392H284" stroke="#e8dccd" stroke-width="2"/>';
  g+='<rect x="233" y="322" width="24" height="32" rx="6" fill="#d9956c"/>';
  g+='<path d="M226 346Q245 358 264 346L258 368Q245 362 232 368Z" fill="#1f7a3f"/><path d="M240 352l5 22 5-22Z" fill="#18632f"/>';
  g+='<circle cx="245" cy="300" r="29" fill="#e3a37c"/><path d="M262 278A29 29 0 0 1 262 322" stroke="#ff9a4a" stroke-width="4" fill="none" opacity=".8"/>';
  g+='<path d="M229 311C236 318 254 318 261 311" stroke="#4a2a1c" stroke-width="4" fill="none" stroke-linecap="round"/><circle cx="253" cy="296" r="2.6" fill="#3a2016"/>';
  g+='<rect x="216" y="252" width="58" height="32" rx="6" fill="#fff8f2"/><ellipse cx="245" cy="252" rx="34" ry="14" fill="#fff"/><path d="M216 280H274" stroke="#e8dccd" stroke-width="2"/>';
  g+='<g class="sc-arms">';
  g+='<path d="M200 380L178 322" stroke="#fff8f2" stroke-width="20" stroke-linecap="round"/><path d="M178 322L188 252" stroke="#e3a37c" stroke-width="14" stroke-linecap="round"/><circle cx="189" cy="246" r="9" fill="#e3a37c"/>';
  g+='<path d="M290 380L312 322" stroke="#ffe6cf" stroke-width="20" stroke-linecap="round"/><path d="M312 322L300 252" stroke="#e8a87e" stroke-width="14" stroke-linecap="round"/><circle cx="299" cy="246" r="9" fill="#e8a87e"/>';
  g+='</g>';
  g+='<ellipse class="sc-dough" cx="244" cy="232" rx="66" ry="11" fill="#f5dcaa" stroke="#e5c27f" stroke-width="2"/>';
  for(let i=0;i<7;i++)g+=`<circle class="sc-flour" style="animation-delay:${(i*.37).toFixed(2)}s" cx="${(200+rnd()*90).toFixed(0)}" cy="${(244+rnd()*10).toFixed(0)}" r="${(1.5+rnd()*1.8).toFixed(1)}" fill="#fff8f2"/>`;
  g+='</g>';
  /* marble counter with dough balls */
  g+='<g mask="url(#fadel)">';
  g+='<rect x="-10" y="446" width="440" height="20" fill="url(#slab)"/><path d="M40 452q40 6 90-2M220 458q50-6 110 2" stroke="#c9b6a3" stroke-width="1.5" fill="none"/>';
  g+='<rect x="-10" y="466" width="440" height="160" fill="#9e1c14"/><path d="M-10 466H430" stroke="#7d1712" stroke-width="3"/>';
  [[60,436],[104,438],[148,436]].forEach(([x,y])=>{g+=`<ellipse cx="${x}" cy="${y+4}" rx="21" ry="5" fill="#000" opacity=".15"/><ellipse cx="${x}" cy="${y}" rx="19" ry="12" fill="#f3dcb4"/><ellipse cx="${x-5}" cy="${y-4}" rx="7" ry="3" fill="#fff8ea" opacity=".8"/>`});
  /* basil pot */
  g+='<path d="M378 446l-6-34h52l-6 34Z" fill="#b5552f"/><rect x="368" y="406" width="60" height="9" rx="3" fill="#c9673c"/>';
  [[398,398,0],[384,392,-35],[412,390,35],[392,378,-15],[406,376,20],[398,366,0],[380,374,-55],[418,372,55]].forEach(([x,y,r])=>{g+=`<g transform="translate(${x} ${y}) rotate(${r})"><path d="M0-14C9-8 9 7 0 14C-9 7-9-8 0-14Z" fill="#2e8b3a"/><path d="M0-14C9-8 9 7 0 14Z" fill="#3fa34a"/><path d="M0-10V12" stroke="#7cc47f" stroke-width="1.2"/></g>`});
  g+='</g>';
  scene.innerHTML=g;
}

/* News ticker: pause button */
const tb=$('tbtn');
if(tb){const tk=tb.closest('.ticker');tb.addEventListener('click',()=>{const p=tk.classList.toggle('paused');tb.setAttribute('aria-pressed',String(p));tb.setAttribute('aria-label',p?tb.dataset.play:tb.dataset.pause);tb.firstElementChild.textContent=p?'▶':'❚❚'})}
}
