(()=>{"use strict";
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)],calm=matchMedia("(prefers-reduced-motion:reduce)").matches,root=document.documentElement;
/* menu and scroll gauge */
const top=$(".top"),bg=$(".burger");
const menu=o=>{top.classList.toggle("open",o);bg.setAttribute("aria-expanded",o);document.body.style.overflow=o?"hidden":""};
bg.onclick=()=>menu(!top.classList.contains("open"));
addEventListener("keydown",e=>{if(e.key==="Escape"&&top.classList.contains("open")){menu(false);bg.focus()}});
matchMedia("(min-width:1021px)").addEventListener("change",e=>e.matches&&menu(false));
const g=$(".gauge"),gp=()=>g.style.setProperty("--p",Math.min(1,scrollY/Math.max(1,root.scrollHeight-innerHeight)));addEventListener("scroll",gp,{passive:true});gp();
/* banner: the photo drifts a little against the page, so the pipes keep their depth */
const bn=$(".ban");if(bn&&!calm){let q=0;const st=(k,v)=>bn.style.setProperty(k,v);addEventListener("scroll",()=>{if(!q&&scrollY<900)q=requestAnimationFrame(()=>{q=0;st("--sy",Math.min(16,scrollY*.05).toFixed(1)+"px")})},{passive:true});
 if(matchMedia("(pointer:fine)").matches)bn.addEventListener("pointermove",e=>{const r=bn.getBoundingClientRect();st("--mx",((e.clientX-r.left)/r.width*2-1).toFixed(3));st("--my",((e.clientY-r.top)/r.height*2-1).toFixed(3))})}
/* keep icons still and clips unloaded while off screen */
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
/* the tube-well: each stroke lifts the handle, then the down-stroke sends water */
const st=$(".stage");if(st){const hero=$(".hero"),lev=$(".lever",st),rod=$(".rod",st),b=$(".pumpbtn",st),P=[155,116.7],T=[196.7,55];
 let a=0,q=0,ph=-1,fl=0,lv=.12,last=0,run=false,held=false;
 const draw=()=>{lev.setAttribute("transform",`rotate(${a} ${P[0]} ${P[1]})`);const r=a*Math.PI/180,x=T[0]-P[0],y=T[1]-P[1];rod.setAttribute("x1",P[0]+x*Math.cos(r)-y*Math.sin(r));rod.setAttribute("y1",P[1]+x*Math.sin(r)+y*Math.cos(r));hero.style.setProperty("--fl",fl.toFixed(3));hero.style.setProperty("--lv",lv.toFixed(3))};

 const tick=t=>{const dt=Math.min(.05,(t-last)/1000||.016);last=t;
  if(ph<0&&(q>0||held)){ph=0;if(q>0)q--}
  if(ph>=0){ph+=dt/.85;const u=Math.min(1,ph);a=u<.42?36*Math.sin(u/.42*Math.PI/2):36*Math.cos((u-.42)/.58*Math.PI/2);if(u>.42)fl=Math.min(1,fl+dt*3.6);if(ph>=1){ph=-1;a=0}}
  if(!(ph>.42))fl=Math.max(0,fl-dt*.85);lv+=((fl>.05?1:.12)-lv)*dt*(fl>.05?.7:.28);draw();
  if(ph>=0||q||held||fl>0||lv>.13)requestAnimationFrame(tick);else run=false};
 const go=n=>{q=Math.min(3,q+n);if(!run){run=true;last=performance.now();requestAnimationFrame(tick)}};
 b.addEventListener("click",()=>go(1));b.addEventListener("pointerdown",()=>{held=false;clearTimeout(b.h);b.h=setTimeout(()=>{held=true;go(0)},450)});["pointerup","pointerleave","pointercancel"].forEach(k=>b.addEventListener(k,()=>{clearTimeout(b.h);held=false}));
 draw();if(calm){fl=.7;lv=.8;draw()}else setTimeout(()=>go(2),900)}
/* factory film */
const pb=$(".playbtn");if(pb){const f=$("#film");pb.onclick=()=>{f.play();f.focus()};f.addEventListener("play",()=>pb.hidden=true);f.addEventListener("ended",()=>pb.hidden=false)}
/* product filter and gallery */
$$("[data-f]").forEach(b=>b.onclick=()=>{$$("[data-f]").forEach(x=>x.setAttribute("aria-pressed",x===b));$$(".tile[data-k]").forEach(t=>t.hidden=b.dataset.f!=="all"&&t.dataset.k!==b.dataset.f)});
$$(".thumbs button").forEach(b=>b.onclick=()=>{$$(".thumbs button").forEach(x=>x.setAttribute("aria-pressed",x===b));$(".gal figure img").src=b.dataset.full});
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
/* certificates */
const dz=$("dialog.zoom");if(dz&&dz.showModal){$$("[data-zoom]").forEach(a=>a.onclick=e=>{e.preventDefault();const i=$("img",dz);i.src=a.href;i.alt=$("h3",a).textContent;dz.showModal()});dz.onclick=e=>{if(e.target===dz||e.target.closest("button"))dz.close()}}
/* enquiry: composed here, sent from the visitor's own app */
const en=$(".enq");if(en){const F=en.elements,s=$(".status",en),u=new URLSearchParams(location.search),pr=u.get("product");if(pr&&[...F.product.options].some(o=>o.value===pr))F.product.value=pr;if(u.get("qty"))F.qty.value=u.get("qty").slice(0,120);
 const say=(t,bad)=>{s.textContent=t;s.classList.toggle("bad",!!bad)},D=en.dataset;
 const text=()=>["name","phone","product","qty","msg"].map(k=>{const el=F[k],v=k==="product"?(el.value?el.selectedOptions[0].text:""):el.value.trim();return v&&el.closest("label").firstChild.textContent.trim()+": "+v}).filter(Boolean).join("\n");
 const ok=()=>{const bad=[F.name,F.phone].filter(f=>{const e=!f.value.trim();f.setAttribute("aria-invalid",e);return e});if(bad.length){say(D.err,true);bad[0].focus();return false}return true};
 const act=async k=>{if(!ok())return;if(k==="copy"){try{await navigator.clipboard.writeText(text())}catch{const t=document.createElement("textarea");t.value=text();document.body.append(t);t.select();document.execCommand("copy");t.remove()}say(D.copied);return}
  location.href=k==="mail"?`mailto:${D.mail}?subject=${encodeURIComponent(D.subject)}&body=${encodeURIComponent(text())}`:`sms:${D.sms}?&body=${encodeURIComponent(text())}`;say(D.opened)};
 en.onsubmit=e=>{e.preventDefault();act("mail")};$$("button[type=button]",en).forEach(b=>b.onclick=()=>act(b.dataset.act));en.oninput=e=>e.target.removeAttribute("aria-invalid")}
})();
