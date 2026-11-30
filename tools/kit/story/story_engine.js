// story_engine.js — 02 Kalın Kontur motoru (core + mürekkep + yüz parçaları), STORY/expr/sahneler hariç; ttvideolar/tools/stil/02_kalin_kontur.html'den türetildi — 30.11.2026
/* =====================================================================
   core.js — "50 Çizim Tarzı" ortak motoru
   render.js / preview.js sözleşmesiyle birebir uyumlu:
     window.SCENES = [sahne süreleri (sn)]
     window.draw(i,t)   -> i. sahnenin t. saniyesini canvas'a çizer
     window.frame(i,t)  -> draw + base64 JPEG döner
   Her tarz dosyası yalnızca defineStyle({...}) çağırır.
   Tarayıcıda doğrudan açınca: döngüde oynar (Space=durdur, ←/→=sahne, R=baştan).
   URL parametreleri: ?embed=1  ?still=i,t  ?sheet=1  ?bench=1
   ===================================================================== */
const W=1080,H=1920;
const c=document.getElementById('c');let x=c.getContext('2d');   // x: aktif 2D bağlam (withCanvas geçici olarak değiştirebilir)
const PI=Math.PI,TAU=Math.PI*2;

// ---------- matematik / easing ----------
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));
const lerp=(a,b,k)=>a+(b-a)*k;
const prog=(t,a,b)=>cl((t-a)/(b-a));
const ease=t=>{t=cl(t);return t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2};
const eOut=t=>{t=cl(t);return 1-Math.pow(1-t,3)};
const eIn=t=>{t=cl(t);return t*t*t};
const back=t=>{t=cl(t);const c1=1.70158,c3=c1+1;return 1+c3*Math.pow(t-1,3)+c1*Math.pow(t-1,2)};
const elastic=t=>{t=cl(t);if(t===0||t===1)return t;return Math.pow(2,-10*t)*Math.sin((t*10-0.75)*(2*PI/3))+1};
const pulse=(t,a,d)=>{const k=(t-a)/d;return k<0||k>1?0:Math.sin(k*PI)};          // 0→1→0
const step=(t,fps)=>Math.floor(t*fps)/fps;                                          // "boiling"/kare atlama
function rng(seed){let s=Math.floor(Math.abs(seed))%2147483647;if(s<=0)s+=2147483646;return()=>{s=(s*16807)%2147483647;return (s-1)/2147483646}}
function hash(n){n=Math.sin(n*127.1+311.7)*43758.5453;return n-Math.floor(n)}
function hash2(a,b){return hash(a*57.13+b*113.71)}
function noise(xv,yv=0){const xi=Math.floor(xv),yi=Math.floor(yv),xf=xv-xi,yf=yv-yi;const u=xf*xf*(3-2*xf),v=yf*yf*(3-2*yf);
  const a=hash2(xi,yi),b=hash2(xi+1,yi),c2=hash2(xi,yi+1),d=hash2(xi+1,yi+1);return lerp(lerp(a,b,u),lerp(c2,d,u),v)}
function fbm(xv,yv=0,oct=4){let s=0,a=0.5,f=1,n=0;for(let i=0;i<oct;i++){s+=a*noise(xv*f+i*17.3,yv*f+i*9.1);n+=a;f*=2;a*=0.5}return s/n}

// ---------- çizim yardımcıları ----------
function rr(px,py,w,h,r){r=Math.min(r,w/2,h/2);x.beginPath();x.moveTo(px+r,py);x.arcTo(px+w,py,px+w,py+h,r);x.arcTo(px+w,py+h,px,py+h,r);x.arcTo(px,py+h,px,py,r);x.arcTo(px,py,px+w,py,r);x.closePath();}
function grad(y0,y1,stops){const g=x.createLinearGradient(0,y0,0,y1);stops.forEach((s,i)=>g.addColorStop(i/(stops.length-1),s));return g}
function lgrad(x0,y0,x1,y1,stops){const g=x.createLinearGradient(x0,y0,x1,y1);stops.forEach((s,i)=>Array.isArray(s)?g.addColorStop(s[0],s[1]):g.addColorStop(i/(stops.length-1),s));return g}
function rgrad(cx,cy,r0,r1,stops,fx,fy){const g=x.createRadialGradient(fx==null?cx:fx,fy==null?cy:fy,r0,cx,cy,r1);stops.forEach((s,i)=>Array.isArray(s)?g.addColorStop(s[0],s[1]):g.addColorStop(i/(stops.length-1),s));return g}
function circle(cx,cy,r){x.beginPath();x.arc(cx,cy,Math.max(0,r),0,TAU);}
function ell(cx,cy,rx,ry,rot=0){x.beginPath();x.ellipse(cx,cy,Math.max(0,rx),Math.max(0,ry),rot,0,TAU);}
function poly(pts,close=true){x.beginPath();pts.forEach((p,i)=>i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1]));if(close)x.closePath();}
function smooth(pts,close=true){ // noktalardan yumuşak eğri (orta nokta kuadratik)
  const n=pts.length;x.beginPath();if(n<3){poly(pts,close);return}
  if(close){const m=(a,b)=>[(a[0]+b[0])/2,(a[1]+b[1])/2];let p0=m(pts[n-1],pts[0]);x.moveTo(p0[0],p0[1]);
    for(let i=0;i<n;i++){const p=pts[i],q=pts[(i+1)%n],mm=m(p,q);x.quadraticCurveTo(p[0],p[1],mm[0],mm[1]);}x.closePath();}
  else{x.moveTo(pts[0][0],pts[0][1]);for(let i=1;i<n-1;i++){const p=pts[i],q=pts[i+1];x.quadraticCurveTo(p[0],p[1],(p[0]+q[0])/2,(p[1]+q[1])/2);}x.lineTo(pts[n-1][0],pts[n-1][1]);}}
