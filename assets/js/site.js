/* Maheshwar Flooring Industries — shared interactions */
(()=>{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const FINE=matchMedia('(hover:hover) and (pointer:fine)').matches;
const store={get(k,d){try{return JSON.parse(localStorage.getItem(k))??d}catch(e){return d}},set(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};

/* ---------- curtain: preloader + page transitions ---------- */
const cur=$('#curtain');
if(cur){
  let first=true;try{first=!sessionStorage.getItem('mfil-seen');sessionStorage.setItem('mfil-seen','1')}catch(e){}
  const lift=()=>{cur.classList.add('up')};
  if(RM){cur.classList.add('up')}
  else if(first){requestAnimationFrame(()=>cur.classList.add('show'));setTimeout(lift,750)}
  else{cur.classList.add('show');setTimeout(lift,120)}
  window.addEventListener('pageshow',e=>{if(e.persisted){cur.classList.remove('down');cur.classList.add('up')}});
  if(!RM)
  document.addEventListener('click',e=>{
    const a=e.target.closest('a[href]');if(!a||e.defaultPrevented||e.metaKey||e.ctrlKey||e.shiftKey||a.target==='_blank'||a.hasAttribute('download'))return;
    const u=new URL(a.href,location.href);if(u.origin!==location.origin||(u.pathname===location.pathname&&u.hash)||u.protocol.indexOf('http')!==0)return;
    e.preventDefault();cur.classList.add('down');requestAnimationFrame(()=>{cur.classList.remove('down','up');cur.classList.add('show');setTimeout(()=>location.href=a.href,400)});
  });
}

/* ---------- header ---------- */
const hd=$('.hd'),pr=$('#prog');let ly=0;
function onScroll(){const y=scrollY,solid=y>40||document.body.dataset.solid==='1';hd&&hd.classList.toggle('solid',solid);
  const hide=y>ly&&y>500&&!$('.drawer.open');hd&&hd.classList.toggle('hide',hide);document.body.classList.toggle('hd-on',!hide);ly=y;
  const h=document.documentElement.scrollHeight-innerHeight;pr&&(pr.style.transform=`scaleX(${h>0?y/h:0})`);
  const tt=$('.totop');if(tt){tt.classList.toggle('on',y>900);const c=$('circle.pg',tt);c&&(c.style.strokeDashoffset=151*(1-(h>0?y/h:0)))}
  par();hscroll();layers();}
let tk=false;addEventListener('scroll',()=>{if(!tk){tk=true;requestAnimationFrame(()=>{onScroll();tk=false})}},{passive:true});
addEventListener('resize',()=>{sizeH();onScroll()});
$('.totop')&&($('.totop').onclick=()=>scrollTo({top:0,behavior:RM?'auto':'smooth'}));

/* mega menu (click for touch / keyboard) */
$$('.mm>button').forEach(b=>b.addEventListener('click',()=>{const m=b.parentElement;const o=!m.classList.contains('open');$$('.mm').forEach(x=>x.classList.remove('open'));m.classList.toggle('open',o);b.setAttribute('aria-expanded',o)}));
document.addEventListener('click',e=>{if(!e.target.closest('.mm'))$$('.mm').forEach(x=>x.classList.remove('open'))});

/* drawer */
const dr=$('.drawer');if(dr){$('.burger').onclick=()=>{dr.classList.add('open');$$('a',dr).forEach((a,i)=>a.style.transitionDelay=(.15+i*.03)+'s')};$('.drawer .x').onclick=()=>dr.classList.remove('open');$$('a',dr).forEach(a=>a.addEventListener('click',()=>dr.classList.remove('open')))}
addEventListener('keydown',e=>{if(e.key==='Escape'){dr&&dr.classList.remove('open');$$('.mm').forEach(x=>x.classList.remove('open'));$('.bd2')&&$('.bd2').classList.remove('open')}});

/* ---------- split headings ---------- */
$$('.split').forEach(h=>{if(h.dataset.done)return;h.dataset.done=1;const walk=n=>{[...n.childNodes].forEach(c=>{if(c.nodeType===3){const f=document.createDocumentFragment();c.textContent.split(/(\s+)/).forEach(t=>{if(!t)return;if(/^\s+$/.test(t)){f.append(t);return}const w=document.createElement('span');w.className='w';const s=document.createElement('span');s.textContent=t;w.append(s);f.append(w)});c.replaceWith(f)}else if(c.nodeType===1&&!c.classList.contains('w'))walk(c)})};walk(h);
  $$('.w>span',h).forEach((s,i)=>s.style.transitionDelay=(i*.055)+'s')});

/* ---------- reveal ---------- */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12,rootMargin:'0px 0px -6% 0px'});
$$('.rv,.split,.mask,.stg,.map').forEach(el=>io.observe(el));
$$('.stg').forEach(g=>[...g.children].forEach((c,i)=>c.style.transitionDelay=(i%8*.07)+'s'));
$$('.hero .split').forEach(h=>setTimeout(()=>h.classList.add('in'),RM?0:(cur&&!cur.classList.contains('up')?900:150)));

/* counters */
const ioc=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;ioc.unobserve(e.target);const el=e.target,n=+el.dataset.n,s=n>1000?1990:0,t1=performance.now();if(RM){el.textContent=n;return}
  (function f(t){const k=Math.min(1,(t-t1)/1600),v=Math.round(s+(n-s)*(1-(1-k)**3));el.textContent=v;if(k<1)requestAnimationFrame(f)})(t1)}),{threshold:.6});
