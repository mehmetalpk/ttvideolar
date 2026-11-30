"""Ortak parçalar: zaman damgalarından kelimeler, altyazı öbekleri, ses zarfı, mux."""
import json,struct,subprocess,os

def load_words(align_path):
    al=json.load(open(align_path))
    c=al['characters'];S=al['character_start_times_seconds'];E=al['character_end_times_seconds']
    words=[];cur='';st=pe=0
    for ch,x,y in zip(c,S,E):
        if ch.isspace():
            if cur:words.append((cur,st,pe));cur=''
        else:
            if not cur:st=x
            cur+=ch;pe=y
    if cur:words.append((cur,st,pe))
    return words

def make_chunks(words,maxw=4,maxchars=26):
    """Altyazı öbekleri: en çok maxw kelime, cümle sonunda böl."""
    chunks=[];cur=[]
    for i,(w,_,_) in enumerate(words):
        cur.append(i)
        n=len(" ".join(words[k][0] for k in cur))
        if w[-1] in '.!?,' or len(cur)>=maxw or n>=maxchars:
            chunks.append(cur);cur=[]
    if cur:chunks.append(cur)
    return chunks

def load_envelope(mp3,tmp='/tmp/_env.raw'):
    subprocess.run(['ffmpeg','-v','error','-y','-i',mp3,'-ac','1','-ar','8000','-f','s16le',tmp],check=True)
    raw=open(tmp,'rb').read();n=len(raw)//2
    sam=struct.unpack('<%dh'%n,raw)
    def amp(t):
        i=int(t*8000);seg=sam[i:i+400]
        return (sum(abs(v) for v in seg)/max(1,len(seg)))/32768 if seg else 0
    return amp

def audio_duration(mp3):
    r=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',mp3],capture_output=True,text=True,check=True)
    return float(r.stdout.strip())

def open_encoder(out,mp3,dur,fps=30):
    """rgb24 1080x1920 ham kareleri stdin'den alır, sesi ekler; bitince out.tmp.mp4 -> out."""
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r',str(fps),'-i','-','-i',mp3,
        '-filter_complex','[1:a]apad=pad_dur=1[a]','-map','0:v','-map','[a]','-t',str(dur),'-c:v','libx264','-preset','veryfast','-crf','22',
        '-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart',out+'.tmp.mp4'],stdin=subprocess.PIPE)
    def close():
        p.stdin.close();p.wait()
        if p.returncode==0:os.rename(out+'.tmp.mp4',out)
        else:raise SystemExit('ffmpeg hata')
    return p.stdin,close
