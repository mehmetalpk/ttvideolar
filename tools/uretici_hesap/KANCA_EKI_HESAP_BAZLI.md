HESAP BAZLI KANCA EKİ (3 Aralık, kullanıcı isteği). KANCA_EKI_G2_G7.md'nin genel maddelerine EK. İlgili görev metnine kendi hesabının bölümünü ekle; başka şeyi ve mevcut paketleri değiştirme. Anahtarlar yazdırılmaz. Hesap kuralları (stil, ses, saat, iskelet, YouTube başlık ≤100) DEĞİŞMEZ.

ORTAK: ilk cümle ≤8 kelime (İngilizce ≤10), rakam içerir, konuyu açık söyler, sonucu saklar; 3–5. saniyede ilk somut kanıt; "…", "secret", "you won't believe", "what happened next" yok; ekran metni konuşmayı tekrar etmez (2 sn'de ≤5 kelime); kancadaki vaat gövdede gerçekleşir. Üretimden önce kanca cümlesini bu hesabın kriterine karşı yaz-kontrol et; geçmezse yeniden yaz.

[G2 · Motivasyonel / İslamî / Osmanlısal — Türkçe küçük hesaplar]
- Motivasyonel: kanca somut bir rakam + davranış ("Sabah 5'te kalkan adamın 3 kuralı"); genel "başarı için…" açılışı yok. 3–5. sn'de kuralın ilki söylenir.
- İslamî: kanca somut bir olay/sahabi/ayet bağlamı + rakam ("Hz. Ömer'in 3 gecelik nöbeti"); dini hüküm vaadi, korkutma ya da abartılı vaat yok; vaat gövdede kaynağıyla karşılanır.
- Osmanlısal: kanca somut kişi/tarih + şaşırtıcı sonuç ("1453'te 7 gün süren tek karar"); "asıl gerçek/saklanan sır" yok. İlk karede dönem + rakam dev yazıyla.
- Üçü: konuşma ilk saniyede; ekran metni 3–5 kelime.

[G3 · Streamer (noobtostreamer, EN)]
- Kanca: somut sayı + yayıncı sonucu ("I streamed 30 days with 0 viewers"). İlk kare: ekran/rakam tek odak.
- 3–5. sn'de ilk gerçek veri (izleyici sayısı, gelir, saat). Abartılı "became a millionaire" vaadi yok; gövdede sayılar tutarlı.
- Giriş selamı yok; ilk cümle sonucu açık, sürecin nasıl bittiğini saklar.

[G4 · Mitoloji (mythsofolympushq, EN)]
- Kanca: somut figür + eylem/ceza + rakam ("Zeus punished him for 9 years"). Tanrı adı ilk cümlede.
- İlk karede figür + dev rakam metni; 3–5. sn'de mitin ilk somut olayı. "The truth they hid" tarzı açılış yok.
- Mitin gerçek sonucu gövdede verilir; uydurma detayla vaat doldurma.

[G5 · Story (talesfromtheloft)]
- P1: ≤10 kelime, somut nesne + ceza/para/kural + otorite; rakam. P2/P3 kancası tek başına anlaşılan YENİ somut olay (önceki partın iç detayıyla açma).
- Kanca P1'i izlememiş birine anlaşılmalı. Redditsel P1/P2/P3 kural seti burada da geçerli (strateji.md).

[G6 · Tarih (historyrewindhq, EN)]
- Kanca: somut yıl/rakam + kişi + şaşırtıcı sonuç ("In 1347, 1 ship killed 25 million"). Yıl ilk cümlede.
- Sepya stil ilk karede dev yıl yazısı; 3–5. sn'de olayın ilk kanıtı. Doğrulanamayan "tarihçilerin sakladığı" vaadi yok; tarihsel iddia kaynaklı.

[G7 · Geography (geoshortsdaily, EN)]
- Kanca: somut ülke/yer + rakam + karşılaştırma ("This country has 11 time zones"). Harita ilk karede, tek odak vurgulu bölge.
- Büyük/küçük ülke ayrımı kitte çözüldü; 3–5. sn'de ilk veri. "Nobody knows" / "you never learned" açılışı yok.

paket.json: `kanca_kontrol:true`, `rakam_var`, `ilk_kanit_3_5sn`, `vaat_gövdede_tutuyor`; biri false ise yeniden yaz. Özette kanca cümlelerini listele.

[G3 · Streamer — HAREKET/CANLILIK EKİ (3 Aralık, kullanıcı geri bildirimi: "sıfır hareket, karakter aktif değil, seslendirme iyi ama canlılık lazım")]
Sorun: jay/render_jay.py'de hareket yalnızca göz kırpma, ağız açıp kapama ve 2 karelik şövale oynaması. Sahne ilk saniyede ve gövde boyunca durağan. Seslendirmeye, stile, hikâyeye, saate DOKUNMA; yalnızca görsel hareketi artır. Kural: frame(t) deterministik kalsın (aynı t → aynı kare), 30 fps, mevcut paleti ve piksel stilini koru.
A) KARAKTER (Jay)
 1. Nefes/oturma: gövde ve kafa 1 px'lik yumuşak yukarı-aşağı (≈0,8 Hz), kafa konuşma şiddetine göre hafif öne eğilir.
 2. Tepki durumları (script'e etiket: `mood` zaman çizelgesi): neutral, hype (kaşlar yukarı, ağız açık, kafa zıplar), shock (göz büyür, kafa geri), sad (kafa düşer, omuz çöker), win (iki kol yukarı, 3 sıçrama). Sözdeki anahtar kelimeden ya da paket.json `mood: [[t,"shock"],…]` ile tetiklenir; her 4–6 sn'de en az bir durum değişimi olsun.
 3. Konuşma vurgusu: ses zarfı (amp) tepeleyince kafa 1–2 px zıplar; göz yönü arada ekrana/kameraya kayar (bakış değişimi).
 4. Eller: klavye/mouse'a basan el animasyonu (2 kare, ses ritmine bağlı), önemli anlarda yumruk/kaldırma.
B) OYUN EKRANI
 5. Oyun sahnesi canlı olsun: şövale/şövalye yürür, düşman gelir, vuruş flaşı, saldırı efekti, kule/kale hasar alır; en az 2 bağımsız hareketli öğe her an ekranda.
 6. Olay anlarında (kazanma, kaybetme, "go live", oylama) ekran sarsıntısı (3–4 px, 0,25 sn) ve beyaz flaş.
