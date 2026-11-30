# Üretici hesap devri (29 Kas 2026)

Video üretimi ikinci bir Claude hesabına taşınıyor. Bu belge iki taraf için de protokoldür. Depo herkese açık: API anahtarı, e-posta adresi ve kazanç rakamı BURAYA YAZILMAZ.

## Roller
- **Üretici hesap (yeni):** hikâyeyi yazar, sesi üretir, videoyu çizer, günün "paketini" GitHub'daki `medya` deposuna iter. Metricool'a DOKUNMAZ.
- **Planlama hesabı (bu depoyu yöneten):** paketi alır, kontrol eder, Metricool'a planlar, stok/hafıza/kuralları tutar, haftalık analizi yapar.

## Günlük döngü
1. Üretici, YARININ (ya da ertesi günün) paketini hazırlar: 2 hat × 3 part = 6 video + 2 manifest.
2. Teslim: hat başına 1 itiş (aşağıda). En geç 02:30 (Türkiye saati) — planlama tarafı 02:41'de ve 21:41'de `medya` deposuna bakar.
3. Planlama tarafı planlar. Yedek: 03:55 görevi, o gün için bir hattın hiçbir slotu doluysa o hattı eski usulle kendi üretir (havuz.md üst notu).
4. Geç kalan paket: yayın saati geçmiş part PLANLANMAZ (seste "on bir buçukta" gibi saat söyleniyor; saat kaydırmak yanlış bilgi olur); o hat için kullanıcıya bildirilir.

## Her gün üretilecek (FORMAT 5)
| Hat | P1 | P2 | P3 (FİNAL) |
|---|---|---|---|
| A | 10:30 | 11:30 | 15:30 |
| B | 17:00 | 18:00 | 22:00 |

- Her hat bir 3 partlık seridir; aynı gün başlar ve biter. İki hat aynı gün FARKLI mekânda geçer. 3 seriden 1'i İrem sesiyle (diğerleri Emrullah).
- **Outro (~2 sn), hem seste hem ekranda:**
  - A hattı: P1 ses "[fast, warm] Devamı bir saat sonra, on bir buçukta. Kaçırmamak için takip et." ekran "PART 2 • 11:30 👀 + TAKİP ET" · P2 ses "[fast, warm] Final bugün üç buçukta. Kaçırmamak için takip et." ekran "FİNAL • 15:30 👀 + TAKİP ET"
  - B hattı: P1 ses "…Devamı bir saat sonra, on sekizde…" ekran "PART 2 • 18:00 …" · P2 ses "…Final bugün akşam onda…" ekran "FİNAL • 22:00 …"
  - P3 (iki hat): ses "[fast, warm] Kaçırmamak için takip et." ekran "+ TAKİP ET". Başka seriye/güne gönderme yapma.
- Güncel kural değişiklikleri için havuz.md'nin en üstündeki "> " notları geçerlidir (en yenisi öncelikli). Bu belge ile çelişirse o not kazanır.

## Sabit video kuralları
- Her part ≤40 sn (güçlü kancalı P1 en çok 60). 1080×1920, 30 fps.
- Kanca ≤8 kelime tek somut cümle, ilk karede (t=0) dev yazı, ses 0.0 sn'de. P2/P3 kancası YENİ somut olay; ilk 3 sn'de tek cümle özet.
- İlk kare tam okunur, büyük yüz; üstte "PART n" rozeti. Altyazı kelime kelime, y≈1150. Filigran @redditselhikayeler üst-orta. Ses efekti YOK.
- **Karakter güvenli bölgesi (30 Kas 2026, kullanıcı kararı):** yüz (göz-ağız) y=450–1300, kafa merkezi ≤1250 (tipik 850–950). Alt 450 px (y>1450) ve sağ 150 px TikTok arayüzüyle örtülür; yüz/el/önemli nesne/yazı oraya konmaz. Kontak sayfasında yüzün y≈1450 çizgisinin üstünde olduğunu doğrula.
- Yasak: #gerçekhikaye ve "gerçek/yaşanmış" ifadeleri; gerçek kişi/vaka/marka/kurum; şiddet, cinsellik, istismar, intihar, ölüm dramı. İsimler Türk ve kurgusal.
- Videolarda ve açıklamalarda YouTube'a/profile yönlendirme YOK.
- Hikâye üretimi: tools/hikaye_uretici/HIKAYE_URETICI.md (formül, puanlama, telif §5b, soyut durumlar). Kaynak: özgün (hikâye üretici) ya da Reddit uyarlaması; Reddit uyarlamasında kaynak satırı, özgünde yok.