$$('[data-n]').forEach(el=>ioc.observe(el));

/* parallax */
const pars=$$('[data-par]');const parOn=new Set();{const io3=new IntersectionObserver(es=>es.forEach(e=>e.isIntersecting?parOn.add(e.target.firstElementChild?e.target:e.target):parOn.delete(e.target)),{rootMargin:'100px'});pars.forEach(im=>{im._p=im.parentElement;io3.observe(im._p)});}
function par(){if(RM)return;for(const im of pars){if(!parOn.has(im._p))continue;const r=im._p.getBoundingClientRect();const p=(r.top+r.height/2-innerHeight/2)/innerHeight;im.style.transform=`translate3d(0,${(-p*100*+im.dataset.par)}%,0) scale(1.12)`}
  const hv=$('.hero .bg');if(hv&&scrollY<innerHeight*1.2){hv.style.transform=`translate3d(0,${scrollY*.25}px,0) scale(${1+scrollY/innerHeight*.08})`}}

/* ---------- horizontal pinned scroll ---------- */
const hss=$$('.hs');const near=new Set();const ion=new IntersectionObserver(es=>es.forEach(e=>e.isIntersecting?near.add(e.target):near.delete(e.target)),{rootMargin:'200px'});
function sizeH(){hss.forEach(h=>{const t=$('.track',h);if(innerWidth<=820||RM){h.style.height='';return}h.style.height=(t.scrollWidth-innerWidth+innerHeight+120)+'px'})}
function hscroll(){if(innerWidth<=820||RM)return;hss.forEach(h=>{if(!near.has(h))return;const r=h.getBoundingClientRect(),t=$('.track',h),max=t.scrollWidth-innerWidth;const p=Math.min(1,Math.max(0,-r.top/(h.offsetHeight-innerHeight)));t.style.transform=`translate3d(${-p*max}px,0,0)`;const b=$('.bar i',h);b&&(b.style.transform=`scaleX(${p})`)})}
sizeH();

/* ---------- layers (exploded vinyl) ---------- */
const lys=$$('.ly');lys.forEach(l=>ion.observe(l));hss.forEach(h=>ion.observe(h));
function layers(){lys.forEach(l=>{if(!near.has(l)&&innerWidth>900)return;const L=$$('.lay',l),items=$$('.lylist div',l);let p;
  if(innerWidth<=900||RM){p=.75}else{const r=l.getBoundingClientRect();p=Math.min(1,Math.max(0,-r.top/(l.offsetHeight-innerHeight)))}
  const n=L.length,act=Math.min(n-1,Math.floor(p*n*0.999));
  L.forEach((el,i)=>{const off=(i-(n-1)/2)*(14+p*58);el.style.transform=`translateY(calc(-50% + ${off}px)) rotateX(58deg) rotateZ(-32deg)`;el.style.opacity=1});
  items.forEach((d,i)=>d.classList.toggle('on',i===act))})}

/* ---------- tilt + magnetic ---------- */
if(FINE&&!RM){
  $$('.tilt').forEach(c=>{c.addEventListener('mousemove',e=>{const r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;c.style.transform=`perspective(900px) rotateY(${x*6}deg) rotateX(${-y*6}deg) translateY(-4px)`});c.addEventListener('mouseleave',()=>c.style.transform='')});
  $$('.btn,.vp').forEach(b=>{b.addEventListener('mousemove',e=>{const r=b.getBoundingClientRect();b.style.transform=`translate(${(e.clientX-r.left-r.width/2)*.18}px,${(e.clientY-r.top-r.height/2)*.28}px)`});b.addEventListener('mouseleave',()=>b.style.transform='')});
  /* cursor */
  const c=document.createElement('div');c.className='cur';const d=document.createElement('div');d.className='dot';document.body.append(c,d);
  let mx=innerWidth/2,my=innerHeight/2,cx=mx,cy=my;addEventListener('mousemove',e=>{mx=e.clientX;my=e.clientY;d.style.transform=`translate3d(${mx}px,${my}px,0)`});
  let run=false;const loop=()=>{cx+=(mx-cx)*.22;cy+=(my-cy)*.22;c.style.transform=`translate3d(${cx}px,${cy}px,0)`;if(Math.abs(mx-cx)+Math.abs(my-cy)>.3)requestAnimationFrame(loop);else run=false};addEventListener('mousemove',()=>{if(!run){run=true;requestAnimationFrame(loop)}},{passive:true});
  document.addEventListener('mouseover',e=>{const t=e.target.closest('[data-cursor],a,button,summary,select,input,textarea');c.classList.remove('big','link');c.textContent='';if(!t)return;if(t.dataset.cursor){c.classList.add('big');c.textContent=t.dataset.cursor}else c.classList.add('link')});
}