C) UI/SAYAÇLAR
 7. İzleyici sayısı artarken/azalırken sayı "pop" yapar (1,3x → 1x, 0,2 sn), renk kısa süre yeşil/kırmızı.
 8. Sohbet mesajları aşağıdan kayarak girer, emote'lu (🔥 ❤ 💀 piksel ikonlar) ve hype anlarında hızlanır; "no messages yet" sahnesi sonrası ilk mesajda sevinç tepkisi.
 9. LIVE rozeti nabız gibi yanıp söner; "DAY X OF 30" balonu ilk saniyede hafif zıplar.
D) KAMERA/TEMPO (araştırma: hızlı açılış, orta tempolu gövde; her 2–3 sn kesme YOK)
 10. İlk 1 sn: kanca anında hareketle açılır (zoom-punch: 1,15x → 1x, 0,3 sn; veya ekran sarsıntısı + mood=shock). İlk kare duran bir poster olmasın.
 11. Gövde: yaklaşık 5 sn'de bir yavaş yakınlaşma ya da facecam/oyun ekranına kadraj geçişi (kesme ya da 0,3 sn kaydırma); olay anında vurgu zoom'u. Aşırı kesme yapma.
 12. Oylama kartı girişinde kart zıplayarak/kayarak gelsin, A/B satırları sırayla vurgulansın (sesle uyumlu).
E) TEST VE KABUL
 13. Üretimden önce 1 örnek (15–20 sn) render et, 1/2/4/8 sn karelerini birbirine karşılaştır: her ardışık kare çiftinde piksel farkı olmalı; 3 sn'den uzun tamamen durağan aralık kalmamalı. Tepki durumları ve 1. saniye hareketi görülmeli. Örneği kullanıcıya göster, onaydan sonra üretime geç; onaylı hareket sürümünü tools/uretici_en/jay/'a işle.
 14. paket.json'a `hareket_v2: true` yaz.


[EK · 3 Aralık niş araştırması (hipotez, kendi verinle ölç) — Story'ye DOKUNMA]
- G6 Tarih: "History of [Ülke]!" serisi, bayraklı kapak, ~61 sn, günde 1; kanca = ülke + ilk cümlede yıl/rakam. Yorumlardaki ülke isteklerini sıraya al.
- G2 Motivasyonel: 6 sn metin kartı, seri numaralı ("#N"); tek büyük başlık + 3–5 madde veya tek cümle; ilk karede başlık.
- G3 Streamer: ikinci tekil kanca ("You…/Never…") ve "Day N of 30" oylu seri; seriyi kısa tut, bitiş tarihi koy.
- G5 Story: değişiklik yok.
