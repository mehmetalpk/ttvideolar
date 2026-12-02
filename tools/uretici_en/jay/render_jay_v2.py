# kit/jay/render_jay_v2.py — Jay Orbit HAREKET v2 (nefes, tepki durumları, canlı oyun ekranı, UI animasyonları, kamera) — 03.12.2026
#!/usr/bin/env python3
"""Streamer (Jay Orbit) piksel sanatı video, hareket v2. Kullanım:
  python3 jay/render_jay_v2.py spec.json cikti.mp4 [--audio x.mp3 --align x.align.json] [--still 1.0,4.0] [--chunks]
Eski spec'lerle geriye uyumlu (render_jay.py alanları aynen çalışır). Yeni alanlar README'de:
  mood   [[t|"kelime", "neutral|hype|shock|sad|win" (,tutma_sn)],...]  yoksa sözdeki anahtar kelimeden otomatik
  events [[t|"kelime", "shake|flash|zoom|win|lose|big"],...]            olay anları (sarsıntı, flaş, zoom, konfeti)
  Zaman alanlarında sayı (sn) yerine "kelime" ya da "kelime+0.4" yazılabilir (sesteki ilk geçtiği an; sesten sonra çözülür).
frame(t) deterministiktir (aynı t -> aynı kare), 30 fps, 270x480 piksel tuval -> 1080x1920."""
import json,math,sys,os,re,zlib,argparse
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib'))
if os.environ.get('JAY_LIB'):sys.path.append(os.environ['JAY_LIB'])      # lib/ (common.py) başka yerdeyse
for _p in ('../../tools/uretici_en/lib','../uretici_en/lib'):
    sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)),_p))
from common import *
from PIL import Image,ImageDraw,ImageFont
W,H=270,480
FB="/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
f8=ImageFont.truetype(FB,8);f10=ImageFont.truetype(FB,10);f14=ImageFont.truetype(FB,14)
def hexc(h):return tuple(int(h[i:i+2],16) for i in (1,3,5))
P=dict(wall=hexc('#2b2050'),wall2=hexc('#231a42'),desk=hexc('#7a4a2a'),desk2=hexc('#5e3a20'),mon=hexc('#12101c'),mon2=hexc('#2a2740'),
 sky1=hexc('#3a6fd8'),sky2=hexc('#6fa3ee'),sky3=hexc('#a9ccf7'),grass=hexc('#3fae5a'),grass2=hexc('#2e8a46'),stone=hexc('#9aa0b5'),stone2=hexc('#6d7388'),
 skin=hexc('#f2c39b'),skin2=hexc('#d99f78'),hair=hexc('#3a2418'),hood=hexc('#1fb5a6'),hood2=hexc('#178a7f'),head=hexc('#3a3a4a'),
 white=(255,255,255),yel=hexc('#ffd23f'),red=hexc('#ff3b4a'),pur=hexc('#9146ff'),dark=hexc('#0d0b14'),gray=hexc('#55526b'),chat=hexc('#1a1726'),
 green=hexc('#3dff7a'),blue=hexc('#6fc8ff'))
def R(d,x0,y0,x1,y1,c):
    x0,y0,x1,y1=int(x0),int(y0),int(x1),int(y1)
    if x1>x0 and y1>y0:d.rectangle([x0,y0,x1-1,y1-1],fill=c)
def T(d,xy,s,f,c,a='la'):d.text(xy,s,font=f,fill=c,anchor=a)
NAMECOL=[hexc('#ff7b7b'),hexc('#7bd0ff'),hexc('#9bff7b'),hexc('#ffd27b'),hexc('#d09bff')]
def clamp(x,a=0.0,b=1.0):return a if x<a else (b if x>b else x)
def eo(x):x=clamp(x);return 1-(1-x)**3            # ease-out
def eio(x):x=clamp(x);return x*x*(3-2*x)          # smoothstep
def lerp(a,b,k):return a+(b-a)*k
def rnd(t):                                         # deterministik "rastgele" -1..1 (python hash KULLANILMAZ)
    return math.sin(t*127.1)*0.5+math.sin(t*311.7+1.3)*0.5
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
BUBBLE_LEAD,HL_EARLY=0.1,0.08  # balon ilk kelimeden 0,1 sn önce tam boyda; vurgu 0,08 sn erken

# ---- piksel emote'lar (7x7): :fire: :heart: :skull: ----
_EM={'fire':["...r...","..rr.r.",".rrrrr.",".rryrr.","rryyyrr","rryyyrr",".rrrrr."],
 'heart':[".rr.rr.","rrrrrrr","rrrrrrr","rrrrrrr",".rrrrr.","..rrr..","...r..."],
 'skull':[".wwwww.","wwwwwww","wdwwwdw","wwwwwww",".wwdww.",".wwwww.",".w.w.w."]}
