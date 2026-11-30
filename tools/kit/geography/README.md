# kit/geography — Geography (geoshortsdaily) düz vektör harita animasyonu (30.11.2026)

01 Düz Vektör+ mantığı (düz renk, kalın hat); PIL+numpy ile Mercator harita: ülke vurgusu, zoom (log ölçek), göl, rota çizgisi, nokta+etiket, sayaç/istatistik kartı. Görünüm merkezi ekranda (500,880): önemli nesne güvenli bölgede.

## Çalıştırma
```bash
python3.13 render_geo.py spec.json cikti.mp4 [--audio x.mp3 --align x.align.json] [--still 2.0,8.0] [--bench]
```
## spec.json
```json
{"handle":"@geoshortsdaily","audio":"g1.mp3","align":"g1.align.json","tail":0.5,"hook":"Satır 1|Satır 2",
 "scenes":[{"hl_fade":true,"from_phrase":"The deepest lake","view":{"from":[60,40,3.2],"to":[100,52,9]},"highlight":["Russia"],"zoom_t":3.2},
  {"from_phrase":"plunges more","view":{"from":[108,53.5,40],"to":[108,53.5,55]},"highlight":["Russia"],"lakes":["Lake Baikal"],
   "points":[{"name":"Lake Baikal","ll":[108,53.5],"at":1.2}],"route":[[lon,lat],[lon,lat]],
   "counter":{"to":1600,"unit":"+ m","label":"deep","at":0.3,"dur":2.2},"stat":{"big":"~20%","small":"..."},"zoom_t":6}]}
```
`view` = [boylam, enlem, piksel/derece] (1080 px genişlikte dünya ≈3,0). s≥8'de 50m ülke verisi kullanılır. Ülke adı Natural Earth `ADMIN` adıdır (`data/` içinde `name`).
NOT: NE 50m "Vatican" çokgeni kaba ve ~2 km kaymış; yalnızca `highlight`'ta açıkça istenirse çizilir, yerine işaret noktası kullan. Tartışmalı sınırlarda NE "de facto" sınırlarını çizer: tartışmalı bölge konularını SEÇME.

## Veri ve lisans
`data/ne_110m_countries.geojson`, `ne_50m_countries.geojson`, `ne_50m_lakes.geojson`: Natural Earth (naturalearthdata.com), KAMU MALI (public domain); `nvkelso/natural-earth-vector` deposundan (raw.githubusercontent.com), yalnızca ad/ISO özelliği ve 3 ondalık koordinatla sadeleştirildi.

## Test (30.11)
Gerçek sesle tam render; kare başı ≈0,03–0,05 sn.

- (düzeltme 30.11.2026) Çok küçük yerler (Vatikan, Nauru...) için sahneye `inset` ekle: dairesel büyüteç (merkez (540,610), r=220; güvenli bölgede), içinde yer işareti + çevre şehir etiketi; ana harita normal ölçekte kalır. Alanlar: `name,name_poly,ll,scale(px/derece),city{name,ll,dx,dy},cx,cy,r,at`. Örnek: ornek_spec_g1.json son sahne.
