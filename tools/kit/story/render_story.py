# render_story.py — Story (talesfromtheloft) 02 Kalın Kontur İngilizce şablonu: spec JSON + ses/hizalama -> 1080x1920 30fps MP4 — 30.11.2026
"""Kullanım: python3 render_story.py spec.json cikti.mp4 [--audio x.mp3 --align x.align.json] [--still all|i:t,i:t] [--work dizin]
spec.json: README.md'ye bak. Ses/hizalama spec içinde 'audio'/'align' alanıyla da verilebilir."""
import json,os,subprocess,sys,argparse,shutil
HERE=os.path.dirname(os.path.abspath(__file__))
ap=argparse.ArgumentParser();ap.add_argument('spec');ap.add_argument('out');ap.add_argument('--audio');ap.add_argument('--align');ap.add_argument('--still');ap.add_argument('--work',default=None)
o=ap.parse_args();spec=json.load(open(o.spec))
mp3=o.audio or spec['audio'];al=o.align or spec['align']
def load_words(path):
    a=json.load(open(path));c=a['characters'];S=a['character_start_times_seconds'];E=a['character_end_times_seconds']
    ws=[];cur='';st=pe=0
    for ch,x,y in zip(c,S,E):
        if ch.isspace():
            if cur:ws.append([cur,st,pe]);cur=''
        else:
            if not cur:st=x
            cur+=ch;pe=y
    if cur:ws.append([cur,st,pe])
    return ws
def dur(f):return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True,check=True).stdout.strip())
def resolve_from(ws,sc):
    """from_word (sıra) ya da from_phrase (metinde ilk geçen kelime dizisi) -> kelime sırası"""
    if 'from_phrase' in sc:
        norm=lambda s:''.join(ch for ch in s.lower() if ch.isalnum() or ch=="'")
        tk=[norm(x) for x in sc['from_phrase'].split()];wl=[norm(w[0]) for w in ws]
        for i in range(len(wl)-len(tk)+1):
            if wl[i:i+len(tk)]==tk:return i
        raise SystemExit('from_phrase bulunamadı: '+sc['from_phrase'])
    return sc['from_word']
words=load_words(al);D=round((dur(mp3)+spec.get('tail',0.5))*30)/30
sc=spec['scenes'];n=len(sc)
for i,s in enumerate(sc):
    a=0.0 if i==0 else words[min(resolve_from(words,s),len(words)-1)][1]-0.05
    b=D if i==n-1 else words[min(resolve_from(words,sc[i+1]),len(words)-1)][1]-0.05
    a=round(a*30)/30;b=round(b*30)/30
    s['_a']=a;s['d']=round(max(0.6,b-a),4)
    if s.get('pop',{}).get('phrase'):
        pw=resolve_from(words,{'from_phrase':s['pop']['phrase']});s['pop']['at']=max(0.1,round(words[pw][1]-a-0.15,2))
# kalan farkı son sahneye ekle (30 fps tam kare toplamı)
spec['cast']=spec.get('cast',{})
work=o.work or os.path.splitext(o.out)[0]+'_work';os.makedirs(work,exist_ok=True)
read=lambda f:open(os.path.join(HERE,f),encoding='utf-8').read()
cap=open(os.path.join(HERE,'..','caption_02.js'),encoding='utf-8').read() if os.path.exists(os.path.join(HERE,'..','caption_02.js')) else read('caption_02.js')
# kelime zamanlarını sahneler kendi içinde değil GLOBAL sürede kullanır; sahne süreleri ardışık olduğundan global = sahne başlarının toplamı. Ses zamanı ile sahne zamanı kaymasın diye sahne başlangıçları ses zamanına oturtulur (ilk sahne 0'dan).
cap=cap.replace('</'+'script>','<\\/'+'script>')
tim=[{'w':[[w,round(s,3),round(e,3)] for w,s,e in words]}]
html=f'''<!DOCTYPE html><html><head><meta charset="utf-8"><title>story</title>
<link rel="stylesheet" href="file://{HERE}/fonts.css">
<style>html,body{{margin:0;background:#000}}canvas{{display:block}}</style></head>
<body><canvas id="c" width="1080" height="1920"></canvas>
<script>const SPEC={json.dumps(spec,ensure_ascii=False)};</script>
<script>{read('story_engine.js')}</script>
<script>{read('story_scenes.js')}</script>
<script>const TIMDATA={json.dumps(tim,ensure_ascii=False)};setWordsG(TIMDATA[0].w);window.CAP_SCENES={json.dumps([i for i,x in enumerate(sc) if x.get('key')!='outro'])};</script>
<script>{cap}</script>
</body></html>'''
o.out=os.path.abspath(o.out);mp3=os.path.abspath(mp3);hp=os.path.abspath(os.path.join(work,'anim.html'));open(hp,'w',encoding='utf-8').write(html)
r=subprocess.run(['node',os.path.join(HERE,'render_story.js'),hp,mp3,o.out]+(['--still',o.still] if o.still else []),cwd=HERE,env=dict(os.environ,NODE_PATH=subprocess.run(['npm','root','-g'],capture_output=True,text=True).stdout.strip()))
sys.exit(r.returncode)