/* ---------- tabs ---------- */
$$('[data-tabs]').forEach(tb=>{const k=tb.dataset.tabs,bs=[...tb.children],ps=$$(`[data-pane="${k}"]`);bs.forEach((b,i)=>b.addEventListener('click',()=>{bs.forEach(x=>x.setAttribute('aria-selected',x===b));ps.forEach((p,j)=>{p.hidden=j!==i;if(j===i){p.style.animation='none';void p.offsetWidth;p.style.animation=''}})}))});

/* ---------- sub-nav / side-nav active ---------- */
const links=$$('.subnav a,.side nav a');
if(links.length){const ioS=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)links.forEach(a=>a.classList.toggle('on',a.getAttribute('href')==='#'+e.target.id))}),{rootMargin:'-40% 0px -55% 0px'});
  links.map(a=>document.getElementById(a.getAttribute('href').slice(1))).filter(Boolean).forEach(s=>ioS.observe(s))}

/* ---------- videos: play only when visible; respect motion ---------- */
$$('video[data-auto]').forEach(v=>{const o=new IntersectionObserver(es=>{if(es[0].isIntersecting&&!RM&&!v.dataset.user){v.play().catch(()=>{})}else v.pause()},{threshold:.15});o.observe(v)});
const vp=$('#vp'),hv=$('#hv');if(vp&&hv){const ic=()=>{$('#vpi').setAttribute('d',hv.paused?'M7 4l13 8-13 8z':'M6 4h4v16H6zM14 4h4v16h-4z');vp.setAttribute('aria-label',hv.paused?'Play background film':'Pause background film')};vp.onclick=()=>{if(hv.paused){delete hv.dataset.user;hv.play()}else{hv.dataset.user=1;hv.pause()}ic()};hv.onplay=hv.onpause=ic}

/* ---------- hero ribbons + ambient worlds ---------- */
function ribbons(cv){const cx=cv.getContext('2d');let w,h;const rs=()=>{const d=1;w=cv.clientWidth;h=cv.clientHeight;cv.width=w*d;cv.height=h*d;cx.setTransform(d,0,0,d,0,0)};rs();addEventListener('resize',rs);
  const R=[['79,205,200',.9],['42,154,207',.7],['29,92,154',.6],['255,255,255',.35]];let vis=true;new IntersectionObserver(e=>vis=e[0].isIntersecting).observe(cv);
  const draw=t=>{cx.clearRect(0,0,w,h);R.forEach(([c,a],k)=>{for(let j=0;j<7;j++){cx.beginPath();const off=k*1.7+j*.1;for(let x=0;x<=w;x+=24){const y=h*.62+Math.sin(x*.0024+t*.00035+off)*h*.18+Math.sin(x*.006-t*.0005+k)*h*.06+j*3.6-k*14;x?cx.lineTo(x,y):cx.moveTo(x,y)}cx.strokeStyle=`rgba(${c},${a*(1-j/7)*.4})`;cx.lineWidth=1;cx.stroke()}})};
  if(RM){draw(0);return}let lt=0;(function loop(t){if(vis&&!document.hidden&&t-lt>33){lt=t;draw(t)}requestAnimationFrame(loop)})(0)}
