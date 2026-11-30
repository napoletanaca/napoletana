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
}
