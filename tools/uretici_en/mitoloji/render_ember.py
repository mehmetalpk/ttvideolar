# tools/uretici_en/mitoloji/render_ember.py yaması — 30.11.2026 (yeniden yazıldı)
#!/usr/bin/env python3
# Mitoloji (Ember) boyama tarzı video. Kullanım: python3 mitoloji/render_ember.py ornekler/mit_medusa.json cikti.mp4 [--audio x.mp3 --align x.align.json] [--still 2.0,8.0]
# Sahne presetleri: hall (Midas sarayı), golden_river (Paktolos), lantern_river, figure_moon (figure: medusa|robed), crowd, ripples, lantern_close. Yeni mit için gerekirse presets ekle.
import json,math,subprocess,sys,os,random
sys.path.insert(0,os.path.join(os.path.dirname(__file__),'..','lib'))
from common import *
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H=540,960
YY,XX=np.mgrid[0:H,0:W].astype(np.float32)
words=[];chunks=[];DUR=0.0;SC=[];SCN=[]
def col(h):return np.array([int(h[i:i+2],16) for i in (1,3,5)],np.float32)
NAVY1=col('#050a1c');NAVY2=col('#10224a');TEAL=col('#1a3d5c');GOLD=col('#ffc857');GOLD2=col('#e89a2c');MOON=col('#f6e3a8')
def grad(top,bot,y0=0,y1=H):
    t=np.clip((YY-y0)/(y1-y0),0,1)[...,None]
    return top*(1-t)+bot*t
def glow(img,x,y,r,color,k=1.0):
    # yalnızca etkilenen dikdörtgen (merkez±4r); eskiden tüm ekran hesaplanıyordu
    xa=max(0,int(math.floor(x-4*r)));xb=min(W,int(math.ceil(x+4*r))+1)
    ya=max(0,int(math.floor(y-4*r)));yb=min(H,int(math.ceil(y+4*r))+1)
    if xa>=xb or ya>=yb:return
    g=np.exp(-((XX[ya:yb,xa:xb]-x)**2+(YY[ya:yb,xa:xb]-y)**2)/(2*r*r))[...,None]*k
    img[ya:yb,xa:xb]+=g*color
rnd=random.Random(7)
STARS=[(rnd.uniform(0,W),rnd.uniform(0,520),rnd.uniform(0.5,1.6),rnd.uniform(0,6.28)) for _ in range(90)]
EMB=[(rnd.uniform(0,W),rnd.uniform(0,H),rnd.uniform(8,26),rnd.uniform(0,6.28),rnd.uniform(0.6,1.6)) for _ in range(34)]
def sky(t,moon=(380,190,46)):
    img=grad(NAVY1,NAVY2,0,560).copy()
    for x,y,r,ph in STARS:
        tw=0.5+0.5*math.sin(t*2+ph)
        glow(img,x,y,r*1.1,np.array([255,240,200],np.float32),0.5*tw)
    mx,my,mr=moon
    glow(img,mx,my,mr*2.6,MOON,0.35)
    m=((XX-mx)**2+(YY-my)**2<mr*mr)[...,None]
    mg=(1-0.18*(((XX-mx+mr*0.3)**2+(YY-my+mr*0.3)**2)**0.5/mr))[...,None]
    img=np.where(m,MOON*np.clip(mg,0.75,1.0),img)
    return img
_RB=None
def _river_bg():
    global _RB
    if _RB is None:
        y0=600;t=np.clip((YY[y0:H]-y0)/(H-y0),0,1)[...,None]
        _RB=col('#0b1a38')*(1-t)+col('#050a1c')*t
    return _RB
def river(img,t,lx=None,ly=None):
    y0=600
    # nehir zemini yalnızca y0..H satırlarında
    img[y0:H]=_river_bg()
    # shimmer lines: her çizgi yalnızca y±1,4 satır, x±wlen
    for i in range(46):
        y=y0+8+i*7.4
        x=(i*97+t*(18+i%5*6))%(W+120)-60
        wlen=30+(i%6)*18
        a=0.25+0.1*math.sin(t*3+i)
        ya=max(0,int(math.floor(y-1.4))-1);yb=min(H,int(math.ceil(y+1.4))+2)
        xa=max(0,int(math.floor(x-wlen))-1);xb=min(W,int(math.ceil(x+wlen))+2)
        if xa>=xb or ya>=yb:continue
        Y=YY[ya:yb,xa:xb];X=XX[ya:yb,xa:xb]
        g=((abs(Y-y)<1.4)&(abs(X-x)<wlen))[...,None]*a
        if lx:img[ya:yb,xa:xb]+=g*GOLD*1.0*np.exp(-abs(X-lx)/260)[...,None]
        else:img[ya:yb,xa:xb]+=g*col('#6f8fd0')*0.6
    return img
