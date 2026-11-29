// d29.js — 29 Kas: Ev Sahibimin Çivi Yasağı (A, Emrullah) + Halamın Yazlık Takvimi (B, İrem)
// ---- A: ev sahibi / çivi ----
const Z_FERIT={skin:'#dca27c',hair:'#8c8c96',shirt:'#5d6b7c',skinShade:'#c08860'};
const Z_NAZAN={skin:'#eebf9c',hair:'#6a4632',hairStyle:'long',shirt:'#a35a7c',blush:true};
const Z_BURAK={skin:'#e8b490',hair:'#4a2e1e',shirt:'#3aa08a'};
const Z_ELIFK={skin:'#f2c8a6',hair:'#b07030',hairStyle:'long',shirt:'#f0a040',blush:true};
const Z_SAFFET={skin:'#d49a72',hair:'#222',hairStyle:'bald',shirt:'#3a3a48',mustache:'#222',skinShade:'#b47e58'};
function ferit(cx,cy,r,o={}){person(Z_FERIT,cx,cy,r,o);
 // ince bıyık
 x.strokeStyle='#2a2a30';x.lineWidth=r*0.06;x.lineCap='round';x.beginPath();x.moveTo(cx-r*0.28,cy+r*0.38);x.quadraticCurveTo(cx,cy+r*0.28,cx+r*0.28,cy+r*0.38);x.stroke();
 // yana taranmış saç çizgisi + parlaklık
 x.strokeStyle='rgba(255,255,255,0.35)';x.lineWidth=r*0.05;x.beginPath();x.moveTo(cx-r*0.45,cy-r*0.98);x.quadraticCurveTo(cx+r*0.1,cy-r*1.2,cx+r*0.75,cy-r*0.75);x.stroke();
 x.strokeStyle='#1e1e24';x.lineWidth=r*0.05;x.beginPath();x.moveTo(cx-r*0.4,cy-r*1.12);x.lineTo(cx-r*0.48,cy-r*0.66);x.stroke();
 // ceket yakası + kravatsız gömlek
 x.fillStyle='#fff';x.beginPath();x.moveTo(cx-r*0.32,cy+r*1.05);x.lineTo(cx,cy+r*1.5);x.lineTo(cx+r*0.32,cy+r*1.05);x.fill();
 x.strokeStyle='#45525f';x.lineWidth=r*0.08;x.beginPath();x.moveTo(cx-r*0.36,cy+r*1.08);x.lineTo(cx-r*0.05,cy+r*2.2);x.moveTo(cx+r*0.36,cy+r*1.08);x.lineTo(cx+r*0.05,cy+r*2.2);x.stroke();}
function nazan(cx,cy,r,o={}){person(Z_NAZAN,cx,cy,r,o);specs(cx,cy,r,'#7a3a5a');x.fillStyle='#f4f0e8';[-1,0,1].forEach(k=>{x.beginPath();x.arc(cx+k*r*0.22,cy+r*1.2+Math.abs(k)*-r*0.05,r*0.06,0,7);x.fill();});}
function burak(cx,cy,r,o={}){person(Z_BURAK,cx,cy,r,o);}
function elifk(cx,cy,r,o={}){person(Z_ELIFK,cx,cy,r,o);}
function saffet(cx,cy,r,o={}){person(Z_SAFFET,cx,cy,r,o);x.fillStyle='#fff';x.beginPath();x.moveTo(cx-r*0.3,cy+r*1.05);x.lineTo(cx,cy+r*1.55);x.lineTo(cx+r*0.3,cy+r*1.05);x.fill();}
function aptWall(o={}){x.fillStyle=o.dark?'#c9bba5':'#f1e8d8';x.fillRect(-60,-60,W+120,H+120);
 x.fillStyle=o.dark?'#a99a85':'#e2d6c2';x.fillRect(-60,1300,W+120,18);x.fillStyle='#a8774c';x.fillRect(-60,1318,W+120,800);x.fillStyle='rgba(0,0,0,0.08)';for(let i=0;i<8;i++)x.fillRect(-60+i*150,1318,6,800);
 (o.holes||[]).forEach(h=>hole(h[0],h[1],h[2]||1));}
