// story_scenes.js — Story hesabı için parametrik 02 stil sahneleri (SPEC JSON'dan STORY, kadro, mekân, sahne çizimi) — 30.11.2026
const STORY={scenes:SPEC.scenes.map(s=>({key:s.key||'s',d:s.d})),hook:SPEC.hook,handle:SPEC.handle,caps:SPEC.scenes.map(()=>[]),part:SPEC.part,parts:SPEC.parts};
function emreHair(cx,cy,r,sp,t){const P=[],N=10;
  for(let k=0;k<=N;k++){const th=PI+PI*k/N;const b=(k>0&&k<N&&k%2)?0.07+sp*(0.26+0.04*Math.sin(t*40+k)):0;P.push([cx+Math.cos(th)*1.04*r*(1+b),cy-0.12*r+Math.sin(th)*1.12*r*(1+b)])}
  P.push([cx+0.92*r,cy-0.28*r],[cx+0.74*r,cy-0.55*r],[cx+0.46*r,cy-0.4*r],[cx+0.2*r,cy-0.64*r],[cx-0.1*r,cy-0.44*r],[cx-0.42*r,cy-0.62*r],[cx-0.72*r,cy-0.42*r],[cx-0.94*r,cy-0.2*r]);smooth(P,true)}
function feritHair(cx,cy,r){const P=[],N=12;
  for(let k=0;k<=N;k++){const th=PI*0.94+PI*1.12*k/N;const b=k%2?0.06:0;P.push([cx+Math.cos(th)*1.06*r*(1+b),cy-0.05*r+Math.sin(th)*1.1*r*(1+b)])}
  P.push([cx+0.86*r,cy+0.16*r],[cx+0.84*r,cy-0.4*r],[cx+0.52*r,cy-0.8*r],[cx+0.16*r,cy-0.8*r],[cx,cy-0.7*r],[cx-0.16*r,cy-0.8*r],[cx-0.52*r,cy-0.8*r],[cx-0.84*r,cy-0.4*r],[cx-0.86*r,cy+0.16*r]);smooth(P,true)}
function longHair(cx,cy,r,P){return()=>{x.beginPath();x.moveTo(cx-1.06*r,cy-0.1*r);x.bezierCurveTo(cx-1.3*r,cy+0.8*r,cx-1.2*r,cy+1.7*r,cx-0.9*r,cy+1.9*r);x.lineTo(cx+0.9*r,cy+1.9*r);x.bezierCurveTo(cx+1.2*r,cy+1.7*r,cx+1.3*r,cy+0.8*r,cx+1.06*r,cy-0.1*r);x.bezierCurveTo(cx+1.0*r,cy-1.2*r,cx-1.0*r,cy-1.2*r,cx-1.06*r,cy-0.1*r);x.closePath()}}
function curlyHair(cx,cy,r){const P=[];for(let k=0;k<=14;k++){const th=PI+PI*k/14;const b=k%2?0.16:0.02;P.push([cx+Math.cos(th)*1.1*r*(1+b),cy-0.1*r+Math.sin(th)*1.12*r*(1+b)])}
  P.push([cx+0.95*r,cy-0.3*r],[cx+0.6*r,cy-0.5*r],[cx,cy-0.62*r],[cx-0.6*r,cy-0.5*r],[cx-0.95*r,cy-0.3*r]);smooth(P,true)}