$$('canvas.rib').forEach(ribbons);
function ambient(sec){const cv=document.createElement('canvas');cv.className='amb';sec.prepend(cv);const cx=cv.getContext('2d');let w,h,P=[];
  const rs=()=>{const d=1;w=sec.clientWidth;h=sec.clientHeight;cv.width=w*d;cv.height=h*d;cx.setTransform(d,0,0,d,0,0);const n=Math.min(FINE?42:22,Math.round(w*h/34000));P=Array.from({length:n},()=>({x:Math.random()*w,y:Math.random()*h,vx:(Math.random()-.5)*.25,vy:(Math.random()-.5)*.25,r:Math.random()*1.6+.6}))};rs();addEventListener('resize',rs);
  let vis=false,mx=-999,my=-999;new IntersectionObserver(e=>vis=e[0].isIntersecting).observe(sec);sec.addEventListener('mousemove',e=>{const r=sec.getBoundingClientRect();mx=e.clientX-r.left;my=e.clientY-r.top});
  const step=()=>{cx.clearRect(0,0,w,h);for(const p of P){p.x+=p.vx;p.y+=p.vy;if(p.x<0||p.x>w)p.vx*=-1;if(p.y<0||p.y>h)p.vy*=-1;const dm=Math.hypot(p.x-mx,p.y-my);if(dm<140){p.x+=(p.x-mx)/dm*.6;p.y+=(p.y-my)/dm*.6}
      cx.fillStyle='rgba(60,196,190,.55)';cx.beginPath();cx.arc(p.x,p.y,p.r,0,7);cx.fill()}
    if(FINE)for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++){const a=P[i],b=P[j],dx=a.x-b.x,dy=a.y-b.y;if(dx*dx+dy*dy>14400)continue;const d=Math.sqrt(dx*dx+dy*dy);if(d<120){cx.strokeStyle=`rgba(42,154,207,${(1-d/120)*.22})`;cx.lineWidth=1;cx.beginPath();cx.moveTo(a.x,a.y);cx.lineTo(b.x,b.y);cx.stroke()}}};
  if(RM){step();return}let lt=0;(function loop(t){if(vis&&!document.hidden&&t-lt>33){lt=t;step()}requestAnimationFrame(loop)})(0)}
$$('.world').forEach(ambient);

/* ---------- export map ---------- */
const mapEl=$('#arcs');if(mapEl){const M={lon0:-15,lon1:150,lat0:62,lat1:-15,W:1000,H:460},pj=(lo,la)=>[(lo-M.lon0)/(M.lon1-M.lon0)*M.W,(M.lat0-la)/(M.lat0-M.lat1)*M.H];
  const home=pj(79.55,28.93),D=[['United Kingdom','Europe',-1.5,52.5],['Saudi Arabia','Middle East',46.7,24.7],['UAE (Dubai)','Middle East',55.3,25.2],['China','East Asia',113,30],['Vietnam','South-East Asia',106,16],['Singapore','South-East Asia',103.8,1.35]];
  let g='';D.forEach(([n,r,lo,la],i)=>{const [x,y]=pj(lo,la),mx=(home[0]+x)/2,my=Math.min(home[1],y)-Math.abs(x-home[0])*.32-20,len=Math.round(Math.hypot(x-home[0],y-home[1])*1.5),sg=n==='Singapore';
    g+=`<path class="arc" style="--len:${len};animation-delay:${i*.18}s" d="M${home[0].toFixed(1)} ${home[1].toFixed(1)}Q${mx.toFixed(1)} ${my.toFixed(1)} ${x.toFixed(1)} ${y.toFixed(1)}"/><g class="pin" data-m="${i}"><circle class="r" cx="${x}" cy="${y}" r="5" style="animation-delay:${i*.3}s"/><circle class="p" cx="${x}" cy="${y}" r="5"/><text x="${x+(sg?-12:10)}" y="${y+(sg?20:-10)}" text-anchor="${sg?'end':'start'}">${n}</text></g>`});
  g+=`<g><circle cx="${home[0]}" cy="${home[1]}" r="7" fill="#fff"/><text x="${home[0]+12}" y="${home[1]+5}" style="fill:#fff;font:600 14px Montserrat">Sitarganj</text></g>`;mapEl.innerHTML=g;
  const ul=$('#mkl');if(ul){ul.innerHTML=D.map(([n,r],i)=>`<li data-m="${i}"><span>${n}</span><small>${r}</small></li>`).join('');$$('li',ul).forEach(li=>{li.onmouseenter=()=>$$('.pin').forEach(p=>p.style.opacity=p.dataset.m===li.dataset.m?1:.25);li.onmouseleave=()=>$$('.pin').forEach(p=>p.style.opacity=1)})}}

/* ---------- marquee ---------- */
const mq=$('#marq');if(mq){const t=mq.innerHTML;mq.innerHTML=t+t}

/* ---------- product filters ---------- */
const pg=$('#pg');if(pg){let fv='all',fa='all';const run=()=>{let n=0;$$('.pc',pg).forEach(c=>{const sh=(fv==='all'||c.dataset.v===fv)&&(fa==='all'||c.dataset.a.split(' ').includes(fa));c.classList.toggle('hid',!sh);c.classList.remove('pop');if(sh){n++;void c.offsetWidth;c.style.animationDelay=(n%6)*.05+'s';c.classList.add('pop')}});$('#none').hidden=n>0};
  $$('#vt button').forEach(b=>b.onclick=()=>{$$('#vt button').forEach(x=>x.setAttribute('aria-pressed',x===b));fv=b.dataset.v;run()});
  $$('#af button').forEach(b=>b.onclick=()=>{$$('#af button').forEach(x=>x.setAttribute('aria-pressed',x===b));fa=b.dataset.a;run()});
  $('#clr')&&($('#clr').onclick=()=>{$$('#vt button')[0].click();$$('#af button')[0].click()});
  const q=new URLSearchParams(location.search).get('v');if(q){const b=$(`#vt button[data-v="${q}"]`);b&&b.click()}}

