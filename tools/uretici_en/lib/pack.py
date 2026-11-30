#!/usr/bin/env python3
"""MP4'ü ≤8 MB'a sıkıştırır. Kullanım: pack.py girdi.mp4 cikti.mp4"""
import subprocess,sys,os
src,dst=sys.argv[1:3]
for crf in (27,30,33,36):
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-c:v','libx264','-preset','slow','-crf',str(crf),'-maxrate','1600k','-bufsize','3200k','-pix_fmt','yuv420p','-c:a','aac','-b:a','96k','-movflags','+faststart',dst],check=True)
    mb=os.path.getsize(dst)/1e6;print(f'crf {crf}: {mb:.1f} MB')
    if mb<=8:break
else:sys.exit('8 MB altına inemedi')