function hole(cx,cy,s){x.save();x.translate(cx,cy);x.scale(s,s);x.fillStyle='#3a2a1a';x.beginPath();x.arc(0,0,9,0,7);x.fill();x.strokeStyle='rgba(120,90,60,0.5)';x.lineWidth=3;x.beginPath();x.arc(0,0,15,0,7);x.stroke();x.restore();}
function nail(cx,cy,s,rot){x.save();x.translate(cx,cy);x.rotate(rot||0);x.scale(s,s);x.fillStyle='#9aa0a8';rr(-6,-70,12,90,4);x.fill();x.fillStyle='#c8ccd2';rr(-24,-82,48,16,6);x.fill();x.beginPath();x.moveTo(-6,20);x.lineTo(6,20);x.lineTo(0,40);x.fill();x.restore();}
function nailHead(cx,cy,s){x.save();x.fillStyle='#8a9098';x.beginPath();x.arc(cx,cy,11*(s||1),0,7);x.fill();x.fillStyle='#d0d4da';x.beginPath();x.arc(cx-3,cy-3,4*(s||1),0,7);x.fill();x.restore();}
function hammer(cx,cy,s,rot){x.save();x.translate(cx,cy);x.rotate(rot||0);x.scale(s,s);x.fillStyle='#8a5a32';rr(-14,-40,28,260,10);x.fill();x.fillStyle='#55606c';rr(-90,-90,180,64,12);x.fill();x.fillStyle='#3e4852';rr(70,-90,40,64,8);x.fill();x.restore();}
function nailBox(cx,cy,s){x.save();x.translate(cx,cy);x.scale(s,s);x.fillStyle='#c0392b';rr(-110,-70,220,140,14);x.fill();x.fillStyle='#fff';x.font=`900 46px ${F}`;x.textAlign='center';x.textBaseline='middle';x.fillText('ÇİVİ',0,4);for(let i=0;i<5;i++)nail(-70+i*35,-80,0.5,0.2*(i-2));x.restore();}
function magnifier(cx,cy,s,rot,inner){x.save();x.translate(cx,cy);x.rotate(rot||0);x.scale(s,s);x.fillStyle='#4a3020';rr(70,70,36,190,14);x.save();x.translate(88,80);x.rotate(-0.78);x.restore();
 x.save();x.translate(0,0);x.fillStyle='rgba(200,230,255,0.35)';x.beginPath();x.arc(0,0,110,0,7);x.fill();if(inner){x.beginPath();x.arc(0,0,104,0,7);x.clip();inner();}x.restore();
 x.strokeStyle='#2a2a2a';x.lineWidth=18;x.beginPath();x.arc(0,0,110,0,7);x.stroke();x.fillStyle='#4a3020';x.save();x.rotate(-0.78);rr(-18,118,36,170,14);x.fill();x.restore();
 x.fillStyle='rgba(255,255,255,0.5)';x.beginPath();x.ellipse(-40,-45,28,14,-0.7,0,7);x.fill();x.restore();}