// kadro üyesi: P={skin,hair,shirt,top2,style:short|long|curly|bun|gray|bald,glasses,beard,hood}
function person(cx,cy,r,e,P,pose,t){const sh=e.shock||0,top=cy+0.86*r,w=2.45*r,parts=[];let A;
  const R=1,mk=(sx)=>sx;
  if(pose==='shock')A=[{s:[cx-1.0*r,top+0.42*r],e:[cx-1.72*r,top+0.62*r],h:[cx-1.05*r,cy+0.42*r],rot:0.25},{s:[cx+1.0*r,top+0.42*r],e:[cx+1.72*r,top+0.62*r],h:[cx+1.05*r,cy+0.42*r],rot:-0.25}];
  else if(pose==='point')A=[{s:[cx-1.0*r,top+0.42*r],e:[cx-1.42*r,top+1.55*r],h:[cx-0.55*r,top+2.05*r],rot:0.9},{s:[cx+1.0*r,top+0.42*r],e:[cx+1.5*r,top+0.25*r],h:[cx+1.86*r,cy+0.46*r],hand:'point',rot:-0.12}];
  else if(pose==='hold')A=[{s:[cx-1.0*r,top+0.42*r],e:[cx-1.35*r,top+1.4*r],h:[cx-0.5*r,top+1.5*r],rot:0.6},{s:[cx+1.0*r,top+0.42*r],e:[cx+1.35*r,top+1.4*r],h:[cx+0.5*r,top+1.5*r],rot:-0.6}];
  else A=[{s:[cx-1.0*r,top+0.42*r],e:[cx-1.42*r,top+1.55*r],h:[cx-0.55*r,top+2.05*r],rot:0.9},{s:[cx+1.0*r,top+0.42*r],e:[cx+1.42*r,top+1.55*r],h:[cx+0.55*r,top+2.05*r],rot:-0.9}];
  const hairF=P.style==='long'?longHair(cx,cy,r,P):null;
  if(hairF)parts.push({p:hairF,f:P.hair});
  parts.push({p:()=>{rr(cx-0.27*r,cy+0.45*r,0.54*r,0.75*r,0.12*r)},f:P.skin,sh:()=>{x.fillRect(cx-0.3*r,cy+0.45*r,0.6*r,0.32*r)}});
  parts.push({p:()=>torso(cx,top,w,cy+7*r),f:P.shirt,sh:()=>{poly([[cx+0.26*w,top],[cx+w,top],[cx+w,cy+7*r],[cx+0.34*w,cy+7*r]]);x.fill()}});
  if(P.top2)parts.push({p:()=>poly([[cx-0.4*r,top+0.04*r],[cx+0.4*r,top+0.04*r],[cx+0.05*r,top+1.5*r],[cx-0.05*r,top+1.5*r]]),f:P.top2});
  A.forEach(a=>parts.push({limb:[a.s,a.e,a.h],w:0.44*r,f:P.shirt}));
  parts.push({p:()=>{ell(cx-0.97*r,cy+0.08*r,0.16*r,0.22*r)},f:P.skin},{p:()=>{ell(cx+0.97*r,cy+0.08*r,0.16*r,0.22*r)},f:P.skin});
  parts.push({p:()=>headP(cx,cy,r),f:P.skin,sh:()=>{ell(cx+1.38*r,cy+0.15*r,0.62*r,1.4*r);x.fill()}});
  const st=P.style||'short';
  if(st==='short'||st==='long'||st==='bun')parts.push({p:()=>emreHair(cx,cy,r,sh,t),f:P.hair,sh:()=>{ell(cx+1.25*r,cy-0.3*r,0.5*r,1.2*r);x.fill()}});
  if(st==='curly')parts.push({p:()=>curlyHair(cx,cy,r),f:P.hair});
  if(st==='gray')parts.push({p:()=>feritHair(cx,cy,r),f:P.hair,sh:()=>{ell(cx+1.25*r,cy-0.2*r,0.45*r,1.2*r);x.fill()}});
  if(st==='bun')parts.push({p:()=>circle(cx,cy-1.15*r,0.36*r),f:P.hair});
  A.forEach(a=>parts.push(handPart(a,r,P.skin)));
  ink(parts);
  eyes(cx,cy,r,e,{old:st==='gray'});brows(cx,cy,r,e,{browCol:st==='gray'?'#8e8f9a':INK});
  ink([{p:noseP(cx,cy,r),f:P.skin,sh:()=>{x.fillRect(cx-r,cy+0.27*r,2*r,r)}}],0,5);mouth(cx,cy,r,e,{});
  if(P.beard)ink([{p:()=>{x.beginPath();x.moveTo(cx-0.8*r,cy+0.35*r);x.bezierCurveTo(cx-0.7*r,cy+1.1*r,cx+0.7*r,cy+1.1*r,cx+0.8*r,cy+0.35*r);x.bezierCurveTo(cx+0.5*r,cy+0.62*r,cx+0.3*r,cy+0.5*r,cx,cy+0.52*r);x.bezierCurveTo(cx-0.3*r,cy+0.5*r,cx-0.5*r,cy+0.62*r,cx-0.8*r,cy+0.35*r)},f:P.hair}],0,5);
  if(P.glasses)glasses(cx,cy,r,t,0);
  x.fillStyle='rgba(255,70,90,.35)';ell(cx-0.55*r,cy+0.32*r,0.14*r,0.07*r);x.fill();ell(cx+0.55*r,cy+0.32*r,0.14*r,0.07*r);x.fill()}
