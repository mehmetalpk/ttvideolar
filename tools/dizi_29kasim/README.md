# 29 Kas üretimi — Ev Sahibimin Çivi Yasağı P1–P3 (A hattı 10:30/11:30/15:30, Emrullah, özgün) + Halamın Yazlık Takvimi P1–P3 (B hattı 17:00/18:00/22:00 saatli, İrem, özgün)
Kurulum: dizi_28kasim/README ile aynı (s2 paketi + dizi_11kasim/mix.py + p23/p4x/p56/p78/tuv/s3/hoca/amca/d19/kar/t20/d21/cop/d23–d28 .js'leri /home/claude/work'e) + bu klasördeki d29.js. hdr.txt = 28'inki + d29.js. anim.html = hdr.txt + sahneler.
Outrolar (o.txt → tts2.py <dir> <voice> 1 o.txt outro → atempo 1.2 + silenceremove + −5 dB): Emrullah ea1 "Devamı bir saat sonra, on bir buçukta…" (3,07 sn → tail 3.3), ea2 "Final bugün üç buçukta…" (2,31 → 2.6), eof (1,15 → 1.5). İrem B: ib1 "Devamı bir saat sonra, on sekizde. Kaçırmamak için takip et." (3,15 → 3.4), ib2 "Final bugün akşam onda. Kaçırmamak için takip et." (2,35 → 2.6), iof (1,14 → 1.5).
Saatli outro sahnesi: devamiSaat(t,T,'PART 2 • 18:00 👀','1 SAAT SONRA',bg) / ('FİNAL • 22:00 👀','BUGÜN').
NOT: d29.js sabitleri Z_ önekli (BURAK vb. hoca.js ile çakışıyordu); kiz/kemal/burak fonksiyonlarını ezer. occ(si,w,k) = k. geçişin zamanı (yaz1).
build.sh <dir> <outrodir> <tail>. Kontak: node contact.js <anim> <pv> 0.8.