function framesFloor(cx,cy,s){x.save();x.translate(cx,cy);x.scale(s,s);const cols=['#5a8ac0','#d08a4a','#6aa06a'];[[-170,0,-0.1,220,300],[0,-20,0.02,260,340],[170,10,0.12,200,260]].forEach((f,i)=>{x.save();x.translate(f[0],f[1]);x.rotate(f[2]);picFrame(0,-f[4]/2,f[3],f[4],()=>{x.fillStyle=cols[i];x.fillRect(-200,-400,400,800);x.fillStyle='rgba(255,255,255,0.5)';x.beginPath();x.arc(-20,-f[4]/2-20,30,0,7);x.fill();x.fillStyle='rgba(0,0,0,0.2)';x.beginPath();x.moveTo(-f[3]/2,0);x.lineTo(-10,-f[4]/2+40);x.lineTo(f[3]/2,0);x.fill();});x.restore();});x.restore();}
function mirrorK(cx,cy,s){x.save();x.translate(cx,cy);x.scale(s,s);x.fillStyle='#c8a040';x.beginPath();x.ellipse(0,0,130,180,0,0,7);x.fill();x.fillStyle='#cfe6f2';x.beginPath();x.ellipse(0,0,110,160,0,0,7);x.fill();x.fillStyle='rgba(255,255,255,0.6)';x.beginPath();x.ellipse(-40,-50,20,70,0.3,0,7);x.fill();x.restore();}
function kiralik(cx,cy,s){x.save();x.translate(cx,cy);x.scale(s,s);x.fillStyle='#d42a2a';rr(-200,-90,400,180,14);x.fill();x.fillStyle='#fff';rr(-185,-75,370,150,10);x.fill();x.font=`900 74px ${F}`;x.textAlign='center';x.textBaseline='middle';x.fillStyle='#d42a2a';x.fillText('KİRALIK',0,4);x.restore();}
function curtainRail(cx,cy,s){x.save();x.translate(cx,cy);x.scale(s,s);x.fillStyle='#6a5a4a';rr(-300,-10,600,20,8);x.fill();x.fillStyle='#d8b0b0';for(let i=0;i<6;i++){rr(-290+i*40,10,34,260,10);x.fill();}for(let i=0;i<6;i++){rr(90+i*40,10,34,260,10);x.fill();}x.restore();}
function shelfK(cx,cy,s){x.save();x.translate(cx,cy);x.scale(s,s);x.fillStyle='#8a5a32';rr(-160,-10,320,24,6);x.fill();x.fillStyle='#4a7ab0';rr(-130,-90,40,80,4);x.fill();x.fillStyle='#c05a40';rr(-80,-70,30,60,4);x.fill();x.fillStyle='#6aa06a';x.beginPath();x.arc(80,-40,34,0,7);x.fill();x.restore();}
function feritPhoto(cx,cy,s){picFrame(cx,cy,220*s,280*s,()=>{x.fillStyle='#9ac0e0';x.fillRect(cx-200,cy-200,400,400);ferit(cx,cy-20*s,70*s,{smile:0.8});});}
function contract(cx,cy,s,rot,hl){sheetX(cx,cy,s,rot,'KİRA KONTRATI',['','MADDE 7:','Duvara çakılan','HER ÇİVİ için','depozitodan','200 lira kesilir.'],{sig:1});if(hl){x.save();x.translate(cx,cy);x.rotate(rot||0);x.scale(s,s);x.fillStyle='rgba(255,220,40,0.45)';(Array.isArray(hl)?hl:[hl]).forEach(h=>{rr(-215,-160+h*58-27,430,52,8);x.fill();});x.restore();}}
function nailDefter(cx,cy,s,rot,n){ledger(cx,cy,s,rot,'ÇİVİ DEFTERİ',[]);x.save();x.translate(cx,cy);x.rotate(rot||0);x.scale(s,s);x.strokeStyle='#1f3a8a';x.lineWidth=9;x.lineCap='round';for(let i=0;i<n;i++){const g=Math.floor(i/5),k=i%5;const bx=-200+g*230+k*36;if(k<4){x.beginPath();x.moveTo(bx,-160);x.lineTo(bx,-20);x.stroke();}else{x.beginPath();x.moveTo(bx-160,-140);x.lineTo(bx+6,-40);x.stroke();}}x.font=`900 120px ${F}`;x.textAlign='center';x.fillStyle='#c0392b';x.fillText(String(n),0,200);x.restore();}
function photoPhone(cx,cy,s,rot,inner,label){phone(cx,cy,s,rot,false,'#111');x.save();x.translate(cx,cy);x.rotate(rot||0);x.scale(s,s);x.save();rr(-125,-230,250,460,20);x.clip();x.fillStyle='#f1e8d8';x.fillRect(-140,-240,280,480);inner&&inner();x.restore();if(label){x.fillStyle='rgba(0,0,0,0.6)';rr(-120,150,240,60,12);x.fill();x.font=`900 30px ${F}`;x.textAlign='center';x.textBaseline='middle';x.fillStyle='#fff';x.fillText(label,0,181,230);}x.restore();}
function bigNum(n,cx,cy,sz,col,p){bigText(String(n),cx,cy,sz,col,p,-0.03);}
function salonCrowd(y,r,o={}){nazan(200,y,r,o.nz||{});saffet(420,y+10,r*0.95,{});burak(680,y,r,o.b||{});elifk(880,y+10,r*0.95,o.e||{});}
function depoBills(cx,cy,s,T){x.save();x.translate(cx,cy);x.scale(s,s);for(let i=0;i<6;i++){x.save();x.rotate(-0.3+i*0.12+Math.sin(T*3+i)*0.03);x.fillStyle='#6ab06a';rr(-150,-70-i*6,300,140,10);x.fill();x.strokeStyle='#3a7a3a';x.lineWidth=6;rr(-130,-55-i*6,260,110,8);x.stroke();x.restore();}x.restore();}
// ---- B: hala / yazlık ----
const Z_KIZ_SHIRT='#3a7ad0';
const Z_FUSUN={skin:'#e8b08a',hair:'#9a3a22',shirt:'#e8743a',skinShade:'#c48a66'};
const Z_KEMAL={skin:'#d8a07a',hair:'#6a6a6a',mustache:'#4a4a4a',shirt:'#5a7a5a',skinShade:'#b8805a'};
const Z_ANNEB={skin:'#eab896',hair:'#4a3020',hairStyle:'long',shirt:'#9a6ab0',blush:true};
const Z_BABAB={skin:'#d9a07a',hair:'#3a3a3a',shirt:'#4a5a8a',skinShade:'#bf8660'};
function kiz(cx,cy,r,o={}){elif(cx,cy,r,{shirt:Z_KIZ_SHIRT,...o});}
function strawHat(cx,cy,r,col){x.fillStyle=col||'#e8c870';x.beginPath();x.ellipse(cx,cy-r*0.72,r*1.55,r*0.32,0,0,7);x.fill();x.beginPath();x.ellipse(cx,cy-r*0.95,r*0.78,r*0.5,0,Math.PI,0);x.fill();x.fillRect(cx-r*0.78,cy-r*0.98,r*1.56,r*0.26);x.fillStyle='#c0392b';x.fillRect(cx-r*0.78,cy-r*0.86,r*1.56,r*0.14);}
function fusun(cx,cy,r,o={}){person(Z_FUSUN,cx,cy,r,o);x.fillStyle='#f0d060';[-1,1].forEach(s=>{x.beginPath();x.arc(cx+s*r*0.9,cy+r*0.3,r*0.07,0,7);x.fill();});
 if(!o.noHat){strawHat(cx,cy,r);x.fillStyle='#111';[-1,1].forEach(s=>{rr(cx+s*r*0.33-r*0.22,cy-r*0.62,r*0.44,r*0.2,r*0.08);x.fill();});x.strokeStyle='#111';x.lineWidth=r*0.05;x.beginPath();x.moveTo(cx-r*0.11,cy-r*0.55);x.lineTo(cx+r*0.11,cy-r*0.55);x.stroke();}
 if(o.fan!=null)fanK(cx+r*1.3,cy+r*1.4,r*0.006,o.fan);}
