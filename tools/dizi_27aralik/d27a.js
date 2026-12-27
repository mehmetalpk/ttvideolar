// d27a.js — 27 Ara: Yengemin Ev Yapımı Kuralı (A, Emrullah) + Komşumun Binmediği Asansör (B, İrem)
// ---- A karakterleri ----
const Q_MERT={skin:'#e8b48c',hair:'#5a3a22',shirt:'#7a1f2e'};
const Q_HATICE={skin:'#e6b08a',hair:'#3a2a20',shirt:'#5a6a8a',skinShade:'#c8936c'};
const Q_SEVIM={skin:'#f0c2a0',hair:'#e8c050',shirt:'#7a3aa0',blush:true};
const Q_HASAN={skin:'#d9a07a',hair:'#777',hairStyle:'bald',mustache:'#9a9aa0',shirt:'#3a4a5a',skinShade:'#bf8660'};
const Q_ECE={skin:'#f2c8a6',hair:'#3a2418',hairStyle:'long',shirt:'#e0607a',blush:true};
function qMouth(cx,cy,r,o){const my=cy+r*0.52;if(o.mouthOpen>0){x.fillStyle='#5a1f25';x.beginPath();x.ellipse(cx,my,r*0.17,r*0.04+r*0.13*o.mouthOpen,0,0,7);x.fill();}else{x.strokeStyle='#8a3a3a';x.lineWidth=r*0.05;x.beginPath();x.moveTo(cx-r*0.16,my);x.quadraticCurveTo(cx,my+(o.smile||0)*r*0.2,cx+r*0.16,my);x.stroke();}}
function mert(cx,cy,r,o={}){person(Q_MERT,cx,cy,r,o);beard(cx,cy,r,'rgba(90,58,34,0.45)');qMouth(cx,cy,r,o);
 // kazak yakası
 x.fillStyle='#5a1420';x.beginPath();x.ellipse(cx,cy+r*1.08,r*0.45,r*0.12,0,0,7);x.fill();
 if(o.box){revaniBox(cx+r*0.15,cy+r*2.0,r*0.0035,{peek:true});}}
function hatice(cx,cy,r,o={}){person(Q_HATICE,cx,cy,r,o);
 // topuz
 x.fillStyle=Q_HATICE.hair;x.beginPath();x.arc(cx,cy-r*1.12,r*0.32,0,7);x.fill();
 // çiçekli önlük
 x.fillStyle='#f4f0e4';x.beginPath();x.moveTo(cx-r*0.6,cy+r*1.2);x.lineTo(cx+r*0.6,cy+r*1.2);x.lineTo(cx+r*0.85,cy+r*4);x.lineTo(cx-r*0.85,cy+r*4);x.closePath();x.fill();
 [['#e05a7a',-0.3,1.6],['#f0a030',0.3,1.9],['#e05a7a',0.1,2.4],['#5aa04a',-0.4,2.7],['#f0a030',0.45,2.9]].forEach(([c,a,b])=>{x.fillStyle=c;x.beginPath();x.arc(cx+a*r,cy+b*r,r*0.08,0,7);x.fill();});
 if(o.tear){x.fillStyle='rgba(120,190,255,0.95)';[-1,1].forEach(s=>{x.beginPath();x.ellipse(cx+s*r*0.36,cy+r*0.2+(o.tear%1)*r*0.25,r*0.05,r*0.08,0,0,7);x.fill();});}}
function sevimY(cx,cy,r,o={}){
 // kabarık fön
 x.fillStyle=Q_SEVIM.hair;x.beginPath();x.ellipse(cx,cy-r*0.35,r*1.25,r*1.05,0,0,7);x.fill();
 person(Q_SEVIM,cx,cy,r,o);
 x.fillStyle=Q_SEVIM.hair;x.beginPath();x.ellipse(cx,cy-r*0.85,r*0.95,r*0.42,0,0,7);x.fill();
 x.strokeStyle='#f8e090';x.lineWidth=r*0.04;for(let i=0;i<4;i++){x.beginPath();x.arc(cx-r*0.5+i*r*0.33,cy-r*0.9,r*0.2,3.4,5.6);x.stroke();}
 // altın küpeler
 x.fillStyle='#e8b830';[-1,1].forEach(s=>{x.beginPath();x.arc(cx+s*r*0.9,cy+r*0.42,r*0.11,0,7);x.fill();x.fillStyle='#fff2a0';x.beginPath();x.arc(cx+s*r*0.88,cy+r*0.39,r*0.035,0,7);x.fill();x.fillStyle='#e8b830';});
 if(o.red){x.fillStyle=`rgba(230,40,40,${o.red*0.3})`;x.beginPath();x.ellipse(cx,cy,r*0.85,r*0.95,0,0,7);x.fill();}}