const EMO={neutral:{smile:0.25},happy:{smile:1,brow:0.3},shock:{shock:1,brow:1,smile:-0.4},angry:{smile:-0.9,brow:-1},confused:{confused:1,smile:-0.2,brow:0.5},smug:{smile:1,brow:0.6},sad:{smile:-0.8,brow:0.4},worried:{smile:-0.5,brow:0.8}};
const POSE_BY_EMO={shock:'shock',angry:'point',confused:'down',happy:'down',neutral:'down',smug:'hold',sad:'down',worried:'hold'};

// ---------- mekânlar (düz renk + kalın kontur) ----------
function dots(c1,c2,gx,gy,r0=0,r1=1380){x.fillStyle=c2;for(let k=0;k*gx<W+gx;k++)for(let j=0;j*gy<r1;j++){if((k+j)%2)continue;circle(k*gx+gx/2,j*gy+gy/2+r0,gx*0.14);x.fill()}}
function floorBand(y,c){x.fillStyle=c;x.fillRect(0,y,W,H-y);x.fillStyle=SH;for(let k=0;k<7;k++)x.fillRect(0,y+40+k*58,W,8);x.fillStyle=INK;x.fillRect(0,y-10,W,14)}
function windowP(cx,cy,w,h,sky,t){ink([{p:()=>{rr(cx-w/2,cy-h/2,w,h,16)},f:sky}],10,5);x.save();rr(cx-w/2,cy-h/2,w,h,16);x.clip();x.fillStyle='rgba(255,255,255,.55)';ell(cx-w*0.15+8*Math.sin(t*0.6),cy-h*0.2,w*0.18,h*0.07);x.fill();x.restore();x.fillStyle=INK;x.fillRect(cx-4,cy-h/2,8,h);x.fillRect(cx-w/2,cy-4,w,8)}
const BG={
 home(t){x.fillStyle='#ffc93a';x.fillRect(0,0,W,H);dots('#ffc93a','#ffd65e',130,120);windowP(250,520,300,380,'#8fd8ff',t);ink([{p:()=>{rr(700,380,220,260,12)},f:'#ff8fb0'},{p:()=>{rr(724,404,172,212,6)},f:'#ffe6f0'}],9,5);floorBand(1500,'#e8662c')},
 kitchen(t){x.fillStyle='#2bb7a4';x.fillRect(0,0,W,H);x.fillStyle='#4fd2bf';for(let k=0;k<9;k++)for(let j=0;j<12;j++)if((k+j)%2)x.fillRect(k*120,j*120,120,120);windowP(780,520,300,360,'#bfe9ff',t);
  ink([{p:()=>{rr(60,300,360,200,16)},f:'#fff0c8'},{p:()=>{rr(60,520,360,180,16)},f:'#fff0c8'}],9,5);floorBand(1450,'#c75b2a')},
 office(t){x.fillStyle='#5f7fc4';x.fillRect(0,0,W,H);x.fillStyle='#7b99d8';for(let k=0;k<10;k++)x.fillRect(k*120+30,0,50,1500);windowP(250,560,360,420,'#a8e0ff',t);ink([{p:()=>{rr(720,420,240,170,10)},f:WH},{p:()=>{rr(748,450,184,110,6)},f:'#d6ecff'}],9,5);floorBand(1500,'#3a4a86')},
 school(t){x.fillStyle='#38b36b';x.fillRect(0,0,W,H);ink([{p:()=>{rr(120,360,840,420,18)},f:'#24724a'}],14,6);x.fillStyle='rgba(255,255,255,.7)';x.font='400 70px "Patrick Hand",cursive';x.textAlign='left';x.fillText('2 + 2 = ?',200,520);x.fillText('read page 12',200,640);
  for(let k=0;k<7;k++)ink([{p:()=>{rr(30+k*150,880,130,520,10)},f:['#ff5a5f','#ffd23f','#4aa3ff','#ff8fb0','#8e6bff','#2fd17a','#ff9f43'][k]}],7,4);floorBand(1500,'#b4814f')},
 yard(t){x.fillStyle='#8fd8ff';x.fillRect(0,0,W,H);x.fillStyle='#fff';ell(250+20*Math.sin(t*0.4),340,150,52);x.fill();ell(760,260,120,40);x.fill();x.fillStyle='#46c46a';x.fillRect(0,1050,W,H-1050);x.fillStyle=SH;x.fillRect(0,1050,W,60);
  for(let k=0;k<12;k++)ink([{p:()=>{x.beginPath();x.moveTo(k*100+10,1000);x.lineTo(k*100+50,950);x.lineTo(k*100+90,1000);x.lineTo(k*100+90,1420);x.lineTo(k*100+10,1420);x.closePath()},f:'#fffdf4',sh:()=>{x.fillRect(k*100+55,940,50,500)}}],7,4);
  ink([{p:()=>{rr(780,300,60,360,12)},f:'#8a5a2b'},{p:()=>{circle(810,300,170)},f:'#2fb35a'}],9,5)},
 street(t){x.fillStyle=grad(0,1300,['#ff9f6b','#ffd6a0']);x.fillRect(0,0,W,H);[[40,520,230],[300,380,260],[600,560,200],[830,430,250]].forEach(([bx,by,bw],k)=>ink([{p:()=>{rr(bx,by,bw,1100-by,6)},f:['#7b5ea7','#5f7fc4','#a56abd','#4e6aa8'][k]}],8,4));floorBand(1400,'#4a4a63')},
 hall(t){x.fillStyle='#6a46d6';x.fillRect(0,0,W,H);x.fillStyle='#7753e4';for(let k=0;k<10;k++)x.fillRect(k*120+28,0,46,1500);ink([{p:()=>{rr(380,330,340,780,14)},f:'#3a2378'},{p:()=>{rr(410,360,280,720,8)},f:'#8a5cff'}],10,5);circle(660,740,18);fillC(YEL);floorBand(1500,'#2a1a5c')},
 night(t){x.fillStyle=grad(0,1500,['#1b1646','#3a2a78']);x.fillRect(0,0,W,H);windowP(780,520,300,380,'#14103a',t);x.fillStyle='#fff7c2';circle(830,480,46);x.fill();floorBand(1500,'#150f38')},
};
// ---------- nesneler ----------
const PROPS={
 note(){ink([{p:()=>{rr(-110,-130,220,260,10)},f:'#fff6a8'}],10,5);x.strokeStyle=INK;x.lineWidth=7;[-60,-20,20,60].forEach(y=>{x.beginPath();x.moveTo(-70,y);x.lineTo(70,y+(y%40?-6:4));x.stroke()})},
 phone(){ink([{p:()=>{rr(-80,-150,160,300,26)},f:'#2b2b3a'},{p:()=>{rr(-66,-128,132,250,14)},f:'#7fd4ff'}],9,5);x.fillStyle=WH;ell(0,-20,38,30);x.fill()},
 cake(){ink([{p:()=>{rr(-130,-20,260,120,18)},f:'#ff8fb0'},{p:()=>{rr(-100,-90,200,80,14)},f:'#fff0c8'},{p:()=>{rr(-10,-150,20,60,6)},f:'#4aa3ff'}],9,5);circle(0,-170,14);fillC('#ff9f43')},
 key(){ink([{p:()=>{circle(-60,0,52)},f:'#ffd23f'},{p:()=>{rr(-10,-14,150,28,10)},f:'#ffd23f'},{p:()=>{rr(90,10,22,50,6)},f:'#ffd23f'}],9,5);circle(-60,0,18);fillC('#6a46d6')},
 box(){ink([{p:()=>{rr(-130,-100,260,200,14)},f:'#c98a4b'},{p:()=>{rr(-130,-100,260,50,10)},f:'#e0a566'},{p:()=>{rr(-24,-100,48,200,4)},f:'#ff3c5c'}],10,5)},
 trophy(){ink([{p:()=>{x.beginPath();x.moveTo(-90,-120);x.lineTo(90,-120);x.bezierCurveTo(90,0,40,40,10,50);x.lineTo(10,90);x.lineTo(60,90);x.lineTo(60,130);x.lineTo(-60,130);x.lineTo(-60,90);x.lineTo(-10,90);x.lineTo(-10,50);x.bezierCurveTo(-40,40,-90,0,-90,-120);x.closePath()},f:'#ffd23f',sh:()=>{x.fillRect(20,-130,100,300)}}],10,5)},
 clock(){ink([{p:()=>{circle(0,0,120)},f:WH}],11,5);x.strokeStyle=INK;x.lineWidth=11;x.lineCap='round';x.beginPath();x.moveTo(0,0);x.lineTo(0,-72);x.moveTo(0,0);x.lineTo(54,24);x.stroke()},
 envelope(){ink([{p:()=>{rr(-140,-90,280,180,12)},f:WH}],10,5);x.strokeStyle=INK;x.lineWidth=8;x.beginPath();x.moveTo(-140,-90);x.lineTo(0,20);x.lineTo(140,-90);x.stroke()},
 bag(){ink([{p:()=>{x.beginPath();x.moveTo(-100,-60);x.lineTo(100,-60);x.lineTo(120,130);x.lineTo(-120,130);x.closePath()},f:'#ff5a5f'}],10,5);x.strokeStyle=INK;x.lineWidth=10;x.beginPath();x.arc(0,-60,45,PI,0);x.stroke()},
 dish(){ink([{p:()=>{rr(-140,-30,280,110,22)},f:'#e0a566'},{p:()=>{rr(-110,-60,220,50,14)},f:'#ffd27a'}],10,5);x.strokeStyle=WH;x.lineWidth=8;[-60,0,60].forEach(k=>{x.beginPath();x.moveTo(k,-90);x.bezierCurveTo(k-20,-120,k+20,-140,k,-170);x.stroke()})},
 clipboard(){ink([{p:()=>{rr(-100,-140,200,280,12)},f:'#c98a4b'},{p:()=>{rr(-80,-110,160,230,6)},f:WH},{p:()=>{rr(-34,-160,68,40,8)},f:'#8a8a99'}],10,5);x.strokeStyle=INK;x.lineWidth=6;[-60,-20,20,60].forEach(y=>{x.beginPath();x.moveTo(-55,y);x.lineTo(55,y);x.stroke()})},
 coin(){ink([{p:()=>{circle(0,0,100)},f:'#ffd23f'}],10,5);inkText('$',0,6,120,{fill:'#c98a00',lw:0.1})},
};
function drawProp(pr,t){if(!pr)return;const p=rubber(prog(t,pr.at==null?0.3:pr.at,(pr.at==null?0.3:pr.at)+0.5),0.3,2.5);if(p[0]<=0)return;x.save();x.translate(pr.x==null?540:pr.x,(pr.y==null?540:pr.y)+4*Math.sin(t*3));x.rotate(pr.rot==null?-0.06:pr.rot);const s=(pr.s||1.25);x.scale(s*p[0],s*p[1]);(PROPS[pr.kind]||PROPS.note)();x.restore()}
function burstTxt(text,t0,t,cy=620){const [sx,sy]=rubber(prog(t,t0,t0+0.65),0.35,3);if(sx<=0)return;x.save();x.translate(540,cy);x.rotate(-0.06);x.scale(sx,sy);
  const pts=[];for(let k=0;k<26;k++){const a=k/26*TAU,rad=k%2?0.72:1;const j=1+0.06*Math.sin(t*30+k*2);pts.push([Math.cos(a)*470*rad*j,Math.sin(a)*215*rad*j])}
  x.fillStyle=INK;x.save();x.translate(16,20);poly(pts);x.fill();x.restore();ink([{p:()=>poly(pts),f:YEL,sh:()=>{x.fillRect(-600,60,1200,300)}}],12,6);
  inkText(text,0,6,128,{fill:RED,maxW:760,lw:0.18});x.restore()}
