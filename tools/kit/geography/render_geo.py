# render_geo.py — Geography (geoshortsdaily) düz vektör harita animasyonu (Natural Earth, Mercator; PIL+numpy): zoom, vurgu, rota, etiket, sayaç — 30.11.2026 (düzeltme 30.11.2026)
"""Kullanım: python3 render_geo.py spec.json cikti.mp4 [--audio x.mp3 --align x.align.json] [--still 2.0,8.0] [--bench]
spec: {"audio","align","hook":"satır1|satır2","scenes":[{"from_word":0,"view":{"from":[lon,lat,px_per_deg],"to":[lon,lat,px_per_deg]},"highlight":["Russia"],
 "points":[{"name":"Lake Baikal","ll":[108,53.5],"at":0.5}],"route":[[lon,lat],...],"lakes":["Lake Baikal"],"counter":{"to":1642,"unit":" m","label":"maximum depth","at":0.5,"dur":1.8},"stat":{"big":"20%","small":"...","at":0.5}}]}
Görünümün merkezi ekranda (500,880) noktasına oturur (güvenli bölge). Veri: data/ (Natural Earth, kamu malı)."""
import json,math,subprocess,sys,os,time,random
import numpy as np
from PIL import Image,ImageDraw,ImageFont
HERE=os.path.dirname(os.path.abspath(__file__))
W,H=1080,1920;CX,CY=500,880
SEA=(18,52,86);LAND=(236,240,230);EDGE=(120,140,150);HI=(255,99,71);LAKE=(120,190,230);INK=(15,30,50);YEL=(255,214,64);GRAT=(34,70,110)
FD='/usr/share/fonts/truetype/dejavu/'
FC={}
def font(sz,b=True):
    k=(sz,b)
    if k not in FC:FC[k]=ImageFont.truetype(FD+('DejaVuSans-Bold.ttf' if b else 'DejaVuSans.ttf'),sz)
    return FC[k]
def merc(lat):return math.degrees(math.log(math.tan(math.pi/4+math.radians(max(-85,min(85,lat)))/2)))
def load(path):
    g=json.load(open(path));out={}
    for f in g['features']:
        polys=[];geo=f['geometry']
        P=geo['coordinates'] if geo['type']=='MultiPolygon' else [geo['coordinates']]
        for poly in P:
            ring=np.array(poly[0],np.float64)
            if len(ring)<3:continue
            polys.append((ring[:,0],np.array([merc(v) for v in ring[:,1]]),(ring[:,0].min(),ring[:,0].max(),merc(ring[:,1].min()),merc(ring[:,1].max()))))
        out.setdefault(f['properties']['name'],[]).extend(polys)
    return out
WORDS=[];DUR=0.0;SC=[];SCN=[];SPEC={};C110=C50=LAKES=None;CH=[]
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
def ease(u):u=max(0,min(1,u));return u*u*(3-2*u)
def seg(t,a,b):return max(0.0,min(1.0,(t-a)/(b-a)))
def view_at(v,u):
    a,b=v['from'],v.get('to',v['from']);u=ease(u)
    return (a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u,math.exp(math.log(a[2])+(math.log(b[2])-math.log(a[2]))*u))
def project(lon,lat,view):
    lo,la,s=view;return CX+(lon-lo)*s,CY-(merc(lat)-merc(la))*s
def draw_polys(d,polys,view,fill,outline,width=2,CX=CX,CY=CY,W=W,H=H,minpx=1.5):
    lo,la,s=view;mc=merc(la);xl,xr=lo-(CX+50)/s,lo+(W-CX+50)/s;yb,yt=mc-(H-CY+50)/s,mc+(CY+50)/s
    for X,Y,(x0,x1,y0,y1) in polys:
        if x1<xl or x0>xr or y1<yb or y0>yt:continue
        pts=list(zip((CX+(X-lo)*s).tolist(),(CY-(Y-mc)*s).tolist()))
        if (x1-x0)*s<minpx and (y1-y0)*s<minpx:continue
        d.polygon(pts,fill=fill,outline=outline,width=width)
