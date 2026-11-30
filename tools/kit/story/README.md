# kit/story — Story (talesfromtheloft) 02 Kalın Kontur İngilizce şablonu (30.11.2026)

Redditsel serinin İngilizce hâli: `tools/stil/02_kalin_kontur.html` motoru, parametrik kadro/mekân/nesne; altyazı `../caption_02.js` (≥2 kelime/balon, balon 0,1 sn erken, vurgu 0,08 sn erken, büyüme yok). `tr_fix.js` gerekmez.

## Çalıştırma
```bash
# 1) ses (tts.py: tools/uretici_en/lib/tts.py) — her metin için BİR kez
python3 tools/uretici_en/lib/tts.py --voice <voice_id> --text-file metin.txt --out calisma/s1 --keyfile /yol/.el_key
# 2) video (node + playwright gerekir; NODE_PATH=$(npm root -g))
python3 render_story.py spec.json s1.mp4 [--audio x.mp3 --align x.align.json] [--still all|i:t,i:t] [--work dizin]
python3 tools/uretici_en/lib/pack.py s1.mp4 paket/AAAA-AA-GG/story/S1.mp4
```
Dosyalar: `render_story.py` (sürücü), `render_story.js` (kare→ffmpeg), `story_engine.js` (02 motoru), `story_scenes.js` (kadro/mekân/nesne/sahne), `fonts.css`+`fonts/` (Lilita One, Inter; OFL).

## spec.json
```json
{"handle":"@talesfromtheloft","part":1,"parts":3,"tail":2.0,
 "audio":"s1.mp3","align":"s1.align.json",
 "hook":[{"text":"SATIR 1"},{"text":"SATIR 2"},{"text":"SATIR 3","accent":true}],
 "cast":{"hero":{"skin":"#b9763f","hair":"#2b1a12","shirt":"#ff7a59","style":"curly|short|long|gray|bun","top2":"#fff0c8","glasses":true,"beard":true}},
 "scenes":[{"key":"a","from_phrase":"metinde ilk geçen ifade" (ya da "from_word":N),"bg":"home|kitchen|office|school|yard|street|hall|night",
   "chars":[{"who":"hero","emo":"neutral|happy|shock|angry|confused|smug|sad|worried","pose":"down|shock|point|hold","talk":false}],
   "prop":{"kind":"note|phone|cake|key|box|trophy|clock|envelope|bag|coin|dish|clipboard","x":540,"y":530,"s":1.0},
   "pop":{"text":"WAIT, WHAT?!","phrase":"patlama ifadesi"}},
  {"key":"outro","from_phrase":"Part two is next"}],
 "outro":[{"text":"PART 2","accent":true},{"text":"IS NEXT"},{"text":"follow so you don't miss it","size":54}]}
```
İlk sahne `hook`u gösterir; ilk karakter konuşur (ağız ses zamanına bağlı); 1 karakter r=165 (yüz y≈900), 2 karakter r=138 (yüz y≈940) → yüz güvenli bölgede. `tail`: sesten sonra eklenen sn (süreyi 60 sn altına düşürmemek için 2.0).

## Test (30.11)
Sahte ses/hizalama ile tam render + 01.12 örnek paketiyle 3 part; kare başı ≈0,033 sn (1080×1920, JPEG→x264). Kontak karelerinde yüzler y≤1450 çizgisinin üstünde; altyazı y≈1150; sağ 150 px'te yüz/yazı yok.