def lantern(img,x,y,s,t):
    fl=1+0.08*math.sin(t*9)+0.05*math.sin(t*14.3)
    glow(img,x,y,90*s*fl,GOLD,0.55);glow(img,x,y,34*s,col('#fff1c2'),0.7)
    return img
def draw_lantern_body(d,x,y,s):
    d.rectangle([x-12*s,y-34*s,x+12*s,y-30*s],fill=(15,12,20))
    d.polygon([(x-10*s,y-30*s),(x+10*s,y-30*s),(x+14*s,y+14*s),(x-14*s,y+14*s)],fill=(255,214,120))
    d.rectangle([x-14*s,y+14*s,x+14*s,y+20*s],fill=(15,12,20))
    d.arc([x-9*s,y-48*s,x+9*s,y-30*s],180,360,fill=(15,12,20),width=max(1,int(2*s)))
    d.line([(x,y-14*s),(x,y+6*s)],fill=(255,120,40),width=max(1,int(3*s)))
def bank(img,side='l'):
    im=Image.fromarray(np.clip(img,0,255).astype(np.uint8));d=ImageDraw.Draw(im)
    dk=(5,8,18)
    if side=='l':
        d.polygon([(0,H),(0,640),(80,620),(190,650),(260,H)],fill=dk)
    else:
        d.polygon([(W,H),(W,640),(420,620),(330,660),(290,H)],fill=dk)
    return im
def snake_hair(d,cx,cy,t,s=1.0):
    k=(4,6,14)
    for i in range(11):
        a=math.radians(-178+i*176/10)
        L=(70+22*math.sin(i*1.7))*s
        px=cx;py=cy
        for j in range(0,56):
            u=j/55
            ang=a+0.9*math.sin(t*2.2+i*0.9+u*6.0)*u*(0.6+0.4*math.sin(i))
            px=cx+math.cos(ang)*L*u+ (math.cos(a)*10*s)
            py=cy+math.sin(ang)*L*u*0.95
            r=(7.5-5*u)*s
            d.ellipse([px-r,py-r,px+r,py+r],fill=k)
        d.ellipse([px-6*s,py-4.5*s,px+6*s,py+4.5*s],fill=k)
        d.ellipse([px-1.6*s,py-1.4*s,px+0.4*s,py+0.4*s],fill=(255,230,120))
def medusa(im,t,x=270,y=560,s=1.0):
    d=ImageDraw.Draw(im);k=(4,6,14)
    sw=math.sin(t*1.4)*3*s
    # flowing robe
    d.polygon([(x-18*s,y-24*s),(x+18*s,y-24*s),(x+52*s,y+6*s),(x+66*s+sw,y+110*s),(x+96*s+sw,y+210*s),(x-96*s-sw,y+210*s),(x-66*s-sw,y+110*s),(x-52*s,y+6*s)],fill=k)
    d.rectangle([x-10*s,y-46*s,x+10*s,y-20*s],fill=k)
    d.ellipse([x-23*s,y-84*s,x+23*s,y-36*s],fill=k)
    snake_hair(d,x,y-66*s,t,s)
    for dx in(-9,9):d.ellipse([x+dx*s-3.5*s,y-62*s-2.5*s,x+dx*s+3.5*s,y-62*s+2.5*s],fill=(255,226,110))
    return im
def hero(d,x,y,s,flip=1):
    k=(6,10,22)
    d.ellipse([x-8*s,y-60*s,x+8*s,y-44*s],fill=k)
    d.polygon([(x-14*s,y-44*s),(x+14*s,y-44*s),(x+10*s,y+30*s),(x-10*s,y+30*s)],fill=k)
    d.line([(x+flip*14*s,y-50*s),(x+flip*60*s,y-96*s)],fill=k,width=max(2,int(3*s)))
    d.polygon([(x+flip*60*s,y-96*s),(x+flip*68*s,y-108*s),(x+flip*52*s,y-100*s)],fill=k)
