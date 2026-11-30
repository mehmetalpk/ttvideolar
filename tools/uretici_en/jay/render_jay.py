# tools/uretici_en/jay/render_jay.py yaması — 30.11.2026 (yeniden yazıldı)
#!/usr/bin/env python3
"""Streamer (Jay Orbit) piksel sanatı video. Kullanım:
  python3 jay/render_jay.py ornekler/jay_gun1.json cikti.mp4 [--audio x.mp3 --align x.align.json] [--still 4.0,7.9]
Bölüm JSON alanları: bkz ornekler/jay_gun1.json ve README.md."""
import json,math,sys,os,argparse
sys.path.insert(0,os.path.join(os.path.dirname(__file__),'..','lib'))
from common import *
from PIL import Image,ImageDraw,ImageFont
W,H=270,480
FB="/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
f8=ImageFont.truetype(FB,8);f10=ImageFont.truetype(FB,10);f14=ImageFont.truetype(FB,14)
def hexc(h):return tuple(int(h[i:i+2],16) for i in (1,3,5))
P=dict(wall=hexc('#2b2050'),wall2=hexc('#231a42'),desk=hexc('#7a4a2a'),desk2=hexc('#5e3a20'),mon=hexc('#12101c'),mon2=hexc('#2a2740'),
 sky1=hexc('#3a6fd8'),sky2=hexc('#6fa3ee'),sky3=hexc('#a9ccf7'),grass=hexc('#3fae5a'),grass2=hexc('#2e8a46'),stone=hexc('#9aa0b5'),stone2=hexc('#6d7388'),
 skin=hexc('#f2c39b'),skin2=hexc('#d99f78'),hair=hexc('#3a2418'),hood=hexc('#1fb5a6'),hood2=hexc('#178a7f'),head=hexc('#3a3a4a'),
 white=(255,255,255),yel=hexc('#ffd23f'),red=hexc('#ff3b4a'),pur=hexc('#9146ff'),dark=hexc('#0d0b14'),gray=hexc('#55526b'),chat=hexc('#1a1726'))
def R(d,x0,y0,x1,y1,c):d.rectangle([x0,y0,x1-1,y1-1],fill=c)
def T(d,xy,s,f,c,a='la'):d.text(xy,s,font=f,fill=c,anchor=a)
NAMECOL=[hexc('#ff7b7b'),hexc('#7bd0ff'),hexc('#9bff7b'),hexc('#ffd27b'),hexc('#d09bff')]
def wrap(d,s,f,maxw):
    out=[];cur=''
    for w in s.split():
        t=(cur+' '+w).strip()
        if d.textlength(t,font=f)<=maxw:cur=t
        else:out.append(cur);cur=w
    if cur:out.append(cur)
    return out

def merge_singles(words,chunks,maxch=28):
    """Tek kelimelik balonları önceki (yoksa sonraki) balona kat; birleşen balon çok uzunsa (>=4 kelime) ikiye böl (her yarı >=2 kelime)."""
    ch=[list(c) for c in chunks];k=0
    while k<len(ch):
        if len(ch[k])==1 and len(ch)>1:
            if k>0:ch[k-1]+=ch[k];del ch[k]
            else:ch[1]=ch[0]+ch[1];del ch[0]
            continue
        k+=1
    out=[]
    for c in ch:
        if len(c)>=4 and len(" ".join(words[i][0] for i in c))>maxch:h=len(c)//2;out+=[c[:h],c[h:]]
        else:out.append(c)
    return out
BUBBLE_LEAD,HL_EARLY=0.1,0.08  # balon ilk kelimeden 0,1 sn önce tam boyda (büyüme animasyonu yok); vurgu 0,08 sn erken

