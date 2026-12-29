const $=s=>document.querySelector(s),safe=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c])), motion=matchMedia('(prefers-reduced-motion: reduce)');let projects=[],toolData=[],paused=motion.matches;const gallery=$('#gallery'),modal=$('#modal');
function links(p){return (p.live?'<a class="button primary" target="_blank" rel="noopener" href="'+safe(p.live)+'">Live demo</a>':'<span class="unavailable">Live demo unavailable</span>')+'<a class="button" target="_blank" rel="noopener" href="'+safe(p.repo)+'">GitHub</a>'}
const key=t=>String(t).toLowerCase().replace(/[^a-z0-9]/g,'');
const matches=(p,t)=>!t||[...p.stack,...(p.documentedTools||[])].some(s=>key(s)===key(t));
function techBadge(t){let a=toolData.find(x=>key(x.name)===key(t));return '<button type="button" class="tech-badge" data-tech="'+safe(t)+'" title="Browse projects using '+safe(t)+'">'+(a?'<img src="'+safe(a.image)+'" alt="" loading="lazy">':'')+safe(t)+'</button>'}
function card(p,duplicate=false){return '<article class="project" '+(duplicate?'aria-hidden="true"':'')+'><button class="thumbButton" data-project="'+safe(p.id)+'" aria-label="View '+safe(p.title)+' case study"><img class="thumb" loading="lazy" src="'+safe(p.image)+'" alt="'+safe(p.title)+' · '+safe(p.imageType)+'"></button><div class="cardbody"><div class="meta"><span>'+safe(p.category)+'</span><span>'+safe(p.imageType)+'</span></div><h3>'+safe(p.title)+'</h3><p>'+safe(p.description)+'</p><div class="tags">'+p.stack.map(techBadge).join('')+'</div><div class="cardactions">'+links(p)+'<button class="button" data-project="'+safe(p.id)+'">Case study</button></div></div></article>'}
function renderGrid(){let q=$('#search').value.toLowerCase(),cat=$('#category').value,t=$('#tech').value;let list=projects.filter(p=>(!cat||p.category===cat||(cat==='AI/ML'&&['Machine Learning','Computer Vision','NLP','Predictive Analytics'].includes(p.category))||(cat==='Analytics'&&['Data Analytics','Geospatial Analytics','Predictive Analytics','Power BI','Tableau'].includes(p.category)))&&matches(p,t)&&[p.title,p.description,p.category,...p.stack,...(p.documentedTools||[])].join(' ').toLowerCase().includes(q));$('#resultCount').textContent=list.length+' of '+projects.length+' projects'+(t?' using '+t:'');$('#grid').innerHTML=list.map(p=>card(p)).join('')||'<p>No matching projects.</p>'}
function browse(cat='',tech=''){ $('#browse').hidden=false;$('#all').setAttribute('aria-expanded','true');$('#all').textContent='Hide project grid';if(modal.open)modal.close();$('#search').value='';$('#category').value=cat;$('#tech').value=[...$('#tech').options].find(o=>key(o.value)===key(tech))?.value||'';renderGrid();$('#browse').scrollIntoView({behavior:motion.matches?'instant':'smooth'}) }
function detail(p){$('#detail').innerHTML='<p class="eyebrow">'+safe(p.category)+'</p><h2>'+safe(p.title)+'</h2><img class="thumb" src="'+safe(p.image)+'" alt="'+safe(p.imageType)+'"><p>'+safe(p.imageType)+'</p><h3>Overview</h3><p>'+safe(p.description)+'</p><h3>Technical stack</h3><div class="tags">'+(p.stack.length?p.stack.map(techBadge).join(''):'Documentation unavailable')+'</div><h3>Documented features</h3>'+(p.features.length?'<ul>'+p.features.map(f=>'<li>'+safe(f)+'</li>').join('')+'</ul>':'<p>Consult source repository for feature details.</p>')+'<h3>Scope and limitations</h3><p>'+safe(p.limit)+'</p><p>'+safe(p.doc)+' · '+safe(p.verification)+(p.updated?' · Updated '+safe(p.updated.slice(0,10)):'')+'</p><div class="actions">'+links(p)+'</div>';modal.showModal()}
document.addEventListener('click',e=>{let b=e.target.closest('[data-project]');if(b){let p=projects.find(p=>p.id===b.dataset.project);if(p)detail(p)}let c=e.target.closest('[data-category]');if(c)browse(c.dataset.category);let t=e.target.closest('[data-tech]');if(t)browse('',t.dataset.tech)});
$('#close').onclick=()=>modal.close();modal.onclick=e=>{if(e.target===modal)modal.close()};$('#menu').onclick=()=>{let show=$('#navlinks').classList.toggle('open');$('#menu').setAttribute('aria-expanded',show)};$('#navlinks').onclick=()=>{$('#navlinks').classList.remove('open');$('#menu').setAttribute('aria-expanded','false')};
$('#theme').onclick=()=>{let l=document.body.classList.toggle('light');try{localStorage.setItem('theme',l?'light':'dark')}catch{}};try{if(localStorage.getItem('theme')==='light')document.body.classList.add('light')}catch{}
function setPause(){gallery.classList.toggle('paused',paused);$('#pause').textContent=paused?'Play galleries':'Pause galleries';$('#pause').setAttribute('aria-pressed',paused)}$('#pause').onclick=()=>{paused=!paused;setPause()};setPause();$('#all').onclick=()=>{if($('#browse').hidden)browse();else{$('#browse').hidden=true;$('#all').textContent='View all 16 projects';$('#all').setAttribute('aria-expanded','false')}};['search','category','tech'].forEach(s=>$('#'+s).addEventListener('input',renderGrid));
async function init(){try{[projects,toolData]=await Promise.all([fetch('projects.json').then(r=>r.json()),fetch('tools.json').then(r=>r.json())]);if(projects.length!==16)throw Error('Unexpected dataset');for(let i=0;i<2;i++){let items=projects.slice(i*8,i*8+8);$('#row'+(i+1)).innerHTML=items.map(p=>card(p)).join('')+items.map(p=>card(p,true)).join('')}let cats=[...new Set(projects.map(p=>p.category))].sort(),tech=[...new Set(projects.flatMap(p=>[...p.stack,...(p.documentedTools||[])]))].sort();$('#category').add(new Option('AI/ML projects','AI/ML'));$('#category').add(new Option('Analytics projects','Analytics'));for(let c of cats)$('#category').add(new Option(c,c));for(let t of tech)$('#tech').add(new Option(t,t));renderTools();renderGrid();document.querySelectorAll('.project[aria-hidden] button,.project[aria-hidden] a').forEach(e=>e.tabIndex=-1);document.querySelectorAll('.track').forEach(track=>{let pointer=null,start=0,offset=0,animation=null;track.addEventListener('pointerdown',e=>{if(e.button!==0)return;pointer=e.pointerId;start=e.clientX;animation=track.getAnimations()[0];offset=Number(animation?.currentTime||0);});track.addEventListener('pointermove',e=>{if(pointer!==e.pointerId||!animation||Math.abs(e.clientX-start)<8)return;track.classList.add('dragging');let dur=animation.effect.getTiming().duration;let dir=track.classList.contains('reverse')?-1:1;animation.currentTime=((offset-(e.clientX-start)*dur/(track.scrollWidth/2)*dir)%dur+dur)%dur;});function end(){pointer=null;track.classList.remove('dragging')}track.addEventListener('pointerup',end);track.addEventListener('pointercancel',end);track.addEventListener('pointerleave',end)});fetch('/api/github').then(r=>r.ok?r.json():null).then(d=>{if(d?.count){$('#githubStatus').textContent=d.count+' public repositories · GitHub metadata refreshed '+d.updated;projects.forEach(p=>{let m=d.repositories?.find(r=>r.name===p.id);if(m)p.updated=m.updated_at});}}).catch(()=>{})}catch(e){gallery.textContent='Project catalogue could not be loaded.'}}
init();
/* Continuous, time-based 3D data network. Resize the canvas only when its bounds change. */
const networkCanvas=$('#network'),networkCtx=networkCanvas.getContext('2d');
const TAU=Math.PI*2;
let networkFrame=0,networkTime=0,networkLastTime=null,networkVisible=true,networkWidth=0,networkHeight=0,networkDpr=1;
// Fibonacci sphere: evenly distributed, deterministic points with no random frame-to-frame flicker.
const networkNodes=Array.from({length:74},(_,i)=>{
 const y=1-2*(i+.5)/74,rad=Math.sqrt(1-y*y),a=i*Math.PI*(3-Math.sqrt(5));
 return {x:Math.cos(a)*rad,y,z:Math.sin(a)*rad,accent:i%9===0,phase:i*.41};
});
const networkEdges=[];
for(let i=0;i<networkNodes.length;i++)for(let j=i+1;j<networkNodes.length;j++){
 const a=networkNodes[i],b=networkNodes[j],d=Math.hypot(a.x-b.x,a.y-b.y,a.z-b.z);
 if(d<.59)networkEdges.push({i,j,signal:(i*7+j*11)%17===0});
}
function sizeNetwork(){
 const w=networkCanvas.clientWidth,h=networkCanvas.clientHeight,dpr=Math.min(window.devicePixelRatio||1,2);
 if(w===networkWidth&&h===networkHeight&&dpr===networkDpr)return;
 networkWidth=w;networkHeight=h;networkDpr=dpr;
 if(w>0&&h>0){networkCanvas.width=Math.round(w*dpr);networkCanvas.height=Math.round(h*dpr)}
}
function drawNetwork(t){
 sizeNetwork();
 const w=networkWidth,h=networkHeight;if(!w||!h||!networkCtx)return;
 const ctx=networkCtx,cx=w*.5,cy=h*.5,r=Math.min(w,h)*.32;
 ctx.setTransform(networkDpr,0,0,networkDpr,0,0);ctx.clearRect(0,0,w,h);
 ctx.save();ctx.translate(cx,cy);
 // Quiet ambient halo behind the animated mesh.
 const aura=ctx.createRadialGradient(0,0,r*.05,0,0,r*1.45);
 aura.addColorStop(0,'rgba(100,129,255,.22)');aura.addColorStop(.55,'rgba(46,86,178,.10)');aura.addColorStop(1,'rgba(46,86,178,0)');
 ctx.fillStyle=aura;ctx.fillRect(-r*1.5,-r*1.5,r*3,r*3);
 const tilt=.34+.09*Math.sin(t*.23),a=t*.27,ca=Math.cos(a),sa=Math.sin(a),ct=Math.cos(tilt),st=Math.sin(tilt);
 function project(x,y,z){
  const X=x*ca+z*sa,Z=-x*sa+z*ca,Y=y*ct-Z*st,D=y*st+Z*ct;
  const scale=3.65/(3.65-D);return {x:X*r*scale,y:Y*r*scale,z:D,scale};
 }
 // Three smooth orbital ribbons; little glowing packets travel along the ribbons continuously.
 const bands=[{incl:.3,heading:.2,color:'116,148,255'},{incl:1.06,heading:2.3,color:'105,230,220'},{incl:1.9,heading:4.4,color:'152,125,255'}];
 function bandPoint(b,theta){
  const x=1.24*Math.cos(theta),y=1.24*Math.sin(theta)*Math.cos(b.incl),z=1.24*Math.sin(theta)*Math.sin(b.incl),ang=b.heading+t*.055;
  return project(x*Math.cos(ang)-y*Math.sin(ang),x*Math.sin(ang)+y*Math.cos(ang),z);
 }
 function orbitPass(front){
  bands.forEach((b,k)=>{
   for(let i=0;i<110;i++){const p=bandPoint(b,i/110*TAU),q=bandPoint(b,(i+1)/110*TAU);if(((p.z+q.z)/2>=0)!==front)continue;
    ctx.beginPath();ctx.moveTo(p.x,p.y);ctx.lineTo(q.x,q.y);ctx.strokeStyle='rgba('+b.color+','+(front?.38:.13)+')';ctx.lineWidth=front?1.2:.8;ctx.stroke();
   }
   const p=bandPoint(b,(t*(.64+k*.12)+k*2.1)%TAU);
   if((p.z>=0)===front){ctx.beginPath();ctx.arc(p.x,p.y,front?3.2:2.1,0,TAU);ctx.fillStyle='rgba('+b.color+','+(front?.98:.48)+')';ctx.shadowBlur=front?15:0;ctx.shadowColor='rgb('+b.color+')';ctx.fill();ctx.shadowBlur=0;}
  });
 }
 orbitPass(false);
 const pts=networkNodes.map(n=>project(n.x,n.y,n.z));
 const orderedEdges=networkEdges.slice().sort((a,b)=>(pts[a.i].z+pts[a.j].z)-(pts[b.i].z+pts[b.j].z));
 for(const e of orderedEdges){
  const p=pts[e.i],q=pts[e.j],depth=Math.max(0,Math.min(1,((p.z+q.z)/2+1)/2));
  ctx.beginPath();ctx.moveTo(p.x,p.y);ctx.lineTo(q.x,q.y);ctx.strokeStyle='rgba(132,165,255,'+(.055+depth*.26)+')';ctx.lineWidth=.65+depth*.45;ctx.stroke();
  if(e.signal&&depth>.36){const u=(t*.24+e.i*.073+e.j*.031)%1;ctx.beginPath();ctx.arc(p.x+(q.x-p.x)*u,p.y+(q.y-p.y)*u,1.6+depth*.65,0,TAU);ctx.fillStyle='rgba(105,230,220,'+(.36+depth*.5)+')';ctx.fill();}
 }
 // A layered core, with a gentle pulse instead of flashing.
 const pulse=1+.065*Math.sin(t*1.6),core=r*.13*pulse;
 const glow=ctx.createRadialGradient(0,0,0,0,0,core*3.2);
 glow.addColorStop(0,'rgba(160,191,255,.75)');glow.addColorStop(.35,'rgba(117,150,255,.28)');glow.addColorStop(1,'rgba(117,150,255,0)');
 ctx.fillStyle=glow;ctx.beginPath();ctx.arc(0,0,core*3.2,0,TAU);ctx.fill();
 ctx.beginPath();ctx.arc(0,0,core,0,TAU);ctx.fillStyle='#a8b9ff';ctx.fill();
 ctx.beginPath();ctx.arc(0,0,core*.47,0,TAU);ctx.fillStyle='#d6e6ff';ctx.fill();
 pts.map((p,i)=>({p,i})).sort((a,b)=>a.p.z-b.p.z).forEach(({p,i})=>{
  const n=networkNodes[i],depth=(p.z+1)/2,flicker=.92+.08*Math.sin(t*1.15+n.phase),radius=(n.accent?3.25:1.65)*p.scale;
  ctx.beginPath();ctx.arc(p.x,p.y,radius,0,TAU);
  ctx.fillStyle=n.accent?'rgba(105,230,220,'+((.45+depth*.5)*flicker)+')':'rgba(183,200,255,'+((.3+depth*.57)*flicker)+')';
  if(n.accent&&depth>.55){ctx.shadowBlur=10;ctx.shadowColor='#69e6dc'}ctx.fill();ctx.shadowBlur=0;
 });
 orbitPass(true);ctx.restore();
}
function animateNetwork(now){
 networkFrame=0;
 if(document.hidden||!networkVisible||motion.matches){networkLastTime=null;return}
 if(networkLastTime!==null)networkTime+=Math.min((now-networkLastTime)/1000,.05);
 networkLastTime=now;drawNetwork(networkTime);networkFrame=requestAnimationFrame(animateNetwork);
}
function syncNetwork(){
 if(networkFrame){cancelAnimationFrame(networkFrame);networkFrame=0}
 networkLastTime=null;drawNetwork(motion.matches?0:networkTime);
 if(!motion.matches&&!document.hidden&&networkVisible)networkFrame=requestAnimationFrame(animateNetwork);
}
if(typeof ResizeObserver!=='undefined')new ResizeObserver(()=>drawNetwork(motion.matches?0:networkTime)).observe(networkCanvas);
else addEventListener('resize',()=>drawNetwork(motion.matches?0:networkTime));
if(typeof IntersectionObserver!=='undefined')new IntersectionObserver(entries=>{networkVisible=entries[0].isIntersecting;syncNetwork()},{rootMargin:'40px'}).observe(networkCanvas);
document.addEventListener('visibilitychange',syncNetwork);
motion.addEventListener('change',syncNetwork);
syncNetwork();