function fillC(col){x.fillStyle=col;x.fill()}
function strokeC(col,w){x.strokeStyle=col;x.lineWidth=w;x.stroke()}
function camera(cx,cy,s,rot=0,dx=0,dy=0){x.translate(cx+dx,cy+dy);x.rotate(rot);x.scale(s,s);x.translate(-cx,-cy)}
function shake(t,a,b,amt){if(t>a&&t<b){const k=1-(t-a)/(b-a);x.translate(Math.sin(t*90)*amt*k,Math.cos(t*70)*amt*k);}}
function vignette(a=0.45,col='0,0,0',inner=0.35){x.fillStyle=rgrad(W/2,H/2,H*inner,H*0.78,[`rgba(${col},0)`,`rgba(${col},${a})`]);x.fillRect(0,0,W,H)}
function makeCanvas(w,h){const cv=document.createElement('canvas');cv.width=w;cv.height=h;return cv}
const _cache={};
function cached(key,w,h,fn){let cv=_cache[key];if(!cv){cv=makeCanvas(w,h);const g=cv.getContext('2d');fn(g,cv);_cache[key]=cv}return cv}
function grainTex(seed=1,size=256,mono=true){return cached('grain'+seed+'_'+size+mono,size,size,(g)=>{const id=g.createImageData(size,size),r=rng(seed);for(let i=0;i<id.data.length;i+=4){const v=r()*255;id.data[i]=mono?v:r()*255;id.data[i+1]=mono?v:r()*255;id.data[i+2]=mono?v:r()*255;id.data[i+3]=255}g.putImageData(id,0,0)})}
function grain(alpha=0.08,t=0,blend='overlay',seed=1){ // tüm kareye canlı film greni
  const tex=grainTex(seed,256);x.save();x.globalAlpha=alpha;x.globalCompositeOperation=blend;const p=x.createPattern(tex,'repeat');
  const ox=Math.floor(hash(Math.floor(t*24))*256),oy=Math.floor(hash(Math.floor(t*24)+7)*256);x.translate(-ox,-oy);x.fillStyle=p;x.fillRect(0,0,W+256,H+256);x.restore()}
function withCanvas(cv,fn){const old=x;const g=cv.getContext('2d');x=g;try{fn(g)}finally{x=old}} // x'i geçici olarak başka canvas'a yönlendir
function lowres(scale,fn,smoothOut=false){ // sahneyi düşük çözünürlükte çiz, büyüt (piksel/kaba görünüm)
  const w=Math.round(W*scale),h=Math.round(H*scale);const cv=cached('lowres'+w+'x'+h,w,h,()=>{});const g=cv.getContext('2d');
  g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,w,h);withCanvas(cv,()=>{x.save();x.scale(scale,scale);fn();x.restore()});
  x.save();x.imageSmoothingEnabled=smoothOut;x.drawImage(cv,0,0,W,H);x.restore()}

