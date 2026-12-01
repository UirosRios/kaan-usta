# Geliştirme raporu: algoritmanın ayarı

- Veri: veri/gelistirme, günler 20261125, 20261128; 19 geçiş, 8 sokak, 51 işaret (ekran / tuş işaretleri hariç).
- Ayar eşiği: 10 m (veri/test/esik.json ile aynı). Algoritma sürümü: 1.0.

## Çukur

Seçilen: tepe >= 30,0 m/s², tepe / taban >= 7,5.

| Kestirim | Doğru | Kaçırılan | Fazladan | Duyarlılık | Kesinlik | F1 |
|---|---|---|---|---|---|---|
| Bütün veriyle ayarlanmış (iyimser) | 42 | 9 | 20 | %82 | %68 | 0,74 |
| Sokak dışarıda bırakılarak (iki değer için dürüst; yine iyimser) | 42 | 9 | 26 | %82 | %62 | 0,71 |

| Dışarıda bırakılan sokak | Seçilen (tepe, oran) | Doğru | Kaçırılan | Fazladan |
|---|---|---|---|---|
| 20261125 K01 | 30,0, 7,5 | 7 | 0 | 4 |
| 20261125 K02 | 30,0, 7,5 | 1 | 0 | 2 |
| 20261125 K03 | 30,0, 7,5 | 1 | 0 | 0 |
| 20261128 K01 | 30,0, 7,5 | 7 | 2 | 2 |
| 20261128 K02 | 30,0, 7,5 | 4 | 1 | 2 |
| 20261128 K05 | 30,0, 6,0 | 14 | 0 | 12 |
| 20261128 K07 | 30,0, 7,5 | 7 | 5 | 4 |
| 20261128 K10 | 30,0, 7,5 | 1 | 1 | 0 |

- 5 m eşikte (aynı değerlerle): doğru 35, kaçırılan 16, fazladan 27.
- 15 m eşikte (aynı değerlerle): doğru 42, kaçırılan 9, fazladan 20.

## Konfor puanı

Seçilen: hız üssü 1,05, puan = 9,89 − 3,43 × ln(indeks).

- Bütün veriyle ayarlanmış (iyimser): 19 geçiş; tam uyum 10, ±1 içinde 19, ortalama mutlak fark 0,47 puan.
- Sokak dışarıda bırakılarak (üç değer için dürüst; yine iyimser): 19 geçiş; tam uyum 8, ±1 içinde 19, ortalama mutlak fark 0,58 puan.

## Referansın kendi tutarlılığı (sürücünün geçişleri arası)

Aynı sokağın geçiş çiftlerinde işaretlerin 10 m içinde bire bir eşleşme oranı: %53 (16 çift). Geçişler ayrı GPS izleri olduğu için kabaca bir göstergedir.

| Sokak | Geçiş 1 | Geçiş 2 | İşaret 1 | İşaret 2 | Eşleşen |
|---|---|---|---|---|---|
| 20261125 K01 | 20261125_030223 | 20261125_030512 | 3 | 4 | 2 |
| 20261128 K01 | 20261128_004515 | 20261128_004627 | 3 | 3 | 3 |
| 20261128 K01 | 20261128_004515 | 20261128_004729 | 3 | 3 | 2 |
| 20261128 K01 | 20261128_004627 | 20261128_004729 | 3 | 3 | 3 |
| 20261128 K02 | 20261128_010101 | 20261128_010359 | 1 | 1 | 0 |
| 20261128 K02 | 20261128_010101 | 20261128_010517 | 1 | 3 | 1 |
| 20261128 K02 | 20261128_010359 | 20261128_010517 | 1 | 3 | 0 |
| 20261128 K05 | 20261128_011627 | 20261128_011728 | 5 | 4 | 1 |
| 20261128 K05 | 20261128_011627 | 20261128_011832 | 5 | 5 | 4 |
| 20261128 K05 | 20261128_011728 | 20261128_011832 | 4 | 5 | 1 |
| 20261128 K07 | 20261128_013930 | 20261128_014029 | 6 | 3 | 2 |
| 20261128 K07 | 20261128_013930 | 20261128_014125 | 6 | 3 | 3 |
| 20261128 K07 | 20261128_014029 | 20261128_014125 | 3 | 3 | 2 |
| 20261128 K10 | 20261128_014836 | 20261128_014927 | 0 | 0 | 0 |
| 20261128 K10 | 20261128_014836 | 20261128_015021 | 0 | 2 | 0 |
| 20261128 K10 | 20261128_014927 | 20261128_015021 | 0 | 2 | 0 |

Not: darbe adaylarının hızı ortanca 13,1 km/h.