function hasan(cx,cy,r,o={}){person(Q_HASAN,cx,cy,r,o);x.fillStyle='#9a9aa0';[-1,1].forEach(s=>{x.beginPath();x.ellipse(cx+s*r*0.82,cy-r*0.25,r*0.12,r*0.3,0,0,7);x.fill();});if(o.specs!==false)specs(cx,cy,r,'#333');}
function eceK(cx,cy,r,o={}){person(Q_ECE,cx,cy,r,o);}
// ---- A objeleri ----
function baklava(cx,cy,s,o={}){x.save();x.translate(cx,cy);x.scale(s,s);x.fillStyle='#9aa0aa';x.beginPath();x.ellipse(0,0,330,120,0,0,7);x.fill();x.fillStyle='#c8ccd4';x.beginPath();x.ellipse(0,-12,310,105,0,0,7);x.fill();
 x.save();x.beginPath();x.ellipse(0,-14,290,92,0,0,7);x.clip();x.fillStyle='#d99a3a';x.fillRect(-300,-110,600,200);x.strokeStyle='#a8661e';x.lineWidth=5;for(let i=-8;i<=8;i++){x.beginPath();x.moveTo(i*70-200,-110);x.lineTo(i*70+200,90);x.stroke();x.beginPath();x.moveTo(i*70+200,-110);x.lineTo(i*70-200,90);x.stroke();}
 x.fillStyle='#5a9a3a';for(let i=-4;i<=4;i++)for(let j=-1;j<=1;j++){x.beginPath();x.arc(i*70,j*50-14,6,0,7);x.fill();}x.restore();
 if(o.steam){x.strokeStyle='rgba(255,255,255,0.6)';x.lineWidth=8;for(let k=0;k<3;k++){x.beginPath();x.moveTo(-100+k*100,-110);x.quadraticCurveTo(-130+k*100,-170,-100+k*100,-230);x.stroke();}}
 x.restore();}
function revaniBox(cx,cy,s,o={}){x.save();x.translate(cx,cy);x.rotate(o.rot||0);x.scale(s,s);x.shadowColor='rgba(0,0,0,0.35)';x.shadowBlur=24;x.fillStyle='#fbfbf8';rr(-260,-150,520,300,16);x.fill();x.shadowBlur=0;
 x.strokeStyle='#e0d8cc';x.lineWidth=6;x.beginPath();x.moveTo(-260,-60);x.lineTo(260,-60);x.stroke();
 x.strokeStyle='#d04a6a';x.lineWidth=10;x.beginPath();x.moveTo(0,-150);x.lineTo(0,150);x.stroke();
 if(!o.peek){x.fillStyle='#fff7c8';rr(-210,-20,420,140,10);x.fill();x.strokeStyle='#c8a030';x.lineWidth=4;x.stroke();
  x.textAlign='center';x.textBaseline='middle';x.fillStyle='#222';x.font=`900 46px ${F}`;x.fillText('REVANİ · 1 TEPSİ',0,20,400);x.fillStyle='#c0392b';x.font=`900 56px ${F}`;x.fillText('850 ₺',-60,80);x.fillStyle='#333';x.font=`800 32px ${F}`;x.fillText('27.12',120,82);}
 x.restore();}
function bagOpen(cx,cy,s){x.save();x.translate(cx,cy);x.scale(s,s);x.fillStyle='#2a2a30';x.beginPath();x.moveTo(-300,-120);x.quadraticCurveTo(-340,260,0,300);x.quadraticCurveTo(340,260,300,-120);x.closePath();x.fill();x.fillStyle='#14141a';x.beginPath();x.ellipse(0,-120,300,70,0,0,7);x.fill();x.restore();}
function yengeKitchen(){kitchen(false);}
function yengeDoor(){aptWall();apartDoor(540,1000,1.05);}
function sofra(){homeBay();x.fillStyle='rgba(255,220,120,0.25)';for(let i=0;i<14;i++){x.beginPath();x.arc(80+i*75,180+(i%2)*30,10,0,7);x.fill();}}
function qJacket(cx,cy,s,open){x.save();x.translate(cx,cy);x.scale(s,s);x.fillStyle='#2a3a5a';rr(-260,-300,520,600,40);x.fill();x.strokeStyle='#c8c8d0';x.lineWidth=8;x.beginPath();x.moveTo(0,-300);x.lineTo(0,300);x.stroke();
 const zp=open?-300+open*560:-280;x.fillStyle='#e8e8f0';rr(-18,zp-20,36,50,6);x.fill();
 if(open>0.3){x.fillStyle='#fbfbf8';rr(-120,-40,240,140,10);x.fill();x.strokeStyle='#d04a6a';x.lineWidth=8;x.beginPath();x.moveTo(0,-40);x.lineTo(0,100);x.stroke();}
 x.restore();}