function fanK(cx,cy,s,T){x.save();x.translate(cx,cy);x.rotate(Math.sin(T*10)*0.25);x.scale(s,s);for(let i=0;i<7;i++){x.save();x.rotate(-1.1+i*0.37);x.fillStyle=i%2?'#d0405a':'#f0f0f0';x.beginPath();x.moveTo(0,0);x.lineTo(-22,-150);x.lineTo(22,-150);x.fill();x.restore();}x.fillStyle='#5a3a2a';x.beginPath();x.arc(0,0,14,0,7);x.fill();x.restore();}
function kemal(cx,cy,r,o={}){person(Z_KEMAL,cx,cy,r,o);}
function riza(cx,cy,r,o={}){if(!o.noCane)cane(cx+r*1.5,cy+r*2.6,r*0.0045);husnu(cx,cy,r,o);}
function hatice(cx,cy,r,o={}){hayriye(cx,cy,r,o);}
function anneB(cx,cy,r,o={}){person(Z_ANNEB,cx,cy,r,o);}
function babaB(cx,cy,r,o={}){person(Z_BABAB,cx,cy,r,o);}
const Z_MONTHS=['HAZİRAN','TEMMUZ','AĞUSTOS','EYLÜL'];
function calWall(cx,cy,s,names,o={}){x.save();x.translate(cx,cy);x.scale(s,s);x.fillStyle='#fff';x.shadowColor='rgba(0,0,0,0.3)';x.shadowBlur=24;rr(-420,-520,840,1040,22);x.fill();x.shadowBlur=0;x.fillStyle='#2a8ac0';rr(-420,-520,840,120,22);x.fill();x.fillRect(-420,-440,840,40);
 x.font=`900 56px ${F}`;x.textAlign='center';x.textBaseline='middle';x.fillStyle='#fff';x.fillText(o.title||'YAZLIK TAKVİMİ ☀️',0,-458,780);
 const n=names.length;const rh=(900)/n;names.forEach((nm,i)=>{const y=-390+i*rh;const p=o.p?o.p[i]:1;x.fillStyle=i%2?'#f4f8fb':'#eaf2f8';x.fillRect(-400,y,800,rh-8);x.font=`900 40px ${F}`;x.textAlign='left';x.fillStyle='#2a5a80';x.fillText(Z_MONTHS[i]||'',-375,y+rh/2-4);
  if(p>0){x.save();x.translate(170,y+rh/2);const k=back(p);x.scale(k,k);x.rotate(-0.04);x.font=`900 ${o.nsz||64}px ${F}`;x.textAlign='center';x.fillStyle=(o.cols&&o.cols[i])||'#d42a2a';x.fillText(nm,0,0,430);x.restore();}});
 x.restore();}
