# Veri özeti: geliştirme ve test sürüşleri

`python3 analiz/veri_ozeti.py` üretir. Kaynak: gün klasörlerindeki ham, sürücü ve algoritma dosyaları. Ortalama hız kesitte ve toplamda süreyle ağırlıklı; başlangıç, kesitin ilk kaydının saati; yön telefonun verdiği kesit yönüne göredir.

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

| Gün | Kesit | Ad (kayıttaki gibi) | Başlangıç | Geçiş | Yön | Uzunluk ortanca (m) | Sürülen yol (m) | Süre toplamı (sn) | Ortalama hız (km/sa) | Sürücü işareti | Algoritma noktası |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 20261125 | K01 | - | 03.02 | 2 | donus, gidis | 66 | 132 | 63 | 11,8 | 7 | 11 |
| 20261125 | K02 | - | 03.03 | 1 | gidis | 49 | 49 | 22 | 11,5 | 1 | 3 |
| 20261125 | K03 | - | 03.03 | 1 | gidis | 31 | 31 | 22 | 8,0 | 1 | 1 |
| 20261128 | K01 | Hüseyinbey Sokak | 00.45 | 3 | donus, gidis | 175 | 519 | 164 | 13,7 | 9 | 9 |
| 20261128 | K02 | Moda Caddesi Son Kısım | 01.01 | 3 | donus, gidis | 82 | 249 | 97 | 11,0 | 5 | 6 |
| 20261128 | K05 | Moda Bostanı Sk. | 01.16 | 3 | donus, gidis | 182 | 553 | 181 | 12,0 | 14 | 20 |
| 20261128 | K07 | Ressam Şeref Akdik Sk. | 01.39 | 3 | donus, gidis | 119 | 355 | 134 | 11,8 | 12 | 11 |
| 20261128 | K10 | Mühürdar Cad. Moda tarafı başlangıç | 01.48 | 3 | donus, gidis | 141 | 420 | 136 | 13,7 | 2 | 1 |
| Toplam | 8 | | | 19 | | 845 | 2309 | 821 | 12,3 | 51 | 62 |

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

| Gün | Kesit | Ad (kayıttaki gibi) | Başlangıç | Geçiş | Yön | Uzunluk ortanca (m) | Sürülen yol (m) | Süre toplamı (sn) | Ortalama hız (km/sa) | Sürücü işareti | Algoritma noktası |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 20261201 | K11 | Rızapaşa | 22.41 | 1 | gidis | 247 | 247 | 70 | 17,5 | 4 | 7 |
| 20261201 | K12 | Fırıldak Sk. Başı | 22.45 | 2 | donus, gidis | 103 | 206 | 80 | 12,2 | 2 | 6 |
| 20261201 | K13 | Gürbüztürk sk. baş | 22.48 | 2 | donus, gidis | 113 | 227 | 86 | 11,8 | 7 | 9 |
| 20261201 | K14 | cemal süreya sk başı | 22.51 | 2 | donus, gidis | 106 | 211 | 87 | 12,1 | 3 | 5 |
| 20261201 | K15 | kilaptancı sk baş | 22.53 | 2 | donus, gidis | 107 | 215 | 82 | 12,2 | 6 | 2 |
| 20261201 | K16 | Mühürdar Karakolu | 22.57 | 1 | gidis | 252 | 252 | 79 | 12,9 | 3 | 2 |
| 20261201 | K17 | moda cd | 23.25 | 2 | donus, gidis | 106 | 211 | 72 | 14,6 | 4 | 5 |
| 20261201 | K19 | leylek | 23.30 | 1 | gidis | 277 | 277 | 95 | 12,4 | 5 | 11 |
| 20261201 | K20 | ağabey | 23.33 | 2 | donus, gidis | 145 | 291 | 90 | 14,9 | 6 | 5 |
| 20261201 | K21 | muratbey | 23.36 | 2 | donus, gidis | 162 | 323 | 93 | 15,7 | 3 | 2 |
| 20261201 | K22 | neşe | 23.39 | 2 | donus, gidis | 123 | 246 | 88 | 14,7 | 5 | 5 |
| 20261201 | K24 | sivastopol | 23.43 | 2 | donus, gidis | 156 | 312 | 116 | 11,6 | 15 | 10 |
| 20261201 | K25 | kağnı | 23.49 | 2 | donus, gidis | 107 | 213 | 78 | 13,6 | 3 | 5 |
| 20261201 | K28 | cemal süreya -2 | 23.55 | 2 | donus, gidis | 220 | 440 | 120 | 15,3 | 13 | 6 |
| 20261202 | K29 | Dr Şakirpaşa | 00.00 | 2 | donus, gidis | 223 | 445 | 124 | 14,3 | 5 | 9 |
| 20261202 | K30 | Hacı Hüssam | 00.03 | 2 | donus, gidis | 116 | 231 | 76 | 14,5 | 5 | 5 |
| 20261202 | K31 | Zuhal | 00.05 | 2 | donus, gidis | 74 | 148 | 64 | 12,7 | 9 | 6 |
| Toplam | 17 | | | 31 | | 2636 | 4496 | 1500 | 13,7 | 98 | 100 |