document.querySelectorAll('.flip-card').forEach(btn=>btn.addEventListener('click',()=>{let turned=btn.classList.toggle('flipped');btn.setAttribute('aria-pressed',turned);btn.querySelector('.flip-front').setAttribute('aria-hidden',turned);btn.querySelector('.flip-back').setAttribute('aria-hidden',!turned)}));
let toolsPaused=motion.matches;const tg=$('#toolGallery'), tp=$('#toolPause');function applyToolPause(){tg.classList.toggle('paused',toolsPaused);tp.setAttribute('aria-pressed',toolsPaused);tp.textContent=toolsPaused?'Play tools':'Pause tools';}tp.addEventListener('click',()=>{toolsPaused=!toolsPaused;applyToolPause()});applyToolPause();function renderTools(){let data=toolData.filter(a=>projects.some(p=>matches(p,a.name)));let mid=Math.ceil(data.length/2);function logo(a,duplicate){return '<button type="button" class="logo-card" data-tech="'+safe(a.name)+'" title="Browse projects using '+safe(a.name)+'" '+(duplicate?'aria-hidden="true" tabindex="-1"':'')+'><img class="'+safe(a.slug)+'" src="'+safe(a.image)+'" alt="" loading="lazy"><span>'+safe(a.name)+'</span></button>'}for(let i=0;i<2;i++){let row=i===0?data.slice(0,mid):data.slice(mid);$('#toolRow'+(i+1)).innerHTML=row.map(a=>logo(a,false)).join('')+row.map(a=>logo(a,true)).join('')}}

/* Animated career roadmap: scroll-driven progress and visible milestone nodes. */
const roadmap=$('.roadmap'),roadmapProgress=$('#roadmapProgress'),stops=[...document.querySelectorAll('.roadmap-stop')];let roadmapQueued=false;
function updateRoadmap(){roadmapQueued=false;const box=roadmap.getBoundingClientRect();const target=window.innerHeight*.67;const amount=motion.matches?1:Math.max(0,Math.min(1,(target-box.top)/Math.max(1,box.height)));roadmapProgress.style.transform='scaleY('+amount+')';stops.forEach(stop=>{if(motion.matches||stop.getBoundingClientRect().top<window.innerHeight*.85)stop.classList.add('roadmap-reached')})}
function queueRoadmap(){if(!roadmapQueued){roadmapQueued=true;requestAnimationFrame(updateRoadmap)}}
addEventListener('scroll',queueRoadmap,{passive:true});addEventListener('resize',queueRoadmap);motion.addEventListener('change',queueRoadmap);updateRoadmap();