// ---- B karakterleri ----
const Q_DERYA={skin:'#f0c4a2',hair:'#7a3e22',hairStyle:'long',shirt:'#3a8a5a',blush:true};
const Q_GULAY={skin:'#eebc98',hair:'#d0502a',shirt:'#5a2a7a',blush:true};
const Q_REMZI={skin:'#d49a72',hair:'#3a3a3a',mustache:'#2a2a2a',shirt:'#6a5a3a',skinShade:'#b47e58'};
function derya(cx,cy,r,o={}){person(Q_DERYA,cx,cy,r,o);specs(cx,cy,r,'#5a2a1a');
 // hırka
 x.fillStyle='#2a6a42';[-1,1].forEach(s=>{x.beginPath();x.moveTo(cx+s*r*1.2,cy+r*1.4);x.lineTo(cx+s*r*0.3,cy+r*1.08);x.lineTo(cx+s*r*0.15,cy+r*5);x.lineTo(cx+s*r*1.2,cy+r*5);x.closePath();x.fill();});
 if(o.folder){x.save();x.translate(cx-r*0.9,cy+r*2.4);x.rotate(-0.15);x.fillStyle='#e8b030';rr(-r*0.6,-r*0.8,r*1.2,r*1.6,r*0.08);x.fill();x.fillStyle='#fff';x.font=`900 ${r*0.2}px ${F}`;x.textAlign='center';x.fillText('YÖNETİM',0,0);x.restore();}}
function gulayK(cx,cy,r,o={}){
 x.fillStyle=Q_GULAY.hair;x.beginPath();x.ellipse(cx,cy-r*0.25,r*1.05,r*0.98,0,0,7);x.fill();
 person(Q_GULAY,cx,cy,r,o);
 x.fillStyle=Q_GULAY.hair;x.beginPath();x.ellipse(cx-r*0.25,cy-r*0.82,r*0.7,r*0.3,-0.3,0,7);x.fill();
 // eşofman şeridi
 x.strokeStyle='#fff';x.lineWidth=r*0.08;[-1,1].forEach(s=>{x.beginPath();x.moveTo(cx+s*r*1.05,cy+r*1.5);x.lineTo(cx+s*r*1.15,cy+r*5);x.stroke();});
 x.fillStyle='#eee';rr(cx-r*0.08,cy+r*1.1,r*0.16,r*1.6,r*0.05);x.fill();
 // telefon askısı
 x.strokeStyle='#ff4fa0';x.lineWidth=r*0.05;x.beginPath();x.moveTo(cx-r*0.4,cy+r*1.05);x.quadraticCurveTo(cx-r*0.1,cy+r*2.3,cx+r*0.25,cy+r*2.4);x.moveTo(cx+r*0.4,cy+r*1.05);x.lineTo(cx+r*0.3,cy+r*2.3);x.stroke();
 x.fillStyle='#222';rr(cx+r*0.05,cy+r*2.3,r*0.5,r*0.85,r*0.08);x.fill();x.fillStyle='#4a6aaa';rr(cx+r*0.1,cy+r*2.36,r*0.4,r*0.72,r*0.05);x.fill();
 if(o.red){x.fillStyle=`rgba(230,40,40,${o.red*0.3})`;x.beginPath();x.ellipse(cx,cy,r*0.85,r*0.95,0,0,7);x.fill();}
 if(o.sweat){x.fillStyle='rgba(120,190,255,0.9)';[[0.7,-0.5],[-0.75,-0.3]].forEach(([a,b],i)=>{const k=((o.sweat*1.5+i*0.3)%1);x.beginPath();x.ellipse(cx+a*r,cy+b*r+k*r*0.4,r*0.06,r*0.1,0,0,7);x.fill();});}}
function remzi(cx,cy,r,o={}){person(Q_REMZI,cx,cy,r,o);x.fillStyle='#3a5a8a';x.beginPath();x.moveTo(cx-r*1.0,cy-r*0.55);x.quadraticCurveTo(cx,cy-r*1.45,cx+r*1.0,cy-r*0.55);x.lineTo(cx+r*1.2,cy-r*0.45);x.lineTo(cx-r*1.2,cy-r*0.45);x.closePath();x.fill();}
// ---- B objeleri ----
function elevator(cx,cy,s,o={}){x.save();x.translate(cx,cy);x.scale(s,s);x.fillStyle='#8a929e';rr(-300,-520,600,1040,10);x.fill();x.fillStyle='#c8ced8';const g=(o.open||0)*140;x.fillRect(-270,-490,270-g,980);x.fillRect(g,-490,270-g,980);x.fillStyle='#5a626e';x.fillRect(-4,-490,8,980);
 x.fillStyle='#111';rr(-110,-640,220,90,14);x.fill();x.fillStyle='#ff4a2a';x.font=`900 64px ${F}`;x.textAlign='center';x.textBaseline='middle';x.fillText(o.floor||'5',0,-595);x.restore();}
