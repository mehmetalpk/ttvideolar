// render_story.js — Playwright ile anim.html karelerini ffmpeg'e (sesle) aktarır; --still ile PNG kareler — 30.11.2026
const {chromium}=require('playwright');const {spawn}=require('child_process');const fs=require('fs');
const [,, html, mp3, out, ...rest]=process.argv;
const stillArg=rest.indexOf('--still')>=0?rest[rest.indexOf('--still')+1]:null;   // "i:t,i:t" ya da "all"
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+require('path').resolve(html));await p.evaluate(()=>window.READY);await p.evaluate(()=>document.fonts.ready);
const durs=await p.evaluate(()=>SCENES);
if(stillArg){const list=stillArg==='all'?durs.map((d,i)=>[i,0]).concat(durs.map((d,i)=>[i,d*0.6])):stillArg.split(',').map(s=>s.split(':').map(Number));
 for(const [i,t] of list){const d=await p.evaluate(([i,t])=>frame(i,t),[i,t]);fs.writeFileSync(`${out}_s${i}_${t.toFixed(1)}.jpg`,Buffer.from(d,'base64'))}await b.close();return}
const total=durs.reduce((a,c)=>a+c,0);
const ff=spawn('ffmpeg',['-loglevel','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-i',mp3,'-filter_complex','[1:a]apad=pad_dur=1[a]','-map','0:v','-map','[a]','-t',String(total),'-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','128k','-movflags','+faststart',out+'.tmp.mp4']);
const done=new Promise((res,rej)=>ff.on('exit',c=>c===0?res():rej(new Error('ffmpeg '+c))));
const t0=Date.now();let n=0;
for(let i=0;i<durs.length;i++){const nf=Math.round(durs[i]*30);for(let f=0;f<nf;f++){const d=await p.evaluate(([i,t])=>frame(i,t),[i,f/30]);if(!ff.stdin.write(Buffer.from(d,'base64')))await new Promise(r=>ff.stdin.once('drain',r));n++}}
ff.stdin.end();await done;fs.renameSync(out+'.tmp.mp4',out);
console.log(`kare=${n} sure=${total.toFixed(1)}s kare_basi=${((Date.now()-t0)/n/1000).toFixed(3)}s`);await b.close()})().catch(e=>{console.error(e);process.exit(1)});
