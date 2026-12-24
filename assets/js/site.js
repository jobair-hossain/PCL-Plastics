(()=>{"use strict";
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)],calm=matchMedia("(prefers-reduced-motion:reduce)").matches,root=document.documentElement;
/* menu and scroll gauge */
const top=$(".top"),bg=$(".burger");
const menu=o=>{top.classList.toggle("open",o);bg.setAttribute("aria-expanded",o);document.body.style.overflow=o?"hidden":""};
bg.onclick=()=>menu(!top.classList.contains("open"));
addEventListener("keydown",e=>{if(e.key==="Escape"&&top.classList.contains("open")){menu(false);bg.focus()}});
matchMedia("(min-width:1241px)").addEventListener("change",e=>e.matches&&menu(false));
const g=$(".gauge"),gp=()=>g.style.setProperty("--p",Math.min(1,scrollY/Math.max(1,root.scrollHeight-innerHeight)));addEventListener("scroll",gp,{passive:true});gp();
/* banner: the photo drifts a little against the page, so the pipes keep their depth */
const bn=$(".ban");if(bn&&!calm){let q=0;const st=(k,v)=>bn.style.setProperty(k,v);addEventListener("scroll",()=>{if(!q&&scrollY<900)q=requestAnimationFrame(()=>{q=0;st("--sy",Math.min(16,scrollY*.05).toFixed(1)+"px")})},{passive:true});
 if(matchMedia("(pointer:fine)").matches)bn.addEventListener("pointermove",e=>{const r=bn.getBoundingClientRect();st("--mx",((e.clientX-r.left)/r.width*2-1).toFixed(3));st("--my",((e.clientY-r.top)/r.height*2-1).toFixed(3))})}
/* daylight mode is the default; dark mode is remembered on this device */
const md=$(".mode"),paint=()=>{const l=root.dataset.theme==="light",t=l?md.dataset.night:md.dataset.day;md.title=t;md.setAttribute("aria-label",t);$("meta[name=theme-color]").content=l?"#f7faf8":"#071918"};
md.onclick=()=>{const n=root.dataset.theme==="light"?"dark":"light",go=()=>{root.dataset.theme=n;paint()};try{localStorage.setItem("pcl-theme",n)}catch{}document.startViewTransition&&!calm?document.startViewTransition(go):go()};paint();
/* keep icons still and clips unloaded while off screen */
$$(".mainpipe").forEach(m=>m.addEventListener("click",()=>m.classList.toggle("held")));
if("IntersectionObserver"in window){
 const io=new IntersectionObserver(es=>es.forEach(e=>e.target.classList.toggle("off",!e.isIntersecting)),{rootMargin:"60px"});$$("svg.ic").forEach(i=>io.observe(i));
 const save=navigator.connection&&navigator.connection.saveData;
 if(!calm&&!save){const vo=new IntersectionObserver(es=>es.forEach(({target:v,isIntersecting:on})=>{if(on){if(!v.src)v.src=v.dataset.src;v.play().catch(()=>{})}else if(v.src)v.pause()}),{threshold:.25});$$("video[data-src]").forEach(v=>vo.observe(v))}
}
/* tabs */
$$("[role=tablist]").forEach(l=>{const ts=$$("[role=tab]",l),pick=(t,f)=>{ts.forEach(b=>{const on=b===t;b.setAttribute("aria-selected",on);b.tabIndex=on?0:-1;document.getElementById(b.getAttribute("aria-controls")).hidden=!on});if(f)t.focus();l.scrollTo({left:t.offsetLeft-l.offsetLeft-(l.clientWidth-t.offsetWidth)/2,behavior:calm?'auto':'smooth'});l.dispatchEvent(new CustomEvent("pick",{detail:t}))};
 ts.forEach((b,i)=>{b.onclick=()=>pick(b);b.onkeydown=e=>{const d={ArrowRight:1,ArrowDown:1,ArrowLeft:-1,ArrowUp:-1}[e.key];if(d){e.preventDefault();pick(ts[(i+d+ts.length)%ts.length],true)}}});l.pick=pick});
