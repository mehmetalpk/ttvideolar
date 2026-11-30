#!/usr/bin/env python3
"""Paket klasörünü doğrular. Kullanım: validate.py paket/AAAA-AA-GG/<hesap>/   (içinde paket.json + mp4'ler)"""
import json,os,subprocess,sys
d=sys.argv[1].rstrip('/');here=os.path.dirname(os.path.abspath(__file__))
H=json.load(open(os.path.join(here,'hesaplar.json')))
m=json.load(open(os.path.join(d,'paket.json')));err=[]
hs=H.get(m.get('hesap'))
if not hs:sys.exit(f"bilinmeyen hesap: {m.get('hesap')}")
lo,hi=hs['sure_sn'];izinli=set((hs.get('saatler') or [])+(hs.get('test_saatleri_ilk14gun') or []))
if not m.get('hazir'):err.append('hazir:true değil')
for v in m['videolar']:
    f=os.path.join(d,v['dosya'])
    if not os.path.exists(f):err.append(f"{v['dosya']} yok");continue
    r=subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height,duration','-of','json',f],capture_output=True,text=True)
    s=json.loads(r.stdout)['streams'][0];dur=float(s['duration'])
    if (int(s['width']),int(s['height']))!=(1080,1920):err.append(f"{v['dosya']}: çözünürlük {s['width']}x{s['height']}")
    if not lo<=dur<=hi+1:err.append(f"{v['dosya']}: süre {dur:.1f} sn, kural {lo}-{hi}")
    if os.path.getsize(f)>8e6:err.append(f"{v['dosya']}: {os.path.getsize(f)/1e6:.1f} MB > 8 MB (lib/pack.py)")
    if izinli and v.get('saat') not in izinli:err.append(f"{v['dosya']}: saat {v.get('saat')} izinli değil {sorted(izinli)}")
    for k in ('tiktok_baslik','yt_baslik','metin'):
        if not v.get(k):err.append(f"{v['dosya']}: {k} boş")
    if not v.get('yapay_zeka',True):err.append(f"{v['dosya']}: yapay zeka etiketi kapalı olamaz")
print('HATA:\n- '+'\n- '.join(err) if err else 'TAMAM');sys.exit(1 if err else 0)