// ---------- yazı ----------
const FONT_SAMPLE='KOMŞUM HER GECE BIRAKIYORDU FERİT DEVAMI şğüöçıİĞÜÖÇŞ abc 0123?!.,"\'—@';
function font(w,size,fam){x.font=`${w} ${Math.max(1,size)}px ${fam}`}
function fitSize(text,w,size,fam,maxW){font(w,size,fam);const m=x.measureText(text).width;return m>maxW?size*maxW/m:size}
function wrapText(text,maxW){const ws=text.split(' ');const L=[];let cur='';for(const w of ws){const t=cur?cur+' '+w:w;if(x.measureText(t).width>maxW&&cur){L.push(cur);cur=w}else cur=t}if(cur)L.push(cur);return L}
// kontürlü yazı: o={w,fam,fill,stroke,lw(oran),maxW,rot,scale,shadow,align,letter}
function textO(tx,cx,cy,size,o={}){x.save();const fam=o.fam||'Inter',w=o.w||900;size=o.maxW?fitSize(tx,w,size,fam,o.maxW):size;font(w,size,fam);
  if(o.letter!=null)x.letterSpacing=o.letter+'px';
  x.textAlign=o.align||'center';x.textBaseline='middle';x.translate(cx,cy);if(o.rot)x.rotate(o.rot);if(o.scale!=null)x.scale(o.scale,o.scale);x.lineJoin='round';
  if(o.shadow){x.save();x.fillStyle=o.shadow;x.fillText(tx,o.sdx||size*0.05,o.sdy||size*0.07);if(o.stroke){x.strokeStyle=o.shadow;x.lineWidth=size*(o.lw||0.2);x.strokeText(tx,o.sdx||size*0.05,o.sdy||size*0.07)}x.restore()}
  if(o.stroke){x.strokeStyle=o.stroke;x.lineWidth=size*(o.lw||0.2);x.strokeText(tx,0,0)}
  x.fillStyle=o.fill||'#fff';x.fillText(tx,0,0);x.restore();return size}

// ---------- ORTAK HİKÂYE (tüm tarzlar aynı içeriği çizer → adil karşılaştırma) ----------
// Konu: Emre (25, koyu saç, mavi tişört) her sabah kapısında not bulur; bir gece kapıyı açar: komşu Ferit Bey
// (60'lar, gri saç + gri bıyık, ince gözlük, kahverengi hırka, elinde kalem).
function syl(w){return Math.max(1,(w.match(/[aeıioöuüâîûAEIİOÖUÜ]/g)||[]).length)}
function buildCaps(){STORY.caps.forEach(list=>list.forEach(ch=>{const ws=ch.text.split(' ');const wt=ws.map(w=>syl(w)+0.35);const tot=wt.reduce((a,b)=>a+b,0);const span=(ch.e-ch.s)-0.3;let tt=ch.s;ch.words=ws.map((w,k)=>{const d=span*wt[k]/tot;const o={text:w,s:tt,e:tt+d};tt+=d;return o})}))}
// karaoke durumu: {words:[{text,s,e,past,cur,k}], a(giriş alfası), t(chunk içi zaman), idx}
function capState(i,t){const list=STORY.caps[i]||[];for(let k=0;k<list.length;k++){const ch=list[k];const end=list[k+1]?list[k+1].s:ch.e;
  if(t>=ch.s-0.05&&t<end){return{idx:k,t:t-ch.s,a:cl((t-ch.s+0.05)/0.1),text:ch.text,words:ch.words.map(w=>({text:w.text,s:w.s,e:w.e,past:t>=w.s,cur:t>=w.s-0.02&&t<w.e+0.06,k:prog(t,w.s,w.e)}))}}}return null}
// mevcut x.font ile satırlara böl: {lines:[{items:[{word,w,x}],w}], lh}
function layoutCaption(cs,maxW=880,gap=0.2,lhK=1.25){const size=parseFloat(x.font.match(/(\d+(\.\d+)?)px/)[1]);const sp=x.measureText(' ').width+size*gap;
  const lines=[{items:[],w:0}];cs.words.forEach(wd=>{const ww=x.measureText(wd.text).width;let L=lines[lines.length-1];if(L.w>0&&L.w+sp+ww>maxW){L={items:[],w:0};lines.push(L)}L.items.push({word:wd,w:ww,x:L.w+(L.w>0?sp:0)});L.w+=(L.w>0?sp:0)+ww});
  return{lines,lh:size*lhK,size,sp}}
// varsayılan karaoke altyazı (mevcut hattaki gibi). opt={fam,w,size,y,fill,cur,stroke,lw,curScale,maxW,upper,box,boxPad,boxR,shadow}
function drawCaption(cs,i,t,opt={}){const size=opt.size||64,y=opt.y||1150,fam=opt.fam||'Inter';x.save();font(opt.w||800,size,fam);x.textBaseline='middle';x.textAlign='center';x.lineJoin='round';
  const words=opt.upper?{...cs,words:cs.words.map(w=>({...w,text:w.text.toLocaleUpperCase('tr-TR')}))}:cs;
  const L=layoutCaption(words,opt.maxW||880,opt.gap==null?0.28:opt.gap);const y0=y-(L.lines.length-1)*L.lh/2;x.globalAlpha=cs.a;
  if(opt.box){const bw=Math.max(...L.lines.map(l=>l.w))+(opt.boxPad||40)*2,bh=L.lines.length*L.lh+(opt.boxPad||40)*0.9;x.fillStyle=opt.box;rr(W/2-bw/2,y-bh/2,bw,bh,opt.boxR==null?24:opt.boxR);x.fill()}
  L.lines.forEach((ln,li)=>{const yy=y0+li*L.lh;let px=W/2-ln.w/2;ln.items.forEach(it=>{const cur=it.word.cur;const sc=cur?(opt.curScale||1.08):1;x.save();x.translate(px+it.x+it.w/2,yy);x.scale(sc,sc);
    if(opt.shadow){x.fillStyle=opt.shadow;x.fillText(it.word.text,size*0.04,size*0.07)}
    if(opt.stroke!==false){x.lineWidth=size*(opt.lw||0.2);x.strokeStyle=opt.stroke||'#000';x.strokeText(it.word.text,0,0)}
    x.fillStyle=cur?(opt.cur||'#ffd23f'):(opt.fill||'#fff');x.fillText(it.word.text,0,0);x.restore()})});x.restore()}
