# ISO 2631-1 ek ölçüleri: ani tepeler ve üç eksenin toplamı (test gecesi 1-2 Aralık 2026)

Keşif, ön kayıtta yok. **Sonradan eklendi (22 Aralık):** standardın metni okununca `konfor_oneriler_20261201-02.md`'deki öneri
6'nın iki eksiği görüldü. Standart, ani tepeli titreşimde ağırlıklı ivmenin (a_w) yanında ek ölçü istiyor ve konfor
tepkilerini üç eksenin toplam değeri için veriyor. Bu ölçüler `konfor_oneriler_kurallar.md`'de yok; sonuçları bir deneme
hesabında görüldükten sonra betiğe yazıldı. Betik: `analiz/iso_ek_olculer.py` (tanımlar ve madde numaraları orada); geçiş
başına değerler: `iso_ek_olculer_20261201-02.csv`. a_w değerleri önceki raporla aynı.

## Ani tepeler: a_w tek başına yeter mi?

31 geçiş; her ölçü yalnız hareketli bölümden.

| Ölçü | En az | Ortanca | En çok | Standardın ölçütü | Aşan geçiş |
|---|---|---|---|---|---|
| Tepe çarpanı | 4,0 | 6,7 | 14,0 | > 9 | 7 / 31 |
| MTVV / a_w | 1,47 | 1,84 | 3,25 | > 1,5 | 30 / 31 |
| VDV / (a_w · T^¼) | 1,40 | 1,55 | 2,51 | > 1,75 | 5 / 31 |

- 31 geçişin 30'u ölçütlerden en az birini aşıyor. Standarda göre böyle bir titreşimde a_w tek başına verilmez, çünkü
  rahatsızlığı olduğundan az gösterebilir. Ek ölçüler: MTVV 5,9-11,3 m/s² (ortanca 8,6),
  VDV 10,4-22,2 m/s^1,75 (ortanca 16,1).
- Ölçütün aşılması titreşimin şiddetini değil, ani tepeli olduğunu gösterir. Çukurlu sokaklarda beklenen budur.
- VDV süreyle büyür: farklı uzunluktaki geçişlerin VDV'si doğrudan kıyaslanmaz.

## Üç eksenin toplamı

Sokak başına a_v 2,9-6,1 m/s² (ortanca 5,2); yalnız dikey a_w 2,5-5,2 idi. Yatay eksenler toplamı
geçişlerde ortanca %16 büyütüyor. 17 kesitin hepsi yine 2 m/s²'nin üstünde.

| Kesit | a_w (dikey), m/s² | a_v (üç eksen), m/s² | Tepe çarpanı | MTVV, m/s² | VDV, m/s^1,75 |
|---|---|---|---|---|---|
| K11 | 2,5 | 2,9 | 12,1 | 7,8 | 15,2 |
| K19 | 2,9 | 3,3 | 9,9 | 8,6 | 16,6 |
| K17 | 2,7 | 3,4 | 12,0 | 8,4 | 13,9 |
| K13 | 3,8 | 4,4 | 6,7 | 6,7 | 13,8 |
| K25 | 3,9 | 4,5 | 5,8 | 6,7 | 13,3 |
| K15 | 3,9 | 4,6 | 5,2 | 6,5 | 13,2 |
| K30 | 4,2 | 4,8 | 5,6 | 6,5 | 14,2 |
| K29 | 4,6 | 5,1 | 6,2 | 8,2 | 18,4 |
| K24 | 4,4 | 5,2 | 8,8 | 9,4 | 19,4 |
| K12 | 4,6 | 5,3 | 6,7 | 8,6 | 16,1 |
| K14 | 4,7 | 5,4 | 4,8 | 7,6 | 15,8 |
| K20 | 4,8 | 5,5 | 8,0 | 10,0 | 19,2 |
| K21 | 5,0 | 5,7 | 7,2 | 10,2 | 19,0 |
| K16 | 5,1 | 5,8 | 4,9 | 10,7 | 21,3 |
| K22 | 5,0 | 5,8 | 6,4 | 8,3 | 17,5 |
| K28 | 5,1 | 5,9 | 8,4 | 9,5 | 21,5 |
| K31 | 5,2 | 6,1 | 6,4 | 10,0 | 17,8 |

## Okuma ve sınırlar

- **Standart konfor için sınır değer koymaz.** Ek C bilgilendiricidir: toplu taşımada beklenen yaklaşık tepkileri verir ve
  tepkinin yolcunun beklentisine göre değiştiğini söyler. "En üst aralık" bu yüzden "sınır aşıldı" diye okunmaz.
- **Ölçüm yeri uymuyor.** Ayakta duran kişide standart ayakların bastığı yüzeyi esas alır, bizim telefon gidonda. Uzuvlara
  doğrudan iletilen titreşimin zararları standardın kapsamı dışında. Yatay eksenlere gidonun dönüşü ve frenleme de karışır.
- 125 Hz örnekleme 62,5 Hz'in üstünü görmez, standardın konfor aralığı 80 Hz'e kadar.
- Tek gece, tek sürücü, 17 kesit. Yeni test sürüşü yapılmayacak; algoritma 1.0 değişmez.