def statue(d,x,y,s):
    k=(32,46,78)
    d.ellipse([x-9*s,y-70*s,x+9*s,y-52*s],fill=k)
    d.polygon([(x-14*s,y-52*s),(x+14*s,y-52*s),(x+12*s,y+30*s),(x-12*s,y+30*s)],fill=k)
    d.line([(x-14*s,y-46*s),(x-26*s,y-10*s)],fill=k,width=int(5*s))
    d.rectangle([x-20*s,y+30*s,x+20*s,y+42*s],fill=(24,34,60))
def preset_lantern_river(t,p,pr):
    img=sky(t);img=river(img,t,330,620)
    img=lantern(img,140,650,1.9,t)
    im=bank(img,'l');d=ImageDraw.Draw(im);d.rectangle([134,670,146,H],fill=(5,8,18));draw_lantern_body(d,140,650,1.9)
    d.polygon([(445,628),(460,628),(462,600),(452,586),(443,600)],fill=(5,8,18))
    return im,1.0+0.06*p,190,690
def figure(im,t,kind,x,y,s):
    if kind=='medusa':return medusa(im,t,x,y,s)
    d=ImageDraw.Draw(im);k=(4,6,14)   # genel cüppeli silüet
    d.polygon([(x-18*s,y-24*s),(x+18*s,y-24*s),(x+52*s,y+6*s),(x+66*s,y+110*s),(x+96*s,y+210*s),(x-96*s,y+210*s),(x-66*s,y+110*s),(x-52*s,y+6*s)],fill=k)
    d.rectangle([x-10*s,y-46*s,x+10*s,y-20*s],fill=k);d.ellipse([x-23*s,y-84*s,x+23*s,y-36*s],fill=k)
    return im
def preset_figure_moon(t,p,pr):
    img=sky(t,(300,330,120));img=river(img,t,300,640)
    im=bank(img,'r').convert('RGB');im=figure(im,t,pr.get('figure','medusa'),285,560,1.2)
    return im,1.0+0.08*p,285,480
def preset_crowd(t,p,pr):
    img=sky(t,(400,220,50));img=river(img,t,300,640)
    im=bank(img,'l');d=ImageDraw.Draw(im)
    for hx,hy,s in((90,590,1.2),(170,598,1.0)):hero(d,hx,hy,s)
    statue(d,400,610,1.1);statue(d,470,620,0.9)
    figure(im,t,pr.get('figure','medusa'),330,610,0.55)
    return im,1.05,270,560
def preset_ripples(t,p,pr):
    img=sky(t,(380,170,46));img=river(img,t,330,640)
    for k2 in range(30):
        glow(img,330+8*math.sin(t*3+k2),600+k2*11,10+k2*0.6,GOLD,0.10)
    img=lantern(img,140,650,1.9,t)
    im=bank(img,'l');d=ImageDraw.Draw(im);d.rectangle([134,670,146,H],fill=(5,8,18));draw_lantern_body(d,140,650,1.9)
    return im,1.03+0.05*p,230,680
def preset_lantern_close(t,p,pr):
    img=sky(t,(300,260,70));img=river(img,t,270,700)
    img=lantern(img,270,560,2.2,t)
    im=Image.fromarray(np.clip(img,0,255).astype(np.uint8));d=ImageDraw.Draw(im);draw_lantern_body(d,270,560,2.2)
    return im,1.02+0.04*p,270,560