const fd=$(".finder");if(fd){const l=$("[role=tablist]",fd),show=k=>$$(".route",fd).forEach(r=>r.classList.toggle("on",r.dataset.r===k));
 l.addEventListener("pick",e=>show(e.detail.dataset.r));$$(".route",fd).forEach(r=>r.addEventListener("click",()=>l.pick($(`[data-r=${r.dataset.r}]`,l))));show("supply")}
/* the tube-well: each stroke lifts the handle, then the down-stroke sends water into the bucket.
   Water is shaded pixel by pixel. A slice of the stream that left the spout at time te keeps its own shape while it falls, speeds up and thins out. */
const st=$(".stage");if(st){const lev=$(".lever",st),rod=$(".rod",st),b=$(".pumpbtn",st),cv=$(".water",st),sg=$(".sight canvas"),P=[155,116.7],T=[196.7,55];
 const X0=250,Y0=310,VW=200,VH=233,SX=336.7,SY=321,SR=10.6,V0=190,GR=3000,VX=26,BX=344,BY=441.3,RX=52.4,RY=13.9,{sin,cos,sqrt,abs,min,max,exp,PI,random:rnd,floor,hypot}=Math;
 let qual=1,a=0,q=0,ph=-1,fl=0,L=.35,lv=.12,t=0,last=0,on=false,seen=false,raf=0,held=false,churn=0,cost=0,k=2,drop=null,nextDrop=3;
 const cx=cv.getContext("2d"),sx=sg.getContext("2d"),oc=document.createElement("canvas"),ox=oc.getContext("2d"),HN=256,HR=240,hist=new Float32Array(HN);let hi=0;
 const NT=new Float32Array(4096).map(rnd),ns=(x,y)=>{const i=floor(x),j=floor(y);let u=x-i,v=y-j;u*=u*(3-2*u);v*=v*(3-2*v);const c=(p,r)=>NT[(p&63)+((r&63)<<6)],p=c(i,j),r=c(i,j+1);return p+(c(i+1,j)-p)*u+(r+(c(i+1,j+1)-r)*u-p-(c(i+1,j)-p)*u)*v},ss=(p,r,x)=>{x=min(1,max(0,(x-p)/(r-p)));return x*x*(3-2*x)};
 const flowAt=te=>{const d=(t-te)*HR;if(d<0||d>HN-2)return 0;const i=floor(d);return hist[(hi-i+HN*2)%HN]*(1-d+i)+hist[(hi-i-1+HN*2)%HN]*(d-i)},fall=y=>(sqrt(V0*V0+2*GR*max(0,y-SY))-V0)/GR;
 const parts=[],rings=[],surf=()=>BY+20-17*L;
 const lever=()=>{lev.setAttribute("transform",`rotate(${a} ${P[0]} ${P[1]})`);const r=a*PI/180,x=T[0]-P[0],y=T[1]-P[1];rod.setAttribute("x1",P[0]+x*cos(r)-y*sin(r));rod.setAttribute("y1",P[1]+x*sin(r)+y*cos(r))};
 const spray=(x,y,n,pw)=>{while(n-->0&&parts.length<110){const s=rnd(),o=rnd()<.09;parts.push({x:x+(rnd()-.5)*9,y,vx:(rnd()-.5)*(o?250:170),vy:-sqrt(2*GR*(4+s*s*46*pw)),r:.45+rnd()*rnd()*1.5,o})}};
 /* surface of the water in the bucket */
 const pool=day=>{const ys=surf(),d=ys-BY,rx=RX*(1-d*.0028),ry=RY*(1-d*.0028),w=Math.ceil(rx*2*k),h=Math.ceil(ry*2*k);if(w<8||h<4)return;const H=new Float32Array((w+1)*(h+1)),xi=(SX+VX*fall(ys)-BX)/rx,zi=.05;
  for(let j=0;j<=h;j++)for(let i=0;i<=w;i++){const X=i/w*2-1,Z=j/h*2-1,r=hypot(X-xi,Z-zi);let v=(ns(X*3+t*.5,Z*3-t*.4)-.5)*(.05+churn*.16);if(churn>.02)v+=churn*(.2*sin(r*24-t*19)*exp(-r*1.7)+(ns(X*9-t*3,Z*9+t*5)-.5)*.42*exp(-r*1.5));
   for(const g of rings){const e=r-g.a*1.25,m=e*7;if(abs(m)<3)v+=g.p*sin(e*30)*exp(-m*m)*exp(-g.a*1.5)}H[j*(w+1)+i]=v}
  const im=ox.createImageData(w,h),D=im.data,W1=w+1,G=.045*w;
  for(let j=0;j<h;j++)for(let i=0;i<w;i++){const X=(i+.5)/w*2-1,Z=(j+.5)/h*2-1,rr=X*X+Z*Z;if(rr>1)continue;const n=j*W1+i,gx=(H[n+1]-H[n])*G,gz=(H[n+W1]-H[n])*G*.27,r=hypot(X-xi,Z-zi);
   let f=.34+.20*Z-gz*1.5+gx*.5;f=min(1,max(0,f));const sp=ss(.30,.62,gx*.9-gz*1.2)*.75+ss(.25,.6,-gx)*.22;let R=30+168*f,Gn=66+158*f,B=78+154*f;
   const foam=churn*ss(.34+r*1.15,.66+r*1.15,ns(X*13+t*2.2,Z*11-t*3.1)*.6+ns(X*27-t*4,Z*23)*.4+.18);const wh=min(1,sp+foam*.9);R+=(246-R)*wh;Gn+=(252-Gn)*wh;B+=(253-B)*wh;const e=ss(.93,.985,rr);R+=(205-R)*e*.5;Gn+=(224-Gn)*e*.5;B+=(230-B)*e*.5;
   const o=(j*w+i)*4;D[o]=R;D[o+1]=Gn;D[o+2]=B;D[o+3]=235*min(1,(1-rr)*18)}
  oc.width=w;oc.height=h;ox.putImageData(im,0,0);cx.save();cx.beginPath();cx.ellipse(BX,BY,RX,RY,0,0,7);cx.clip();
  const s=cx.createLinearGradient(0,BY-RY,0,ys);s.addColorStop(0,"rgba(8,20,24,.10)");s.addColorStop(1,"rgba(8,20,24,.42)");cx.fillStyle=s;cx.fillRect(BX-RX,BY-RY,RX*2,RY*2);
  cx.drawImage(oc,BX-rx,ys-ry,rx*2,ry*2);cx.restore()};
 /* falling stream */
 const stream=day=>{const ye=surf()+.6,xl=SX-19,w=Math.ceil(46*k),h=Math.ceil((ye-SY)*k);if(!hist.some(v=>v>.02))return;const im=ox.createImageData(w,h),D=im.data;
  for(let j=0;j<h;j++){const y=SY+j/k,tau=fall(y),te=t-tau,f=flowAt(te);if(f<.03)continue;const q1=tau/.27,th=(V0/(V0+GR*tau))**.36,brk=(ns(te*31,3.3)-.46)*(1.25-f)*(.3+q1*1.5);let r=SR*sqrt(min(1,f*1.15))*th*(1+brk);if(r<.7)continue;
   const c=SX+VX*tau+(ns(te*7,9.1)-.5)*7*q1,rl=r*(1+(ns(te*21,1.7)-.5)*.5*q1),rr=r*(1+(ns(te*24,5.2)-.5)*.5*q1),i0=max(0,floor((c-rl-xl)*k)-1),i1=min(w-1,Math.ceil((c+rr-xl)*k)+1);
   for(let i=i0;i<=i1;i++){const dx=xl+(i+.5)/k-c,R0=dx<0?rl:rr,u=dx/R0,au=abs(u);if(au>=1.06)continue;const cu=min(.995,au),nz0=sqrt(1-cu*cu),am=.55+q1*.6,n1=ns(u*2.1+7,te*27),n2=ns(u*4.3+31,te*58),nx=u*.95+(n1-.5)*am+(n2-.5)*.4*am,ny=(ns(u*2.6+50,te*36)-.5)*am,ed=1-nz0;
    const hl=ss(.17,.03,abs(nx+.47+ny*.25))*(.55+.45*n2),h2=ss(.13,.02,abs(nx-.60-ny*.3))*.6,dk=ss(.12,.55,abs(nx-.12)-.02)*ss(1.15,.6,abs(nx)),air=ss(.60,.86,n2*.6+n1*.4+q1*.10)*q1*.55,wh=min(1,hl+h2+air);
    let R,G,B,A;if(day){const m=min(1,ed*1.15+dk*.42);R=208-150*m;G=230-122*m;B=236-104*m;A=.36+.5*m}else{const m=min(1,ed*1.1+dk*.25);R=66+92*m;G=112+92*m;B=124+92*m;A=.42+.36*m}
    R+=(250-R)*wh;G+=(254-G)*wh;B+=(255-B)*wh;A+=(1-A)*wh*.95;const o=(j*w+i)*4;D[o]=R;D[o+1]=G;D[o+2]=B;D[o+3]=255*A*min(1,(1.06-au)*R0*k*.8)}}
  oc.width=w;oc.height=h;ox.putImageData(im,0,0);cx.save();cx.beginPath();cx.rect(X0,Y0,VW,BY-Y0);cx.ellipse(BX,BY,RX,RY,0,0,7);cx.clip();cx.drawImage(oc,xl,SY,w/k,h/k);cx.restore()};
 const bead=(x,y,r,s,day)=>{const g=cx.createRadialGradient(x-r*.3,y-r*.4,r*.1,x,y,r*1.05);g.addColorStop(0,"#fff");g.addColorStop(.35,day?"rgba(190,218,228,.85)":"rgba(130,180,192,.8)");g.addColorStop(1,day?"rgba(52,98,122,.85)":"rgba(196,228,236,.85)");cx.fillStyle=g;cx.beginPath();cx.ellipse(x,y,r,r*s,0,0,7);cx.fill()};
 /* water running through the big pipe */
 const pipe=()=>{const w=sg.width,h=sg.height,z=h/26;if(!w)return;sx.clearRect(0,0,w,h);const top=h*(.80-.56*lv),am=(.7+fl*1.3)*z,N=Math.ceil(w/(5*z)),wave=(x,o)=>top-o*z+am*(sin(x*.021+t*2.1+o)+.6*sin(x*.047+t*3.3+o*2)+.35*sin(x*.013-t*.8)),line=o=>{for(let i=0;i<=N;i++){const x=i*5*z;sx.lineTo(x,wave(x/z,o))}};
  sx.fillStyle="#8fc0cf";sx.beginPath();sx.moveTo(0,h);line(3.2);sx.lineTo(w,h);sx.fill();const g=sx.createLinearGradient(0,top-2*z,0,h);g.addColorStop(0,"#4f94ab");g.addColorStop(.35,"#246a84");g.addColorStop(1,"#0f3f55");sx.fillStyle=g;sx.beginPath();sx.moveTo(0,h);line(0);sx.lineTo(w,h);sx.fill();
  sx.strokeStyle="rgba(232,248,252,.75)";sx.lineWidth=.9*z;sx.beginPath();line(.2);sx.stroke();sx.lineCap="round";
  for(let i=0;i<w/z/46;i++){const s=NT[i*7+3],W=w/z+140,x=((i*46+s*60-t*(38+s*34)*(1+fl*.8))%W+W)%W-70,y=top/z+4+NT[i*5+1]*(h-top)/z*.72;sx.strokeStyle=`rgba(200,236,246,${.10+.22*NT[i*3+2]})`;sx.lineWidth=(.7+NT[i*11]*.9)*z;sx.beginPath();sx.moveTo(x*z,y*z);sx.quadraticCurveTo((x+12+s*12)*z,(y+sin(t*2+i)*1.6)*z,(x+26+s*30)*z,y*z);sx.stroke()}};
 const draw=()=>{const day=root.dataset.theme==="light";lever();cx.setTransform(k,0,0,k,-X0*k,-Y0*k);cx.clearRect(X0,Y0,VW,VH);pool(day);const back=p=>!p.o||p.vy<0;
  const dots=f=>{cx.lineCap="round";for(const p of parts)if(f(p)){const s=.011,x2=p.x-p.vx*s,y2=p.y-p.vy*s;cx.strokeStyle=day?"rgba(66,112,136,.62)":"rgba(170,212,224,.6)";cx.lineWidth=p.r*2;cx.beginPath();cx.moveTo(p.x,p.y);cx.lineTo(x2,y2);cx.stroke();cx.strokeStyle="rgba(255,255,255,.9)";cx.lineWidth=p.r*.9;cx.beginPath();cx.moveTo(p.x-p.r*.3,p.y);cx.lineTo((p.x+x2)/2-p.r*.3,(p.y+y2)/2);cx.stroke()}};
  dots(back);stream(day);dots(p=>!back(p));if(drop){const g=drop.g;if(drop.v)bead(drop.x,drop.y,2.3,1.22,day);else bead(SX,SY+2+g*3.4,1+g*1.5,1+g*.35,day)}pipe()};
 const step=dt=>{t+=dt;if(ph<0&&(q>0||held)){ph=0;if(q>0)q--}
  if(ph>=0){ph+=dt/.95;const u=min(1,ph);a=u<.42?36*sin(u/.42*PI/2):36*cos((u-.42)/.58*PI/2);if(u>.42)fl=min(1,fl+dt*4.2);if(ph>=1){ph=-1;a=0}}
  if(!(ph>.42))fl=max(0,fl-dt*1.05);
  const n=max(1,Math.round(dt*HR));for(let i=0;i<n;i++){hi=(hi+1)%HN;hist[hi]=fl}
  const ys=surf(),tau=fall(ys),fi=flowAt(t-tau),xi=SX+VX*tau;churn+=(fi-churn)*min(1,dt*(fi>churn?9:2.2));L=min(1,L+fi*.30*dt);L+=(.35-L)*min(1,dt*(fi>.05?.02:.10));lv+=((fi>.05?1:.22)-lv)*dt*(fi>.05?.6:.2);
  if(fi>.06){const e=fi*190*dt;spray(xi,ys-1,floor(e)+(rnd()<e%1?1:0),.35+fi*.65)}
  for(let i=parts.length;i--;){const p=parts[i];p.vy+=GR*dt;p.x+=p.vx*dt;p.y+=p.vy*dt;const inside=abs(p.x-BX)<RX*.96;if(p.vy>0&&((!p.o&&inside&&p.y>ys+(rnd()-.5)*8)||p.y>536)){if(!p.o&&inside&&p.r>1&&rings.length<5)rings.push({a:0,p:.12});parts.splice(i,1)}}
  for(let i=rings.length;i--;)if((rings[i].a+=dt)>2.6)rings.splice(i,1);
  if(drop){if(!drop.v){drop.g+=dt/1.1;if(fl>.02)drop=null;else if(drop.g>=1){drop.v=20;drop.x=SX;drop.y=SY+5.4}}else{drop.v+=GR*dt;drop.y+=drop.v*dt;drop.x+=2*dt;if(drop.y>=ys){rings.push({a:0,p:.55});spray(drop.x,ys-1,4,.28);drop=null;nextDrop=t+1.8+rnd()*2.6}}}else if(fl===0&&t>nextDrop)drop={g:0,v:0};if(fl>.02)nextDrop=t+1.6};
 const busy=()=>ph>=0||q>0||held||fl>0||churn>.02||parts.length>0;
 const loop=n=>{raf=0;const dt=min(.05,(n-last)/1000);if(!busy()&&dt<.03){raf=requestAnimationFrame(loop);return}last=n;for(let r=dt;r>0;r-=.0125)step(min(r,.0125));const c0=performance.now();draw();cost+=(performance.now()-c0-cost)*.06;if(cost>9&&k>1.1&&fl>0){qual*=.75;cost=0;size()}if(on&&(!calm||busy()))raf=requestAnimationFrame(loop)};
 const wake=()=>{if(!raf&&on){last=performance.now();raf=requestAnimationFrame(loop)}};
 const go=n=>{q=min(3,q+n);on=true;wake()};
 const size=()=>{const r=min(2,devicePixelRatio||1),w=cv.clientWidth;k=max(1,w*r*qual/VW);cv.width=Math.round(VW*k);cv.height=Math.round(VH*k);const e=min(1.5,r);sg.width=Math.round(sg.clientWidth*e);sg.height=Math.round(sg.clientHeight*e);draw()};
 b.addEventListener("click",()=>go(1));b.addEventListener("pointerdown",()=>{held=false;clearTimeout(b.h);b.h=setTimeout(()=>{held=true;go(0)},450)});["pointerup","pointerleave","pointercancel"].forEach(e=>b.addEventListener(e,()=>{clearTimeout(b.h);held=false}));
 size();if("ResizeObserver"in window)new ResizeObserver(size).observe(st);else addEventListener("resize",size);
 if("IntersectionObserver"in window)new IntersectionObserver(([e])=>{on=e.isIntersecting;if(!on)return;if(!calm)wake();else draw();if(!seen&&!calm&&e.intersectionRatio>.5){seen=true;setTimeout(()=>go(2),500)}},{threshold:[0,.55]}).observe(st);else{on=true;if(!calm)go(2)}
 new MutationObserver(draw).observe(root,{attributes:true,attributeFilter:["data-theme"]})}