def find(name,detail):
    return (C50 if detail and name in C50 else C110).get(name,[])
def scene_img(sc,t,p):
    v=view_at(sc['view'],seg(t,0.0,sc.get('zoom_t',3.0)));im=Image.new('RGB',(W,H),SEA);d=ImageDraw.Draw(im)
    lo,la,s=v
    step=30 if s<6 else (10 if s<30 else (2 if s<300 else 0.5))
    g=-180.0
    while g<=180:
        x=CX+(g-lo)*s
        if 0<=x<=W:d.line([(x,0),(x,H)],fill=GRAT,width=1)
        g+=step
    detail=s>=8
    hi=set(sc.get('highlight',[]));
    for nm,polys in C110.items():
        if nm in hi:continue
        if detail and nm in C50:continue
        draw_polys(d,polys,v,LAND,EDGE)
    if detail:
        for nm,polys in C50.items():
            if nm in hi or nm=='Vatican':continue   # NE 50m Vatican çokgeni kaba/kaymış: yalnızca açıkça istenirse çizilir
            draw_polys(d,polys,v,LAND,EDGE)
    hu=ease(seg(t,0.2,0.9)) if sc.get('hl_fade') else 1.0
    col=tuple(int(LAND[k]*(1-hu)+HI[k]*hu) for k in range(3))
    for nm in hi:draw_polys(d,find(nm,detail),v,col,(150,50,40),3)
    for nm in sc.get('lakes',[]):draw_polys(d,LAKES.get(nm,[]),v,LAKE,(60,120,170),2)
    route=sc.get('route',[])
    if len(route)>1:
        tot=ease(seg(t,sc.get('route_at',0.6),sc.get('route_at',0.6)+sc.get('route_t',2.0)))*(len(route)-1)
        pts=[project(a,b,v) for a,b in route]
        for i in range(len(pts)-1):
            f=max(0,min(1,tot-i))
            if f<=0:break
            (x0,y0),(x1,y1)=pts[i],pts[i+1];n=max(1,int(math.hypot(x1-x0,y1-y0)/26))
            for k in range(int(n*f)):
                xx,yy=x0+(x1-x0)*k/n,y0+(y1-y0)*k/n;d.ellipse([xx-7,yy-7,xx+7,yy+7],fill=YEL,outline=INK,width=2)
    for pt in sc.get('points',[]):
        u=ease(seg(t,pt.get('at',0.5),pt.get('at',0.5)+0.4))
        if u<=0:continue
        x,y=project(pt['ll'][0],pt['ll'][1],v);r=22*u+4*math.sin(t*5)*u
        d.ellipse([x-r*1.7,y-r*1.7,x+r*1.7,y+r*1.7],outline=YEL,width=4);d.ellipse([x-r,y-r,x+r,y+r],fill=HI,outline=(255,255,255),width=4)
        if pt.get('name'):
            tw=font(44).getlength(pt['name']);ox=min(max(x,tw/2+30),W-160-tw/2);d.rounded_rectangle([ox-tw/2-18,y+r+14,ox+tw/2+18,y+r+78],14,fill=INK);d.text((ox,y+r+46),pt['name'],font=font(44),fill=(255,255,255),anchor='mm')
    # HUD: sayaç / istatistik kartı (hook bölgesi y≈300-720)
    c=sc.get('counter')
    if c:
        u=ease(seg(t,c.get('at',0.5),c.get('at',0.5)+0.35))
        if u>0:
            val=c['to']*ease(seg(t,c.get('at',0.5)+0.2,c.get('at',0.5)+0.2+c.get('dur',1.8)))
            s_=f"{val:,.0f}{c.get('unit','')}"
            card(d,s_,c.get('label',''),u)
    st=sc.get('stat')
    if st:
        u=ease(seg(t,st.get('at',0.5),st.get('at',0.5)+0.35))
        if u>0:card(d,st['big'],st.get('small',''),u)
    if sc.get('inset'):draw_inset(im,d,sc['inset'],t,v)
    return im
