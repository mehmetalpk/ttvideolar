# Otomatik görevler (Claude zamanlanmış görevleri — mehmetalp hesabında)
Görevler bu depoyu okuyarak çalışır; kurallar dosyalarda, görev metni sadece akışı tarif eder. API anahtarları burada YOK.

| Saat (İstanbul) | Görev | Ne yapar | Kurallar |
|---|---|---|---|
| Her gece 03:55 | Redditsel günlük | FORMAT 5: 6 video = 2 tam 3'lük seri (A 10:30/11:30/15:30, B 17:00/18:00/22:00; iki hat da saatli bekleme, outroda saat söylenir), havuzda seri yoksa tools/hikaye_uretici ile yazar; Metricool brand 8012068 | havuz.md üst notları, HIKAYE_URETICI.md, strateji.md |
| Her gece 03:55 | Küçük hesaplar | İŞ 1: yarını boş hesaplara 1 video; İŞ 2: rotasyondaki hesabın 7 günlük stoğu | stok/URETIM.md |
| Her gün 02:41 ve 21:41 | Üretici paketini al ve planla | İkinci Claude hesabının Gmail'le teslim ettiği `[REDDITSEL-PAKET]` e-postalarını alır, kontrol eder, `medya` dalı üzerinden Metricool'a planlar (brand 8012068), stories.md/HAFIZA.md'yi günceller | tools/uretici_hesap/README.md |
| Pazar 21:37 | Haftalık analiz | FORMAT 5 testini ölçer, hikâyeni gönder testini (havuz.md notu) ve raporlar/rakip_olcum.md tablosunu rapora ekler, strateji.md + HIKAYE_URETICI.md örnek defterini günceller, havuzda ≥4 seri tutar | strateji.md, HIKAYE_URETICI.md |

Redditsel üretimi 29 Kas'tan itibaren ikinci Claude hesabına geçiyor (tools/uretici_hesap/README.md); 03:55 Redditsel görevi yalnızca boş kalan hattı üretir (havuz.md üst notu). Başka biri (ör. arkadaşın Claude'u) küçük hesaplar için üretim yapacaksa: görevlerin işini ÇİFT yapmamak için Metricool'a PLANLAMA yapmasın; MP4 + stok.md satırını stok/<hesap>/ altına push etsin, gece görevi planlar.