/* ---------- sample basket ---------- */
let bag=store.get('mfil-samples',[]);const bk=$('.bk'),bd2=$('.bd2');
function rb(){if(!bk)return;$('b',bk).textContent=bag.length;bk.classList.toggle('on',bag.length>0);const ul=$('ul',bd2);ul.innerHTML=bag.length?bag.map((s,i)=>`<li><span></span><button type="button" data-i="${i}" aria-label="Remove">×</button></li>`).join(''):'<li>No designs yet.</li>';$$('li span',ul).forEach((s,i)=>s.textContent=bag[i]);$$('li button',ul).forEach(b=>b.onclick=()=>{bag.splice(+b.dataset.i,1);save()})}
function save(){store.set('mfil-samples',bag);rb()}
window.addSample=n=>{if(bag.includes(n)){toast(n+' is already in your sample request');return}if(bag.length>=6){toast('Sample request is full (6 designs)');bd2&&bd2.classList.add('open');return}bag.push(n);save();toast('Added to sample request: '+n);if(bk){bk.classList.remove('bump');void bk.offsetWidth;bk.classList.add('bump')}};
if(bk){bk.onclick=()=>bd2.classList.add('open');$('.bdx',bd2).onclick=()=>bd2.classList.remove('open');$('.bgo',bd2).onclick=()=>{store.set('mfil-prefill',{type:'Sample request',msg:'Please send samples of: '+bag.join(', ')+'.'});location.href=bd2.dataset.contact}}
$$('[data-sample]').forEach(b=>b.addEventListener('click',()=>window.addSample(b.dataset.sample)));
rb();

/* ---------- forms ---------- */
$$('form.form').forEach(f=>{const pre=store.get('mfil-prefill',null);if(pre&&$('[name=type]',f)){$('[name=type]',f).value=pre.type;$('[name=msg]',f)&&($('[name=msg]',f).value=pre.msg);store.set('mfil-prefill',null)}
  const qt=new URLSearchParams(location.search).get('type');if(qt&&$('[name=type]',f)){[...$('[name=type]',f).options].forEach(o=>{if(o.value.toLowerCase().startsWith(qt.toLowerCase()))$('[name=type]',f).value=o.value})}
  f.addEventListener('submit',e=>{e.preventDefault();const n=($('[name=name]',f)||{}).value||'',em=($('[name=email]',f)||{}).value||'',ok=$('.ok',f);ok.style.display='block';
    if(!n.trim()||!/^\S+@\S+\.\S+$/.test(em)){ok.textContent='Please add your name and a valid email address.';return}
    ok.textContent=`Thank you, ${n.trim()}. Online submission will be connected when the site goes live; meanwhile please email maheshwarflooringindustriesltd@gmail.com.`})});

/* ---------- state dealer finder ---------- */
const stb=$('#stb');stb&&(stb.onclick=()=>{const o=$('#sto');o.style.display='block';o.textContent=`Dealer list for ${$('#st').value} is being compiled. Our sales team will connect you with the nearest distributor — use the contact form.`});

/* ---------- floor visualiser ---------- */
const vz=$('#vzc');if(vz&&window.MFILViz){const base=vz.dataset.base;let viz=null,k='original';const start=()=>{if(!viz){viz=MFILViz(vz,{base});viz.set('original')}};
  new IntersectionObserver((es,o)=>{if(es[0].isIntersecting){start();o.disconnect()}},{rootMargin:'400px'}).observe(vz);
  $$('#sw button').forEach(b=>b.onclick=async()=>{start();$$('#sw button').forEach(x=>x.setAttribute('aria-pressed',x===b));k=b.dataset.k;const nm=b.querySelector('span').textContent;$('#vzl').textContent=k==='original'?'Original floor':nm+' · loading…';await viz.set(k,base+'tx_'+k+'.jpg',b.dataset.kind);if(b.getAttribute('aria-pressed')==='true')$('#vzl').textContent=k==='original'?'Original floor':nm});
  $('#vzadd')&&($('#vzadd').onclick=()=>{const b=$('#sw button[aria-pressed=true]');window.addSample(k==='original'?'PVC Flooring (SUNSHINE)':'Floor design: '+b.querySelector('span').textContent)})}