function drawWatermark(i,t,opt={}){x.save();x.globalAlpha=opt.a||0.6;font(opt.w||700,opt.size||40,opt.fam||'Inter');x.textAlign='center';x.textBaseline='middle';x.lineJoin='round';
  if(opt.stroke!==false){x.lineWidth=opt.lw||6;x.strokeStyle=opt.stroke||'#000';x.strokeText(STORY.handle,W/2,opt.y||120)}x.fillStyle=opt.fill||'#fff';x.fillText(STORY.handle,W/2,opt.y||120);x.restore()}
function drawTransition(i,t,d){const N=STORY.scenes.length;const a=Math.max(i===0?0:1-t/0.1,i===N-1?0:1-(d-t)/0.1);if(a>0){x.fillStyle=`rgba(0,0,0,${cl(a)})`;x.fillRect(0,0,W,H)}}
// sahne geçiş ilerlemesi: giriş (0→1, ilk 'dur' sn) ve çıkış (1→0, son 'dur' sn)
function transIn(i,t,dur=0.12){return i===0?1:cl(t/dur)}
function transOut(i,t,dur=0.12){const N=STORY.scenes.length;return i===N-1?1:cl((STORY.scenes[i].d-t)/dur)}

// ---------- ORTAK OYUNCULUK (ifade eğrileri) ----------
// Tarzlar bunları kendi karakter çizimine eşler → her tarzda aynı zamanlama.
// hero/neigh alanları: shock 0..1, confused 0..1, smile -1..1, eye 0..1 (göz açıklığı, kırpma),
//   talk 0..1 (ağız açıklığı), lookX -1..1 (sağ +), lookY -1..1 (aşağı +), brow -1..1 (kaş kalkık +), tremble (px)
function blinkAt(t,times,d=0.14){let o=1;times.forEach(b=>{const k=Math.abs(t-b)/(d/2);if(k<1)o=Math.min(o,k)});return o}
function resetCtx(){x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;x.globalCompositeOperation='source-over';x.filter='none';x.shadowBlur=0;x.shadowOffsetX=0;x.shadowOffsetY=0;x.shadowColor='rgba(0,0,0,0)';
  x.setLineDash([]);x.lineCap='round';x.lineJoin='round';x.textAlign='center';x.textBaseline='middle';x.imageSmoothingEnabled=true;try{x.letterSpacing='0px'}catch(e){}}
window.draw=function(i,t){const S=STYLE,d=STORY.scenes[i].d;const E=expr(i,t);
  resetCtx();x.clearRect(0,0,W,H);   // önceki karenin kuyruktaki çizimini at (periyodik takılmaları önler)
  x.save();S.scenes[i](t,E);x.restore();resetCtx();
  const cs=capState(i,t);if(cs){x.save();(S.caption||drawCaption)(cs,i,t);x.restore();resetCtx();}
  x.save();(S.watermark||drawWatermark)(i,t);x.restore();resetCtx();
  if(S.post){x.save();S.post(i,t,E);x.restore();resetCtx();}
  x.save();(S.transition||drawTransition)(i,t,d);x.restore();resetCtx();};
window.frame=function(i,t){draw(i,t);return c.toDataURL('image/jpeg',0.92).split(',')[1]};

function defineStyle(s){STYLE=s;window.STYLE=s;buildCaps();window.SCENES=STORY.scenes.map(sc=>sc.d);if(s.init)s.init();boot();}

