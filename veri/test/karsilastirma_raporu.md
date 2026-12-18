# Karşılaştırma raporu: Claude ↔ sürücü

- Veri: TEST; günler: mikromobilite_20261201, mikromobilite_20261202
- Algoritma sürümü: 1.0
- mikromobilite_20261201_claude.gpkg içerik özeti: `900ba0e3e2ec202d1c6e85ddd5483269d15ce0801aa22717a24f39067370e16d`
- mikromobilite_20261202_claude.gpkg içerik özeti: `5461338223ea2ca3289280c5251552c24768950f23d5494ea44a601acf215b23`
- Seçilen eşik: 10,0 m

## Kural

- Konum: iki nokta da ham GPS izinde t_s anına doğrusal ara değer. Dosyalardaki konumlar bu kurala uyuyor (en büyük fark 0,4 mm).
- Eşleştirme: aynı kayıt içinde, bire bir, mesafe ≤ eşik; olabildiğince çok çift kurulur, eşitlikte toplam mesafe en küçük olan seçilir (Macar yöntemi).
- Doğru = eşleşen işaret; kaçırılan = eşleşmeyen işaret; fazladan = eşleşmeyen Claude noktası.
- Duyarlılık = doğru / işaret sayısı; kesinlik = doğru / Claude noktası sayısı.
- Dışlanan: ekran / telefon tuşu işaretleri (0), onlara 1 sn'den yakın Claude noktaları (0), konumu olmayan işaretler (0).

## Sonuç

İşaret: 98, Claude noktası: 100

| Eşik | Doğru | Kaçırılan | Fazladan | Duyarlılık | Kesinlik |
|---|---|---|---|---|---|
| 5,0 m | 58 | 40 | 42 | %59 | %58 |
| **10,0 m (seçilen)** | 63 | 35 | 37 | %64 | %63 |
| 15,0 m | 66 | 32 | 34 | %67 | %66 |

## Şans düzeyi

Claude'un noktaları aynı sayıda, aynı kaydın hareket halindeki GPS izi boyunca rastgele konsaydı kaç işaret tesadüfen eşleşirdi (1000 tekrar, tohum 1). Düzeltilmiş duyarlılık = (gözlenen − beklenen) / (işaret − beklenen), kappa'daki şans düzeltmesi gibi; p = rastgele yerleştirmelerin gözlenen kadar ya da daha çok doğru verme oranı.

| Eşik | Gözlenen doğru | Şansla beklenen | Şansla duyarlılık | Düzeltilmiş duyarlılık | p |
|---|---|---|---|---|---|
| 5,0 m | 58 | 20,7 | %21 | %48 | 0,0010 |
| **10,0 m (seçilen)** | 63 | 34,7 | %35 | %45 | 0,0010 |
| 15,0 m | 66 | 44,6 | %46 | %40 | 0,0010 |

## Eşik kararı için

- GPS doğruluğu (`dogruluk_m`, hareket halindeki noktalar, m): en küçük 2,5, ortanca 5,0, %68 5,5, %90 6,5, %95 6,5, en büyük 31,5 (n = 1120)
- Her işaretin aynı kayıttaki en yakın Claude noktasına uzaklığı (m): en küçük 0,0, ortanca 3,6, %68 10,8, %90 34,8, %95 75,0, en büyük 158,7 (n = 96)
- Aynı çiftlerde zaman farkı, basış − darbe (s; eksi: basış darbeden önce): en küçük -41,75, ortanca 0,59, %68 0,83, %90 4,89, %95 9,57, en büyük 23,02 (n = 96)
- İşaret anındaki hız (km/h): en küçük 2,2, ortanca 15,3, %68 16,6, %90 18,9, %95 19,9, en büyük 21,5 (n = 96)
- Not: işaret ve Claude noktası aynı GPS izinden konum aldığı için GPS'in kendi hatası büyük ölçüde sadeleşir; mesafeyi çoğunlukla basış gecikmesi × hız belirler.