function badgeN(cx,cy,t){x.save();x.translate(cx,cy);x.rotate(-0.09+0.03*Math.sin(t*6));ink([{p:()=>{rr(-125,-40,250,80,40)},f:WH}],8,5);inkText('PART '+STORY.part+'/'+STORY.parts,0,4,44,{fill:RED,lw:0.1});x.restore()}

// ---------- konuşma zamanı ----------
let WORDS_G=[];window.setWordsG=w=>{WORDS_G=w};
function speaking(T){for(const w of WORDS_G){if(T>=w[1]-0.02&&T<=w[2]+0.05)return true}return false}
const OFF=[];{let a=0;SPEC.scenes.forEach(s=>{OFF.push(a);a+=s.d})}
function expr(i,t){const sc=SPEC.scenes[i],T=OFF[i]+t,E={i,t,d:sc.d,chars:[]};E.zoom=1+0.05*ease(t/sc.d);
  (sc.chars||[]).forEach((ch,k)=>{const emo=Object.assign({},EMO[ch.emo||'neutral']);const spk=ch.talk!==false&&k===0||ch.talk===true;
    const sp=spk&&speaking(T);const e=Object.assign({shock:0,confused:0,smile:0.2,brow:0,lookX:ch.look||0,lookY:0},emo);
    e.talk=sp?0.35+0.4*Math.abs(Math.sin(T*13)):0;e.eye=blinkAt(T+k*0.7,[1.2+k,3.4+k,5.6+k,7.9+k,10.3+k,12.9+k,15.6+k,18.4+k,21.5+k,24.8+k,28.3+k,32+k,35.9+k,40.1+k,44.6+k,49.3+k,54.2+k,59.5+k,65+k,70.9+k]);
    const sk=emo.shock?Math.sin(T*47)*(t<1?3:1):0;e.tremble=sk;E.chars.push(e)});return E}
