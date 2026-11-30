# kit/tarih — Tarih (historyrewindhq) sepya/parşömen 2D video (30.11.2026)

`mitoloji/render_ember.py` (kit/render_ember.py, hızlandırılmış) çatalı; Mitoloji'nin gece/fener görünümünden farklı: açık parşömen zemin, kahverengi mürekkep, sepya silüetler. Sahneler: `map` (harita parşömeni, rota, iğne), `figures` (silüet: ruler/soldier/scholar/baker/scribe), `document` (belge + mühür), `timeline` (yıl etiketli zaman çizgisi), `stone` (üç bantlı taş), `skyline` (şehir silüeti, `fire`:true/false). Harita stilize, ölçeksizdir.

## Çalıştırma
```bash
python3.13 render_tarih.py spec.json cikti.mp4 [--audio x.mp3 --align x.align.json] [--still 2.0,8.0] [--bench]
```
Gerekli: python3.13 + numpy + Pillow, ffmpeg, DejaVu Serif. Çizim 540×960'ta (yalnızca etkilenen dikdörtgenler, tam ekran piksel hesabı yok), 1080×1920'ye büyütülür.

## spec.json
```json
{"audio":"t1.mp3","align":"t1.align.json","tail":0.5,"hook":"Satır 1|Satır 2|Satır 3",
 "scenes":[{"preset":"stone","from_phrase":"For about fourteen","year":"Ancient Egypt"},
  {"preset":"map","from_phrase":"Then, in","year":"1799","route":[[150,420],[300,360]],"pin":[300,360],"label":"Rashid"},
  {"preset":"figures","from_word":20,"figs":[{"kind":"scholar","x":270,"s":1.15}]},
  {"preset":"document","from_word":30,"title":"DECREE","seal":"A"},
  {"preset":"timeline","from_word":40,"marks":[{"year":"196 BC"},{"year":1799}]},
  {"preset":"skyline","from_word":50,"fire":true,"year":"1666"}]}
```
Koordinatlar yarı çözünürlük (540×960); kafa merkezi y≤625 (tam çözünürlükte ≤1250). Altyazı y=1150 (balon ≥2 kelime, 0,1 sn erken, vurgu 0,08 sn erken; geniş balonda font küçülür), kanca üstte ilk 2,6 sn.

## Test (30.11)
Sahte ve gerçek sesle tam render; kare başı ≈0,03–0,05 sn (Ember: ~0,13 sn). Veri/lisans yok (tamamı kodla çizilir; DejaVu fontları serbest lisans).

- (düzeltme 30.11.2026) Sahne geçişinde üst etiket (`year`) tek görünür: önceki etiket 0,25 sn'de söner, yenisi ondan sonra 0,25 sn'de belirir (etiket artık sahneden ayrı, `chip_full`).