# --- Midas için yeni presetler (30.11) ---
def king(im,t,x,y,s=1.0,ears=False,arm=0.0):
    """Silüet kral: cüppe + taç (+ isteğe bağlı eşek kulağı). y = başın merkezi civarı."""
    d=ImageDraw.Draw(im);k=(4,6,14);sw=math.sin(t*1.2)*2*s
    d.polygon([(x-20*s,y+22*s),(x+20*s,y+22*s),(x+58*s,y+56*s),(x+70*s+sw,y+170*s),(x+100*s+sw,y+280*s),(x-100*s-sw,y+280*s),(x-70*s-sw,y+170*s),(x-58*s,y+56*s)],fill=k)
    d.rectangle([x-11*s,y+4*s,x+11*s,y+28*s],fill=k)
    if ears:
        for sg in(-1,1):d.polygon([(x+sg*16*s,y-18*s),(x+sg*34*s,y-82*s),(x+sg*44*s,y-30*s),(x+sg*20*s,y+4*s)],fill=k)
    d.ellipse([x-23*s,y-30*s,x+23*s,y+18*s],fill=k)
    cr=(255,200,87)
    d.polygon([(x-24*s,y-26*s),(x-24*s,y-52*s),(x-12*s,y-40*s),(x,y-64*s),(x+12*s,y-40*s),(x+24*s,y-52*s),(x+24*s,y-26*s)],fill=cr)
    d.rectangle([x-24*s,y-30*s,x+24*s,y-22*s],fill=(232,154,44))
    return im
def preset_hall(t,p,pr):
    """Saray salonu: silüet kral, altın ışıltı. Kral başı y≈2x(430), sağ 150px ve alt 450px boş."""
    top=col('#1a1026');bot=col('#07050d')
    img=grad(top,bot,0,H).copy()
    # arka duvardan altın ışık (taht arkası)
    kx=pr.get('x',250)
    fl=1+0.05*math.sin(t*2.3)+0.03*math.sin(t*5.1)
    glow(img,kx,430,190*fl,GOLD2,0.55);glow(img,kx,430,80*fl,col('#fff1c2'),0.45)
    im=Image.fromarray(np.clip(img,0,255).astype(np.uint8));d=ImageDraw.Draw(im);dk=(5,6,14)
    # sütunlar (sol/sağ), zemin
    for cx in(40,150,350,450):
        s=0.7 if cx in(150,350) else 1.0
        d.rectangle([cx-16*s,150,cx+16*s,700],fill=(13,10,22));d.rectangle([cx-22*s,140,cx+22*s,158],fill=(24,18,34));d.rectangle([cx-22*s,690,cx+22*s,706],fill=(24,18,34))
    d.polygon([(0,700),(W,700),(W,H),(0,H)],fill=(9,7,16))
    # taht basamakları
    d.polygon([(kx-120,700),(kx+120,700),(kx+150,740),(kx-150,740)],fill=(30,22,40))
    # altın ışık hüzmesi zeminde
    arr=np.array(im,np.float32);glow(arr,kx,705,70,GOLD,0.25)
    # yüzen altın tozu
    for x0,y0,r,ph,sp in EMB:
        glow(arr,(x0+12*math.sin(t*1.1+ph))%W,(y0-t*14*sp)%700,2.4,GOLD,0.4*(0.5+0.5*math.sin(t*3+ph)))
    im=Image.fromarray(np.clip(arr,0,255).astype(np.uint8))
    king(im,t,kx,430,1.25,ears=pr.get('ears',False))
    return im,1.0+0.06*p,kx,480
def preset_golden_river(t,p,pr):
    """Paktolos: altın kumlu nehir. Altın parıltılı akış, solda kumsal, kral/figür sağda değil ortada-solda."""
    img=sky(t,(380,170,46));img=river(img,t,300,640)
    # altın kum bankı + parıltılar
    for k2 in range(26):
        xx=40+k2*14+8*math.sin(t*1.7+k2);yy=655+(k2*37%60)
        glow(img,xx,yy,5+(k2%3)*2,GOLD,0.22*(0.5+0.5*math.sin(t*4+k2*1.3)))
    for k2 in range(18):
        glow(img,300+12*math.sin(t*2.6+k2),615+k2*14,9+k2*0.5,GOLD,0.12)
    im=Image.fromarray(np.clip(img,0,255).astype(np.uint8));d=ImageDraw.Draw(im)
    d.polygon([(0,H),(0,650),(70,634),(170,656),(250,720),(290,H)],fill=(58,42,20))
    d.polygon([(0,H),(0,668),(70,652),(150,676),(215,730),(250,H)],fill=(96,70,28))
    arr=np.array(im,np.float32)
    for k2 in range(40):  # kum tanecikleri (altın)
        glow(arr,10+(k2*53)%230,672+(k2*29)%90,1.6,GOLD,0.6*(0.5+0.5*math.sin(t*5+k2*0.9)))
    im=Image.fromarray(np.clip(arr,0,255).astype(np.uint8))
    if pr.get('king',True):king(im,t,pr.get('x',140),400,1.0)
    return im,1.0+0.05*p,230,480
