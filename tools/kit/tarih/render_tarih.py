# render_tarih.py — Tarih (historyrewindhq) sepya/parşömen 2D video: harita, silüet, belge/mühür, zaman çizgisi, taş, şehir yangını — 30.11.2026 (düzeltme 30.11.2026)
"""Kullanım: python3 render_tarih.py spec.json cikti.mp4 [--audio x.mp3 --align x.align.json] [--still 2.0,8.0] [--bench]
spec: {"audio","align","hook":"metin","year":"1799","scenes":[{"preset":"map|figures|document|timeline|stone|skyline","from_word":0,...}]}
Çizim 540x960'ta yapılır (yalnızca etkilenen dikdörtgenler), 1080x1920'ye büyütülür. Fontlar: DejaVu Serif."""
import json,math,subprocess,sys,os,random,time,struct
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H=540,960
words=[];DUR=0.0;SC=[];SCN=[];SPEC={}
def load_words(p):
    a=json.load(open(p));c=a['characters'];S=a['character_start_times_seconds'];E=a['character_end_times_seconds']
    ws=[];cur='';st=pe=0
    for ch,x,y in zip(c,S,E):
        if ch.isspace():
            if cur:ws.append((cur,st,pe));cur=''
        else:
            if not cur:st=x
            cur+=ch;pe=y
    if cur:ws.append((cur,st,pe))
    return ws

def resolve_from(ws,sc):
    """from_word (sıra) ya da from_phrase (metinde ilk geçen kelime dizisi) -> kelime sırası"""
    if 'from_phrase' in sc:
        norm=lambda s:''.join(ch for ch in s.lower() if ch.isalnum() or ch=="'")
        tk=[norm(x) for x in sc['from_phrase'].split()];wl=[norm(w[0]) for w in ws]
        for i in range(len(wl)-len(tk)+1):
            if wl[i:i+len(tk)]==tk:return i
        raise SystemExit('from_phrase bulunamadı: '+sc['from_phrase'])
    return sc['from_word']
def audio_dur(f):return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True,check=True).stdout.strip())
def hx(h):return tuple(int(h[i:i+2],16) for i in (1,3,5))
PARCH1=hx('#ecd9a8');PARCH2=hx('#c9a468');INK=hx('#3a2310');SEPIA=hx('#6b4423');SEPIA2=hx('#8a5a2e');RED=hx('#8e2b1f');GOLD=hx('#b8862b');SEA=hx('#b9a77c');FIRE=hx('#e0662a')
FD='/usr/share/fonts/truetype/dejavu/'
def F(sz,b=True):return ImageFont.truetype(FD+('DejaVuSerif-Bold.ttf' if b else 'DejaVuSerif.ttf'),sz)
FONTS={}
def font(sz,b=True):
    k=(sz,b)
    if k not in FONTS:FONTS[k]=F(sz,b)
    return FONTS[k]
