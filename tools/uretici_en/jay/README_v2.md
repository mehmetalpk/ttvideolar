# Jay Orbit — render_jay_v2.py (HAREKET v2 örneği, 03.12.2026)

**Durum: ONAY BEKLİYOR.** Günlük pakete bağlanmadı. `ttvideolar`'a yazma yetkisi yok; onaylanırsa alıcı hesap `render_jay_v2.py`'yi
`tools/uretici_en/jay/` altına işler (`../lib/common.py` orada zaten var; başka yerdeyse `JAY_LIB=<lib yolu>` ortam değişkeni).

Önizleme: `onizleme/streamer_hareket_v2.mp4` (17,5 sn, 2,2 MB) ve `onizleme/streamer_hareket_v2_kareler.png` (kanca 0/0,1/0,3 sn, 1/2/4/8 sn, oy kartı).
Ses: gerçek ElevenLabs sesi (Lukas, tek istek), altyazı/ağız/klavye ritmi bu sesin zarfından ve zaman damgalarından gelir.
Kanca (örnek metin): "I streamed 30 days with 0 viewers. Today, one person finally showed up! Then chat went wild, and a boss smashed my castle! I almost quit, but I fought back, and I won! Now you decide. Should I go all in, or quit?"

## Kullanım
`python3 render_jay_v2.py spec.json cikti.mp4 [--audio x.mp3 --align x.align.json] [--still 1.0,4.0] [--chunks]` — v1 seçenekleri aynen.
Eski spec'ler (`jay_gun1*.json`) değişmeden çalışır; `mood` yoksa sözdeki anahtar kelimelerden otomatik tetiklenir.
`frame(t)` deterministiktir (aynı t → aynı kare; v1'deki `hash()` rastgeleliği `crc32` ile giderildi); 30 fps, 270×480 → 1080×1920, palet/piksel stili aynı.
`Jay.render(t)` = kare + kamera + flaş (nihai 1080×1920); `Jay.frame(t)` = kamerasız 270×480.

## Yeni spec alanları
- `mood`: `[[zaman,"neutral|hype|shock|sad|win"(,tutma_sn)], ...]`. `zaman` saniye **ya da** sesteki kelime (`"smashed"`, `"wild+0.4"`).
  Yoksa otomatik: shock (0, zero, smashed…), hype (wild, finally, showed…), sad (quit, lost…), win (won…); t≈0'da `shock` (kanca), ilk sohbet mesajında `hype`; 6 sn'den uzun boşluğa `hype` eklenir.
  Durum tutma süresi sonra yumuşakça `neutral`'e döner (hype 2,0 / shock 1,8 / sad 2,4 / win 2,6 sn).
- `events`: `[[zaman,"shake|flash|zoom|win|lose|big"], ...]` — sarsıntı (3–4 px, 0,25 sn), beyaz flaş (0,14 sn), vurgu zoom'u, `win` konfeti+3 sıçrama, `lose` kırmızı flaş + kale hasarı.
  Otomatik olaylar: `golive_word` (shake+flash), oy kartı girişi (flash+zoom), izleyici artışı (zoom), shock/win mood (shake).
- `viewers`, `chat`, `vote_hl` içinde de zaman yerine kelime yazılabilir. Sohbet metninde `:fire:` `:heart:` `:skull:` piksel emote olur.
- `vote_word` (oy kartı bu kelimeden 0,2 sn önce girer; yoksa `vote_last_sec`), `vote_hl: {"A":zaman|kelime,"B":...}` (A/B satırı sırayla vurgulanır).

## Hareket maddeleri (A–D)
A1 nefes ≈0,8 Hz 1 px + konuşmada öne eğilme ✔ · A2 5 durum ✔ (hype: kaş+ağız+zıplama, shock: göz büyür+kafa geri+"!", sad: kafa/omuz düşer+gözyaşı, win: iki kol yukarı+3 sıçrama+kıvılcım) ✔ ·
A3 ses tepesinde 1–2 px kafa zıplaması, göz yönü ~1,4 sn'de kayar ✔ · A4 klavye eli ses ritmine bağlı (2 kare + tuş yanması), hype/shock'ta yumruk ✔ (mouse eli yok → kısmen) ·
B5 şövalye yürür/düşman gelir/vuruş flaşı+slash/okçu oku/kale hasar+HP+duman; bulut, yarasa, paralaks dağ, bayrak (≥6 bağımsız hareketli öğe) ✔ · B6 olay sarsıntısı+flaş ✔ ·
C7 izleyici pop 1,3×→1× 0,2 sn + yeşil/kırmızı 0,8 sn ✔ · C8 sohbet aşağıdan kayar (hype'ta 0,12 sn), emote'lar, hype'ta yükselen emote, ilk mesajda hype tepkisi ✔ · C9 LIVE nabzı 1,25 Hz, DAY balonu ilk sn'de sönümlü zıplar ✔ ·
D10 ilk karede zoom-punch 1,15×→1× (0,3 sn) + shock + sarsıntı ✔ · D11 5 sn'de bir kadraj (wide→facecam→oyun→Jay, 0,3 sn kayma, yavaş yakınlaşma), olayda zoom ✔ (kesme yok) · D12 oy kartı zıplayarak girer, A/B sırayla vurgulanır ✔.
Altyazı balonu kameradan bağımsız sabit konumda çizilir (zoom'da kırpılmaz); zoomlu kadrajlarda sohbet kutusunun alt kısmını örter.

## Test sonuçları (gerçek sesli örnek; 17,53 sn, 525 kare)
- Aynı t → aynı kare: evet. Eski/yeni kare başı render (1080×1920'e ölçekleme dahil, kodlama hariç): 0,011 sn / 0,030 sn. Tam örnek ≈19 sn.
- Ardışık kare farkı (ort. mutlak, 0–255): en düşük 0,51; medyan 1,16 (1/2/4/8 sn → sonraki kare: 1,01 / 1,55 / 1,11 / 1,30).
- 0,5 sn aralıklı kare çiftleri: en düşük ortalama fark 2,48 (blok bazlı en düşük 5,10); ardışık fark <0,2 olan durağan aralık: 0,00 sn (en uzun durağan aralık yok).
- Mood değişimleri arası en uzun aralık 3,5 sn (hedef ≤4–6 sn). Güvenli bölge: yerleşim v1 ile aynı (yüz/facecam y=450–1300 px içinde). Dikkat: v1'de de alt ~450 px (Jay gövdesi) ve sağ ~150 px (izleyici sayacı, okçu) dolu; v2 bunlara yalnızca hareket ekledi (kollar/eller gövde bölgesinde, kaldırılan kollar y≈1170 px'e çıkar), yeni sabit öğe eklemedi.