function liftPanel(cx,cy,s,taped,tp){x.save();x.translate(cx,cy);x.scale(s,s);x.fillStyle='#b8bec8';rr(-180,-360,360,720,24);x.fill();x.strokeStyle='#8a909a';x.lineWidth=6;x.stroke();
 for(let i=0;i<6;i++){const fl=5-i,y=-280+i*110;x.fillStyle='#e8ecf2';x.beginPath();x.arc(0,y,44,0,7);x.fill();x.strokeStyle='#666';x.lineWidth=4;x.stroke();x.fillStyle='#222';x.font=`900 48px ${F}`;x.textAlign='center';x.textBaseline='middle';x.fillText(fl===0?'Z':String(fl),0,y+2);
  if(fl===2&&taped){const p=cl(tp==null?1:tp);x.save();x.rotate(-0.12);x.fillStyle='rgba(250,230,140,0.97)';rr(-160*p,y-38,320*p,76,6);x.fill();if(p>0.9){x.fillStyle='#c0392b';x.font=`900 30px ${F}`;x.fillText('BU KATTA DURMAZ',0,y+2,300);}x.restore();}}
 x.restore();}
function damacana(cx,cy,s,rot){x.save();x.translate(cx,cy);x.rotate(rot||0);x.scale(s,s);x.fillStyle='rgba(120,190,240,0.85)';rr(-110,-150,220,300,60);x.fill();x.fillStyle='#3a7ac0';rr(-30,-210,60,70,10);x.fill();x.fillStyle='rgba(255,255,255,0.4)';rr(-80,-110,30,200,15);x.fill();x.restore();}
function marketBag(cx,cy,s){x.save();x.translate(cx,cy);x.scale(s,s);x.fillStyle='#f4f4f4';x.beginPath();x.moveTo(-90,-60);x.lineTo(90,-60);x.lineTo(110,120);x.lineTo(-110,120);x.closePath();x.fill();x.strokeStyle='#ccc';x.lineWidth=12;x.beginPath();x.arc(0,-60,50,3.3,6.1);x.stroke();x.fillStyle='#e05a3a';x.beginPath();x.arc(-30,-60,28,0,7);x.fill();x.fillStyle='#5aa03a';x.beginPath();x.arc(30,-55,24,0,7);x.fill();x.restore();}
function lobby(){aptWall();x.fillStyle='#9a8a74';x.fillRect(-60,1380,W+120,700);x.fillStyle='#d8ccb8';for(let i=0;i<8;i++)x.fillRect(-60+i*160,1380,8,700);}
function stairBg(){x.fillStyle='#e8dcc8';x.fillRect(-60,-60,W+120,H+120);x.fillStyle='#b89a74';for(let i=0;i<12;i++){x.fillRect(-60+i*100,1500-i*90,W,90);}x.fillStyle='#8a6a48';for(let i=0;i<12;i++){x.fillRect(-60+i*100,1500-i*90,W,10);}x.strokeStyle='#5a4a3a';x.lineWidth=12;x.beginPath();x.moveTo(-60,1250);x.lineTo(1140,170);x.stroke();}
function dilekce(cx,cy,s,rot,sig,hl){paper(cx,cy,s,rot,'DİLEKÇE',['','Asansörü',['KULLANMIYORUM.',hl?'#c0392b':'#222'],'Katımda durmasına','gerek yok.','','     Gülay ✍️'],{});}
function aidatSheet(cx,cy,s,rot,o={}){paper(cx,cy,s,rot,'AİDAT ÇİZELGESİ',[['D.1  ✅ ✅ ✅','#1b6a2a'],[o.muaf?'D.2  MUAF (dilekçe)':'D.2  0 ₺ · 0 ₺ · 0 ₺',o.muaf?'#1f4a8a':'#c0392b'],['D.3  ✅ ✅ ✅','#1b6a2a'],['D.4  ✅ ✅ ✅','#1b6a2a'],['D.5  ✅ ✅ ✅','#1b6a2a']],{});}
function grpPhone(cx,cy,s,msgs,T){phoneUI(cx,cy,s,'APARTMAN GRUBU',msgs,T);}