def draw_inset(im,d,ins,t,v):
    """Küçük yerler (Vatikan, Nauru...) için dairesel büyüteç. ins: {name, ll:[lon,lat], scale (px/derece, ör. 3000), city:{name,ll,dx,dy}, cx,cy,r, at}
    Daire y<1150 üstünde, sağ 150 px ve alt 450 px dışında kalır (varsayılan merkez (540,610), r=220). Ana harita normal ölçekte kalır."""
    u=ease(seg(t,ins.get('at',0.8),ins.get('at',0.8)+0.45))
    if u<=0:return
    R0=ins.get('r',220);cx,cy=ins.get('cx',540),ins.get('cy',610);R=int(R0*u)
    if R<8:return
    ll=ins['ll'];sc=ins.get('scale',3000);iv=tuple(ins.get('view',[ll[0],ll[1],sc]))[:3]
    if len(iv)==2:iv=(iv[0],iv[1],sc)
    # ana haritadaki yere işaret çizgisi
    mx,my=project(ll[0],ll[1],v);d.line([(mx,my),(cx,cy+R)],fill=YEL,width=6)
    S=2*R0;loc=Image.new('RGB',(S,S),SEA);ld=ImageDraw.Draw(loc);kw=dict(CX=R0,CY=R0,W=S,H=S,minpx=0)
    for nm,polys in C110.items():
        if nm in C50:continue
        draw_polys(ld,polys,iv,LAND,EDGE,**kw)
    for nm,polys in C50.items():
        if nm==ins.get('name_poly',ins.get('name')):continue
        if nm=='Vatican' and ins.get('name_poly',ins.get('name'))!='Vatican':continue
        draw_polys(ld,polys,iv,LAND,EDGE,**kw)
    for nm in ins.get('lakes',[]):draw_polys(ld,LAKES.get(nm,[]),iv,LAKE,(60,120,170),2,**kw)
    pn=ins.get('name_poly',ins.get('name'))
    if pn!='Vatican':draw_polys(ld,find(pn,True),iv,HI,(150,50,40),3,**kw)   # NE Vatican çokgeni kaymış: yalnızca işaret
    px,py=R0+(ll[0]-iv[0])*iv[2],R0-(merc(ll[1])-merc(iv[1]))*iv[2]
    ld.ellipse([px-34,py-34,px+34,py+34],outline=YEL,width=6);ld.ellipse([px-12,py-12,px+12,py+12],fill=HI,outline=(255,255,255),width=3)
    c=ins.get('city')
    if c:
        qx,qy=R0+(c['ll'][0]-iv[0])*iv[2],R0-(merc(c['ll'][1])-merc(iv[1]))*iv[2]
        ld.ellipse([qx-13,qy-13,qx+13,qy+13],fill=INK,outline=(255,255,255),width=4)
        tw=font(42).getlength(c['name']);lx=min(max(qx+c.get('dx',0),tw/2+40),S-tw/2-40);ly=qy+c.get('dy',-50)
        ld.rounded_rectangle([lx-tw/2-14,ly-28,lx+tw/2+14,ly+28],12,fill=INK);ld.text((lx,ly),c['name'],font=font(42),fill=(255,255,255),anchor='mm')
    if ins.get('name'):
        tw=font(44).getlength(ins['name']);ld.rounded_rectangle([R0-tw/2-18,52,R0+tw/2+18,110],14,fill=INK);ld.text((R0,81),ins['name'],font=font(44),fill=YEL,anchor='mm')
    loc=loc.resize((2*R,2*R),Image.LANCZOS) if R!=R0 else loc
    m=Image.new('L',(8*R,8*R),0);ImageDraw.Draw(m).ellipse([0,0,8*R-1,8*R-1],fill=255);m=m.resize((2*R,2*R),Image.LANCZOS)
    d.ellipse([cx-R-10,cy-R-10,cx+R+10,cy+R+10],fill=INK)
    im.paste(loc,(int(cx-R),int(cy-R)),m)
    d.ellipse([cx-R,cy-R,cx+R,cy+R],outline=YEL,width=8)