## Kayıt başına

Doğru sütunu 10,0 m eşikle.

| Kayıt | Kesit | Ad | İşaret | Claude | Doğru | İnsan puanı | Claude puanı |
|---|---|---|---|---|---|---|---|
| 20261201_224141 | K11 | Rızapaşa | 4 | 7 | 4 | 3 | 5 |
| 20261201_224500 | K12 | Fırıldak Sk. Başı | 1 | 3 | 1 | 2 | 1 |
| 20261201_224604 | K12 | Fırıldak Sk. Başı | 1 | 3 | 1 | 2 | 2 |
| 20261201_224816 | K13 | Gürbüztürk sk. baş | 4 | 5 | 4 | 1 | 2 |
| 20261201_224914 | K13 | Gürbüztürk sk. baş | 3 | 4 | 3 | 2 | 3 |
| 20261201_225120 | K14 | cemal süreya sk başı | 2 | 3 | 0 | 2 | 1 |
| 20261201_225222 | K14 | cemal süreya sk başı | 1 | 2 | 1 | 2 | 1 |
| 20261201_225351 | K15 | kilaptancı sk baş | 3 | 1 | 1 | 2 | 2 |
| 20261201_225437 | K15 | kilaptancı sk baş | 3 | 1 | 1 | 2 | 2 |
| 20261201_225718 | K16 | Mühürdar Karakolu | 3 | 2 | 2 | 1 | 1 |
| 20261201_232514 | K17 | moda cd | 2 | 3 | 2 | 4 | 5 |
| 20261201_232705 | K17 | moda cd | 2 | 2 | 2 | 4 | 4 |
| 20261201_233014 | K19 | leylek | 5 | 11 | 5 | 3 | 3 |
| 20261201_233307 | K20 | ağabey | 3 | 3 | 2 | 2 | 2 |
| 20261201_233407 | K20 | ağabey | 3 | 2 | 2 | 2 | 2 |
| 20261201_233638 | K21 | muratbey | 1 | 2 | 1 | 1 | 2 |
| 20261201_233736 | K21 | muratbey | 2 | 0 | 0 | 1 | 2 |
| 20261201_233919 | K22 | neşe | 3 | 1 | 0 | 2 | 1 |
| 20261201_234014 | K22 | neşe | 2 | 4 | 2 | 2 | 2 |
| 20261201_234343 | K24 | sivastopol | 8 | 5 | 5 | 2 | 1 |
| 20261201_234500 | K24 | sivastopol | 7 | 5 | 4 | 2 | 1 |
| 20261201_234944 | K25 | kağnı | 1 | 1 | 0 | 3 | 2 |
| 20261201_235039 | K25 | kağnı | 2 | 4 | 1 | 3 | 2 |
| 20261201_235533 | K28 | cemal süreya -2 | 6 | 2 | 2 | 3 | 2 |
| 20261201_235708 | K28 | cemal süreya -2 | 7 | 4 | 4 | 2 | 2 |
| 20261202_000013 | K29 | Dr Şakirpaşa | 2 | 4 | 2 | 1 | 2 |
| 20261202_000124 | K29 | Dr Şakirpaşa | 3 | 5 | 3 | 1 | 2 |
| 20261202_000350 | K30 | Hacı Hüssam | 2 | 2 | 1 | 3 | 2 |
| 20261202_000436 | K30 | Hacı Hüssam | 3 | 3 | 2 | 3 | 2 |
| 20261202_000554 | K31 | Zuhal | 3 | 2 | 1 | 3 | 2 |
| 20261202_000635 | K31 | Zuhal | 6 | 4 | 4 | 3 | 1 |

## Konfor puanı

Puanlanmış 31 kayıtta: tam uyum 10 (%32), ±1 içinde 29 (%94), ortalama mutlak fark 0,74 puan.