// ---------- önizleme / kontrol modları (render.js altında devre dışı) ----------
const Q=new URLSearchParams(window.__Q!=null?window.__Q:location.search);   // __Q: tek dosya galeride srcdoc iframe'leri için
const MODE=Q.has('sheet')?'sheet':Q.has('still')?'still':Q.has('bench')?'bench':(navigator.webdriver?'render':'play');
const EMBED=Q.has('embed');
function showErr(e){const msg=(e&&e.stack)||String(e);let p=document.getElementById('err');if(!p){p=document.createElement('pre');p.id='err';p.style.cssText='position:fixed;left:0;top:0;right:0;margin:0;padding:12px;background:#b00020;color:#fff;font:14px monospace;white-space:pre-wrap;z-index:9;max-height:50vh;overflow:auto';document.body.appendChild(p)}p.textContent+=msg+'\n';document.title='ERR '+String(e&&e.message||e).slice(0,80)}
window.addEventListener('error',e=>showErr(e.error||e.message));
function pageCss(){const st=document.createElement('style');st.textContent='html,body{margin:0;height:100%;background:#000;overflow:hidden}body{display:flex;align-items:center;justify-content:center}canvas{display:block;max-width:100vw;max-height:100vh;width:auto;height:auto}';document.head.appendChild(st)}
function boot(){const loads=(STYLE.fonts||[]).map(f=>document.fonts.load(f,FONT_SAMPLE).catch(()=>null));
  const timeout=new Promise(r=>setTimeout(r,5000));
  window.READY=Promise.race([Promise.all(loads).then(()=>document.fonts.ready),timeout]).catch(()=>null);
  if(MODE==='render')return;pageCss();
  const go=()=>{try{({play:startPlay,still:doStill,sheet:doSheet,bench:doBench})[MODE]()}catch(e){showErr(e)}};
  READY.then(()=>{if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go()});}
function locate(T){const S=window.SCENES,tot=S.reduce((a,b)=>a+b,0);T=((T%tot)+tot)%tot;for(let i=0;i<S.length;i++){if(T<S[i])return[i,T];T-=S[i]}return[S.length-1,S[S.length-1]-0.001]}
function startPlay(){const S=window.SCENES,tot=S.reduce((a,b)=>a+b,0);let playing=true,T0=performance.now(),Tp=0,last=0,cur=0;
  let bar=null,lab=null;
  if(!EMBED){const ui=document.createElement('div');ui.style.cssText='position:fixed;left:0;right:0;bottom:0;padding:10px 16px;background:linear-gradient(transparent,rgba(0,0,0,.75));color:#fff;font:600 14px system-ui,sans-serif;display:flex;gap:14px;align-items:center';
    lab=document.createElement('div');lab.textContent=(STYLE.no?String(STYLE.no).padStart(2,'0')+' · ':'')+(STYLE.name||'')+(window.innerWidth>760?'   —   Space: durdur · ←/→: sahne · R: baştan':'');lab.style.whiteSpace='nowrap';
    const tr=document.createElement('div');tr.style.cssText='flex:1;height:6px;background:rgba(255,255,255,.25);border-radius:3px;cursor:pointer;position:relative';bar=document.createElement('div');bar.style.cssText='position:absolute;left:0;top:0;bottom:0;background:#ffd23f;border-radius:3px;width:0';tr.appendChild(bar);
    tr.onclick=e=>{const r=tr.getBoundingClientRect();seek((e.clientX-r.left)/r.width*tot)};ui.appendChild(lab);ui.appendChild(tr);document.body.appendChild(ui);}
  const now=()=>playing?(performance.now()-T0)/1000:Tp;
  function seek(T){Tp=T;T0=performance.now()-T*1000;render(T)}
  function render(T){const [i,t]=locate(T);try{draw(i,t)}catch(e){showErr(e);playing=false}if(bar)bar.style.width=((((T%tot)+tot)%tot)/tot*100)+'%'}
  function loop(ts){requestAnimationFrame(loop);if(!playing)return;if(ts-last<1000/30-2)return;last=ts;render(now())}
  function setPlay(p){if(p===playing)return;if(p){T0=performance.now()-Tp*1000}else{Tp=now()}playing=p;render(now())}
  window.addEventListener('keydown',e=>{if(e.code==='Space'){setPlay(!playing);e.preventDefault()}else if(e.key==='ArrowRight'||e.key==='ArrowLeft'){const [i]=locate(now());const ni=(i+(e.key==='ArrowRight'?1:-1)+S.length)%S.length;seek(S.slice(0,ni).reduce((a,b)=>a+b,0)+0.001)}else if(e.key==='r'||e.key==='R')seek(0)});
  window.addEventListener('message',e=>{const m=e.data||{};if(m.cmd==='play')setPlay(true);else if(m.cmd==='pause')setPlay(false);else if(m.cmd==='restart')seek(0);else if(m.cmd==='seek')seek(+m.T||0)});
  c.addEventListener('click',()=>setPlay(!playing));
  if(Q.has('paused')){playing=false;Tp=+Q.get('paused')||0.8}
  render(now());requestAnimationFrame(loop);}
function doStill(){const [i,t]=(Q.get('still')||'0,0').split(',').map(Number);draw(i,t);document.title='READY'}
function doSheet(){const cw=360,ch=640,cols=4,rows=Math.ceil(KEYFRAMES.length/cols);const sh=makeCanvas(cw*cols,ch*rows),g=sh.getContext('2d');g.fillStyle='#111';g.fillRect(0,0,sh.width,sh.height);
  KEYFRAMES.forEach(([i,t],k)=>{try{draw(i,t)}catch(e){showErr(e)}g.drawImage(c,(k%cols)*cw,Math.floor(k/cols)*ch,cw,ch);g.fillStyle='rgba(0,0,0,.6)';g.fillRect((k%cols)*cw,Math.floor(k/cols)*ch,92,26);g.fillStyle='#fff';g.font='600 16px monospace';g.textAlign='left';g.textBaseline='top';g.fillText(`s${i} t${t}`,(k%cols)*cw+6,Math.floor(k/cols)*ch+5)});
  c.style.display='none';sh.style.cssText='display:block;max-width:100vw;max-height:100vh';document.body.appendChild(sh);document.title='READY'}