class Jay:
    def __init__(s,spec,mp3,align):
        s.sp=spec;s.words=load_words(align);s.amp=load_envelope(mp3);s.dur=audio_duration(mp3)+0.6
        s.chunks=merge_singles(s.words,make_chunks(s.words))
        gw=spec.get('golive_word')
        s.t_live=None;s.t_press=None
        if gw:
            for w,a,b in s.words:
                if w.strip('.,!?').lower()==gw.lower():s.t_live=a;s.t_press=max(0,a-0.24);break
        s.vote=spec.get('vote');s.vote_t=s.dur-spec.get('vote_last_sec',4.0) if s.vote else None
    def viewers(s,t):
        v=0
        for tt,n in s.sp.get('viewers',[[0,0]]):
            if t>=tt:v=n
        return v
    def frame(s,t):
        sp=s.sp;im=Image.new('RGB',(W,H),P['wall']);d=ImageDraw.Draw(im);d.fontmode="1"
        for y in range(0,310,20):R(d,0,y,W,y+10,P['wall2'])
        for i in range(0,W,18):
            yy=10+int(4*math.sin(i/18*1.2));on=((i//18)+int(t*2))%3!=0
            R(d,i,yy,i+4,yy+4,P['yel'] if on else hexc('#8a7a30'))
        R(d,0,12,W,13,hexc('#14102a'))
        pop=min(1,t/0.25);bw=int(96*pop)
        if bw>4:
            R(d,135-bw//2,26,135+bw//2,46,P['pur'])
            if pop>=1:T(d,(135,36),f"DAY {sp['day']} OF {sp.get('total',30)}",f10,P['white'],'mm')
        R(d,18,50,252,254,P['mon']);R(d,22,54,248,250,P['mon2']);R(d,26,58,244,246,P['dark'])
        R(d,118,254,152,268,P['gray']);R(d,96,266,174,274,P['mon'])
        gx0,gx1=28,242
        for i,(y0,y1) in enumerate([(60,96),(96,124),(124,152)]):R(d,gx0,y0,gx1,y1,[P['sky1'],P['sky2'],P['sky3']][i])
        R(d,gx0,152,gx1,190,P['grass']);R(d,gx0,170,gx1,190,P['grass2'])
        for x in range(0,214,2):
            h=max(3,int(16+10*math.sin(x/30.0)+6*math.sin(x/11.0)));R(d,gx0+x,152-h,gx0+x+2,152,hexc('#7b8fc4'))
        cx=170
        R(d,cx,118,cx+44,160,P['stone']);R(d,cx,118,cx+44,122,P['stone2'])
        for k in range(4):R(d,cx+2+k*11,112,cx+8+k*11,118,P['stone'])
        R(d,cx+16,138,cx+28,160,P['dark']);R(d,cx+6,128,cx+10,136,P['dark']);R(d,cx+34,128,cx+38,136,P['dark'])
        R(d,cx+20,96,cx+22,112,P['stone2']);R(d,cx+22,96,cx+32,102,P['red'])
        bob=int(t*4)%2
        for kx in (64,92,120):
            R(d,kx,162-bob,kx+6,168-bob,P['stone2']);R(d,kx+1,168-bob,kx+5,174-bob,P['red'])
        T(d,(135,76),sp.get('game','PIXEL SIEGE'),f14,P['white'],'mm')
        # facecam
        R(d,34,128,86,186,P['pur']);R(d,36,130,84,184,hexc('#3d2d6b'))
        a=s.amp(t);m=0 if a<0.01 else (1 if a<0.05 else 2)
        R(d,46,154,74,176,P['hood']);R(d,50,138,70,158,P['skin']);R(d,48,134,72,142,P['hair']);R(d,47,138,51,148,P['hair']);R(d,69,138,73,146,P['hair'])
        blink=(t%3.1)<0.12
        R(d,54,146,57,149 if not blink else 147,P['dark']);R(d,63,146,66,149 if not blink else 147,P['dark'])
        if m==0:R(d,57,152,63,153,P['skin2'])
        elif m==1:R(d,57,151,63,154,P['dark'])
        else:R(d,56,150,64,156,P['dark']);R(d,58,154,62,156,P['red'])
        R(d,46,140,48,150,P['head']);R(d,72,140,74,150,P['head']);R(d,48,136,72,138,P['head'])
        live=(s.t_live is not None and t>=s.t_live) or sp.get('live_from_start',False)
        if live:R(d,32,64,66,76,P['red']);T(d,(49,70),"LIVE",f8,P['white'],'mm')
        else:R(d,32,64,80,76,P['gray']);T(d,(56,70),"OFFLINE",f8,P['white'],'mm')
        R(d,196,64,238,76,P['dark']);R(d,199,68,205,72,P['white']);T(d,(213,70),str(s.viewers(t)),f10,P['white'],'lm')
        # chat
        R(d,gx0,192,gx1,246,P['chat']);R(d,gx0,192,gx1,202,hexc('#2d2840'));T(d,(34,197),"STREAM CHAT",f8,hexc('#bdb7d6'),'lm')
        msgs=[m_ for m_ in sp.get('chat',[]) if t>=m_[0]][-4:]
        if msgs:
            for k,(tt,nm,tx) in enumerate(msgs):
                y=208+k*9;T(d,(34,y),nm+":",f8,NAMECOL[hash(nm)%5],'lm');T(d,(34+d.textlength(nm+": ",font=f8),y),tx[:26],f8,P['white'],'lm')
        elif s.t_press is None or t<s.t_press-0.4:
            if int(t*1.5)%2==0:T(d,(135,226),"no messages yet...",f8,hexc('#8a84a8'),'mm')
        if s.t_press is not None and t>=s.t_press-0.4 and not live:
            press=s.t_press<=t<s.t_live;by=218+(2 if press else 0)
            R(d,95,by-2,175,by+16,P['pur']);T(d,(135,by+7),"GO LIVE",f10,P['white'],'mm')
            cxp=150;cyp=by+12
            R(d,cxp,cyp,cxp+2,cyp+10,P['white']);R(d,cxp,cyp,cxp+7,cyp+2,P['white']);R(d,cxp+2,cyp+2,cxp+5,cyp+8,P['white'])
        # vote card
        if s.vote and t>=s.vote_t:
            R(d,30,84,240,244,hexc('#120e24'));R(d,30,84,240,86,P['yel']);R(d,30,242,240,244,P['yel'])
            T(d,(135,98),"YOU DECIDE",f14,P['yel'],'mm')
            for k,(key,colr) in enumerate((('A',hexc('#2f6fed')),('B',hexc('#e0482f')))):
                y0=112+k*50;R(d,38,y0,232,y0+42,colr);R(d,38,y0,60,y0+42,hexc('#ffffff'));T(d,(49,y0+21),key,f14,colr,'mm')
                for j,l in enumerate(wrap(d,s.vote[key],f8,164)[:3]):T(d,(66,y0+8+j*11),l,f8,P['white'],'lm')
            T(d,(135,237),"COMMENT A OR B",f8,P['white'],'mm')
        # desk + Jay
        R(d,0,334,W,H,P['desk']);R(d,0,334,W,340,P['desk2']);R(d,0,400,W,H,P['desk2'])
        R(d,70,322,200,334,hexc('#2a2740'))
        for kx in range(73,198,6):R(d,kx,325,kx+4,328,hexc('#5b5780'));R(d,kx,329,kx+4,332,hexc('#5b5780'))
        R(d,222,308,234,334,hexc('#1ec26b'));R(d,222,308,234,312,P['white']);R(d,226,316,230,326,P['yel'])
        R(d,30,314,46,334,P['white']);R(d,46,318,52,328,P['white']);R(d,34,316,42,320,hexc('#6b3b1e'))
        R(d,86,420,184,H,P['hood']);R(d,100,396,170,424,P['hood']);R(d,96,400,174,412,P['hood2'])
        R(d,110,350,160,402,P['hair']);R(d,106,372,114,392,P['skin']);R(d,156,372,164,392,P['skin'])
        R(d,116,346,154,356,hexc('#4a2e1d'));R(d,104,360,112,380,P['head']);R(d,158,360,166,380,P['head']);R(d,110,350,160,356,P['head'])
        R(d,118,392,152,400,P['skin2'])
        # altyazı
        if not (s.vote and t>=s.vote_t):
            for ch in s.chunks:
                ws=s.words[ch[0]][1];we=s.words[ch[-1]][2]
                if ws-BUBBLE_LEAD<=t<we+0.25:
                    txt=[s.words[k][0] for k in ch];full=" ".join(txt);tw=d.textlength(full,font=f14);x=135-tw/2;y=292
                    R(d,int(x)-4,y-8,int(x+tw)+4,y+10,(0,0,0))
                    for k,wd in zip(ch,txt):
                        cur=s.words[k][1]-HL_EARLY<=t<s.words[k][2]+0.06
                        d.text((x,y),wd,font=f14,fill=P['yel'] if cur else P['white'],anchor='lm');x+=d.textlength(wd+" ",font=f14)
                    break
        return im

if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument('spec');ap.add_argument('out')
    ap.add_argument('--audio');ap.add_argument('--align');ap.add_argument('--still');ap.add_argument('--chunks',action='store_true')
    o=ap.parse_args();spec=json.load(open(o.spec))
    mp3=o.audio or spec['audio'];al=o.align or spec['align']
    J=Jay(spec,mp3,al)
    if o.chunks:
        for c in J.chunks:print(round(J.words[c[0]][1],2),' '.join(J.words[i][0] for i in c))
        print('tek kelimelik balon:',sum(len(c)<2 for c in J.chunks));sys.exit()
    if o.still:
        for tt in map(float,o.still.split(',')):J.frame(tt).resize((540,960),Image.NEAREST).save(f'jay_still_{tt}.png')
        sys.exit()
    stdin,close=open_encoder(o.out,mp3,J.dur)
    for i in range(int(J.dur*30)):stdin.write(J.frame(i/30).resize((1080,1920),Image.NEAREST).tobytes())
    close()