function drawChars(sc,E,t){const n=(sc.chars||[]).length;
  (sc.chars||[]).forEach((ch,k)=>{const P=SPEC.cast[ch.who];if(!P)return;const two=n>1;const r=two?138:165;
    const cx=ch.x!=null?ch.x:(two?(k===0?320:740):540),cy=(two?940:900)+5*Math.sin(t*2.6+k*1.7);
    const ent=rubber(prog(t,0.02+0.12*k,0.45+0.12*k),0.12,2);const e=E.chars[k];
    x.save();x.translate(cx+(e.tremble||0),cy+r*5);x.scale(ent[0]||0.001,ent[1]||0.001);x.translate(-cx,-(cy+r*5));
    if(ch.flip){x.translate(cx,0);x.scale(-1,1);x.translate(-cx,0)}
    person(cx,cy,r,e,P,ch.pose||POSE_BY_EMO[ch.emo||'neutral']||'down',t);x.restore()})}
function sceneGen(i){return function(t,E){const sc=SPEC.scenes[i],isOut=sc.key==='outro';
  if(isOut){x.fillStyle=grad(0,H,['#2a1a5c','#6a46d6']);x.fillRect(0,0,W,H);x.fillStyle='rgba(255,255,255,.08)';for(let k=0;k<9;k++){circle(120+k*110+30*Math.sin(t*1.5+k),400+((k*173)%700),30);x.fill()}
    const L=SPEC.outro||[];const ys=[560,730,880,1010];L.forEach((l,k)=>{const p=rubber(prog(t,0.05+0.18*k,0.5+0.18*k),0.25,2.5);if(p[0]<=0)return;inkText(l.text,540,ys[k],l.size||(k===0?150:84),{fill:l.accent?YEL:WH,maxW:900,sx:p[0],sy:p[1],rot:(k%2?0.02:-0.03)})});return}
  x.save();camera(540,1000,E.zoom);(BG[sc.bg]||BG.home)(t);if(sc.prop&&sc.prop.behind)drawProp(sc.prop,t);drawChars(sc,E,t);x.restore();
  if(sc.prop&&!sc.prop.behind)drawProp(sc.prop,t);
  if(i===0)hookText(t);
  if(sc.pop)burstTxt(sc.pop.text,sc.pop.at||0.5,t,sc.pop.y||560);
  if(i<SPEC.scenes.length-1)badgeN(200,230,t)}}