PRESETS=dict(hall=preset_hall,golden_river=preset_golden_river,lantern_river=preset_lantern_river,figure_moon=preset_figure_moon,crowd=preset_crowd,ripples=preset_ripples,lantern_close=preset_lantern_close)
def scene(i,t):
    lt=t-SC[i][0];span=SC[i][1]-SC[i][0];p=min(1,lt/span)
    im,zoom,cx,cy=PRESETS[SCN[i]['preset']](t,p,SCN[i])
    img2=np.array(im,np.float32)
    for x,y,r,ph,sp in EMB:
        yy=(y-t*20*sp)%H;xx=x+12*math.sin(t*1.3+ph)
        glow(img2,xx,yy,2.2,GOLD,0.35*(0.5+0.5*math.sin(t*3+ph)))
    out=Image.fromarray(np.clip(img2,0,255).astype(np.uint8))
    cw,ch=W/zoom,H/zoom
    x0=min(max(cx-cw/2,0),W-cw);y0=min(max(cy-ch/2,0),H-ch)
    return out.crop((x0,y0,x0+cw,y0+ch)).resize((W,H),Image.BICUBIC)
def init(spec,mp3,align):
    global words,chunks,DUR,SC,SCN
    words=load_words(align);chunks=make_chunks(words,maxw=4,maxchars=24)
    DUR=audio_duration(mp3)+0.6
    SCN=spec['scenes'];SC=[]
    for i,sc in enumerate(SCN):
        a=0.0 if i==0 else words[min(sc['from_word'],len(words)-1)][1]
        b=DUR if i==len(SCN)-1 else words[min(SCN[i+1]['from_word'],len(words)-1)][1]
        SC.append((a,b))
VIG=np.clip(1-0.5*(((XX-W/2)/(W*0.75))**2+((YY-H/2)/(H*0.7))**2),0.35,1)[...,None]
rng=np.random.default_rng(1)
def frame(t):
    t=min(t,DUR-0.01)
    idx=[k for k,(a,b) in enumerate(SC) if a<=t<b][0]
    a=scene(idx,t)
    # crossfade 0.45s at start of scenes 1..
    s0=SC[idx][0]
    if idx>0 and t-s0<0.45:
        prev=scene(idx-1,t);m=(t-s0)/0.45
        a=Image.blend(prev,a,m)
    arr=np.array(a,np.float32)*VIG
    arr+=rng.normal(0,3.0,arr.shape[:2])[...,None]
    im=Image.fromarray(np.clip(arr,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6)).resize((1080,1920),Image.LANCZOS)
    return im
FS=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",64)
def captions(im,t):
    d=ImageDraw.Draw(im)
    for ch in chunks:
        ws=words[ch[0]][1];we=words[ch[-1]][2]
        if ws-0.05<=t<we+0.3:
            txt=[words[k][0] for k in ch];full=" ".join(txt)
            tw=d.textlength(full,font=FS);x=540-tw/2;y=1150
            for k,wd in zip(ch,txt):
                cur=words[k][1]-0.03<=t<words[k][2]+0.08
                cc=(255,200,87) if cur else (255,255,255)
                d.text((x+3,y+4),wd,font=FS,fill=(0,0,0),anchor='lm');d.text((x,y),wd,font=FS,fill=cc,anchor='lm')
                x+=d.textlength(wd+" ",font=FS)
            break
    return im
if __name__=="__main__":
    import argparse
    ap=argparse.ArgumentParser();ap.add_argument('spec');ap.add_argument('out');ap.add_argument('--audio');ap.add_argument('--align');ap.add_argument('--still')
    o=ap.parse_args();spec=json.load(open(o.spec))
    mp3=o.audio or spec['audio'];al=o.align or spec['align']
    init(spec,mp3,al)
    if o.still:
        for tt in map(float,o.still.split(',')):captions(frame(tt),tt).resize((540,960)).save(f'ember_still_{tt}.png')
        sys.exit()
    stdin,close=open_encoder(o.out,mp3,DUR)
    for i in range(int(DUR*30)):
        t=i/30;stdin.write(captions(frame(t),t).tobytes())
    close()
