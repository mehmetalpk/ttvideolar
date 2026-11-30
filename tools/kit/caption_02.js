// tools/stil/02_kalin_kontur.html yaması — 30.11.2026 (yeniden yazıldı)
// Takma: 02_kalin_kontur.html'de ana <script> bloğunun ARDINA (</body> öncesi) şunları ekle: <script>const TIMDATA=[...]</script> (timing.js çıktısı) ve <script src="caption_02.js"></script> (ya da içeriğini satır içi yapıştır). tr_fix.js bundan önce yüklenmeli.
// Etki: STORY.caps yerine TIMDATA kelime zamanlarından balon üretir (≥2 kelime, balon 0,1 sn önce tam boyda, vurgu 0,08 sn erken, iç kelime başları yumuşatılır); caption() içindeki rubber(...) büyüme ölçeği yok. Altyazısız sahneler (örn. outro) STORY.caps[i] boşsa boş kalır; farklıysa window.CAP_SCENES=[1,2] ile ver.
(function(){
if(typeof TIMDATA==='undefined'||!Array.isArray(TIMDATA)||!TIMDATA.length)return;   // veri yoksa eski STORY.caps davranışı sürer
const LEAD=0.1,EARLY=0.08,SMOOTH=0.3,MINW=0.1,MAXW=4,MAXCH=26;
// 1) kelime listesi (global zaman)
const WL=[];TIMDATA.forEach(ph=>(ph.w||[]).forEach(([w,s,e])=>WL.push({w,s,e})));
// 2) balonlar: cümle sonu / MAXW / MAXCH'te böl; tek kelimelik balon önceki (yoksa sonraki) balona katılır
let G=[],cur=[];WL.forEach((o,i)=>{cur.push(i);if(/[.!?…]$/.test(o.w)||cur.length>=MAXW||cur.map(k=>WL[k].w).join(' ').length>=MAXCH){G.push(cur);cur=[]}});if(cur.length)G.push(cur);
for(let k=0;k<G.length;){if(G[k].length===1&&G.length>1){if(k>0){G[k-1]=G[k-1].concat(G[k]);G.splice(k,1)}else{G[1]=G[0].concat(G[1]);G.splice(0,1)}continue}k++}
// 3) iç kelime başlarını yumuşat: s' = s + 0,3·((s_önceki+s_sonraki)/2 − s); sıra korunur, her kelime ≥0,1 sn
const S0=WL.map(o=>o.s),S1=S0.slice();G.forEach(g=>{for(let j=1;j<g.length-1;j++){const k=g[j];S1[k]=S0[k]+SMOOTH*((S0[g[j-1]]+S0[g[j+1]])/2-S0[k])}});
for(let k=1;k<S1.length;k++)S1[k]=Math.max(S1[k],S1[k-1]+MINW);
// 4) sahnelere dağıt (sahne başlangıçları STORY.scenes[].d toplamı), yerel zamana çevir
const origHas=STORY.caps.map(l=>l&&l.length>0);const capScenes=(window.CAP_SCENES||origHas.map((h,i)=>h?i:-1).filter(i=>i>=0));
const g0=[];let acc=0;STORY.scenes.forEach(sc=>{g0.push(acc);acc+=sc.d});
const caps=STORY.scenes.map(()=>[]);
G.forEach((g,gi)=>{const first=S1[g[0]],si=g0.findIndex((a,i)=>first>=a-0.001&&first<a+STORY.scenes[i].d-0.001);if(si<0||!capScenes.includes(si))return;
  const off=g0[si],end=off+STORY.scenes[si].d,lastE=WL[g[g.length-1]].e;
  const nextS=G[gi+1]?S1[G[gi+1][0]]-LEAD:Infinity;
  const s=Math.max(off,first-LEAD),e=Math.min(end,Math.max(lastE+0.05,Math.min(nextS,lastE+0.4)));
  const words=g.map(k=>({text:WL[k].w,s:S1[k]-EARLY-off,e:Math.max(WL[k].e,S1[k]+MINW)-off}));
  caps[si].push({text:g.map(k=>WL[k].w).join(' '),s:s-off,e:e-off,words})});
STORY.caps=caps;
// 5) capState: giriş solması yok (a=1), vurgu erken (words[].s zaten −0,08)
window.capState=function(i,t){const list=STORY.caps[i]||[];for(let k=0;k<list.length;k++){const ch=list[k];const end=list[k+1]?Math.min(ch.e,list[k+1].s):ch.e;
  if(t>=ch.s&&t<end)return{idx:k,t:t-ch.s,a:1,text:ch.text,words:ch.words.map(w=>({text:w.text,s:w.s,e:w.e,past:t>=w.s,cur:t>=w.s&&t<w.e+0.06,k:prog(t,w.s,w.e)}))}}return null};
// 6) caption(): orijinalden rubber(...) ölçeği kaldırılmış hâli
STYLE.caption=function(cs,i,t){const size=60;x.save();font(400,size,F);const L=layoutCaption(cs,800,0.32,1.25);const bw=Math.max(...L.lines.map(l=>l.w))+90,bh=L.lines.length*L.lh+52,y=1150;
  x.translate(W/2,y);x.rotate(-0.012);x.translate(-W/2,-y);
  x.fillStyle=INK;rr(W/2-bw/2+12,y-bh/2+14,bw,bh,26);x.fill();ink([{p:()=>{rr(W/2-bw/2,y-bh/2,bw,bh,26)},f:WH}],0,8);
  const y0=y-(L.lines.length-1)*L.lh/2;x.textAlign='center';x.textBaseline='middle';
  L.lines.forEach((ln,li)=>{const yy=y0+li*L.lh;let px=W/2-ln.w/2;ln.items.forEach(it=>{const cx=px+it.x+it.w/2;
    if(it.word.cur){const b=Math.sin(cl(it.word.k)*PI)*6;x.save();x.translate(cx,yy-b);x.rotate(-0.03);ink([{p:()=>{rr(-it.w/2-14,-size*0.62,it.w+28,size*1.2,14)},f:YEL}],0,5);x.restore();x.fillStyle=INK;x.fillText(it.word.text,cx,yy+3-b)}
    else{x.fillStyle=it.word.past?INK:'#5b4f7a';x.fillText(it.word.text,cx,yy+3)}})});x.restore()};
window.__CAP02_BUBBLES=caps;   // test/denetim için
})();
