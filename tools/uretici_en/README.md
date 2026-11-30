# İngilizce hesaplar üretim hattı (30 Kas 2026)

Depo herkese açık: API anahtarı, e-posta, kazanç rakamı BURAYA YAZILMAZ. Bu kit, ikinci (üretici) Claude hesabı için hazırdır. Alma/planlama tarafı bu depoyu yöneten hesaptır. Eski Redditsel protokolü (`tools/uretici_hesap/README.md`) AYNEN geçerli kalır; bu belge yalnızca 5 yeni İngilizce hesabı ekler.

## Durum (hangi hesap için ne hazır)
| Hesap | Kit | Not |
|---|---|---|
| Streamer (Jay Orbit) | HAZIR `jay/render_jay.py` | ses Lukas, piksel sanatı, 1 video/gün, A/B oylama |
| Mitoloji (Ember) | HAZIR `mitoloji/render_ember.py` | ses Christian, boyama 2D, 2 video/gün |
| Story | YOK | stil henüz kararlaştırılmadı (Redditsel tarzı seri); hesap açılırken karar |
| Tarih | YOK | stil ve ses kararlaştırılmadı |
| Geography | YOK | stil ve ses kararlaştırılmadı |
Hesap kuralları (süre, saat, ses, kullanıcı adı): `hesaplar.json`. Streamer ve Mitoloji dışındaki hesaplar için üretici ÖNCE kullanıcıya stil/ses sorar, tahmin etmez.

## Hat
1. Metin: üretici, hikâyeyi/mitin metnini yazar (kendi kelimeleriyle, kaynak doğrulamalı; gerçek kişi/marka/telif yok). Streamer için kurallar `HAFIZA.md` ve çatı dokümanında (karakter, oylama, güvenlik sınırları).
2. Ses: `python3 lib/tts.py --voice <ID> --text-file metin.txt --out calisma/ad` → `ad.mp3` + `ad.align.json` (ElevenLabs eleven_v4, anahtar `ELEVENLABS_API_KEY` ortam değişkeni; ASLA yazdırma/commit).
3. Video: bölüm JSON'u hazırla (`ornekler/` altındaki örneklere bak), `python3 jay/render_jay.py bolum.json cikti.mp4` veya `python3 mitoloji/render_ember.py mit.json cikti.mp4`. Ön izleme için `--still 2.0,8.0` kareleri PNG'ye döker; YAYINLAMADAN ÖNCE kareleri bak (altyazı, kanca, taşma).
4. Sıkıştır: `python3 lib/pack.py cikti.mp4 paket/AAAA-AA-GG/<hesap>/S1.mp4` (≤8 MB).
5. Manifest: `paket/AAAA-AA-GG/<hesap>/paket.json` (örnek: `ornekler/paket_streamer.json`), sonra `python3 validate.py paket/AAAA-AA-GG/<hesap>/` TAMAM vermeli.
6. Teslim: `tools/uretici_hesap/README.md` "Teslim protokolü" (medya deposuna itiş) ile; dizin `paket/AAAA-AA-GG/<hesap>/` olur (hesap anahtarı `hesaplar.json`'daki). Son 3 gün kalır.

## Hesaplara özel kurallar
- **Streamer:** 1 video/gün 15:00 TR (ilk 14 gün test saatleri 12:00/15:00/20:00). 60–90 sn. `Day N of 30`. Oylamada son ~4 sn "YOU DECIDE / COMMENT A OR B" kartı (`vote` alanı); bir sonraki bölüm, önceki videonun 24 saatlik yorum penceresindeki A/B sayısına göre yazılır, gerçek yüzde söylenir ("You voted A. 61% of you."), oy yoksa A. Kurgusal oyun: `Pixel Siege`; gerçek yayıncı/marka yok. 14. günde 10K+ video yoksa konsept değişir.
- **Mitoloji:** 2 video/gün 12:00 ve 19:00 TR, 90–120 sn. Anlatıcı Ember, kapanış `Ember keeps the light on.` Önce Yunan mitleri (Medusa, Midas, Orpheus, Icarus, Persephone, Pandora, Sisyphus, Prometheus, Arachne, Cassandra), sonra Norse/Mısır/Mezopotamya/Japon. Canlı din mitleri başta yok. Yüzler silüet, fotogerçekçi yapay zeka yok.
- **Karakter güvenli bölgesi (30 Kas 2026, kullanıcı kararı):** yüz (göz-ağız) y=450–1300, kafa merkezi ≤1250 (tipik 850–950). Alt 450 px (y>1450) ve sağ 150 px TikTok arayüzüyle örtülür; yüz/el/önemli nesne/yazı oraya konmaz. Kontak sayfasında yüzün y≈1450 çizgisinin üstünde olduğunu doğrula.
- Her hesapta yapay zeka etiketi AÇIK; açıklama ve başlıkta YouTube/profil yönlendirmesi yok.

## Dosyalar
`hesaplar.json` kurallar · `lib/` tts, ortak parçalar, sıkıştırma · `jay/` ve `mitoloji/` çizim motorları · `ornekler/` örnek bölüm/manifest JSON'ları · `validate.py` teslim öncesi kontrol. MP4'ler depoya KONMAZ.

## Bilinen eksikler (hesaplar açılınca)
- Alıcı görev (`trig_015Ct6…`) şu an yalnızca Redditsel A/B paketini tanır; yeni `paket/AAAA-AA-GG/<hesap>/` dizinleri için güncellenecek, hesap→Metricool brandId eşlemesi `metricool_brandlar.md`'ye eklenecek.
- Story/Tarih/Geography kitleri; YouTube/Instagram kullanıcı adı kontrolü; Jay'in yüzü (şu an yalnız facecam) ve Medusa'nın saçı/cüppesi gibi çizim ince ayarları.
