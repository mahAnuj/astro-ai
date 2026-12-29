// Shubh Bhagya's sky. Drawn on a plain 2D canvas with its own perspective: no library, nothing fetched but two small pictures.
// `Sky.draw` paints one moment: the ring of twelve signs, the nine planets at their real places, and (from m=1 to m=2) the
// same sky folded into the square kundli. The bottom of the file runs it on any element marked `data-sky`.
(function(root){
const T=Math.PI*2,D=Math.PI/180,mix=(a,b,t)=>a+(b-a)*t,ease=t=>t<0?0:t>1?1:t*t*(3-2*t);
const H=[[[.5,.5],[0,1],[-.5,.5],[0,0]],[[0,1],[-.5,1],[-1,1],[-.5,.5]],[[-1,1],[-1,.5],[-1,0],[-.5,.5]],[[-.5,.5],[-1,0],[-.5,-.5],[0,0]],[[-1,0],[-1,-.5],[-1,-1],[-.5,-.5]],[[-1,-1],[-.5,-1],[0,-1],[-.5,-.5]],[[-.5,-.5],[0,-1],[.5,-.5],[0,0]],[[0,-1],[.5,-1],[1,-1],[.5,-.5]],[[1,-1],[1,-.5],[1,0],[.5,-.5]],[[.5,-.5],[1,0],[.5,.5],[0,0]],[[1,0],[1,.5],[1,1],[.5,.5]],[[1,1],[.5,1],[0,1],[.5,.5]]];
const C=[[0,.5],[-.5,.83],[-.83,.5],[-.5,0],[-.83,-.5],[-.5,-.79],[0,-.5],[.5,-.79],[.83,-.5],[.5,0],[.83,.5],[.5,.83]];
const EL=['#DE6222','#14805C','#1890AA','#3A4BC0'],R=[.7,.36,.8,.5,.9,.6,1,.5,.5],SZ=[1.25,.95,.95,.85,1.15,.95,1.45,1.1,1.05];
// s: {m:0..2, pos:[9 longitudes], lag, turn, names, signs, coins, globes, east, you, font}
function draw(c,w,h,s){
  const m=s.m,a=ease(m),f=ease(m-1),tilt=mix(56,0,a)*D,ct=Math.cos(tilt),st=Math.sin(tilt),k=Math.min(w/mix(2.34,2.1,f),h/mix(s.asp||1.62,2.1,a)),cx=w/2,cy=h*.5+mix(k*(.02-(s.up||0)),0,a);
  const ls=s.lag==null?0:Math.floor(s.lag/30),base=s.lag==null?s.turn||0:mix(180-s.lag+(s.turn||0),90-(ls*30+15),a);
  const pr=(x,y,z)=>{const d=3.4/(3.4+y*st-(z||0)*ct);return[cx+x*d*k,cy-(y*ct+(z||0)*st)*d*k,d]};
  const at=(l,r,z)=>{const t=(l+base)*D;return pr(Math.cos(t)*r,Math.sin(t)*r,z)};
  c.textAlign='center';c.textBaseline='middle';
  const fs=Math.max(12.5,Math.min(16,w/26));
  const back=[];
  for(let i=0;i<12;i++){const hn=((i-ls)%12+12)%12,mid=i*30+15,y=Math.sin((mid+base)*D);back.push([y,i,hn])}
  back.sort((p,q)=>q[0]-p[0]);
  const cs=back.map(([y,i,hn])=>{const p=at(i*30+15,.95),z=mix(k*.2*p[2],k*.17,f),q=C[hn],ap=H[hn][3],
    tx=cx+mix(q[0],ap[0],hn%3?.42:.7)*k,ty=cy-mix(q[1],ap[1],hn%3?.42:.7)*k;
    return[mix(p[0],tx,f),mix(p[1]-z*.18*(1-a),ty,f),mix(z,k*.15,f),i]});
  // planets
  const G=[],cell={};s.pos.forEach((l,i)=>{const hn=((Math.floor(l/30)-ls)%12+12)%12;(cell[hn]=cell[hn]||[]).push(i)});
  s.pos.forEach((l,i)=>{const p=at(l,R[i]*.9),e=at(l,.84),hn=((Math.floor(l/30)-ls)%12+12)%12,L=cell[hn],j=L.indexOf(i),n=L.length,dia=hn%3==0,side=!dia&&(hn%6==2||hn%6==4);
    let dx=0,dy=0;const g=.235;if(dia){dx=(n<2?0:(j%2-.5)*g*1.15);dy=-(Math.floor(j/2)-(Math.ceil(n/2)-1)/2)*g+.06*Math.sign(C[hn][1]||0)}else if(side){dy=-(j-(n-1)/2)*g}else dx=(j-(n-1)/2)*g*.98;
    const X=mix(p[0],cx+(C[hn][0]*(dia?1.04:1.03)+dx)*k,f),Y=mix(p[1],cy-(C[hn][1]*(dia?1.04:1.03)+dy)*k,f),S=mix(k*.135*p[2],k*.125,f)*SZ[i];G.push([p[2],i,X,Y,S,e])});
  G.sort((p,q)=>p[0]-q[0]);
  // Names: every name takes the place that covers least, and then each one looks again now that the others have settled.
  c.font=`600 ${fs}px ${s.font}`;
  const ov=(x,y,W,H,u,v,w,h)=>Math.max(0,(W+w)/2-Math.abs(x-u))*Math.max(0,(H+h)/2-Math.abs(y-v)),Oo=pr(0,0),yw=s.you?c.measureText(s.you).width:0,fold=f>.99;
  const cost=(x,y,tw,me)=>{let t=x-tw/2<2||x+tw/2>w-2||y<fs*.6||y>h-fs*.6?1e4:0;
    for(const l of L)if(l[0]!=me)t+=3*ov(x,y,tw+6,fs*1.05,l[1][0],l[1][1],l[4],fs*1.05);
    for(const g of G)if(g[1]!=me)t+=1.6*ov(x,y,tw,fs*.8,g[2],g[3],g[4]*.92,g[4]*.92);
    if(f<.5)for(const o of cs)t+=1.4*ov(x,y,tw,fs*.8,o[0],o[1],o[2]*.8,o[2]*.8);
    return t};
  const L=[];let you=null;
  const spots=(X,Y,S,tw)=>{const o=[];for(const e of[0,.8,1.7,2.7]){const v=S*.46+fs*(.62+e),z=S*.44+tw/2+3+e*fs*.7;for(const[p,q]of[[0,1],[1,0],[-1,0],[0,-1],[1,.6],[-1,.6],[1,-.6],[-1,-.6],[.6,1],[-.6,1],[.6,-1],[-.6,-1]])o.push([X+p*z,Y+q*v,e>1])}return o};
  if(s.you&&f<.5)L.push([-1,[Oo[0],Oo[1]+k*.035+fs*.8],Oo[0],Oo[1],yw,0]);
  for(const g of G)L.push([g[1],[g[2],g[3]+g[4]*.46+fs*.62],g[2],g[3],c.measureText(s.names[g[1]]).width,0]);
  let score=0;
  if(!fold)for(let n=0;n<4;n++){score=0;for(const l of L){const S=l[0]<0?k*.07:G.find(g=>g[1]==l[0])[4];let b=1e9;
    spots(l[2],l[3],S,l[4]).forEach((q,j)=>{const v=cost(q[0],q[1],l[4],l[0])+j*1.5;if(v<b){b=v;l[1]=q;l[5]=q[2]}});score+=b}}
  const names=L.filter(l=>l[0]>=0).map(l=>[l[0],l[1],l[2],l[3],l[5]]);you=L.find(l=>l[0]<0);
  for(const p of G)for(const q of G)if(p[1]<q[1])score+=Math.max(0,(p[4]+q[4])*.36-Math.hypot(p[2]-q[2],p[3]-q[3]))*30;
  if(s.dry)return{score,L,G,cs};
  c.clearRect(0,0,w,h);c.lineJoin='round';
  // stars
  if(f<1){c.fillStyle='#fff';let q=7;for(let i=0;i<70;i++){q=q*16807%2147483647;const x=q%w;q=q*16807%2147483647;const y=q%h;c.globalAlpha=(1-f)*(.15+(q%50)/100);c.fillRect(x,y,i%9?1:2,i%9?1:2)}c.globalAlpha=1}
  // twelve signs: ring pieces that become houses
  for(const[y,i,hn]of back){const P=[],n=8,ho=H[hn],ri=mix(.94,.0,f>0?1:0);
    const inner=mix(.93,.42,a*.0+f*0);
    for(let j=0;j<=n;j++){const t=j/n,p=at(i*30+30*t,1.06),e=t<.5?[mix(ho[0][0],ho[1][0],t*2),mix(ho[0][1],ho[1][1],t*2)]:[mix(ho[1][0],ho[2][0],t*2-1),mix(ho[1][1],ho[2][1],t*2-1)];P.push([mix(p[0],cx+e[0]*k,f),mix(p[1],cy-e[1]*k,f)])}
    for(let j=n;j>=0;j--){const p=at(i*30+30*j/n,.84);P.push([mix(p[0],cx+ho[3][0]*k,f),mix(p[1],cy-ho[3][1]*k,f)])}
    c.beginPath();P.forEach((p,j)=>j?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.closePath();
    const on=s.lag!=null&&hn==0?a:0;
    c.globalAlpha=mix(.92,1,f);c.fillStyle=EL[i%4];c.fill();if(f>0){c.globalAlpha=f;c.fillStyle=hn==0?'#2A3796':'#18205C';c.fill()}
    c.globalAlpha=1;c.strokeStyle=f>.5?'#E2C078':'#F3DDA6';c.lineWidth=mix(1.1,1.4,f);c.stroke();
    if(on&&f<1){c.globalAlpha=on*(1-f);c.lineWidth=3;c.strokeStyle='#FFD45C';c.stroke();c.globalAlpha=1}}
  // coins standing on the ring
  for(const[X,Y,S,i]of cs)if(s.coins)c.drawImage(s.coins,i*(s.cw||88),0,s.cw||88,s.cw||88,X-S/2,Y-S/2,S,S);
  // you, in the middle
  if(f<1){c.globalAlpha=1-f;const p=pr(0,0);c.fillStyle='#6FB7E8';c.beginPath();c.arc(p[0],p[1],k*.035,0,T);c.fill();c.fillStyle='#CFE3FF';c.font=`600 ${fs}px ${s.font}`;if(you)c.fillText(s.you,you[1][0],you[1][1]);c.globalAlpha=1}
  // horizon mark
  if(s.lag!=null&&f<1&&s.east){const p=at(s.lag,1.06),g=(1-ease(m*2));if(g>0){c.globalAlpha=g;c.strokeStyle='#FFD45C';c.lineWidth=2;c.beginPath();const o=pr(0,0);c.setLineDash([5,5]);c.moveTo(o[0],o[1]);c.lineTo(p[0],p[1]);c.stroke();c.setLineDash([]);c.globalAlpha=1}}
  if(f<1){c.lineWidth=1;for(const g of G){c.globalAlpha=.5*(1-f);c.strokeStyle='#DDE4FF';c.beginPath();c.moveTo(g[2],g[3]);c.lineTo(g[5][0],g[5][1]);c.stroke()}c.globalAlpha=1}
  for(const[d,i,X,Y,S]of G)if(s.globes)c.drawImage(s.globes,i*(s.gw||96),0,s.gw||96,s.gw||96,X-S/2,Y-S/2,S,S);
  c.font=`600 ${fs}px ${s.font}`;
  for(const[i,P,X,Y,far]of names){if(far){c.globalAlpha=.75;c.strokeStyle='#fff';c.lineWidth=1;c.beginPath();c.moveTo(X,Y);c.lineTo(P[0],P[1]);c.stroke();c.globalAlpha=1}}
  for(const[i,P]of names){const t=s.names[i];c.lineWidth=3.5;c.strokeStyle='#0E1440';c.strokeText(t,P[0],P[1]);c.fillStyle='#fff';c.fillText(t,P[0],P[1])}
  return{coins:cs,planets:G,names}
}
// A lit globe: e = angle between Sun and Moon in degrees (0 new, 180 full)
function globe(c,S,tx,TW,TH,e,rot){
  const im=c.createImageData(S,S),o=im.data,r=S/2-1,lx=Math.sin(e*D),lz=-Math.cos(e*D);
  for(let j=0,q=0;j<S;j++)for(let i=0;i<S;i++,q+=4){const x=(i+.5-S/2)/r,y=(j+.5-S/2)/r,n=x*x+y*y;if(n>1.03)continue;const z=Math.sqrt(Math.max(0,1-n)),u=((Math.atan2(x,z)/T+rot+2)%1)*TW|0,v=Math.min(TH-1,(Math.asin(Math.max(-1,Math.min(1,y)))/Math.PI+.5)*TH|0),g=tx[(v*TW+u)*4],l=x*lx+z*lz,b=.075+1.02*Math.pow(Math.max(0,l*1.1+.02),.7);
    o[q]=Math.min(255,g*b+3);o[q+1]=Math.min(255,g*b*.985+5);o[q+2]=Math.min(255,g*b*.95+16);o[q+3]=255*Math.max(0,Math.min(1,(1-Math.sqrt(n))*r+1))}
  c.putImageData(im,0,0)}
// The turn at which this sky is least crowded.
function calm(c,w,h,s){let b=1e18,t=0;for(let q=0;q<360;q+=12){const v=draw(c,w,h,Object.assign({},s,{turn:q,dry:1})).score;if(v<b){b=v;t=q}}return t}
root.Sky={draw,globe,ease,calm};

// ── On the page ────────────────────────────────────────────────────────────────────────────────────────────────────────
// <div data-sky='{"from":"2026-12-29","days":[[eight longitudes, Sun to Rahu]...],"names":[9],"signs":[12],"you":"You",
//   "in":"{planet} in {sign}","lang":"en"}'> holds a still picture, which stays for a visitor whose browser cannot run this.
// The slider and the line of words sit in the same [data-sky-box]. Nothing starts until the sky is near the screen.
const still=()=>matchMedia('(prefers-reduced-motion: reduce)').matches;
const load=u=>new Promise((ok,no)=>{const i=new Image;i.onload=()=>ok(i);i.onerror=no;i.src=u});
function begin(el){
  const o=JSON.parse(el.getAttribute('data-sky')),box=el.closest('[data-sky-box]')||el,range=box.querySelector('input[type=range]'),line=box.querySelector('[data-sky-line]');
  const c=document.createElement('canvas'),x=c.getContext&&c.getContext('2d');if(!x)return;
  c.setAttribute('aria-hidden','true');c.style.cssText='position:absolute;inset:0;width:100%;height:100%;touch-action:pan-y;cursor:grab';
  let w=0,h=0,day=0,turn=0,lead=0,quiet=false,coins,globes;
  // Between two evenings the planets move smoothly. The shorter way round, so 359 to 1 is two degrees and not 358.
  const at=d=>{const i=Math.min(o.days.length-1,Math.floor(d)),n=o.days[Math.min(o.days.length-1,i+1)],r=o.days[i].map((v,j)=>(v+((n[j]-v+540)%360-180)*(d-i)+360)%360);r.push((r[7]+180)%360);return r};
  const state=()=>({m:0,pos:at(day),turn:turn+lead,asp:o.asp||1.34,up:.18,names:quiet?o.names.map(()=>''):o.names,you:o.you,font:'Hind,sans-serif',coins,globes});
  const paint=()=>{if(w)draw(x,w,h,state())};
  const fit=()=>{const b=el.getBoundingClientRect(),r=Math.min(2,devicePixelRatio||1);if(!b.width||(Math.abs(b.width-w)<1&&Math.abs(b.height-h)<1))return;w=b.width;h=b.height;c.width=w*r;c.height=h*r;x.setTransform(r,0,0,r,0,0);paint()};
  const words=()=>{if(!line)return;const t=new Date(Date.parse(o.from+'T00:00:00Z')+Math.round(day)*864e5),p=at(Math.round(day));
    const when=t.toLocaleDateString(o.lang=='hi'?'hi-IN-u-nu-latn':'en-IN',{day:'numeric',month:'long',year:'numeric',timeZone:'UTC'});
    const where=(o.say||[1,0,4]).map(i=>o.in.replace('{planet}',o.names[i]).replace('{sign}',o.signs[Math.floor(p[i]/30)])).join(', ');
    line.textContent='';const b=document.createElement('strong');b.textContent=when;line.append(b,' '+where);range&&range.setAttribute('aria-valuetext',when+'. '+where)};
  Promise.all([load(o.coins),load(o.globes),document.fonts?document.fonts.load('600 15px Hind','Sun सूर्य').catch(()=>0):0]).then(([a,b])=>{
    coins=a;globes=b;el.append(c);fit();if(!w)return;
    turn=calm(x,w,h,state());const img=el.querySelector('img');
    // One slow turn as it comes into view, names last. A visitor who asked for less motion gets the finished sky at once.
    if(still()){paint()}else{quiet=true;const t0=performance.now(),go=t=>{const q=Math.min(1,(t-t0)/2200);lead=-70*Math.pow(1-q,3);quiet=q<1;paint();q<1&&c.isConnected&&requestAnimationFrame(go)};requestAnimationFrame(go)}
    if(img)img.style.visibility='hidden';
    if(range){range.disabled=false;range.addEventListener('input',()=>{day=+range.value;paint();words()})}
    let from=null;c.addEventListener('pointerdown',e=>{from=e.clientX;c.setPointerCapture(e.pointerId)});
    c.addEventListener('pointermove',e=>{if(from!=null){turn+=(e.clientX-from)*.35;from=e.clientX;paint()}});
    for(const k of['pointerup','pointercancel'])c.addEventListener(k,()=>{from=null});
    if('ResizeObserver'in window)new ResizeObserver(fit).observe(el);
  }).catch(()=>{});
}
// htmx swaps pages in without a reload and runs this file again, so each element is marked once it is taken.
function start(){for(const el of document.querySelectorAll('[data-sky]:not([data-sky-on])')){el.setAttribute('data-sky-on','');
  const go=()=>(window.requestIdleCallback||setTimeout)(()=>begin(el));
  if(!('IntersectionObserver'in window)){go();continue}
  const w=new IntersectionObserver(e=>{if(e.some(v=>v.isIntersecting)){w.disconnect();go()}},{rootMargin:'200px'});w.observe(el)}}
if(typeof document!='undefined'){document.readyState=='loading'?document.addEventListener('DOMContentLoaded',start):start()}
})(typeof window=='undefined'?globalThis:window);