const KEYFRAMES=SPEC.scenes.map((s,i)=>[i,Math.min(s.d*0.5,2.5)]);
defineStyle({no:2,id:'02_kalin_kontur_en',name:'Kalın Konturlu Çizgi Film (EN)',fonts:['400 100px "Lilita One"'],scenes:SPEC.scenes.map((s,i)=>sceneGen(i)),
  watermark(i,t){x.save();x.globalAlpha=0.8;inkText(STORY.handle,W/2,120,40,{fill:WH,lw:0.16});x.restore()},
  transition(i,t,d){const N=STORY.scenes.length;let p=-1,out;if(i<N-1&&t>d-0.2){p=eIn(prog(t,d-0.2,d));out=1}else if(i>0&&t<0.2){p=eOut(prog(t,0,0.2));out=0}if(p<0)return;
    const e=lerp(-420,W+420,p),sl=300;x.beginPath();if(out){x.moveTo(-600,0);x.lineTo(e+sl,0);x.lineTo(e-sl,H);x.lineTo(-600,H)}else{x.moveTo(e+sl,0);x.lineTo(W+600,0);x.lineTo(W+600,H);x.lineTo(e-sl,H)}x.closePath();
    x.fillStyle=RED;x.fill();const dir=out?-1:1;[[0,YEL,70],[110,WH,26]].forEach(([off,col,bw])=>{const a=e+dir*off;x.beginPath();x.moveTo(a+sl,0);x.lineTo(a+sl+dir*bw,0);x.lineTo(a-sl+dir*bw,H);x.lineTo(a-sl,H);x.closePath();x.fillStyle=col;x.fill();x.lineWidth=9;x.strokeStyle=INK;x.stroke()})},
});