def card(d,big,small,u):
    cy=470;h=int(250*u);d.rounded_rectangle([90,cy-h/2,990,cy+h/2],36,fill=INK,outline=YEL,width=6)
    if u>0.8:
        d.text((540,cy-28),big,font=font(130),fill=YEL,anchor='mm')
        d.text((540,cy+80),small,font=font(40,False),fill=(255,255,255),anchor='mm')
def make_balloons(maxw=4,maxch=26):
    G=[];cur=[]
    for i,(w,_,_) in enumerate(WORDS):
        cur.append(i)
        if w[-1] in '.!?' or len(cur)>=maxw or len(' '.join(WORDS[k][0] for k in cur))>=maxch:G.append(cur);cur=[]
    if cur:G.append(cur)
    k=0
    while k<len(G):
        if len(G[k])==1 and len(G)>1:
            if k>0:G[k-1]+=G[k];del G[k]
            else:G[1]=G[0]+G[1];del G[0]
            continue
        k+=1
    return G
def overlay(im,t):
    d=ImageDraw.Draw(im,'RGBA')
    h=SPEC.get('hook')
    if h and t<2.6:
        a=1.0 if t<2.2 else 1-(t-2.2)/0.4;lines=h.split('|');f=font(76);y0=480-len(lines)*50
        wm=max(d.textlength(l,font=f) for l in lines)+80
        d.rounded_rectangle([540-wm/2,y0-40,540+wm/2,y0+len(lines)*100+10],26,fill=INK+(int(235*a),),outline=YEL+(int(255*a),),width=5)
        for k,l in enumerate(lines):d.text((540,y0+50+k*100),l,font=f,fill=(255,255,255,int(255*a)),anchor='mm')
    f=font(60)
    for gi,g in enumerate(CH):
        ws=WORDS[g[0]][1]-0.1;nxt=WORDS[CH[gi+1][0]][1]-0.1 if gi+1<len(CH) else 1e9;we=min(nxt,WORDS[g[-1]][2]+0.4)
        if ws<=t<we:
            txs=[WORDS[k][0] for k in g];full=' '.join(txs);fs_=60
            while d.textlength(full,font=font(fs_))>900 and fs_>34:fs_-=2
            f=font(fs_);tw=d.textlength(full,font=f)
            d.rounded_rectangle([540-tw/2-34,1150-52,540+tw/2+34,1150+52],26,fill=INK+(235,))
            x=540-tw/2
            for k,wd in zip(g,txs):
                cur=WORDS[k][1]-0.08<=t<WORDS[k][2];d.text((x,1150),wd,font=f,fill=YEL if cur else (255,255,255),anchor='lm');x+=d.textlength(wd+' ',font=f)
            break
    d.text((540,120),SPEC.get('handle','@geoshortsdaily'),font=font(38),fill=(255,255,255,170),anchor='mm')
    return im.convert('RGB') if im.mode!='RGB' else im
def init(spec,mp3,align):
    global WORDS,DUR,SC,SCN,SPEC,C110,C50,LAKES,CH
    SPEC=spec;WORDS=load_words(align);DUR=round((audio_dur(mp3)+spec.get('tail',0.5))*30)/30
    C110=load(os.path.join(HERE,'data','ne_110m_countries.geojson'));C50=load(os.path.join(HERE,'data','ne_50m_countries.geojson'));LAKES=load(os.path.join(HERE,'data','ne_50m_lakes.geojson'))
    SCN=spec['scenes'];SC=[]
    for i,sc in enumerate(SCN):
        a=0.0 if i==0 else WORDS[min(resolve_from(WORDS,sc),len(WORDS)-1)][1]
        b=DUR if i==len(SCN)-1 else WORDS[min(resolve_from(WORDS,SCN[i+1]),len(WORDS)-1)][1]
        SC.append((a,b))
    CH=make_balloons()
def frame(t):
    t=min(t,DUR-0.01);i=[k for k,(a,b) in enumerate(SC) if a<=t<b][0];a,b=SC[i]
    return overlay(scene_img(SCN[i],t-a,(t-a)/(b-a)),t)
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
