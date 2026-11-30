#!/usr/bin/env python3
"""ElevenLabs eleven_v4 with-timestamps. Anahtar: ELEVENLABS_API_KEY ortam değişkeni ya da --keyfile. ASLA yazdırma/commit etme.
Kullanım: tts.py --voice ID --text "..." --out klasör/ad   -> ad.mp3 + ad.align.json
"""
import argparse,json,base64,os,sys,time,urllib.request,urllib.error
a=argparse.ArgumentParser()
a.add_argument('--voice',required=True);a.add_argument('--text');a.add_argument('--text-file')
a.add_argument('--out',required=True);a.add_argument('--keyfile',default='/home/claude/work/.el_key')
a.add_argument('--model',default='eleven_v4')
o=a.parse_args()
text=o.text or open(o.text_file,encoding='utf-8').read().strip()
key=os.environ.get('ELEVENLABS_API_KEY') or (open(o.keyfile).read().strip() if os.path.exists(o.keyfile) else None)
if not key:sys.exit('API anahtarı yok (ELEVENLABS_API_KEY).')
url=f"https://api.elevenlabs.io/v1/text-to-speech/{o.voice}/with-timestamps?output_format=mp3_44100_128"
for deneme in range(6):
    req=urllib.request.Request(url,data=json.dumps({"text":text,"model_id":o.model}).encode(),headers={"xi-api-key":key,"Content-Type":"application/json"})
    try:
        r=json.load(urllib.request.urlopen(req,timeout=180));break
    except urllib.error.HTTPError as e:
        if e.code==429 and deneme<5:time.sleep(20);continue
        sys.exit(f'ElevenLabs HTTP {e.code}')
os.makedirs(os.path.dirname(o.out) or '.',exist_ok=True)
open(o.out+'.mp3','wb').write(base64.b64decode(r['audio_base64']))
json.dump(r['alignment'],open(o.out+'.align.json','w'))
print('ok',o.out)
