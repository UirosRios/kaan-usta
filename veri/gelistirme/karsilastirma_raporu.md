# Karşılaştırma raporu: Claude ↔ sürücü

- Veri: geliştirme; günler: mikromobilite_20261125, mikromobilite_20261128
- Algoritma sürümü: 1.0
- mikromobilite_20261125_claude.gpkg içerik özeti: `abf45daaead467cd3e428ee8c0c3864ead61b43c27d6d619cf4b2d9df1cfd4ae`
- mikromobilite_20261128_claude.gpkg içerik özeti: `a8388ecae9c9582051fd19d74ca03c1af342764cd1f5047d86f9fbbf564d6906`
- Seçilen eşik: henüz seçilmedi

## Kural

- Konum: iki nokta da ham GPS izinde t_s anına doğrusal ara değer. Dosyalardaki konumlar bu kurala uyuyor (en büyük fark 0,5 mm).
- Eşleştirme: aynı kayıt içinde, bire bir, mesafe ≤ eşik; olabildiğince çok çift kurulur, eşitlikte toplam mesafe en küçük olan seçilir (Macar yöntemi).
- Doğru = eşleşen işaret; kaçırılan = eşleşmeyen işaret; fazladan = eşleşmeyen Claude noktası.
- Duyarlılık = doğru / işaret sayısı; kesinlik = doğru / Claude noktası sayısı.
- Dışlanan: ekran / telefon tuşu işaretleri (0), onlara 1 sn'den yakın Claude noktaları (0), konumu olmayan işaretler (0).

## Sonuç

İşaret: 51, Claude noktası: 62

| Eşik | Doğru | Kaçırılan | Fazladan | Duyarlılık | Kesinlik |
|---|---|---|---|---|---|
| 5,0 m | 35 | 16 | 27 | %69 | %56 |
| 10,0 m | 42 | 9 | 20 | %82 | %68 |
| 15,0 m | 42 | 9 | 20 | %82 | %68 |

## Şans düzeyi

Claude'un noktaları aynı sayıda, aynı kaydın hareket halindeki GPS izi boyunca rastgele konsaydı kaç işaret tesadüfen eşleşirdi (1000 tekrar, tohum 1). Düzeltilmiş duyarlılık = (gözlenen − beklenen) / (işaret − beklenen), kappa'daki şans düzeltmesi gibi; p = rastgele yerleştirmelerin gözlenen kadar ya da daha çok doğru verme oranı.

| Eşik | Gözlenen doğru | Şansla beklenen | Şansla duyarlılık | Düzeltilmiş duyarlılık | p |
|---|---|---|---|---|---|
| 5,0 m | 35 | 14,8 | %29 | %56 | 0,0010 |
| 10,0 m | 42 | 23,5 | %46 | %67 | 0,0010 |
| 15,0 m | 42 | 29,0 | %57 | %59 | 0,0010 |

## Eşik kararı için

- GPS doğruluğu (`dogruluk_m`, hareket halindeki noktalar, m): en küçük 3,0, ortanca 4,5, %68 5,0, %90 5,5, %95 6,0, en büyük 7,0 (n = 635)
- Her işaretin aynı kayıttaki en yakın Claude noktasına uzaklığı (m): en küçük 0,1, ortanca 3,2, %68 4,7, %90 13,7, %95 27,5, en büyük 89,8 (n = 51)
- Aynı çiftlerde zaman farkı, basış − darbe (s; eksi: basış darbeden önce): en küçük -10,57, ortanca 0,75, %68 0,93, %90 1,22, %95 2,82, en büyük 27,06 (n = 51)
- İşaret anındaki hız (km/h): en küçük 5,5, ortanca 13,0, %68 14,3, %90 16,3, %95 17,9, en büyük 18,8 (n = 51)
- Not: işaret ve Claude noktası aynı GPS izinden konum aldığı için GPS'in kendi hatası büyük ölçüde sadeleşir; mesafeyi çoğunlukla basış gecikmesi × hız belirler.

## Kayıt başına

Doğru sütunu 10,0 m eşikle.

| Kayıt | Kesit | Ad | İşaret | Claude | Doğru | İnsan puanı | Claude puanı |
|---|---|---|---|---|---|---|---|
| 20261125_030223 | K01 |  | 3 | 6 | 3 | 2 | 2 |
| 20261125_030314 | K02 |  | 1 | 3 | 1 | 3 | 3 |
| 20261125_030351 | K03 |  | 1 | 1 | 1 | 4 | 3 |
| 20261125_030512 | K01 |  | 4 | 5 | 4 | 2 | 2 |
| 20261128_004515 | K01 | Hüseyinbey Sokak | 3 | 4 | 2 | 2 | 3 |
| 20261128_004627 | K01 | Hüseyinbey Sokak | 3 | 2 | 2 | 2 | 3 |
| 20261128_004729 | K01 | Hüseyinbey Sokak | 3 | 3 | 3 | 2 | 3 |
| 20261128_010101 | K02 | Moda Caddesi Son Kısım | 1 | 2 | 1 | 4 | 4 |
| 20261128_010359 | K02 | Moda Caddesi Son Kısım | 1 | 2 | 1 | 4 | 4 |
| 20261128_010517 | K02 | Moda Caddesi Son Kısım | 3 | 2 | 2 | 4 | 4 |
| 20261128_011627 | K05 | Moda Bostanı Sk. | 5 | 7 | 5 | 1 | 2 |
| 20261128_011728 | K05 | Moda Bostanı Sk. | 4 | 6 | 4 | 1 | 1 |
| 20261128_011832 | K05 | Moda Bostanı Sk. | 5 | 7 | 5 | 1 | 2 |
| 20261128_013930 | K07 | Ressam Şeref Akdik Sk. | 6 | 3 | 3 | 1 | 1 |
| 20261128_014029 | K07 | Ressam Şeref Akdik Sk. | 3 | 3 | 2 | 2 | 1 |
| 20261128_014125 | K07 | Ressam Şeref Akdik Sk. | 3 | 5 | 2 | 2 | 1 |
| 20261128_014836 | K10 | Mühürdar Cad. Moda tarafı başlangıç | 0 | 0 | 0 | 5 | 5 |
| 20261128_014927 | K10 | Mühürdar Cad. Moda tarafı başlangıç | 0 | 0 | 0 | 5 | 5 |
| 20261128_015021 | K10 | Mühürdar Cad. Moda tarafı başlangıç | 2 | 1 | 1 | 5 | 4 |

## Konfor puanı

Puanlanmış 19 kayıtta: tam uyum 10 (%53), ±1 içinde 19 (%100), ortalama mutlak fark 0,47 puan.