function doBench(){const S=window.SCENES,tot=S.reduce((a,b)=>a+b,0),N=48;const ts=[];for(let k=0;k<N;k++){const [i,t]=locate(k/N*tot);const a=performance.now();draw(i,t);x.getImageData(0,0,1,1);ts.push(performance.now()-a)}   // getImageData: kuyruktaki GPU çizimini zorla → gerçek maliyet
  ts.shift();const avg=ts.reduce((a,b)=>a+b,0)/ts.length,mx=Math.max(...ts);const p=document.createElement('pre');p.id='bench';p.style.cssText='position:fixed;left:0;top:0;color:#0f0;background:#000;font:20px monospace;margin:0;padding:10px';p.textContent=`BENCH avg=${avg.toFixed(1)}ms max=${mx.toFixed(1)}ms`;document.body.appendChild(p);document.title=p.textContent}

const INK='#15111b',SH='rgba(62,14,128,.30)',YEL='#ffe23a',RED='#ff3c5c',WH='#fffdf4';
const F='"Lilita One",sans-serif',HAND='"Patrick Hand",cursive';
const EM={skin:'#ffbd88',hair:'#3d2417',shirt:'#2f6bff',str:'#fffdf4'};
const FE={skin:'#f2a676',hair:'#d5d6de',must:'#b8b9c3',card:'#a3592a',shirt:'#fff0c8',pen:'#ff3c5c'};
const OUT=13,INN=6;

// ---------- mürekkep motoru: önce tüm parçaların kalın dış hattı, sonra dolgu + ince iç hat ----------
function pl(pts){x.beginPath();x.moveTo(pts[0][0],pts[0][1]);for(let k=1;k<pts.length;k++)x.lineTo(pts[k][0],pts[k][1])}
function ink(parts,ow=OUT,iw=INN){parts=parts.filter(Boolean);x.save();x.lineJoin='round';x.lineCap='round';x.strokeStyle=INK;
  parts.forEach(p=>{if(p.limb){x.lineWidth=p.w+ow*2;pl(p.limb)}else{x.lineWidth=ow*2;p.p()}x.stroke()});
  parts.forEach(p=>{x.strokeStyle=INK;
    if(p.limb){x.lineWidth=p.w+iw*2;pl(p.limb);x.stroke();x.strokeStyle=p.f;x.lineWidth=p.w;x.stroke();return}
    p.p();x.fillStyle=p.f;x.fill();if(p.sh){x.save();x.clip();x.fillStyle=SH;p.sh();x.restore();p.p()}x.lineWidth=p.iw||iw;x.stroke()});
  x.restore()}
function rubber(p,amt=0.3,wob=2.5){if(p<=0)return[0,0];const b=back(p),w=Math.sin(p*PI*wob)*(1-p)*amt;return[b*(1+w),b*(1-w)]}
function inkText(tx,cx,cy,size,o={}){x.save();font(400,size,F);if(o.maxW){const m=x.measureText(tx).width;if(m>o.maxW){size*=o.maxW/m;font(400,size,F)}}
  x.textAlign='center';x.textBaseline='middle';x.translate(cx,cy);if(o.rot)x.rotate(o.rot);x.scale(o.sx==null?1:o.sx,o.sy==null?1:o.sy);x.lineJoin='round';
  const lw=size*(o.lw||0.2);x.fillStyle=INK;x.strokeStyle=INK;x.lineWidth=lw;x.strokeText(tx,size*0.05,size*0.08);x.fillText(tx,size*0.05,size*0.08);
  if(o.outer){x.strokeStyle=o.outer;x.lineWidth=lw+size*0.16;x.strokeText(tx,0,0);x.strokeStyle=INK;x.lineWidth=lw+size*0.16+8;x.globalCompositeOperation='destination-over';x.strokeText(tx,0,0);x.globalCompositeOperation='source-over'}
  x.strokeStyle=INK;x.lineWidth=lw;x.strokeText(tx,0,0);x.fillStyle=o.fill||WH;x.fillText(tx,0,0);x.restore();return size}

