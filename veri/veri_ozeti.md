# Veri özeti: geliştirme ve test sürüşleri

`python3 analiz/veri_ozeti.py` üretir. Kaynak: gün klasörlerindeki ham, sürücü ve algoritma dosyaları. Ortalama hız kesitte süreyle ağırlıklı; yön telefonun verdiği kesit yönüne göredir.

## Geliştirme

- Günler: 20261125, 20261128; ilk kayıt 2026-11-25 03:02:23, son kayıt 2026-11-28 01:50:21 (İstanbul saati)
- Geçiş (kayıt): 19; kesit (gün içinde kod): 8
- Kayıt süresi toplamı: 13,7 dk; geçiş uzunlukları toplamı: 2,31 km; geçiş uzunluğu ortanca 119 m (en kısa 31, en uzun 191)
- Geçiş başına ortalama hız: 8,0-17,1 km/sa
- GPS noktası: 820; hareketli (3 km/sa ve üstü) 635; telefonun bildirdiği doğruluk (hareketli): ortanca 4,5 m, %95 6,0 m, en büyük 7,0 m
- İvme örnekleme hızı: 125,1-125,2 Hz
- Sürücü işareti: 51 (kumanda 51); puanlı geçiş: 19 / 19
- Algoritma noktası: 62
- Cihaz: samsung SM-M215F (Android 12); ivmeölçer: ICM42605M Accelerometer (TDK Invensense); scooter (kayıttaki): Hop, Hop Scooter
- Uygulama sürümü: 2.0.0 (yapı 34), 2.1.0 (yapı 43); hava servisinin kaydı: Açık, Kapalı, 12.0, 12.1, 12.2, 4.1 °C

| Gün | Kesit | Ad (kayıttaki gibi) | Geçiş | Yön | Uzunluk ortanca (m) | Süre toplamı (sn) | Ortalama hız (km/sa) | Sürücü işareti | Algoritma noktası |
|---|---|---|---|---|---|---|---|---|---|
| 20261125 | K01 | - | 2 | donus, gidis | 66 | 63 | 11,8 | 7 | 11 |
| 20261125 | K02 | - | 1 | gidis | 49 | 22 | 11,5 | 1 | 3 |
| 20261125 | K03 | - | 1 | gidis | 31 | 22 | 8,0 | 1 | 1 |
| 20261128 | K01 | Hüseyinbey Sokak | 3 | donus, gidis | 175 | 164 | 13,7 | 9 | 9 |
| 20261128 | K02 | Moda Caddesi Son Kısım | 3 | donus, gidis | 82 | 97 | 11,0 | 5 | 6 |
| 20261128 | K05 | Moda Bostanı Sk. | 3 | donus, gidis | 182 | 181 | 12,0 | 14 | 20 |
| 20261128 | K07 | Ressam Şeref Akdik Sk. | 3 | donus, gidis | 119 | 134 | 11,8 | 12 | 11 |
| 20261128 | K10 | Mühürdar Cad. Moda tarafı başlangıç | 3 | donus, gidis | 141 | 136 | 13,7 | 2 | 1 |

## Test

- Günler: 20261201, 20261202; ilk kayıt 2026-12-01 22:41:41, son kayıt 2026-12-02 00:06:35 (İstanbul saati)
- Geçiş (kayıt): 31; kesit (gün içinde kod): 17
- Kayıt süresi toplamı: 25,0 dk; geçiş uzunlukları toplamı: 4,50 km; geçiş uzunluğu ortanca 118 m (en kısa 72, en uzun 277)
- Geçiş başına ortalama hız: 10,4-17,5 km/sa
- GPS noktası: 1481; hareketli (3 km/sa ve üstü) 1120; telefonun bildirdiği doğruluk (hareketli): ortanca 5,0 m, %95 6,5 m, en büyük 31,5 m
- İvme örnekleme hızı: 125,1-125,2 Hz
- Sürücü işareti: 98 (kumanda 98); puanlı geçiş: 31 / 31
- Algoritma noktası: 100
- Cihaz: samsung SM-M215F (Android 12); ivmeölçer: ICM42605M Accelerometer (TDK Invensense); scooter (kayıttaki): Hop Scooter
- Uygulama sürümü: 2.1.0 (yapı 43); hava servisinin kaydı: Yağmurlu, 5.2, 5.3 °C

| Gün | Kesit | Ad (kayıttaki gibi) | Geçiş | Yön | Uzunluk ortanca (m) | Süre toplamı (sn) | Ortalama hız (km/sa) | Sürücü işareti | Algoritma noktası |
|---|---|---|---|---|---|---|---|---|---|
| 20261201 | K11 | Rızapaşa | 1 | gidis | 247 | 70 | 17,5 | 4 | 7 |
| 20261201 | K12 | Fırıldak Sk. Başı | 2 | donus, gidis | 103 | 80 | 12,2 | 2 | 6 |
| 20261201 | K13 | Gürbüztürk sk. baş | 2 | donus, gidis | 113 | 86 | 11,8 | 7 | 9 |
| 20261201 | K14 | cemal süreya sk başı | 2 | donus, gidis | 106 | 87 | 12,1 | 3 | 5 |
| 20261201 | K15 | kilaptancı sk baş | 2 | donus, gidis | 107 | 82 | 12,2 | 6 | 2 |
| 20261201 | K16 | Mühürdar Karakolu | 1 | gidis | 252 | 79 | 12,9 | 3 | 2 |
| 20261201 | K17 | moda cd | 2 | donus, gidis | 106 | 72 | 14,6 | 4 | 5 |
| 20261201 | K19 | leylek | 1 | gidis | 277 | 95 | 12,4 | 5 | 11 |
| 20261201 | K20 | ağabey | 2 | donus, gidis | 145 | 90 | 14,9 | 6 | 5 |
| 20261201 | K21 | muratbey | 2 | donus, gidis | 162 | 93 | 15,7 | 3 | 2 |
| 20261201 | K22 | neşe | 2 | donus, gidis | 123 | 88 | 14,7 | 5 | 5 |
| 20261201 | K24 | sivastopol | 2 | donus, gidis | 156 | 116 | 11,6 | 15 | 10 |
| 20261201 | K25 | kağnı | 2 | donus, gidis | 107 | 78 | 13,6 | 3 | 5 |
| 20261201 | K28 | cemal süreya -2 | 2 | donus, gidis | 220 | 120 | 15,3 | 13 | 6 |
| 20261202 | K29 | Dr Şakirpaşa | 2 | donus, gidis | 223 | 124 | 14,3 | 5 | 9 |
| 20261202 | K30 | Hacı Hüssam | 2 | donus, gidis | 116 | 76 | 14,5 | 5 | 5 |
| 20261202 | K31 | Zuhal | 2 | donus, gidis | 74 | 64 | 12,7 | 9 | 6 |