/* ---------- SUNSHINE roll calculator ---------- */
const cl=$('#cl');if(cl){const calc=()=>{const l=+cl.value||0,w=+$('#cw').value||0,ws=+$('#cs').value,a=l*w*(1+ws);$('#ra').textContent=a?a.toFixed(1)+' m²':'—';$('#r2').textContent=a?Math.ceil(a/70*10)/10:'—';$('#r15').textContent=a?Math.ceil(a/52.5*10)/10:'—'};['#cl','#cw','#cs'].forEach(s=>$(s).addEventListener('input',calc));calc()}

/* ---------- smooth scroll (desktop) ---------- */
if(false&&window.Lenis){const l=new Lenis({lerp:.11,smoothWheel:true});(function r(t){l.raf(t);requestAnimationFrame(r)})(0);$$('a[href^="#"]').forEach(a=>a.addEventListener('click',e=>{const t=document.getElementById(a.getAttribute('href').slice(1));if(t){e.preventDefault();l.scrollTo(t,{offset:-90})}}))}

/* ===== v3 interactions ===== */
function toast(msg){const t=$('.toast');if(!t)return;t.textContent=msg;t.classList.add('on');clearTimeout(t._t);t._t=setTimeout(()=>t.classList.remove('on'),2600)}
window.mfilToast=toast;
/* button label roll */
$$('.btn').forEach(b=>{if(b.querySelector('.rl'))return;const tn=[...b.childNodes].find(n=>n.nodeType===3&&n.textContent.trim());if(!tn)return;const t=tn.textContent.trim();const w=document.createElement('span');w.className='rl';w.innerHTML='<span></span><span aria-hidden="true"></span>';w.children[0].textContent=t;w.children[1].textContent=t;tn.replaceWith(w)});
/* ripple */
document.addEventListener('pointerdown',e=>{const b=e.target.closest('.btn,.pill-row button,.sbtn');if(!b||RM)return;const r=b.getBoundingClientRect(),d=Math.max(r.width,r.height),s=document.createElement('span');s.className='rp';s.style.cssText=`width:${d}px;height:${d}px;left:${e.clientX-r.left-d/2}px;top:${e.clientY-r.top-d/2}px`;if(getComputedStyle(b).position==='static')b.style.position='relative';b.style.overflow='hidden';b.append(s);setTimeout(()=>s.remove(),750)});
/* spotlight */
if(FINE){document.addEventListener('pointermove',e=>{const c=e.target.closest('.card,.qk,.doc,.pc');if(!c)return;const r=c.getBoundingClientRect();c.style.setProperty('--mx',(e.clientX-r.left)+'px');c.style.setProperty('--my',(e.clientY-r.top)+'px')},{passive:true})}
/* hero mouse parallax */
const hw=$('.hero .wrap');if(hw&&FINE&&!RM){const h=hw.parentElement;h.addEventListener('pointermove',e=>{const x=e.clientX/innerWidth-.5,y=e.clientY/innerHeight-.5;hw.style.transform=`translate3d(${x*-14}px,${y*-10}px,0)`});h.addEventListener('pointerleave',()=>hw.style.transform='')}
/* marquee responds to scroll velocity */
const mqd=$('#marq');if(mqd&&!RM){let last=scrollY,v=0,run=false,vis=false;new IntersectionObserver(e=>vis=e[0].isIntersecting).observe(mqd);const f=()=>{const d=scrollY-last;last=scrollY;v+=(d-v)*.12;mqd.style.transform=`skewX(${Math.max(-10,Math.min(10,-v*.45))}deg)`;if(Math.abs(v)>.05&&vis)requestAnimationFrame(f);else{run=false;mqd.style.transform=''}};addEventListener('scroll',()=>{if(vis&&!run){run=true;last=scrollY;requestAnimationFrame(f)}},{passive:true})}
/* smooth accordions */
$$('details').forEach(d=>{const s=$('summary',d);s.addEventListener('click',e=>{if(RM)return;e.preventDefault();if(d.open){const h=d.offsetHeight;d.style.height=h+'px';requestAnimationFrame(()=>{d.style.transition='height .4s cubic-bezier(.2,.7,.1,1)';d.style.height=s.offsetHeight+'px'});setTimeout(()=>{d.open=false;d.style.height='';d.style.transition=''},400)}else{const h0=d.offsetHeight;d.open=true;const h1=d.scrollHeight;d.style.height=h0+'px';requestAnimationFrame(()=>{d.style.transition='height .45s cubic-bezier(.2,.7,.1,1)';d.style.height=h1+'px'});setTimeout(()=>{d.style.height='';d.style.transition=''},460)}})});
/* lightbox */
const lb=$('.lb');if(lb){const items=$$('.gi'),im=$('img',lb);let i=0;const show=k=>{i=(k+items.length)%items.length;im.src=items[i].dataset.full;im.style.animation='none';void im.offsetWidth;im.style.animation=''};
  items.forEach((g,k)=>g.onclick=()=>{show(k);lb.hidden=false;$('.lbx',lb).focus()});$('.lbx',lb).onclick=()=>lb.hidden=true;$('.lbp',lb).onclick=()=>show(i-1);$('.lbn',lb).onclick=()=>show(i+1);
  lb.addEventListener('click',e=>{if(e.target===lb)lb.hidden=true});addEventListener('keydown',e=>{if(lb.hidden)return;if(e.key==='Escape')lb.hidden=true;if(e.key==='ArrowRight')show(i+1);if(e.key==='ArrowLeft')show(i-1)})}