function headP(cx,cy,r){x.beginPath();x.moveTo(cx,cy-r);x.bezierCurveTo(cx+0.74*r,cy-r,cx+r,cy-0.52*r,cx+0.98*r,cy+0.04*r);
  x.bezierCurveTo(cx+0.96*r,cy+0.66*r,cx+0.6*r,cy+1.02*r,cx,cy+1.02*r);x.bezierCurveTo(cx-0.6*r,cy+1.02*r,cx-0.96*r,cy+0.66*r,cx-0.98*r,cy+0.04*r);
  x.bezierCurveTo(cx-r,cy-0.52*r,cx-0.74*r,cy-r,cx,cy-r);x.closePath()}
function torso(cx,top,w,bot){x.beginPath();x.moveTo(cx-w*0.54,bot);x.lineTo(cx-w/2,top+0.2*w);x.bezierCurveTo(cx-w/2,top+0.03*w,cx-w*0.36,top,cx-w*0.2,top);
  x.quadraticCurveTo(cx,top+0.17*w,cx+w*0.2,top);x.bezierCurveTo(cx+w*0.36,top,cx+w/2,top+0.03*w,cx+w/2,top+0.2*w);x.lineTo(cx+w*0.54,bot);x.closePath()}
function handPart(a,r,skin){const [hx,hy]=a.h,s=0.27*r;return{f:skin,p:()=>{x.save();x.translate(hx,hy);x.rotate(a.rot||0);x.beginPath();
  if(a.hand==='point'){x.ellipse(0,0,s*0.95,s*0.85,0,0,TAU);x.moveTo(s*2.05,-s*0.25);x.ellipse(s*1.25,-s*0.25,s*0.8,s*0.26,0,0,TAU)}
  else{x.ellipse(0,0,s,s*1.1,0,0,TAU);x.moveTo(-s*0.55,s*0.1);x.ellipse(-s*0.95,s*0.1,s*0.36,s*0.55,-0.5,0,TAU)}x.restore()}}}
function eyes(cx,cy,r,e,o){const sh=e.shock||0,open=e.eye==null?1:e.eye,ey=cy-0.02*r,rx=(o.old?0.17:0.2)*r*(1+0.16*sh),ry=(o.old?0.17:0.25)*r*(1+0.42*sh);
  [-1,1].forEach(s=>{const px=cx+s*0.37*r;x.lineCap='round';
    if(open<0.2){x.strokeStyle=INK;x.lineWidth=7;x.beginPath();x.moveTo(px-rx,ey);x.quadraticCurveTo(px,ey+ry*0.55,px+rx,ey);x.stroke();return}
    const h=ry*open;ell(px,ey,rx,h);x.fillStyle=WH;x.fill();x.save();x.clip();
    const pr=r*(0.09-0.04*sh),lx=(e.lookX||0)*rx*0.5,ly=(e.lookY||0)*h*0.5;x.fillStyle=INK;circle(px+lx,ey+ly,pr);x.fill();
    x.fillStyle='#fff';circle(px+lx+pr*0.4,ey+ly-pr*0.4,pr*0.36);x.fill();
    if(o.lid){const ly2=ey-h+2*h*o.lid*(s>0?0.85:1);x.fillStyle=o.skin;x.fillRect(px-rx-4,ey-h-4,2*rx+8,ly2-(ey-h)+4);x.strokeStyle=INK;x.lineWidth=7;x.beginPath();x.moveTo(px-rx,ly2);x.lineTo(px+rx,ly2);x.stroke()}
    x.restore();ell(px,ey,rx,h);x.strokeStyle=INK;x.lineWidth=6;x.stroke()})}
function brows(cx,cy,r,e,o){const by=cy-0.33*r-(e.shock||0)*0.1*r;x.strokeStyle=o.browCol||INK;x.lineCap='round';x.lineWidth=r*0.09;
  [-1,1].forEach(s=>{let iy=by,oy=by+0.03*r;const b=e.brow||0,c=e.confused||0;
    if(o.smug){if(s>0){iy-=0.1*r*b;oy-=0.2*r*b}else{iy+=0.05*r*b;oy+=0.02*r*b}}else{iy-=b*0.09*r;oy-=b*0.05*r}
    if(c){if(s<0){iy-=c*0.14*r;oy-=c*0.18*r}else{iy+=c*0.07*r}}
    x.beginPath();x.moveTo(cx+s*0.17*r,iy);x.quadraticCurveTo(cx+s*0.36*r,Math.min(iy,oy)-0.08*r,cx+s*0.55*r,oy);x.stroke()})}