_EC={'r':P['red'],'y':P['yel'],'w':P['white'],'d':P['dark']}
def emote(d,x,y,name):
    for j,row in enumerate(_EM[name]):
        for i,c in enumerate(row):
            if c!='.':d.point((int(x)+i,int(y)+j),fill=_EC[c])
KW={'shock':{'0','zero','wow','what','boom','smashed','destroyed','wrecked','crashed','broke'},
    'hype':{'wild','finally','showed','exploded','yes','live','go','amazing','insane','new'},
    'sad':{'lost','quit','nobody','alone','cry','died','lose','sleep','empty'},
    'win':{'won','win','victory','beat','winner','champion'}}
HOLD={'neutral':9,'hype':2.0,'shock':1.8,'sad':2.4,'win':2.6}

class Jay:
    def __init__(s,spec,mp3,align):
        s.sp=spec;s.words=load_words(align);s.dur=audio_duration(mp3)+0.6
        a=load_envelope(mp3);s.e=[a(i/100) for i in range(int(s.dur*100)+60)]   # 100 Hz zarf tablosu (hızlı)
        s.chunks=merge_singles(s.words,make_chunks(s.words))
        s.norm=[re.sub(r"[^\w']",'',w.lower()) for w,_,_ in s.words]
        gw=spec.get('golive_word');s.t_live=None;s.t_press=None
        if gw:
            for w,a_,b in s.words:
                if w.strip('.,!?').lower()==gw.lower():s.t_live=a_;s.t_press=max(0,a_-0.24);break
        # zarf yumuşatma + vurgu tepeleri
        n=len(s.e);s.es=[sum(s.e[max(0,i-4):i+1])/len(s.e[max(0,i-4):i+1]) for i in range(n)]
        srt=sorted(s.es);thr=max(0.03,srt[int(len(srt)*0.80)]) if srt else 0.03
        s.peaks=[];last=-1
        for i in range(3,n-3):
            if s.es[i]>=thr and s.es[i]==max(s.es[i-6:i+7]) and i-last>=22:s.peaks.append(i/100);last=i
        s.sp_thr=0.012
        # zaman çözümü
        s.vote=spec.get('vote')
        vw=spec.get('vote_word')
        if s.vote:
            s.vote_t=s.rt(vw,0)-0.2 if vw else s.dur-spec.get('vote_last_sec',4.0)
            hl=spec.get('vote_hl',{});tot=s.dur-s.vote_t
            s.hlA=s.rt(hl['A'],s.vote_t) if 'A' in hl else s.vote_t+0.5
            s.hlB=s.rt(hl['B'],s.vote_t) if 'B' in hl else s.vote_t+tot*0.5
        else:s.vote_t=None
        s.views=[];base=0
        for tt,nn in spec.get('viewers',[[0,0]]):
            base=s.rt(tt,base);s.views.append((base,nn))
        s.views.sort()
        s.chat=[];base=0
        for tt,nm,tx in spec.get('chat',[]):
            base=s.rt(tt,base);s.chat.append((base,nm,tx))
        s.chat.sort(key=lambda x:x[0])
        s.events=[];base=0
        for tt,k in spec.get('events',[]):
            base=s.rt(tt,base);s.events.append((base,k))
        if s.t_live is not None:s.events+= [(s.t_live,'shake'),(s.t_live,'flash')]
        if s.vote_t is not None:s.events+=[(s.vote_t,'flash'),(s.vote_t,'zoom')]
        for k in range(1,len(s.views)):
            if s.views[k][0]>0.5:s.events.append((s.views[k][0],'zoom'))
        # mood çizelgesi
        s.moods=[];base=0
        if 'mood' in spec:
            for m in spec['mood']:
                base=s.rt(m[0],base);s.moods.append((base,m[1],m[2] if len(m)>2 else HOLD[m[1]]))
            s.auto_mood=False
        else:
            s.auto_mood=True;lastt=-9
            for i,(w,a_,b) in enumerate(s.words):
                for mo,ks in KW.items():
                    if s.norm[i] in ks and a_-lastt>=1.2:s.moods.append((a_,mo,HOLD[mo]));lastt=a_;break
        if s.chat:
            ft=s.chat[0][0]
            if not any(abs(m[0]-ft)<0.8 for m in s.moods):s.moods.append((ft,'hype',1.4))
        if not any(m[0]<0.4 for m in s.moods):s.moods.append((0.0,'shock',1.6))   # kanca: ilk sn tepki
        s.moods.sort(key=lambda x:x[0])
        k=0
        while k<len(s.moods)-1 and s.auto_mood is not None:                           # 6 sn'den uzun boşluğa 'hype' koy
            if s.moods[k+1][0]-s.moods[k][0]>6.0:s.moods.insert(k+1,(s.moods[k][0]+3.0,'hype',1.5))
            k+=1
        for t_,mo,hd in s.moods:                                                      # mood -> olay (sarsıntı)
            if mo in('shock','win'):s.events.append((t_,'shake'))
            if mo=='win':s.events.append((t_,'flash'))
        s.events.sort()
    # kelime -> zaman. x sayı ya da "kelime" / "kelime+0.4"
    def rt(s,x,after=0):
        if isinstance(x,(int,float)):return float(x)
        off=0.0;m=re.match(r"^(.*?)([+-]\d+(\.\d+)?)$",x)
        if m and m.group(1):x=m.group(1);off=float(m.group(2))
        key=re.sub(r"[^\w']",'',x.lower())
        for i,n in enumerate(s.norm):
            if n==key and s.words[i][1]>=after-0.001:return s.words[i][1]+off
        return after+off
    def A(s,t):i=int(clamp(t,0,1e4)*100);return s.es[min(i,len(s.es)-1)]
    def speaking(s,t):return s.A(t)>s.sp_thr
    def viewers(s,t):
        v=0
        for tt,n in s.views:
            if t>=tt:v=n
        return v
    def viewer_change(s,t):
        """(son değişimden beri sn, +1/-1) ya da None"""
        prev=0;r=None
        for tt,n in s.views:
            if t>=tt:
                if tt>0.05 and n!=prev:r=(t-tt,1 if n>prev else -1)
                prev=n
        return r
    def mood(s,t):
        cur=None
        for m in s.moods:
            if m[0]<=t:cur=m
        if cur is None:return 'neutral',0.0,0.0
        lt=t-cur[0];hd=cur[2]
        w=eo(lt/0.12)*(1-eio((lt-hd)/0.15))
        return (cur[1] if w>0.02 else 'neutral'),lt,clamp(w)
    def ev(s,t,kinds):
        """belirli türdeki en son olaydan beri geçen süre (yoksa 99)"""
        r=99.0
        for et,k in s.events:
            if k in kinds and et<=t:r=min(r,t-et)
        return r
    # ---------------- kamera ----------------
    FOC={'wide':(135,238,1.04,0.03),'cam':(78,170,1.3,0.04),'game':(150,150,1.12,0.03),'jay':(135,330,1.15,0.03)}
    def focus_sched(s):
        seq=['wide','cam','game','jay'];out=[(0.0,'wide')];t=5.0;i=1
        while t<s.dur:out.append((t,seq[i%4]));t+=5.0;i+=1
        if s.vote_t is not None:
            out=[o for o in out if o[0]<s.vote_t-0.6]+[(s.vote_t-0.1,'wide')]
        return out
    def cam(s,t):
        if not hasattr(s,'_fs'):s._fs=s.focus_sched()
        fs=s._fs;i=max(k for k,(a,_) in enumerate(fs) if a<=t+1e-9)
        def par(k,tt):
            a,nm=fs[k];cx,cy,z,dr=s.FOC[nm];return cx,cy,z+dr*max(0,tt-a)
        cx,cy,z=par(i,t)
        if i>0:
            bl=eio((t-fs[i][0])/0.3)
            if bl<1:
                px,py,pz=par(i-1,fs[i][0]);cx,cy,z=lerp(px,cx,bl),lerp(py,cy,bl),lerp(pz,z,bl)
        z*=1+0.15*(1-eo(t/0.3))                               # açılış zoom-punch 1.15 -> 1
        z+=0.07*max(0,1-s.ev(t,('zoom','win','lose','big'))/0.3)  # olay vurgu zoom'u
        sh=0.0
        for k,amp in (('shake',3.0),('win',3.5),('lose',4.0),('big',4.0)):
            e=s.ev(t,(k,));
            if e<0.25:sh=max(sh,amp*(1-e/0.25))
        ww,wh=W/z,H/z
        x0=cx-ww/2+sh*rnd(t*1.0+0.1);y0=cy-wh/2+sh*rnd(t*1.7+5)
        return clamp(x0,0,W-ww),clamp(y0,0,H-wh),ww,wh
    # ---------------- yüz ----------------
    def face(s,d,t,mo,lt,w,hx,hy,mouth,gz,sag):
        R(d,46,154+sag,74,176,P['hood']);R(d,44,174,76,178,P['hood2'])
        X=lambda x:x+hx;Y=lambda y:y+hy
        R(d,X(50),Y(138),X(70),Y(158),P['skin']);R(d,X(48),Y(134),X(72),Y(142),P['hair']);R(d,X(47),Y(138),X(51),Y(148),P['hair']);R(d,X(69),Y(138),X(73),Y(146),P['hair'])
        blink=(t%3.1)<0.12
        ex=1 if gz==1 else (-1 if gz==2 else 0)
        L,Rr=54+ex,63+ex
        if mo=='shock':
            for x in (53,62):R(d,X(x),Y(144),X(x+5),Y(151),P['white']);R(d,X(x+1+ex),Y(146),X(x+3+ex),Y(149),P['dark'])
            R(d,X(53),Y(141),X(58),Y(142),P['hair']);R(d,X(62),Y(141),X(67),Y(142),P['hair'])
            R(d,X(58),Y(152),X(62),Y(157),P['dark']);R(d,X(59),Y(155),X(61),Y(157),P['red'])
            R(d,78,128+int(t*6)%2,80,134+int(t*6)%2,P['yel']);R(d,78,136+int(t*6)%2,80,138+int(t*6)%2,P['yel'])      # "!"
        elif mo=='sad':
            R(d,X(L),Y(148),X(L+3),Y(150),P['dark']);R(d,X(Rr),Y(148),X(Rr+3),Y(150),P['dark'])
            R(d,X(53),Y(146),X(55),Y(147),P['hair']);R(d,X(55),Y(145),X(58),Y(146),P['hair']);R(d,X(65),Y(146),X(67),Y(147),P['hair']);R(d,X(62),Y(145),X(65),Y(146),P['hair'])
            R(d,X(58),Y(154),X(62),Y(155),P['dark']);R(d,X(57),Y(155),X(58),Y(156),P['dark']);R(d,X(62),Y(155),X(63),Y(156),P['dark'])
            ty=int(lt*10)%8;R(d,X(55),Y(151+ty),X(56),Y(153+ty),P['blue']);R(d,X(64),Y(151+(ty+4)%8),X(65),Y(153+(ty+4)%8),P['blue'])
        elif mo=='win':
            for x in (54,63):
                d.point((X(x),Y(148)),fill=P['dark']);d.point((X(x+1),Y(147)),fill=P['dark']);d.point((X(x+2),Y(148)),fill=P['dark']);d.point((X(x+1),Y(146)),fill=P['dark'])
            R(d,X(55),Y(151),X(65),Y(154),P['dark']);R(d,X(56),Y(151),X(64),Y(152),P['white']);R(d,X(58),Y(153),X(62),Y(155),P['red'])
            for k in range(4):                                                         # kıvılcım
                a=t*5+k*1.57;R(d,60+22*math.cos(a),156+22*math.sin(a)*0.8,60+22*math.cos(a)+2,156+22*math.sin(a)*0.8+2,P['yel'])
        else:
            hy_=-1 if mo=='hype' else 0
            R(d,X(L),Y(146+hy_),X(L+3),Y(149 if not blink else 147),P['dark']);R(d,X(Rr),Y(146+hy_),X(Rr+3),Y(149 if not blink else 147),P['dark'])
            if mo=='hype':R(d,X(53),Y(142),X(58),Y(143),P['hair']);R(d,X(62),Y(142),X(67),Y(143),P['hair'])
            m=mouth
            if mo=='hype':m=2
            if m==0:R(d,X(57),Y(152),X(63),Y(153),P['skin2'])
            elif m==1:R(d,X(57),Y(151),X(63),Y(154),P['dark'])
            else:R(d,X(56),Y(150),X(64),Y(156),P['dark']);R(d,X(58),Y(154),X(62),Y(156),P['red'])
        R(d,X(46),Y(140),X(48),Y(150),P['head']);R(d,X(72),Y(140),X(74),Y(150),P['head']);R(d,X(48),Y(136),X(72),Y(138),P['head'])
    # ---------------- oyun ekranı ----------------
    def game(s,d,t,sh_in):
        gx0,gx1=28,242
        for i,(y0,y1) in enumerate([(60,96),(96,124),(124,152)]):R(d,gx0,y0,gx1,y1,[P['sky1'],P['sky2'],P['sky3']][i])
        # bulutlar (bağımsız hareketli öğe 1,2)
        for k,(sp_,yy,wd) in enumerate(((7,92,22),(4,108,16),(9,70,18))):
            cxp=gx0+int((t*sp_+k*80)%(214+wd*2))-wd;c=hexc('#dbe9fb')
            R(d,max(gx0,cxp),yy,min(gx1,cxp+wd),yy+4,c);R(d,max(gx0,cxp+4),yy-3,min(gx1,cxp+wd-4),yy,c)
        # yavaş kayan dağlar (paralaks)
        off=int(t*3)
        for x in range(0,214,2):
            h=max(3,int(16+10*math.sin((x+off)/30.0)+6*math.sin((x+off)/11.0)));R(d,gx0+x,152-h,gx0+x+2,152,hexc('#7b8fc4'))
        R(d,gx0,152,gx1,190,P['grass']);R(d,gx0,170,gx1,190,P['grass2'])
        for k in range(9):                                                          # kayan çimen tutamları
            gxp=gx0+int((k*29-t*14)%214);R(d,gxp,184+(k%2)*2,gxp+3,186+(k%2)*2,hexc('#57c777'))
        # bat (3)
        bx=gx0+int((t*26)%300)-30;by=84+int(7*math.sin(t*3))
        if bx<gx1-6:
            fl=int(t*10)%2;R(d,bx+2,by+2,bx+6,by+5,P['dark']);R(d,bx,by+(0 if fl else 3),bx+3,by+2+(0 if fl else 3),P['dark']);R(d,bx+5,by+(0 if fl else 3),bx+8,by+2+(0 if fl else 3),P['dark'])
        # kale + hasar
        n=int(t/4.0);u=t-n*4.0
        imp=(u>=1.4)+n;hp=max(20,100-10*imp)
        lose=s.ev(t,('lose',))
        cx=170;ox=1 if (0<u-1.4<0.12 or 0<lose<0.2) else 0
        R(d,cx+ox,118,cx+44+ox,160,P['stone']);R(d,cx+ox,118,cx+44+ox,122,P['stone2'])
        for k in range(4):R(d,cx+2+k*11+ox,112,cx+8+k*11+ox,118,P['stone'])
        R(d,cx+16+ox,138,cx+28+ox,160,P['dark']);R(d,cx+6+ox,128,cx+10+ox,136,P['dark']);R(d,cx+34+ox,128,cx+38+ox,136,P['dark'])
        R(d,cx+20+ox,96,cx+22+ox,112,P['stone2'])
        fw=int(2*math.sin(t*8));R(d,cx+22+ox,96,cx+32+ox+fw,102,P['red'])           # dalgalanan bayrak
        if hp<=80:R(d,cx+8,124,cx+10,130,P['stone2']);R(d,cx+10,130,cx+12,134,P['stone2'])
        if hp<=60:R(d,cx+30,140,cx+32,146,P['stone2']);R(d,cx+26,146,cx+30,148,P['stone2']);R(d,cx+38,114,cx+44,118,P['sky3'])
        if hp<=40:
            for k in range(3):R(d,cx+14+k*5+int(2*math.sin(t*4+k)),104-int((t*14+k*7)%18),cx+17+k*5+int(2*math.sin(t*4+k)),107-int((t*14+k*7)%18),hexc('#4a4860'))   # duman
        R(d,cx,102,cx+44,105,P['dark']);R(d,cx+1,103,cx+1+int(42*hp/100),104,P['green'] if hp>50 else P['red'])   # HP çubuğu
        # okçu + ok (4)
        R(d,236,140,241,152,hexc('#6b3b1e'));R(d,236,136,241,141,P['skin'])
        if 0.6<=u<1.4:
            k=(u-0.6)/0.8;ax=236-k*(236-204);ay=150-k*22-30*k*(1-k)*1.0*-1
            ay=150-22*k-26*math.sin(math.pi*k)
            R(d,ax,ay,ax+5,ay+2,P['white']);R(d,ax,ay,ax+2,ay+2,P['yel'])
        if 1.4<=u<1.62:
            r=int((u-1.4)/0.22*9);R(d,cx+34-r,122-r,cx+44+r,132+r,P['white']) if r<4 else (R(d,cx+36-r//2,124-r//2,cx+42+r//2,130+r//2,P['yel']))
        # savaş döngüsü (4 sn): şövalyeler yürür, düşman gelir, vuruş
        lead=92+min(u,2.0)/2.0*100 if u<2.4 else 192-(u-2.4)/1.6*100
        facing=1 if u<2.4 else -1;walk=u<2.0 or u>=2.4;st=int(t*8)%2
        for k in range(3):
            kx=int(lead-k*12);by_=162-(st if walk else 0)
            R(d,kx,by_,kx+6,by_+6,P['stone2']);R(d,kx+1,by_+6,kx+5,by_+12,P['red'])
            R(d,kx+1,by_+12,kx+3,by_+14-(st if walk else 0),P['dark']);R(d,kx+3,by_+12,kx+5,by_+14-((1-st) if walk else 0),P['dark'])
            sy=by_+3-(3 if 2.0<=u<2.4 and int(u*20)%2 else 0)
            if facing==1:R(d,kx+6,sy,kx+9,sy+2,P['white'])
            else:R(d,kx-3,sy,kx,sy+2,P['white'])
        # düşman
        if u<2.0:ex=246-u/2.0*40;alive=True
        elif u<2.4:ex=206+(u-2.0)/0.4*16;alive=True
        else:ex=222;alive=False
        if alive and not(2.0<=u<2.4 and int(u*30)%2):
            hop=int(abs(math.sin(t*9))*3) if u<2.0 else 0
            R(d,ex,162-hop,ex+9,172-hop,P['pur']);R(d,ex+2,164-hop,ex+4,167-hop,P['white']);R(d,ex+5,164-hop,ex+7,167-hop,P['white']);R(d,ex+3,168-hop,ex+7,170-hop,P['dark'])
        if 2.4<=u<2.9:
            r=int((u-2.4)/0.5*14)
            for a in range(6):R(d,222+r*math.cos(a)-1,168+r*math.sin(a)*0.7-1,222+r*math.cos(a)+1,168+r*math.sin(a)*0.7+1,P['white'] if int(u*20)%2 else P['yel'])
        if 2.0<=u<2.25:                                                          # vuruş flaşı + saldırı efekti
            r=(u-2.0)/0.25
            if u<2.1:R(d,200,160,214,176,P['white'])
            for a in range(7):
                an=-1.2+a*0.4;R(d,206+22*r*math.cos(an)*0.6,166+26*r*math.sin(an)-1,206+22*r*math.cos(an)*0.6+3,166+26*r*math.sin(an)+2,P['yel'])
        # konfeti (win) / kırmızı flaş (lose)
        we=s.ev(t,('win',))
        if we<2.0:
            for k in range(34):
                px=gx0+(k*37+int(rnd(k*1.7)*40))%214;py=60+int((we*70+k*13)%130)
                R(d,px,py,px+2,py+2,[P['yel'],P['red'],P['green'],P['blue'],P['white']][k%5])
        if lose<0.22:
            for yy in range(60,190,4):R(d,gx0,yy,gx1,yy+2,hexc('#b02030') if int(lose*60)%2 else P['red'])
    # ---------------- kare ----------------
    def _cap(s,d,t):
        """altyazı balonu (kamera zoom'undan bağımsız çizilir: her zaman tam görünür)"""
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

    def frame(s,t,cap=True):
        sp=s.sp;im=Image.new('RGB',(W,H),P['wall']);d=ImageDraw.Draw(im);d.fontmode="1"
        mo,lt,w=s.mood(t)
        for y in range(0,310,20):R(d,0,y,W,y+10,P['wall2'])
        for i in range(0,W,18):
            yy=10+int(4*math.sin(i/18*1.2+t*2));on=((i//18)+int(t*3))%3!=0
            R(d,i,yy,i+4,yy+4,P['yel'] if on else hexc('#8a7a30'))
        R(d,0,12,W,13,hexc('#14102a'))
        # DAY balonu: t=0'da tam boy, ilk sn'de sönümlü zıplama
        bo=int(round(-9*math.exp(-t*3.2)*abs(math.cos(t*11)))) if t<1.3 else 0
        R(d,87,26+bo,183,46+bo,P['pur']);T(d,(135,36+bo),f"DAY {sp['day']} OF {sp.get('total',30)}",f10,P['white'],'mm')
        R(d,18,50,252,254,P['mon']);R(d,22,54,248,250,P['mon2']);R(d,26,58,244,246,P['dark'])
        R(d,118,254,152,268,P['gray']);R(d,96,266,174,274,P['mon'])
        s.game(d,t,None)
        T(d,(135,76),sp.get('game','PIXEL SIEGE'),f14,P['white'],'mm')
        # ---- facecam ----
        R(d,34,128,86,186,P['pur']);R(d,36,130,84,184,hexc('#3d2d6b'))
        a=s.A(t);m=0 if a<0.01 else (1 if a<0.05 else 2)
        sag=0;hx=0;hy=0
        br=int(round(0.5+0.5*math.sin(2*math.pi*0.8*t-1.0)))
        pk=[p for p in s.peaks if 0<=t-p<0.15]
        bounce=-(1+(1 if a>0.08 else 0)) if pk else 0
        lean=1 if a>0.04 else 0
        hy=br+bounce+lean
        jump=0
        if mo=='hype':hy-=int(abs(math.sin(2*math.pi*2.5*lt))*2*w+0.5)
        elif mo=='shock':hy-=int(2*w+0.5);hx=int(rnd(t*30)*1.2*w)
        elif mo=='sad':hy+=int(2*w+0.5);sag=int(2*w+0.5)
        elif mo=='win':
            jump=int(abs(math.sin(math.pi*lt/0.5))*6*w+0.5) if lt<1.5 else 0;hy-=jump//2
        gz=(int(t/1.4)*7+3)%5;gz=0 if gz<2 else (1 if gz<4 else 2)
        s.face(d,t,mo,lt,w,hx,hy,m,gz,sag)
        # ---- rozetler ----
        live=(s.t_live is not None and t>=s.t_live) or sp.get('live_from_start',False)
        if live:
            pl=0.5+0.5*math.sin(2*math.pi*1.25*t);c=tuple(int(lerp(a_,b_,pl)) for a_,b_ in zip(hexc('#b81f2e'),P['red']))
            R(d,32,64,66,76,c);R(d,32,64,66,65,P['white']) if pl>0.85 else None
            R(d,35,68,39,72,P['white'] if pl>0.35 else c);T(d,(54,70),"LIVE",f8,P['white'],'mm')
        else:R(d,32,64,80,76,P['gray']);T(d,(56,70),"OFFLINE",f8,P['white'],'mm')
        R(d,196,64,238,76,P['dark']);R(d,199,68,205,72,P['white'])
        vc=s.viewer_change(t);num=str(s.viewers(t));col=P['white'];k=1.0
        if vc and vc[0]<0.8:col=P['green'] if vc[1]>0 else P['red']
        if vc and vc[0]<0.2:k=1+0.3*(1-vc[0]/0.2)
        tw=int(d.textlength(num,font=f10))+2;pt=Image.new('RGBA',(tw,12),(0,0,0,0));pd=ImageDraw.Draw(pt);pd.fontmode="1";pd.text((1,6),num,font=f10,fill=col,anchor='lm')
        if k>1:pt=pt.resize((int(tw*k),int(12*k)),Image.NEAREST)
        im.paste(pt,(212,70-pt.size[1]//2),pt)
        # ---- sohbet ----
        R(d,28,192,242,246,P['chat']);R(d,28,192,242,202,hexc('#2d2840'));T(d,(34,197),"STREAM CHAT",f8,hexc('#bdb7d6'),'lm')
        past=[c for c in s.chat if t>=c[0]]
        if past:
            cp=Image.new('RGB',(214,44),P['chat']);cd=ImageDraw.Draw(cp);cd.fontmode="1"
            vis=past[-5:]
            for j,(tj,nm,tx) in enumerate(vis):
                hy_=s.mood(tj+0.01)[0] in('hype','win');dur_=0.12 if hy_ else 0.25
                shift=0.0
                for tk,_,_ in past:
                    if tk>tj:shift+=eo((t-tk)/(0.12 if s.mood(tk+0.01)[0] in('hype','win') else 0.25))
                y=34-shift*9+(1-eo((t-tj)/dur_))*10
                if y<-6 or y>44:continue
                x=6;cd.text((x,y),nm+":",font=f8,fill=NAMECOL[zlib.crc32(nm.encode())%5],anchor='lm');x+=cd.textlength(nm+": ",font=f8)
                for part in re.split(r"(:fire:|:heart:|:skull:)",tx[:34]):
                    if part in(':fire:',':heart:',':skull:'):emote(cd,x,y-3,part[1:-1]);x+=8
                    elif part:cd.text((x,y),part,font=f8,fill=P['white'],anchor='lm');x+=cd.textlength(part,font=f8)
            im.paste(cp,(28,203))
        elif s.t_press is None or t<s.t_press-0.4:
            if int(t*1.5)%2==0:T(d,(135,226),"no messages yet...",f8,hexc('#8a84a8'),'mm')
        if mo in('hype','win'):                                                   # hype'ta yükselen emote'lar
            for k in range(3):
                ph=((t*1.6+k*0.33)%1.0);ex_=60+k*70+int(6*math.sin(t*6+k));emote(d,ex_,240-ph*60,['fire','heart','fire'][k])
        if s.t_press is not None and t>=s.t_press-0.4 and not live:
            press=s.t_press<=t<s.t_live;by=218+(2 if press else 0)
            R(d,95,by-2,175,by+16,P['pur']);T(d,(135,by+7),"GO LIVE",f10,P['white'],'mm')
            cxp=150;cyp=by+12
            R(d,cxp,cyp,cxp+2,cyp+10,P['white']);R(d,cxp,cyp,cxp+7,cyp+2,P['white']);R(d,cxp+2,cyp+2,cxp+5,cyp+8,P['white'])
        # ---- oy kartı (zıplayarak gelir, A/B sırayla vurgulanır) ----
        if s.vote and t>=s.vote_t:
            vt=t-s.vote_t;k=vt/0.45
            off=int(190*(1-eo(k)))-(int(10*math.sin(math.pi*clamp((k-0.7)/0.3))) if 0.7<k<1 else 0) if k<1 else 0
            reg=im.crop((26,58,244,246));rd=ImageDraw.Draw(reg);rd.fontmode="1";ox,oy=-26,-58+off
            def RR(x0,y0,x1,y1,c):R(rd,x0+ox,y0+oy,x1+ox,y1+oy,c)
            def TT(xy,s_,f,c,a):T(rd,(xy[0]+ox,xy[1]+oy),s_,f,c,a)
            RR(30,84,240,244,hexc('#120e24'));RR(30,84,240,86,P['yel']);RR(30,242,240,244,P['yel'])
            TT((135,98),"YOU DECIDE",f14,P['yel'] if int(t*4)%2 else P['white'],'mm')
            for kk,(key,colr) in enumerate((('A',hexc('#2f6fed')),('B',hexc('#e0482f')))):
                act=(t>=s.hlA and t<s.hlB) if key=='A' else t>=s.hlB
                y0=112+kk*50;xo=3 if act else 0
                if act:RR(35,y0-3,236,y0+45,P['white'])
                RR(38+xo,y0,232+xo,y0+42,colr if act else tuple(int(c*0.55) for c in colr));RR(38+xo,y0,60+xo,y0+42,P['white']);TT((49+xo,y0+21),key,f14,colr,'mm')
                for j,l in enumerate(wrap(rd,s.vote[key],f8,164)[:3]):TT((66+xo,y0+8+j*11),l,f8,P['white'] if act else hexc('#c9c5de'),'lm')
            if int(t*2.5)%2==0:TT((135,237),"COMMENT A OR B",f8,P['white'],'mm')
            im.paste(reg,(26,58))
        # ---- masa + Jay ----
        R(d,0,334,W,H,P['desk']);R(d,0,334,W,340,P['desk2']);R(d,0,400,W,H,P['desk2'])
        R(d,70,322,200,334,hexc('#2a2740'))
        spk=s.speaking(t);pL=spk and int(t*9)%2==0;pR=spk and int(t*9+1)%3==0
        for kx in range(73,198,6):
            c=hexc('#5b5780')
            if (pL and 90<=kx<110) or (pR and 150<=kx<172):c=hexc('#cfcaf5')
            R(d,kx,325,kx+4,328,c);R(d,kx,329,kx+4,332,c)
        R(d,222,308,234,334,hexc('#1ec26b'));R(d,222,308,234,312,P['white']);R(d,226,316,230,326,P['yel'])
        R(d,30,314,46,334,P['white']);R(d,46,318,52,328,P['white']);R(d,34,316,42,320,hexc('#6b3b1e'))
        bd=int(round(0.5+0.5*math.sin(2*math.pi*0.8*t)))                               # nefes (≈0,8 Hz, 1 px)
        by0=bd-jump;hdy=int(round(0.5+0.5*math.sin(2*math.pi*0.8*t-0.8)))-jump+(1 if a>0.04 else 0)+(bounce if pk else 0)
        hdx=0;sg=0;arms='type'
        if mo=='hype':hdy-=int(abs(math.sin(2*math.pi*2.5*lt))*2*w+0.5)
        elif mo=='shock':hdy-=int(2*w+0.5);by0-=int(w+0.5);hdx=int(rnd(t*30)*w+0.5)
        elif mo=='sad':hdy+=int(3*w+0.5);sg=int(2*w+0.5)
        elif mo=='win':arms='up'
        if mo=='hype' and lt<0.9:arms='fist'
        if mo=='shock':arms='fist'
        # gövde
        R(d,86,420+by0+sg,184,H,P['hood']);R(d,100,396+by0+sg,170,424+by0+sg,P['hood']);R(d,96,400+by0+sg,174,412+by0+sg,P['hood2'])
        # kollar + eller
        hyl=324+(2 if pL else 0)+sg;hyr=324+(2 if pR else 0)+sg
        if arms=='up':
            sw=int(3*math.sin(t*14))
            d.line([(103,404+by0),(86,306+sw)],fill=P['hood'],width=11);d.line([(167,404+by0),(184,306-sw)],fill=P['hood'],width=11)
            R(d,80,292+sw,92,306+sw,P['skin']);R(d,178,292-sw,190,306-sw,P['skin'])
        else:
            R(d,97,hyl+8,110,406+by0+sg,P['hood']);R(d,100,hyl,108,hyl+8,P['skin'])
            if arms=='fist':d.line([(164,404+by0+sg),(176,344)],fill=P['hood'],width=11);R(d,171,332,183,346,P['skin']);R(d,171,332,183,335,P['skin2'])
            else:R(d,160,hyr+8,173,406+by0+sg,P['hood']);R(d,163,hyr,171,hyr+8,P['skin'])
        R(d,118,392+by0+sg,152,400+by0+sg+1,P['skin2'])
        R(d,110+hdx,350+hdy,160+hdx,402+hdy,P['hair']);R(d,106+hdx,372+hdy,114+hdx,392+hdy,P['skin']);R(d,156+hdx,372+hdy,164+hdx,392+hdy,P['skin'])
        R(d,116+hdx,346+hdy,154+hdx,356+hdy,hexc('#4a2e1d'));R(d,104+hdx,360+hdy,112+hdx,380+hdy,P['head']);R(d,158+hdx,360+hdy,166+hdx,380+hdy,P['head']);R(d,110+hdx,350+hdy,160+hdx,356+hdy,P['head'])
        if cap:s._cap(d,t)
        return im
    def render(s,t):
        """frame(t) + kamera (zoom/kaydırma/sarsıntı) + beyaz flaş -> 1080x1920 (deterministik)"""
        im=s.frame(t,cap=False);x0,y0,ww,wh=s.cam(t)
        out=im.resize((1080,1920),Image.NEAREST,box=(x0,y0,x0+ww,y0+wh))
        ov=Image.new('RGBA',(W,H),(0,0,0,0));od=ImageDraw.Draw(ov);od.fontmode="1";s._cap(od,t)
        out.paste(ov.resize((1080,1920),Image.NEAREST),(0,0),ov.resize((1080,1920),Image.NEAREST))
        fl=s.ev(t,('flash','win','big'))
        if fl<0.14:out=Image.blend(out,Image.new('RGB',(1080,1920),(255,255,255)),0.55*(1-fl/0.14))
        return out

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
        for tt in map(float,o.still.split(',')):J.render(tt).resize((540,960),Image.NEAREST).save(f'jay_still_{tt}.png')
        sys.exit()
    stdin,close=open_encoder(o.out,mp3,J.dur)
    for i in range(int(J.dur*30)):stdin.write(J.render(i/30).tobytes())
    close()