/* factory film */
const pb=$(".playbtn");if(pb){const f=$("#film"),go=()=>f.play();f.controls=false;f.style.cursor="pointer";f.addEventListener("click",()=>{if(!f.controls)go()});pb.onclick=()=>{go();f.focus()};f.addEventListener("play",()=>{pb.hidden=true;f.controls=true;f.style.cursor=""},{once:true})}
/* product filter and gallery */
$$("[data-f]").forEach(b=>b.onclick=()=>{$$("[data-f]").forEach(x=>x.setAttribute("aria-pressed",x===b));$$(".tile[data-k]").forEach(t=>t.hidden=b.dataset.f!=="all"&&t.dataset.k!==b.dataset.f)});
$$(".thumbs button").forEach(b=>b.onclick=()=>{$$(".thumbs button").forEach(x=>x.setAttribute("aria-pressed",x===b));$$(".gal figure img").forEach(i=>{const d=i.classList.contains("dy")?"-l":"";i.srcset="";i.src=b.dataset.full+d+".webp"})});
/* pipe size tool */
$$(".ptool").forEach(w=>{const d=JSON.parse($("script",w).textContent),R=$("input",w),ch=$(".chips",w);let s="bs",c=2;
 const f=(a,u=" mm")=>(a[0]===a[1]?a[0].toFixed(1):a[0].toFixed(1)+"–"+a[1].toFixed(1))+u;
 const up=()=>{const S=d[s],z=S.sizes[+R.value];if(!z.w[c]){let k=-1,m=9;z.w.forEach((v,i)=>{if(v&&Math.abs(i-c)<m){m=Math.abs(i-c);k=i}});c=k}
  $(".o-size",w).textContent=z.l;R.setAttribute("aria-valuetext",z.l);ch.replaceChildren(...S.classes.map((n,i)=>{const b=document.createElement("button");b.type="button";b.textContent=n;b.setAttribute("aria-pressed",i===c);if(!z.w[i]){b.setAttribute("aria-disabled","true");b.title=d.na}else b.onclick=()=>{c=i;up();ch.children[i].focus()};return b}));
  const v=z.w[c],od=(z.od[0]+z.od[1])/2,id=od-(v[0]+v[1]);$(".o-wall",w).textContent=f(v);$(".o-od",w).textContent=z.od[0]===z.od[1]?z.od[0]+" mm":f(z.od);$(".o-id",w).textContent=id.toFixed(1)+" mm";const L=Math.PI*id*id/4000;$(".o-vol",w).textContent=L.toFixed(L<1?2:1)+" "+d.l;
  const o=46+68*Math.sqrt((od-17)/593),n=o*id/od;$$(".r-out",w).forEach(e=>e.setAttribute("r",o));$$(".r-in",w).forEach(e=>e.setAttribute("r",n));
  $(".ask",w).href=d.contact+"?product=upvc-pipes&qty="+encodeURIComponent(z.l+", "+(s==="bs"?"BS 3505 ":"ISO 4422 ")+S.classes[c])};
 $$("[data-std]",w).forEach(b=>b.onclick=()=>{$$("[data-std]",w).forEach(x=>x.setAttribute("aria-pressed",x===b));const o=d[s].sizes[+R.value].od[0];s=b.dataset.std;const Z=d[s].sizes;R.max=Z.length-1;R.value=Z.reduce((m,z,i)=>Math.abs(z.od[0]-o)<Math.abs(Z[m].od[0]-o)?i:m,0);c=2;up()});
 R.max=d.bs.sizes.length-1;R.oninput=up;up()});