function mouth(cx,cy,r,e,o){const my=cy+0.56*r,open=Math.max(e.talk||0,(e.shock||0)*0.9);x.lineCap='round';x.lineJoin='round';
  if(open>0.06){const mw=0.24*r*(1+0.15*(e.shock||0)),mh=0.05*r+0.26*r*open;x.save();x.beginPath();x.moveTo(cx-mw,my-mh*0.35);x.quadraticCurveTo(cx,my-mh*0.6,cx+mw,my-mh*0.35);
    x.bezierCurveTo(cx+mw*1.05,my+mh*0.9,cx-mw*1.05,my+mh*0.9,cx-mw,my-mh*0.35);x.closePath();x.fillStyle='#6d1230';x.fill();x.save();x.clip();
    x.fillStyle='#ff6b81';ell(cx+mw*0.15,my+mh*0.75,mw*0.62,mh*0.42);x.fill();x.fillStyle=WH;x.fillRect(cx-mw,my-mh*0.7,mw*2,mh*0.42);x.restore();x.strokeStyle=INK;x.lineWidth=6;x.stroke();x.restore();return}
  x.strokeStyle=INK;x.lineWidth=7;x.beginPath();const s=e.smile||0;
  if((e.confused||0)>0.3){x.moveTo(cx-0.22*r,my+0.03*r);x.bezierCurveTo(cx-0.08*r,my-0.08*r,cx+0.06*r,my+0.1*r,cx+0.22*r,my-0.03*r)}
  else if(o.smug){x.moveTo(cx-0.24*r,my+0.02*r);x.quadraticCurveTo(cx+0.02*r,my+0.12*r*s,cx+0.3*r,my-0.12*r*s);x.stroke();x.beginPath();x.moveTo(cx+0.27*r,my-0.2*r*s);x.lineTo(cx+0.34*r,my-0.06*r*s)}
  else{x.moveTo(cx-0.2*r,my);x.quadraticCurveTo(cx,my+s*0.24*r,cx+0.2*r,my)}x.stroke()}
function noseP(cx,cy,r,big){return()=>{ell(cx,cy+0.24*r,(big?0.16:0.1)*r,(big?0.13:0.085)*r)}}
function must(cx,cy,r){return()=>{x.beginPath();x.moveTo(cx,cy+0.3*r);x.bezierCurveTo(cx-0.2*r,cy+0.22*r,cx-0.46*r,cy+0.3*r,cx-0.52*r,cy+0.56*r);
  x.lineTo(cx-0.4*r,cy+0.5*r);x.lineTo(cx-0.34*r,cy+0.58*r);x.lineTo(cx-0.22*r,cy+0.5*r);x.lineTo(cx-0.1*r,cy+0.56*r);x.lineTo(cx,cy+0.48*r);
  x.lineTo(cx+0.1*r,cy+0.56*r);x.lineTo(cx+0.22*r,cy+0.5*r);x.lineTo(cx+0.34*r,cy+0.58*r);x.lineTo(cx+0.4*r,cy+0.5*r);x.lineTo(cx+0.52*r,cy+0.56*r);
  x.bezierCurveTo(cx+0.46*r,cy+0.3*r,cx+0.2*r,cy+0.22*r,cx,cy+0.3*r);x.closePath()}}
function glasses(cx,cy,r,t,flash=0){const gy=cy-0.02*r;x.save();x.strokeStyle=INK;x.lineWidth=5;
  [-1,1].forEach(s=>{rr(cx+s*0.37*r-0.25*r,gy-0.2*r,0.5*r,0.4*r,0.12*r);x.fillStyle=`rgba(190,235,255,${0.18+0.75*flash})`;x.fill();x.stroke();
    x.save();x.clip();x.strokeStyle='rgba(255,255,255,.85)';x.lineWidth=0.06*r;const gx=cx+s*0.37*r-0.3*r+((t*0.5)%1)*0.7*r;x.beginPath();x.moveTo(gx,gy+0.25*r);x.lineTo(gx+0.2*r,gy-0.25*r);x.stroke();x.restore()});
  x.beginPath();x.moveTo(cx-0.12*r,gy-0.04*r);x.quadraticCurveTo(cx,gy-0.1*r,cx+0.12*r,gy-0.04*r);x.moveTo(cx-0.62*r,gy-0.06*r);x.lineTo(cx-0.95*r,gy-0.1*r);x.moveTo(cx+0.62*r,gy-0.06*r);x.lineTo(cx+0.95*r,gy-0.1*r);x.stroke();x.restore()}
function hookText(t){
  ink([{p:()=>{x.save();x.translate(540,622);x.rotate(-0.03);x.beginPath();x.moveTo(-500,-92);x.lineTo(500,-92);x.lineTo(470,0);x.lineTo(500,92);x.lineTo(-500,92);x.lineTo(-470,0);x.closePath();x.restore()},f:RED,sh:()=>{x.fillRect(0,640,W,100)}}],12,6);
  const L=STORY.hook,ys=[318,458,620],sz=[116,132,150],rot=[-0.035,0.025,-0.03];
  L.forEach((l,k)=>{const sy=1+0.025*Math.sin(t*7+k*1.4);inkText(l.text,540,ys[k],sz[k],{fill:l.accent?YEL:WH,rot:rot[k]+0.012*Math.sin(t*5+k*1.3),sx:2-sy,sy,maxW:l.accent?860:960})})}