/* site search */
const sr=$('.srch'),root=document.body.dataset.root||'';
if(sr){const inp=$('input',sr),ul=$('.sres',sr);let sel=-1;
  const esc=t=>t.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  const hl=(t,q)=>{let o=esc(t);q.forEach(w=>{if(w.length>1)o=o.replace(new RegExp('('+w.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+')','ig'),'<mark>$1</mark>')});return o};
  const run=()=>{const q=inp.value.toLowerCase().trim().split(/\s+/).filter(Boolean),I=window.MFIL_INDEX||[];sel=-1;
    if(!q.length){ul.innerHTML='';return}
    const r=I.map(p=>{const T=p.t.toLowerCase(),D=(p.d+' '+p.k).toLowerCase();let s=0;for(const w of q){if(T.includes(w))s+=5;else if(D.includes(w))s+=1;else return null}return [s,p]}).filter(Boolean).sort((a,b)=>b[0]-a[0]).slice(0,8);
    ul.innerHTML=r.length?r.map(([,p],k)=>`<li><a href="${root}${p.u}" style="animation-delay:${k*.04}s"><b>${hl(p.t,q)}</b><small>${hl(p.d.slice(0,140),q)}</small></a></li>`).join(''):'<li class="none">No results. Try “flooring”, “IPO” or “export”.</li>'};
  const open=()=>{sr.classList.add('open');dr&&dr.classList.remove('open');setTimeout(()=>inp.focus(),60)},close=()=>{sr.classList.remove('open')};
  $$('[data-search]').forEach(b=>b.addEventListener('click',open));$('.sx',sr).onclick=close;sr.addEventListener('click',e=>{if(e.target===sr)close()});
  inp.addEventListener('input',run);
  addEventListener('keydown',e=>{if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='k'){e.preventDefault();open()}if(!sr.classList.contains('open'))return;if(e.key==='Escape')close();const as=$$('a',ul);if(!as.length)return;
    if(e.key==='ArrowDown'||e.key==='ArrowUp'){e.preventDefault();sel=(sel+(e.key==='ArrowDown'?1:-1)+as.length)%as.length;as.forEach((a,k)=>a.classList.toggle('on',k===sel))}if(e.key==='Enter'&&document.activeElement===inp){(as[sel]||as[0]).click()}})}
/* sliding tab content */
$$('[data-tabs] button').forEach(b=>b.addEventListener('click',()=>{const k=b.parentElement.dataset.tabs;$$(`[data-pane="${k}"]`).forEach(p=>{if(!p.hidden){p.style.opacity=0;p.style.transform='translateY(10px)';requestAnimationFrame(()=>{p.style.transition='opacity .45s,transform .5s cubic-bezier(.2,.7,.1,1)';p.style.opacity=1;p.style.transform='none'})}})}));

/* ===== v4: compare, share, print, recently viewed, filters, cookie ===== */
$$('[data-print]').forEach(b=>b.onclick=()=>print());
$$('[data-share]').forEach(b=>b.onclick=async()=>{const d={title:document.title,url:location.href};try{if(navigator.share){await navigator.share(d);return}await navigator.clipboard.writeText(location.href);toast('Link copied to clipboard')}catch(e){}});
const rvh=$('[data-rv]');{let L=store.get('mfil-rv',[]);if(rvh){const [s,n,im]=rvh.dataset.rv.split('|');L=[{s,n,im},...L.filter(x=>x.s!==s)].slice(0,6);store.set('mfil-rv',L)}
  const box=$('.rvw');if(box){const cur=rvh?rvh.dataset.rv.split('|')[0]:'';const items=L.filter(x=>x.s!==cur);if(items.length){box.hidden=false;const pre=rvh?'':'products/';$('.rvl',box).innerHTML=items.map(x=>`<a href="${pre}${x.s}.html"><img src="${rvh?'../':''}img/${x.im}.jpg" alt=""><span></span></a>`).join('');$$('.rvl span',box).forEach((sp,i)=>sp.textContent=items[i].n)}}}