YY,XX=np.mgrid[0:H,0:W].astype(np.float32)
def base_parchment():
    t=np.clip(YY/H,0,1)[...,None];img=np.array(PARCH1,np.float32)*(1-t)+np.array(PARCH2,np.float32)*t
    rr=np.random.default_rng(3);n=rr.normal(0,4,(H//4,W//4))
    n=np.array(Image.fromarray(n.astype(np.float32)).resize((W,H),Image.BICUBIC))
    img+=n[...,None]*1.5
    v=np.clip(1-0.55*(((XX-W/2)/(W*0.62))**2+((YY-H/2)/(H*0.6))**2),0.45,1)[...,None]
    return Image.fromarray(np.clip(img*v,0,255).astype(np.uint8))
BASE=None
def new():return BASE.copy()
def txt(d,xy,s,sz,fill=INK,anchor='mm',b=True,stroke=0,sf=None):
    d.text(xy,s,font=font(sz,b),fill=fill,anchor=anchor,stroke_width=stroke,stroke_fill=sf)
def ease(u):u=max(0,min(1,u));return u*u*(3-2*u)
def seg(t,a,b):return max(0.0,min(1.0,(t-a)/(b-a)))
rnd=random.Random(11)
MOTES=[(rnd.uniform(0,W),rnd.uniform(0,H),rnd.uniform(0.6,1.8),rnd.uniform(0,6.28),rnd.uniform(6,20)) for _ in range(26)]
def motes(d,t):
    for x,y,r,ph,sp in MOTES:
        xx=(x+10*math.sin(t*0.9+ph))%W;yy=(y-t*sp)%H;a=0.5+0.5*math.sin(t*2+ph)
        c=tuple(int(PARCH1[k]*(1-0.5*a)+GOLD[k]*0.5*a) for k in range(3))
        d.ellipse([xx-r,yy-r,xx+r,yy+r],fill=c)
def frame_border(d):
    d.rectangle([14,14,W-15,H-15],outline=SEPIA,width=3);d.rectangle([22,22,W-23,H-23],outline=SEPIA2,width=1)
def silhouette(d,kind,x,y,s,t=0,flip=1):
    """Silüet figür: y = kafa merkezi (yarı çözünürlük). Kafa merkezi yarı çözünürlükte ≤625 (tam çözünürlükte ≤1250)."""
    k=INK;sw=math.sin(t*1.3)*2*s
    d.polygon([(x-14*s,y+16*s),(x+14*s,y+16*s),(x+40*s,y+40*s),(x+52*s+sw,y+130*s),(x+78*s+sw,y+230*s),(x-78*s-sw,y+230*s),(x-52*s-sw,y+130*s),(x-40*s,y+40*s)],fill=k)
    d.rectangle([x-8*s,y+2*s,x+8*s,y+22*s],fill=k);d.ellipse([x-20*s,y-26*s,x+20*s,y+12*s],fill=k)
    if kind=='ruler':
        d.polygon([(x-21*s,y-20*s),(x-21*s,y-46*s),(x-10*s,y-34*s),(x,y-54*s),(x+10*s,y-34*s),(x+21*s,y-46*s),(x+21*s,y-20*s)],fill=GOLD,outline=INK)
    elif kind=='soldier':
        d.polygon([(x-23*s,y-8*s),(x-20*s,y-36*s),(x,y-46*s),(x+20*s,y-36*s),(x+23*s,y-8*s)],fill=SEPIA)
        d.rectangle([x-2*s,y-60*s,x+2*s,y-44*s],fill=RED)
        d.line([(x+54*s,y-80*s),(x+54*s,y+200*s)],fill=k,width=max(2,int(4*s)));d.polygon([(x+54*s,y-100*s),(x+48*s,y-78*s),(x+60*s,y-78*s)],fill=k)
    elif kind=='scholar':
        d.ellipse([x-26*s,y-34*s,x+26*s,y-12*s],fill=SEPIA);d.rectangle([x-38*s,y+78*s,x+22*s,y+96*s],fill=PARCH1,outline=k)
    elif kind=='baker':
        d.rectangle([x-20*s,y-40*s,x+20*s,y-18*s],fill=PARCH1,outline=k);d.ellipse([x-26*s,y-56*s,x+26*s,y-30*s],fill=PARCH1,outline=k)
    elif kind=='scribe':
        d.rectangle([x-30*s,y+70*s,x+10*s,y+90*s],fill=PARCH1,outline=k)
def sun(d,x,y,r,t):
    for k in range(16):
        a=k/16*math.tau+t*0.1;d.polygon([(x+math.cos(a)*r*1.05,y+math.sin(a)*r*1.05),(x+math.cos(a+0.08)*r*1.5,y+math.sin(a+0.08)*r*1.5),(x+math.cos(a-0.08)*r*1.5,y+math.sin(a-0.08)*r*1.5)],fill=GOLD)
    d.ellipse([x-r,y-r,x+r,y+r],fill=GOLD,outline=SEPIA,width=2)
CHIP_IN_SCENE=False
def chip(d,s,y=118):
    if not s or not CHIP_IN_SCENE:return
    w=font(34).getlength(s)+40;d.rounded_rectangle([W/2-w/2,y-24,W/2+w/2,y+24],12,fill=INK);txt(d,(W/2,y),s,34,PARCH1)
LAND=[[(40,300),(120,260),(220,280),(300,250),(380,300),(360,380),(260,420),(180,400),(90,420),(50,370)],
      [(330,470),(420,440),(500,470),(490,560),(410,600),(340,560)],[(60,520),(150,500),(210,540),(190,620),(110,640),(60,590)]]
def p_map(t,p,pr):
    im=new();d=ImageDraw.Draw(im)
    for gx in range(0,W,60):d.line([(gx,40),(gx,H-40)],fill=SEA,width=1)
    for gy in range(40,H-40,60):d.line([(40,gy),(W-40,gy)],fill=SEA,width=1)
    for poly in LAND:d.polygon(poly,fill=hx('#d9bf86'),outline=SEPIA2)
    for poly in LAND:d.line(poly+[poly[0]],fill=SEPIA,width=3)
    route=pr.get('route',[])
    if len(route)>1:
        tot=ease(seg(t,0.3,0.3+pr.get('route_t',2.2)))*(len(route)-1);
        for i in range(len(route)-1):
            f=max(0,min(1,tot-i))
            if f<=0:break
            x0,y0=route[i];x1,y1=route[i+1];n=int(math.hypot(x1-x0,y1-y0)/10)
            for k in range(int(n*f)):d.ellipse([x0+(x1-x0)*k/n-2.5,y0+(y1-y0)*k/n-2.5,x0+(x1-x0)*k/n+2.5,y0+(y1-y0)*k/n+2.5],fill=RED)
    pin=pr.get('pin',route[-1] if route else (270,380));pu=ease(seg(t,0.2,0.7));bob=4*math.sin(t*4)
    if pu>0:
        px,py=pin[0],pin[1]-bob;d.ellipse([px-14*pu,py-14*pu-20,px+14*pu,py+14*pu-20],fill=RED,outline=INK,width=2);d.polygon([(px-8*pu,py-12),(px+8*pu,py-12),(px,py+2)],fill=RED)
        if pr.get('label'):
            lw=font(26).getlength(pr['label'])+28;d.rounded_rectangle([px-lw/2,py+14,px+lw/2,py+52],8,fill=INK);txt(d,(px,py+33),pr['label'],26,PARCH1)
    # pusula
    cx,cy=100,740;d.ellipse([cx-34,cy-34,cx+34,cy+34],outline=SEPIA,width=3);d.polygon([(cx,cy-44),(cx-9,cy),(cx+9,cy)],fill=RED);d.polygon([(cx,cy+44),(cx-9,cy),(cx+9,cy)],fill=SEPIA)
    motes(d,t);frame_border(d);chip(d,pr.get('year'));return im,1.0+0.05*p,pin[0],pin[1]
def p_figures(t,p,pr):
    im=new();d=ImageDraw.Draw(im);sun(d,pr.get('sun_x',380),230,62,t)
    d.rectangle([0,690,W,H],fill=hx('#a67c46'));d.rectangle([0,682,W,694],fill=SEPIA)
    for f in pr.get('figs',[{'kind':'ruler','x':270,'s':1.1}]):
        silhouette(d,f.get('kind','robed'),f.get('x',270),f.get('y',460),f.get('s',1.0),t,f.get('flip',1))
    motes(d,t);frame_border(d);chip(d,pr.get('year'));return im,1.0+0.05*p,270,500
def squig(d,x,y,w,seed,col=INK,wd=2):
    r=random.Random(seed);xx=x
    while xx<x+w:
        n=r.randint(14,40);d.line([(xx,y),(min(xx+n,x+w),y)],fill=col,width=wd);xx+=n+r.randint(6,12)
def p_document(t,p,pr):
    im=new();d=ImageDraw.Draw(im)
    dx,dy,dw,dh=90,230,360,470
    d.rectangle([dx+8,dy+10,dx+dw+8,dy+dh+10],fill=hx('#8d6e3d'));d.rectangle([dx,dy,dx+dw,dy+dh],fill=hx('#f3e6c0'),outline=SEPIA,width=3)
    if pr.get('title'):txt(d,(dx+dw/2,dy+46),pr['title'],30,INK)
    for i in range(11):
        u=seg(t,0.3+i*0.12,0.3+i*0.12+0.3)
        if u>0:squig(d,dx+30,dy+100+i*30,int((dw-60)*u),i+pr.get('seed',0))
    su=ease(seg(t,pr.get('seal_at',1.8),pr.get('seal_at',1.8)+0.4))
    if su>0:
        sx,sy=dx+dw-90,dy+dh-80;r=44*(1.3-0.3*su)
        d.ellipse([sx-r,sy-r,sx+r,sy+r],fill=RED,outline=hx('#5c1810'),width=3);d.ellipse([sx-r*0.62,sy-r*0.62,sx+r*0.62,sy+r*0.62],outline=hx('#c9503f'),width=2);txt(d,(sx,sy),pr.get('seal','✦'),int(r*0.7),hx('#e8a090'))
    qy=dy+130+(t*40)%240;d.line([(dx+130,qy),(dx+200,qy-110)],fill=SEPIA,width=5)
    motes(d,t);frame_border(d);chip(d,pr.get('year'));return im,1.0+0.04*p,270,470
def p_timeline(t,p,pr):
    im=new();d=ImageDraw.Draw(im);ly=480;marks=pr.get('marks',[]);
    d.line([(40,ly),(W-40,ly)],fill=INK,width=6)
    n=len(marks)
    for i,m in enumerate(marks):
        mx=120+(W-240)*i/max(1,n-1);u=ease(seg(t,0.2+i*0.6,0.7+i*0.6))
        if u<=0:continue
        d.line([(mx,ly),(mx,ly-70*u)],fill=SEPIA,width=4);d.ellipse([mx-13,ly-13,mx+13,ly+13],fill=RED,outline=INK,width=3)
        up=i%2==0;yy=ly-118 if up else ly-215
        txt(d,(mx,yy),str(m['year']),38,INK)
        if m.get('label'):txt(d,(mx,yy+36),m['label'],22,SEPIA,b=False)
    motes(d,t);frame_border(d);return im,1.0+0.04*p,270,480
def p_stone(t,p,pr):
    im=new();d=ImageDraw.Draw(im);sx,sy,sw,sh=130,200,280,420
    d.polygon([(sx,sy+40),(sx+60,sy),(sx+sw-30,sy+10),(sx+sw,sy+80),(sx+sw-10,sy+sh),(sx+30,sy+sh+8),(sx-6,sy+sh-60)],fill=hx('#4a4038'),outline=INK)
    bands=pr.get('bands',['HIEROGLYPHS','DEMOTIC','ANCIENT GREEK'])
    for i,b in enumerate(bands):
        y0=sy+36+i*125;u=ease(seg(t,0.3+i*0.5,0.8+i*0.5))
        d.rectangle([sx+18,y0,sx+sw-24,y0+92],fill=hx('#5a4e44'))
        for r in range(3):squig(d,sx+30,y0+16+r*26,int((sw-70)*u),i*7+r,col=hx('#d9c9a4'),wd=3)
        if u>0.5:d.rounded_rectangle([sx+sw/2-82,y0+86,sx+sw/2+58,y0+116],8,fill=INK);txt(d,(sx+sw/2-12,y0+101),b,19,PARCH1)
    motes(d,t);frame_border(d);chip(d,pr.get('year'));return im,1.0+0.04*p,270,430
def p_skyline(t,p,pr):
    im=new();d=ImageDraw.Draw(im);fire=pr.get('fire',True)
    arr=np.array(im,np.float32)
    if fire:
        ya,yb,xa,xb=250,720,0,W;g=np.exp(-(((XX[ya:yb,xa:xb]-270)/(240+20*math.sin(t*3)))**2+((YY[ya:yb,xa:xb]-640)/150)**2))[...,None]
        arr[ya:yb,xa:xb]=arr[ya:yb,xa:xb]*(1-g*0.75)+np.array(FIRE,np.float32)*g*0.75
    im=Image.fromarray(np.clip(arr,0,255).astype(np.uint8));d=ImageDraw.Draw(im)
    r=random.Random(5);x=-10
    while x<W:
        w=r.randint(40,80);h=r.randint(90,230);y=700-h
        d.polygon([(x,700),(x,y),(x+w/2,y-r.randint(20,50)),(x+w,y),(x+w,700)],fill=INK)
        if fire:
            for k in range(3):
                fx=x+8+k*w/3;fy=y+r.randint(10,40);fl=6*math.sin(t*9+x+k)
                d.polygon([(fx,fy+16),(fx+8,fy-14+fl),(fx+16,fy+16)],fill=FIRE)
        x+=w+r.randint(0,8)
    d.rectangle([0,700,W,H],fill=hx('#3b2a1a'))
    # dome
    d.ellipse([330,430,450,550],fill=INK);d.rectangle([330,500,450,700],fill=INK);d.rectangle([386,400,394,440],fill=INK)
    if fire:
        for k in range(26):
            a=((t*0.6+k*0.137)%1.0);ex=60+(k*83)%440+10*math.sin(t*2+k);ey=640-a*400;d.ellipse([ex-2,ey-2,ex+2,ey+2],fill=hx('#ffb347'))
    motes(d,t);frame_border(d);chip(d,pr.get('year'));return im,1.0+0.05*p,270,520
PRESETS=dict(map=p_map,figures=p_figures,document=p_document,timeline=p_timeline,stone=p_stone,skyline=p_skyline)
def init(spec,mp3,align):
    global words,DUR,SC,SCN,SPEC,BASE,CH
    SPEC=spec;BASE=base_parchment();words=load_words(align);DUR=round((audio_dur(mp3)+spec.get('tail',0.5))*30)/30
    SCN=spec['scenes'];SC=[]
    for i,sc in enumerate(SCN):
        a=0.0 if i==0 else words[min(resolve_from(words,sc),len(words)-1)][1]
        b=DUR if i==len(SCN)-1 else words[min(resolve_from(words,SCN[i+1]),len(words)-1)][1]
        SC.append((a,b))
    CH=make_balloons()
def make_balloons(maxw=4,maxch=26):
    """≥2 kelime/balon, balon 0,1 sn erken, vurgu 0,08 sn erken."""
    G=[];cur=[]
    for i,(w,_,_) in enumerate(words):
        cur.append(i)
        if w[-1] in '.!?' or len(cur)>=maxw or len(' '.join(words[k][0] for k in cur))>=maxch:G.append(cur);cur=[]
    if cur:G.append(cur)
    k=0
    while k<len(G):
        if len(G[k])==1 and len(G)>1:
            if k>0:G[k-1]+=G[k];del G[k]
            else:G[1]=G[0]+G[1];del G[0]
            continue
        k+=1
    return G
def scene(i,t):
    a,b=SC[i];p=min(1,(t-a)/max(0.01,b-a))
    return PRESETS[SCN[i]['preset']](t-a,p,SCN[i])
def zoomed(res,t):
    im,zoom,cx,cy=res
    cw,ch=W/zoom,H/zoom;x0=min(max(cx-cw/2,0),W-cw);y0=min(max(cy-ch/2,0),H-ch)
    return im.resize((W*2,H*2),Image.BICUBIC,box=(x0,y0,x0+cw,y0+ch))
def chip_full(im,s,a):
    """Üst yıl/başlık etiketi tam çözünürlükte, alfa ile (geçişte tek etiket görünsün diye sahneden ayrı çizilir)."""
    if not s or a<=0.01:return
    d=ImageDraw.Draw(im,'RGBA');f=font(68);w=f.getlength(s)+80;y=236
    d.rounded_rectangle([540-w/2,y-48,540+w/2,y+48],24,fill=INK+(int(255*a),));d.text((540,y),s,font=f,fill=PARCH1+(int(255*a),),anchor='mm')
def hook(im,t):
    h=SPEC.get('hook')
    if not h or t>2.6:return
    a=1.0 if t<2.2 else 1-(t-2.2)/0.4
    d=ImageDraw.Draw(im,'RGBA');lines=h.split('|');f=ImageFont.truetype(FD+'DejaVuSerif-Bold.ttf',70)
    y0=470-len(lines)*45;wmax=max(d.textlength(l,font=f) for l in lines)+80
    d.rounded_rectangle([540-wmax/2,y0-40,540+wmax/2,y0+len(lines)*92+10],24,fill=INK+(int(235*a),))
    for k,l in enumerate(lines):d.text((540,y0+20+k*92+30),l,font=f,fill=PARCH1+(int(255*a),),anchor='mm')
def captions(im,t):
    d=ImageDraw.Draw(im);f=ImageFont.truetype(FD+'DejaVuSerif-Bold.ttf',60)
    for gi,g in enumerate(CH):
        ws=words[g[0]][1]-0.1;nxt=words[CH[gi+1][0]][1]-0.1 if gi+1<len(CH) else 1e9
        we=min(nxt,words[g[-1]][2]+0.4)
        if ws<=t<we:
            txs=[words[k][0] for k in g];full=' '.join(txs);fs_=60
            while d.textlength(full,font=ImageFont.truetype(FD+'DejaVuSerif-Bold.ttf',fs_))>900 and fs_>34:fs_-=2
            f=ImageFont.truetype(FD+'DejaVuSerif-Bold.ttf',fs_);tw=d.textlength(full,font=f)
            d.rounded_rectangle([540-tw/2-34,1150-52,540+tw/2+34,1150+52],26,fill=INK)
            x=540-tw/2
            for k,wd in zip(g,txs):
                cur=words[k][1]-0.08<=t<words[k][2]
                d.text((x,1150),wd,font=f,fill=(240,200,90) if cur else PARCH1,anchor='lm');x+=d.textlength(wd+' ',font=f)
            break
    return im
def frame(t):
    t=min(t,DUR-0.01);idx=[k for k,(a,b) in enumerate(SC) if a<=t<b][0]
    im=zoomed(scene(idx,t),t);s0=SC[idx][0]
    if idx>0 and t-s0<0.4:
        im=Image.blend(zoomed(scene(idx-1,t),t),im,ease((t-s0)/0.4))
    cur=SCN[idx].get('year');dt=t-s0
    if idx>0 and dt<0.5:
        prev=SCN[idx-1].get('year')
        if prev==cur:chip_full(im,cur,1)
        else:
            chip_full(im,prev,1-seg(dt,0,0.25))   # önceki etiket 0,25 sn'de söner
            chip_full(im,cur,seg(dt,0.25,0.5))    # yenisi ondan sonra 0,25 sn'de belirir
    else:chip_full(im,cur,1)
    hook(im,t);return captions(im,t)
def encoder(out,mp3):
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i',mp3,'-filter_complex','[1:a]apad=pad_dur=1[a]','-map','0:v','-map','[a]','-t',str(DUR),'-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart',out+'.tmp.mp4'],stdin=subprocess.PIPE)
    def close():
        p.stdin.close();p.wait()
        if p.returncode:raise SystemExit('ffmpeg hata')
        os.rename(out+'.tmp.mp4',out)
    return p.stdin,close
if __name__=='__main__':
    import argparse
    ap=argparse.ArgumentParser();ap.add_argument('spec');ap.add_argument('out');ap.add_argument('--audio');ap.add_argument('--align');ap.add_argument('--still');ap.add_argument('--bench',action='store_true')
    o=ap.parse_args();spec=json.load(open(o.spec));mp3=o.audio or spec['audio'];al=o.align or spec['align']
    init(spec,mp3,al)
    if o.still:
        for tt in map(float,o.still.split(',')):frame(tt).save(f'{o.out}_still_{tt}.png')
        sys.exit()
    if o.bench:
        t0=time.time();n=15
        for k in range(n):frame(k*DUR/n)
        print(f'kare_basi={(time.time()-t0)/n:.3f}s');sys.exit()
    stdin,close=encoder(o.out,mp3);t0=time.time();N=int(DUR*30)
    for i in range(N):stdin.write(frame(i/30).tobytes())
    close();print(f'kare={N} sure={DUR:.1f}s kare_basi={(time.time()-t0)/N:.3f}s')