/* cement calculator, 30 s timer */
const cf=$(".cemf");if(cf){const s=$("select",cf),n=$("input",cf),up=()=>{const g=+s.value,k=Math.max(0,Math.min(10000,Math.floor(+n.value||0))),t=g*k;$("output",cf).textContent=t.toLocaleString("en",{maximumFractionDigits:t<100?1:0});$("small span",cf).textContent=g};cf.oninput=up;up()}
const tm=$(".timer");if(tm){const l=$("span",tm),o=l.textContent;let h;tm.onclick=()=>{clearInterval(h);const end=Date.now()+30000,k=()=>{const r=Math.ceil((end-Date.now())/1000);if(r<=0){clearInterval(h);l.textContent=tm.dataset.done;if(navigator.vibrate)navigator.vibrate([200,100,200]);setTimeout(()=>l.textContent=o,9000)}else l.textContent=tm.dataset.hold+": "+r};k();h=setInterval(k,250)}}
/* catalogue reader: two pages side by side on wide screens, one on phones */
const rd=$(".read");if(rd){const S=$(".rstage",rd),B=$(".rbook",rd),no=$(".rno",rd),L=$$(".rpages li"),P=L.map((l,i)=>({w:+l.dataset.w,h:+l.dataset.h,set:$("img",l).dataset.m,t:$("strong",l).textContent,l})),G=[[0],[1,2],[3,4],[5],[6],[7,8],[9,10]],q=k=>$("."+k,rd),dg=rd.dataset.dig,num=n=>dg?String(n).replace(/\d/g,d=>dg[d]):n;let c=0,z=1;
 const two=()=>S.clientWidth>=900,view=()=>two()?G.find(g=>g.includes(c)):[c],size=()=>{const v=view(),W=S.clientWidth-40,H=S.clientHeight-40,h=v.map(i=>P[i]),r=h.reduce((s,p)=>s+p.w/p.h,0),fit=two()?Math.min(H,W/r):W/r;[...B.children].forEach((m,k)=>{const y=fit*z;m.style.height=y+"px";m.style.width=y*h[k].w/h[k].h+"px";m.sizes=Math.round(y*h[k].w/h[k].h)+"px"});S.classList.toggle("zoomed",z>1);q("zout").disabled=z<=1;q("zin").disabled=z>=3};
 const show=(d=0)=>{const v=view();B.replaceChildren(...v.map((i,k)=>{const m=new Image;m.alt=rd.dataset.page+" "+num(i+1)+": "+P[i].t;m.draggable=false;m.srcset=P[i].set;if(d&&!calm)m.className=d>0?(k===v.length-1?"go":""):(k===0?"back":"");return m}));size();S.scrollTo(0,0);no.textContent=rd.dataset.page+" "+v.map(i=>num(i+1)).join("–")+" "+rd.dataset.of+" "+num(P.length);q("prev").disabled=v[0]===0;q("next").disabled=v[v.length-1]===P.length-1;L.forEach((l,i)=>v.includes(i)?l.setAttribute("aria-current","true"):l.removeAttribute("aria-current"))};
 const go=(i,jump)=>{if(i<0||i>=P.length)return;const d=i-c;c=i;z=1;show(d);history.replaceState(null,"","#p"+(i+1));if(jump)rd.scrollIntoView({behavior:calm?"auto":"smooth",block:"start"})},step=d=>{const v=view();go(d>0?v[v.length-1]+1:v[0]-1)};
 const zoom=(n,e)=>{const o=z,r=S.getBoundingClientRect(),x=e?e.clientX-r.left:r.width/2,y=e?e.clientY-r.top:r.height/2,X=(S.scrollLeft+x)/o,Y=(S.scrollTop+y)/o;z=Math.max(1,Math.min(3,n));size();S.scrollTo(X*z-x,Y*z-y)};
 q("prev").onclick=()=>step(-1);q("next").onclick=()=>step(1);q("zin").onclick=()=>zoom(z+.5);q("zout").onclick=()=>zoom(z-.5);
 if(rd.requestFullscreen)q("full").onclick=()=>document.fullscreenElement?document.exitFullscreen():rd.requestFullscreen();else q("full").hidden=true;
 S.ondblclick=e=>zoom(z>1?1:2,e);S.onkeydown=e=>{const k={ArrowRight:()=>step(1),PageDown:()=>step(1),ArrowLeft:()=>step(-1),PageUp:()=>step(-1),"+":()=>zoom(z+.5),"=":()=>zoom(z+.5),"-":()=>zoom(z-.5)}[e.key];if(k&&!(z>1&&e.key.startsWith("Arrow"))){e.preventDefault();k()}};
 let p=null;S.onpointerdown=e=>{p={x:e.clientX,y:e.clientY,l:S.scrollLeft,t:S.scrollTop,m:e.pointerType==="mouse"}};S.onpointermove=e=>{if(p&&p.m&&z>1){S.classList.add("drag");S.scrollTo(p.l-e.clientX+p.x,p.t-e.clientY+p.y)}};
 let tx=null;S.addEventListener("touchstart",e=>{tx=e.touches.length===1?[e.touches[0].clientX,e.touches[0].clientY]:null},{passive:true});S.addEventListener("touchend",e=>{if(!tx||z>1)return;const t=e.changedTouches[0],dx=t.clientX-tx[0],dy=t.clientY-tx[1];tx=null;if(Math.abs(dx)>50&&Math.abs(dx)>Math.abs(dy)*1.6)step(dx<0?1:-1)},{passive:true});
 ["pointerup","pointerleave","pointercancel"].forEach(k=>S.addEventListener(k,()=>{p=null;S.classList.remove("drag")}));
 L.forEach((l,i)=>$("a",l).onclick=e=>{if(e.metaKey||e.ctrlKey)return;e.preventDefault();go(i,true)});let ro;new ResizeObserver(()=>{cancelAnimationFrame(ro);const n=B.children.length;ro=requestAnimationFrame(()=>view().length===n?size():show())}).observe(S);
 const h=+(location.hash.match(/^#p(\d+)$/)||[])[1];if(h>=1&&h<=P.length)c=h-1;show()}
/* certificates */
const dz=$("dialog.zoom");if(dz&&dz.showModal){$$("[data-zoom]").forEach(a=>a.onclick=e=>{e.preventDefault();const i=$("img",dz);i.src=a.href;i.alt=$("h3",a).textContent;dz.showModal()});dz.onclick=e=>{if(e.target===dz||e.target.closest("button"))dz.close()}}
/* enquiry: composed here, sent from the visitor's own app */
const en=$(".enq");if(en){const F=en.elements,s=$(".status",en),u=new URLSearchParams(location.search),pr=u.get("product");if(pr&&[...F.product.options].some(o=>o.value===pr))F.product.value=pr;if(u.get("qty"))F.qty.value=u.get("qty").slice(0,120);
 const say=(t,bad)=>{s.textContent=t;s.classList.toggle("bad",!!bad)},D=en.dataset;
 const text=()=>["name","phone","product","qty","msg"].map(k=>{const el=F[k],v=k==="product"?(el.value?el.selectedOptions[0].text:""):el.value.trim();return v&&el.closest("label").firstChild.textContent.trim()+": "+v}).filter(Boolean).join("\n");
 const ok=()=>{const bad=[F.name,F.phone].filter(f=>{const e=!f.value.trim();f.setAttribute("aria-invalid",e);return e});if(bad.length){say(D.err,true);bad[0].focus();return false}return true};
 const act=async k=>{if(!ok())return;if(k==="copy"){try{await navigator.clipboard.writeText(text())}catch{const t=document.createElement("textarea");t.value=text();document.body.append(t);t.select();document.execCommand("copy");t.remove()}say(D.copied);return}
  location.href=k==="mail"?`mailto:${D.mail}?${D.cc?`cc=${D.cc}&`:""}subject=${encodeURIComponent(D.subject)}&body=${encodeURIComponent(text())}`:`sms:${D.sms}?&body=${encodeURIComponent(text())}`;say(D.opened)};
 en.onsubmit=e=>{e.preventDefault();act("mail")};$$("button[type=button]",en).forEach(b=>b.onclick=()=>act(b.dataset.act));en.oninput=e=>e.target.removeAttribute("aria-invalid")}
})();