function familyTree(cx,cy,s,p,T){x.save();x.translate(cx,cy);x.scale(s,s);x.fillStyle='#fffaf0';rr(-460,-520,920,1040,24);x.fill();x.font=`900 50px ${F}`;x.textAlign='center';x.textBaseline='middle';x.fillStyle='#2a6a3a';x.fillText('AİLE AĞACI 🌳',0,-450);
 const nodes=[[-200,-280,'RIZA DEDE','91',0],[200,-280,'BABAANNEM','88',1],[-260,40,'KEMAL','61',2],[0,40,'FÜSUN','58',3],[260,40,'BABAM','55',4],[0,330,'BEN','26',5]];
 x.strokeStyle='#8a6a4a';x.lineWidth=8;x.beginPath();x.moveTo(200,-220);x.lineTo(200,-120);x.lineTo(-260,-120);x.lineTo(-260,-20);x.moveTo(0,-120);x.lineTo(0,-20);x.moveTo(260,-120);x.lineTo(260,-20);x.moveTo(260,100);x.lineTo(260,200);x.lineTo(0,200);x.lineTo(0,270);x.stroke();
 nodes.forEach(([nx,ny,nm,age,i])=>{const q=cl((p||1)*6-i);if(q<=0)return;x.save();x.translate(nx,ny);x.scale(back(q),back(q));x.fillStyle=nm==='FÜSUN'?'#ffd9cc':(i<2?'#fff1b8':'#e6f0ff');rr(-125,-55,250,110,20);x.fill();x.font=`900 34px ${F}`;x.fillStyle='#333';x.fillText(nm,0,-16,235);x.font=`900 38px ${F}`;x.fillStyle=i<2?'#c0392b':'#555';x.fillText(age+' YAŞ',0,26);x.restore();});x.restore();}