## Çizim stili: tools/stil/
- Yeni deneme stilleri: `02_kalin_kontur.html` (kalın kontürlü çizgi film) ve `01_duz_vektor_plus.html` (düz vektör). Önce 02 ile başla; 01'i arada dene.
- Yazı tipleri yerel: `fonts.css` + `fonts/` (Google Fonts sandbox'ta 403 verir). HTML dosyası `fonts.css`'i görecek konumda durmalı.
- Sözleşme: `window.SCENES` (sahne süreleri, sn), `window.draw(i,t)`, `window.frame(i,t)` (base64 JPEG). `tools/render.js` bunu Playwright ile JPEG'lere, ffmpeg ile MP4'e çevirir. Modlar: `?sheet=1` (kontak sayfası), `?still=i,t`, `?bench=1`.
- Dosyalar tek bir demo hikâyeye (Emre/Ferit Bey) sabitlenmiştir. Motor + karakter + mekân + yazı parçaları yeniden kullanılır; `STORY`, `expr()` ve "sahneler" bölümü HER HİKÂYE için yeniden yazılır.
- Her videonun kontak sayfasına bak: t=0 okunuyor mu, altyazı y≈1150, saç tek parça, outro, filigran.

## Ses
ElevenLabs `eleven_v4`, `with-timestamps` uç noktası, İngilizce ses etiketleri, sayılar yazıyla. Sesler: Emrullah `QftNgZhlSOYKrYbk7WR7`, İrem `R0D8QjgVyRju4HRoCrIC`. İstekler SIRAYLA; 429'da 20 sn bekle (en çok 6 deneme). `atempo=1.2`, baş sessizliği kırp, outro ayrı −5 dB. API anahtarını kullanıcı üretici hesaba kendisi verir; depoya/komut satırı çıktısına/loglara yazılmaz; aynısı GitHub erişim anahtarı için de geçerli.

## Teslim protokolü (GitHub `medya` deposu, git komut satırı)
Üretici hesap bağlayıcı KULLANMAZ; `git` komut satırıyla herkese açık **`mehmetalpk/medya`** deposuna iter (yalnızca geçici medya; ana depo MP4 taşımaz). Kimlik: kullanıcının verdiği, yalnızca bu depoya `Contents: Read and write` yetkili ince ayarlı kişisel erişim anahtarı. Anahtar dosyada (chmod 600) durur; sohbete, loglara, commit'e, remote adresine yazılmaz (aşağıdaki `http.extraheader` yöntemi). Üretici sandbox'ından github.com'a erişilemezse üretici bunu kullanıcıya hemen söyler (yedek yollar).

**Dizin:** `paket/AAAA-AA-GG/A/{A1.mp4,A2.mp4,A3.mp4,paket.json}` ve `paket/AAAA-AA-GG/B/...`. Her MP4 ≤8 MB (sıkıştırma: `ffmpeg -i in.mp4 -c:v libx264 -preset slow -crf 27 -maxrate 1600k -bufsize 3200k -pix_fmt yuv420p -c:a aac -b:a 96k -movflags +faststart out.mp4`; büyükse crf 30). Düzeltme: aynı klasörü yeniden it, `paket.json`'da `surum` artır.

**İtiş (her hat için bir kez; geçmiş her seferinde sıfırlanır, depo şişmez, son 3 gün kalır):**
```bash
T=$(cat /home/claude/work/.gh_token)          # dosya yolu örnektir, anahtar ekrana basılmaz
AUTH="AUTHORIZATION: basic $(printf 'x-access-token:%s' "$T" | base64 -w0)"
rm -rf /tmp/medya && mkdir /tmp/medya && cd /tmp/medya && git init -q -b main
git remote add origin https://github.com/mehmetalpk/medya.git
git -c http.extraheader="$AUTH" fetch -q --depth 1 origin main 2>/dev/null && git checkout -q FETCH_HEAD -- .   # varsa önceki günleri al
mkdir -p paket/AAAA-AA-GG/A && cp <dosyalar> paket/AAAA-AA-GG/A/
ls paket | sort | head -n -3 | while read d; do rm -rf "paket/$d"; done                                      # 3 günden eskiyi sil
git add -A && git -c user.name=uretici -c user.email=uretici@example.invalid commit -q -m "paket AAAA-AA-GG A"
git -c http.extraheader="$AUTH" push -q -f origin HEAD:main
```
("push negotiation failed" uyarısı zararsız; sonunda `git ls-remote` ile commit'in uzakta olduğunu doğrula.) `paket.json` aynı commit'te ve `hazir:true` ise paket teslim sayılır.

### paket.json
```json
{
  "paket_surumu": 1,
  "surum": 1,
  "tarih": "2026-11-30",
  "hat": "A",
  "seri": "Seri Adı",
  "ses": "Emrullah",
  "kaynak": "özgün",
  "stil": "02_kalin_kontur",
  "hazir": true,
  "videolar": [
    {
      "dosya": "A1.mp4",
      "part": 1,
      "saat": "10:30",
      "sure_sn": 37.4,
      "tiktok_baslik": "Kanca cümlesi",
      "yt_baslik": "Kanca cümlesi | Seri Adı Part 1 #shorts",
      "metin": "Tam açıklama: kanca + soru 👇 + Part 1 — devamı 11:30'da 👀 + Takip etmeyi unutma ✅ + 6–8 hashtag",
      "yt_etiketler": ["etiket1", "etiket2"]
    }
  ]
}
```
- `hazir:false` ise alıcı planlamaz. `saat` değerleri yukarıdaki tabloyla ve seste/ekranda söylenen saatle AYNI olmalı.
- Açıklama (`metin`) biçimi: kanca + soru 👇 + "Part n — devamı <saat>'da 👀" (P2: "Part 2 — FİNAL <saat>'da 👀"; P3: "Part 3 — FİNAL") + "Takip etmeyi unutma ✅" + 6–8 hashtag. #gerçekhikaye ve (özgünde) #reddithikayeleri YOK.
- **"Hikâyeni gönder" testi (30.11'den 1 hafta):** her serinin P3 `metin` SONUNA tek satır: `Başından geçen bir olay mı var? DM'den ya da yorumlara yaz, bir sonraki seride çizelim 🎬`. P1/P2 ve ses/ekran yazıları değişmez.

## Alma tarafı (planlama hesabı) ne yapar
1. `medya` deposunu klonlar; `paket/*/*/paket.json` içinden işlenmemiş (uretici_gelen.md'de tarih|hat|surum yok) ve `hazir:true` olanları alır.
2. Kontrol: MP4 1080×1920, süre ≤40 sn (P1 ≤60), t=0 karesi okunur, saat/seri/part manifestle tutarlı, slot Metricool'da boş, yayın saati geçmemiş.
3. Ham URL `https://raw.githubusercontent.com/mehmetalpk/medya/<commit-sha>/paket/<tarih>/<hat>/<dosya>` ile tek createScheduledPost: tiktok + instagram + youtube (tiktokData isAigc:true; youtubeData type short, madeForKids:false, isAiGeneratedContent:true, category COMEDY; instagramData REEL, isAiGenerated:true). Dosyalar `medya` deposunda üreticinin bir sonraki itişine kadar kalır; alma tarafı depoya yazmaz.
4. stories.md, havuz.md ("Kullanıldı"), HAFIZA.md ve uretici_gelen.md güncellenir; kullanıcıya kısa rapor.

### Alıcı: tarih ve çakışma kuralları (30 Kas 21:55, bağlayıcı; öncekini ezer)
- **Gerçek yayın günü sırası:** (1) paket.json `not` alanında "DD.MM SS:DD slotu içindir" kalıbı varsa o gün+saat esastır (klasör/`tarih` alanı yalnızca teslim günüdür); (2) yoksa video başına `tarih`, o da yoksa manifest `tarih` + video `saat`.
- Üretici paketleri bugünün klasörüne toplu koymuş olabilir (örn. islamik/osmanlisal/motivasyonel part 3 videoları `paket/2026-12-01/` içinde ama slotu 03–05.12). Klasör tarihine göre planlama YAPMA; yukarıdaki gerçek güne planla. Yayın günü geçmediyse paketi silme/atlama.
- **Çakışmada KAYDIRMA YOK:** gerçek slotta aynı brand'de zaten gönderi varsa o videoyu planlama, "çakışma bekliyor" diye raporla (seri part sırası bozulur; kayma yanlıştır). Part n (n>1) videosunu, aynı serinin önceki partları Metricool'da (planlı/yayında) görünmüyorsa planlama, raporla.
- `not` içinde açık gün yoksa ve `tarih` bugünden önceyse: planlama, raporla.
- **Tekrar konu:** aynı hesapta aynı konu Metricool'da ya da uretici_gelen.md'de varsa planla ama raporda "olası tekrar" yaz.
- Çoklu hesaplı paketlerde brand tools/uretici_en/hesaplar.json'daki brandId'den; brandId yoksa (yemeksel) planlama, paket bekler (uretici_gelen.md'ye "işlendi" yazma).
- **Zaten planlı paket:** üretici bir paketi başka tarih klasörüne taşır/yeniden iterse ve hedef slotta aynı metin/başlıklı gönderi Metricool'da zaten varsa (ya da uretici_gelen.md'de aynı hesap+part işlenmişse) paketi tekrar PLANLAMA; uretici_gelen.md'ye "zaten planlı" satırı yaz (sessizce, rapora tek satır). Yemeksel: hesaplar.json durum DURDURULDU → paketi sessizce atla.
- Bu kural düzeltildi: önceki sürümdeki "sonraki boş slota kaydır" maddesi GEÇERSİZ.

## Üretici ne zaman hikâye ister / ne bildirir
- Havuz ve kullanılmış seri listesi üretici hesapta tutulur (başlangıç paketi kullanıcı tarafından yüklenir). Alma tarafı manifestteki `seri` adlarını stories.md'ye yazar; listeler haftada bir senkronlanır (kullanıcı güncel `stories.md` konu listesini üreticiye yapıştırır).
- Üretici bir sorunla karşılaşırsa (kredi bitti, render hatası) teslim yerine kullanıcıya sohbette bildirir; eksik hat için 03:55 yedek görevi devreye girer.

## Bulut modu (önerilen: bilgisayar açık olmasın)
Üretici hesapta günlük görev, o hesabın bulutta çalışan zamanlanmış görevi olarak kurulur (claude.ai/code → Scheduled; masaüstü uygulamada "Remote" seçilir, "Local" bilgisayarı gerektirir). Ortam: ağ erişimi `api.elevenlabs.io` ve `github.com`'u içerecek şekilde özelleştirilir; anahtarlar ortam değişkeni olarak girilir (`ELEVENLABS_API_KEY`, `GITHUB_PAT`), görev metnine yazılmaz. Görev bu depoyu (herkese açık) yalnızca okur, stil kitini ve kuralları buradan alır; `medya` deposuna iter. Zamanlama: her gün öğleden sonra (ör. 15:23) ertesi günün paketi; alıcı görev 21:41'de planlar. Görev metni üretici hesapta tutulur (zip'teki GOREV_BULUT.txt).

## Yedek yollar
- github.com'a itiş olmazsa: (1) Gmail — üretici hat başına e-posta atar (konu `[REDDITSEL-PAKET] AAAA-AA-GG A`, ekler 3 MP4 ≤7 MB + paket.json); alma tarafında ayrı kurulum gerekir. (2) Manuel: üretici MP4'leri + paket.json'u sohbette kullanıcıya verir; kullanıcı bu sohbete yükler ("planla" der), planlama hesabı aynı adımları uygular.

- **YouTube başlığı ≤100 karakter (30 Kas 23:35, bağlayıcı):** `yt_baslik` 100 karakteri geçerse YouTube 'invalid or empty video title' ile reddeder (TikTok/IG yine yayınlanır). Alıcı planlamadan önce `youtubeData.title` uzunluğunu sayar; >100 ise kanca kısmını kısaltır (seri adı + Part n + #shorts kalır). Üretici de `yt_baslik` ≤100 üretir. Kaynak: 30.11 Redditsel 11:30 ve 15:30 YT hataları.