const af=$('#artf');if(af){$$('button',af).forEach(b=>b.onclick=()=>{$$('button',af).forEach(x=>x.setAttribute('aria-pressed',x===b));let n=0;$$('#arts .art').forEach(c=>{const sh=b.dataset.c==='all'||c.dataset.cat===b.dataset.c;c.classList.toggle('hid',!sh);if(sh){c.style.animation='none';void c.offsetWidth;c.style.animation=`pop .6s var(--ease) ${(n++%6)*.05}s both`}})})}
const cmp=$('#cmp');if(cmp&&window.MFIL_PRODUCTS){const D=window.MFIL_PRODUCTS,SUN=window.MFIL_SUN||{},sels=$$('.cmpsel select');
  const ph='<span class="ph">To be updated</span>';const esc=t=>String(t).replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));
  const draw=()=>{const ks=sels.map(s=>s.value);cmp.innerHTML=ks.map(k=>{if(!k)return '<div class="empty">Choose a product</div>';const p=D[k],sun=k==='pvc-flooring';
    const row=(l,v)=>`<dt>${l}</dt><dd>${v}</dd>`;return `<div class="c"><img src="img/${p.img}.jpg" alt=""><div class="b"><small class="note" style="margin:0">${esc(p.v)}</small><h3 style="margin-top:4px">${esc(p.n)}</h3><p class="note">${esc(p.s)}</p><dl>${row('Typical uses',esc(p.apps.join(', ')))}${row('Thickness',sun?SUN['Thickness']:ph)}${row('Width',sun?SUN['Roll width']:ph)}${row('Roll length',sun?SUN['Roll length']:ph)}${row('Finish',sun?SUN['Surface texture']:ph)}</dl><div class="cta" style="margin-top:16px"><a class="btn ln" href="products/${k}.html">View</a><button class="btn ink" type="button" data-add="${esc(p.n)}">Add sample</button></div></div></div>`}).join('');
    $$('[data-add]',cmp).forEach(b=>b.onclick=()=>window.addSample(b.dataset.add));const u=new URL(location.href);u.searchParams.set('p',ks.filter(Boolean).join(','));history.replaceState(null,'',u)};
  const q=(new URLSearchParams(location.search).get('p')||'').split(',').filter(k=>D[k]);q.slice(0,3).forEach((k,i)=>sels[i].value=k);sels.forEach(s=>s.onchange=draw);draw()}
const ck=$('.cookie');if(ck&&!store.get('mfil-ck',false)){setTimeout(()=>ck.hidden=false,2500);$('button',ck).onclick=()=>{store.set('mfil-ck',true);ck.hidden=true}}

/* ===== v5: before/after showcase, document library ===== */
const ba=$('#ba');if(ba){const set=x=>{ba.style.setProperty('--x',(Math.max(0,Math.min(1,x))*100)+'%')};let drag=false;
  const mv=e=>{const r=ba.getBoundingClientRect();set((e.clientX-r.left)/r.width)};
  ba.addEventListener('pointerdown',e=>{drag=true;ba.setPointerCapture(e.pointerId);mv(e)});ba.addEventListener('pointermove',e=>{if(drag||e.pointerType==='mouse')mv(e)});ba.addEventListener('pointerup',()=>drag=false);
  ba.addEventListener('pointerleave',()=>{if(!drag)set(.5)});
  $$('#badots button').forEach(b=>b.onclick=()=>{$$('#badots button').forEach(x=>x.setAttribute('aria-pressed',x===b));const im=$('.af',ba);im.style.opacity=0;setTimeout(()=>{im.src='img/'+b.dataset.img+'.jpg';im.onload=()=>im.style.opacity=1},200)});
  if(!RM){let t0=null;const io2=new IntersectionObserver(es=>{if(es[0].isIntersecting&&!t0){t0=1;let s=performance.now();(function f(t){const k=Math.min(1,(t-s)/1600);set(.5+Math.sin(k*Math.PI*2)*.28*(1-k));if(k<1)requestAnimationFrame(f)})(s)}},{threshold:.5});io2.observe(ba)}}
const dll=$('#dll');if(dll){const run=()=>{const q=$('#dlq').value.toLowerCase(),t=$('#dlt').value,v=$('#dlv').value;let n=0;$$('.dl-row',dll).forEach(r=>{const sh=(!q||r.textContent.toLowerCase().includes(q))&&(!t||r.dataset.t===t)&&(!v||r.dataset.v===v);r.classList.toggle('hid',!sh);if(sh)n++});$('#dln').textContent=n+' documents'};['#dlq','#dlt','#dlv'].forEach(s=>$(s).addEventListener('input',run));run()}

const yr=$('#yr');yr&&(yr.textContent=new Date().getFullYear());
onScroll();
})();
