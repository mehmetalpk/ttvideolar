// tools/stil/02_kalin_kontur.html yaması — 30.11.2026 (yeniden yazıldı)
(function(){const P=CanvasRenderingContext2D.prototype,oF=P.fillText,oS=P.strokeText,oM=P.measureText;
const MAP={'Ğ':'G','ğ':'g','Ş':'S','ş':'s','İ':'I'},RX=/[ĞğŞşİ]/;
const need=(g,t)=>typeof t==='string'&&RX.test(t)&&/Lilita/i.test(g.font);const base=t=>t.replace(/[ĞğŞşİ]/g,c=>MAP[c]);
P.measureText=function(t){return oM.call(this,need(this,t)?base(t):t)};
function mark(g,ch,cx,w,stroke){const size=parseFloat((g.font.match(/([\d.]+)px/)||[0,100])[1]);const m=oM.call(g,MAP[ch]),top=-m.actualBoundingBoxAscent,bot=m.actualBoundingBoxDescent;g.beginPath();
 if(ch==='Ğ'||ch==='ğ'){const rw=Math.min(w*0.32,size*0.2),th=size*0.075,gap=size*(ch==='Ğ'?0.05:0.06),cy=top-gap-rw*0.55;g.moveTo(cx-rw,cy);g.quadraticCurveTo(cx,cy+rw*1.25,cx+rw,cy);g.lineTo(cx+rw-th*0.15,cy-th*0.9);g.quadraticCurveTo(cx,cy+rw*1.25-th*1.9,cx-rw+th*0.15,cy-th*0.9);g.closePath();}
 else if(ch==='İ'){const r=size*0.085;g.arc(cx,top-size*0.055-r,r,0,Math.PI*2);}
 else{const s=size*(ch==='Ş'?1:0.85),y0=bot-size*0.02;g.moveTo(cx-s*0.03,y0);g.lineTo(cx+s*0.07,y0);g.lineTo(cx+s*0.045,y0+s*0.06);g.quadraticCurveTo(cx+s*0.17,y0+s*0.09,cx+s*0.08,y0+s*0.2);g.quadraticCurveTo(cx-s*0.02,y0+s*0.25,cx-s*0.12,y0+s*0.21);g.lineTo(cx-s*0.1,y0+s*0.155);g.quadraticCurveTo(cx-s*0.01,y0+s*0.18,cx+s*0.03,y0+s*0.145);g.quadraticCurveTo(cx+s*0.05,y0+s*0.1,cx-s*0.02,y0+s*0.09);g.closePath();}
 if(stroke)g.stroke();else g.fill();}
function draw(g,orig,t,px,py,mw,stroke){if(!need(g,t))return mw==null?orig.call(g,t,px,py):orig.call(g,t,px,py,mw);
 const b=base(t),tw=oM.call(g,b).width,al=g.textAlign;let sx=px;if(al==='center')sx=px-tw/2;else if(al==='right'||al==='end')sx=px-tw;
 let k=1;if(mw!=null&&tw>mw)k=mw/tw;g.save();g.translate(sx,py);g.scale(k,1);g.textAlign='left';orig.call(g,b,0,0);
 let acc='';[...t].forEach(c=>{if(MAP[c]){const x0=oM.call(g,base(acc)).width,w=oM.call(g,MAP[c]).width;mark(g,c,x0+w/2,w,stroke)}acc+=c});g.restore();}
P.fillText=function(t,px,py,mw){draw(this,oF,t,px,py,mw,false)};P.strokeText=function(t,px,py,mw){draw(this,oS,t,px,py,mw,true)};})();