function seaBg(T,o={}){const g=x.createLinearGradient(0,0,0,H);g.addColorStop(0,o.cold?'#a8b8c8':'#7ec8f0');g.addColorStop(0.45,o.cold?'#d8dfe6':'#d8f0ff');g.addColorStop(0.46,o.cold?'#5a7a92':'#1e8ac8');g.addColorStop(0.66,o.cold?'#7a98ac':'#4ab0e0');g.addColorStop(0.67,'#f0d8a0');g.addColorStop(1,'#e0c080');x.fillStyle=g;x.fillRect(-60,-60,W+120,H+120);
 if(!o.cold)sun(860,300,0.8,T);x.strokeStyle='rgba(255,255,255,0.6)';x.lineWidth=6;for(let i=0;i<5;i++){const y=900+i*60,o2=(T*40+i*90)%200;x.beginPath();for(let k=-1;k<7;k++){const xx=k*200+o2;x.moveTo(xx,y);x.quadraticCurveTo(xx+50,y-14,xx+100,y);}x.stroke();}}
function umbrellaB(cx,cy,s){x.save();x.translate(cx,cy);x.scale(s,s);x.strokeStyle='#666';x.lineWidth=10;x.beginPath();x.moveTo(0,-200);x.lineTo(0,300);x.stroke();for(let i=0;i<6;i++){x.fillStyle=i%2?'#fff':'#e84a4a';x.beginPath();x.moveTo(0,-220);x.arc(0,-60,280,Math.PI+i*Math.PI/6,Math.PI+(i+1)*Math.PI/6);x.closePath();x.fill();}x.restore();}
function yazlikFront(T,o={}){const g=x.createLinearGradient(0,0,0,H);g.addColorStop(0,'#8ad0f4');g.addColorStop(1,'#e8f6ff');x.fillStyle=g;x.fillRect(-60,-60,W+120,H+120);if(o.morning)sun(180,260,0.7,T);
 x.fillStyle='#fbfaf6';x.fillRect(80,520,920,1000);x.fillStyle='#d8602a';x.beginPath();x.moveTo(40,540);x.lineTo(540,300);x.lineTo(1040,540);x.fill();
 x.fillStyle='#5aa0d0';[[200,700],[880,700]].forEach(([a,b])=>{rr(a-80,b-90,160,180,10);x.fill();});x.fillStyle='#6aa04a';for(let i=0;i<6;i++){x.beginPath();x.arc(120+i*170,1510,70,0,7);x.fill();}
 x.fillStyle='#e8d8b8';x.fillRect(-60,1520,W+120,500);x.fillStyle='#ff8ab0';for(let i=0;i<10;i++){x.beginPath();x.arc(100+i*95,600+Math.sin(i)*20,14,0,7);x.fill();}}
function doorOpenFig(cx,cy,s,open,inner){x.save();x.translate(cx,cy);x.scale(s,s);x.fillStyle='#3a2a1a';rr(-230,-560,460,1120,10);x.fill();x.fillStyle='#2a2018';rr(-210,-540,420,1100,8);x.fill();x.save();rr(-210,-540,420,1100,8);x.clip();inner&&inner();x.restore();
 x.fillStyle='#2a6a9a';x.save();x.transform(1-open*0.85,0,0,1,-210*open*0.85,0);rr(-210,-540,420,1100,8);x.fill();x.fillStyle='rgba(0,0,0,0.15)';rr(-160,-480,320,420,8);x.fill();rr(-160,20,320,420,8);x.fill();x.fillStyle='#e0c070';x.beginPath();x.arc(150,30,22,0,7);x.fill();x.restore();x.restore();}
function bavul(cx,cy,s){suitcase(cx,cy,s,'#d0405a');}
function shiver(T,a){return Math.sin(T*60)*a;}
function sandSleep(cx,cy,s,T){x.save();x.translate(cx,cy);x.scale(s,s);x.fillStyle='#f4f4f4';rr(-300,-40,600,90,40);x.fill();x.fillStyle='#e84a4a';for(let i=0;i<5;i++){x.fillRect(-300+i*120,-40,60,90);}x.restore();}

function cbox(cx,cy,s){x.save();x.translate(cx,cy);x.scale(s,s);x.fillStyle='#c8955a';rr(-130,-100,260,200,8);x.fill();x.fillStyle='#b07a42';x.fillRect(-130,-100,260,40);x.fillStyle='#e8d8a0';x.fillRect(-30,-100,60,200);x.restore();}
