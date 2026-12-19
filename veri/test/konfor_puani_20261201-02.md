# Konfor puanı incelemesi (test gecesi 1-2 Aralık 2026)

Keşif amaçlı, ön kayıtta yok. Kurallar sonuçlardan önce yazılıp ayrı commit'le gönderildi: `konfor_puani_kurallar.md`
(commit `3ec780b`; kurallardan önce görülen birkaç sayı orada yazılı). Betik: `analiz/konfor_puani.py`; geçiş başına
değerler: `konfor_puani_20261201-02.csv`. Algoritma 1.0 değişmedi; ortalama hız ve RMS donmuş kodla ham dosyadan yeniden
hesaplandı, indeks ve ondalık puan 31 geçişin hepsinde Claude dosyasıyla aynı çıktı.

**Konfor puanı nasıl hesaplanıyor:** hareket hâlindeki 1 sn'lik blokların dikey sarsıntı RMS'i, 15 km/h'e göre düzeltilir
(indeks = RMS × (15 / ortalama hız)^1,05); puan = 9,89 − 3,43 × ln(indeks),
1-5 arasına sıkıştırılıp yuvarlanır. Hız üssü ve çeviri doğrusu geliştirme verisinden (19 geçiş) seçildi.

Test gecesinde 31 geçiş, 17 sokak. Sürücü puanları: 1: 6, 2: 14, 3: 9, 4: 2, 5: 0;
Claude puanları: 1: 8, 2: 18, 3: 2, 4: 1, 5: 2.

## 1. Kıyas tabanı

| Tahmin | Tam uyum | ±1 içinde | Ortalama mutlak fark | Ortalama fark (tahmin − sürücü) | Karesel ağırlıklı kappa | Spearman |
|---|---|---|---|---|---|---|
| **Claude (Algoritma 1.0)** | 10 / 31 (%32) | 29 / 31 (%94) | 0,74 | −0,16 | 0,50 | 0,38 |
| Her geçişe 2 (testte sürücünün en sık puanı; cevabı bilen taban) | 14 / 31 (%45) | 29 / 31 (%94) | 0,61 | −0,23 | 0,00 | tanımsız |
| Her geçişe 2 (geliştirmede sürücünün en sık puanı) | 14 / 31 (%45) | 29 / 31 (%94) | 0,61 | −0,23 | 0,00 | tanımsız |
| Claude puanları rastgele karıştırılınca (beklenen) | 10,3 | 24,1 | 0,97 | −0,16 | −0,00 | −0,00 |
| p (rastgele karıştırma en az Claude kadar iyi) | 0,642 | 0,003 | 0,035 | | 0,003 | 0,019 |

Rastgele karıştırma: Claude'un 31 puanı geçişler arasında 10000 kez karıştırıldı (tohum 1); p, karıştırılmış
puanların en az gözlenen kadar iyi çıkma payı (tek yönlü). Geçişler bağımsız değil, bu p'ler iyimserdir.

**Çapraz çizelge (geçiş sayısı):**

| Sürücü ↓ / Claude → | 1 | 2 | 3 | 4 | 5 | Toplam |
|---|---|---|---|---|---|---|
| 1 | 1 | 5 | · | · | · | 6 |
| 2 | 6 | 7 | 1 | · | · | 14 |
| 3 | 1 | 6 | 1 | · | 1 | 9 |
| 4 | · | · | · | 1 | 1 | 2 |
| 5 | · | · | · | · | · | 0 |
| Toplam | 8 | 18 | 2 | 1 | 2 | 31 |

**Sokak düzeyi (17 sokak, geçişlerin ortalaması):** Spearman 0,49 (permütasyon p 0,024); sürücü
ortalaması ile Claude ondalık ortalaması arasındaki ortalama mutlak fark 0,68 puan (her sokağa 2
demek: 0,65).

## 2. Sıralama mı, ölçek mi?

- **Sıralama:** sürücü puanı ile sarsıntı indeksi (yuvarlanmamış; büyük indeks = sarsıntılı) arasında Spearman, geçiş
  düzeyinde 0,45 (p 0,005), sokak düzeyinde 0,49 (p 0,024). Yuvarlanmış Claude
  puanıyla geçiş düzeyinde 0,38.
- **Ölçek:** sürücü puanlarının yayılımı (standart sapma) 0,83, Claude ondalık puanlarınınki 0,94.
  Geliştirmede sürücü puanlarının yayılımı 1,41 idi.
- **İndeks aralığı:** testte 4,2-14,0 m/s² (ortanca 10,5),
  geliştirmede 4,1-14,5 m/s² (ortanca 8,2).
- **Doğrular (yalnız betimleme):** geliştirmedeki çeviri puan = 9,89 − 3,43 × ln I;
  geliştirme verisine en küçük kareler (bu betikte, kırpmasız) 9,89 − 3,43 × ln I; test verisine
  6,09 − 1,69 × ln I.

| Sürücünün puanı | Geçiş | Claude ondalık puanı: ortanca (en az-en çok) | İndeks, m/s²: ortanca (en az-en çok) |
|---|---|---|---|
| 1 | 6 | 1,67 (1,29-2,27) | 11,0 (9,2-12,3) |
| 2 | 14 | 1,67 (1,00-2,55) | 11,0 (8,5-14,0) |
| 3 | 9 | 2,13 (1,00-4,98) | 9,6 (4,2-13,8) |
| 4 | 2 | 4,18 (3,76-4,60) | 5,3 (4,7-6,0) |

## 3. Tutarlılık

İki geçişli 14 sokakta gidiş ve dönüş: sürücü 12 sokakta aynı puanı verdi (±1 içinde 14); Claude
9 sokakta (±1 içinde 14). Claude ondalık puanının gidiş ile dönüş arasındaki ortalama mutlak farkı
0,47 puan. Bu farkın (dönüş − gidiş) hız farkıyla Spearman'ı 0,08, RMS farkıyla −0,64.
Puan RMS'ten hesaplandığı için ikincisi beklenen bir ilişki; asıl bilgi, aynı sokağın iki yönünde ölçülen sarsıntının
farklı çıkması ve bunun hızla açıklanmaması.

| Kesit | Ad | Sürücü (gidiş / dönüş) | Claude (gidiş / dönüş) | Claude ondalık | Hız, km/h | RMS, m/s² |
|---|---|---|---|---|---|---|
| K12 | Fırıldak Sk. Başı | 2 / 2 | 1 / 2 | 1,00 / 1,96 | 10,4 / 13,6 | 9,5 / 9,1 |
| K13 | Gürbüztürk sk. baş | 1 / 2 | 2 / 3 | 1,51 / 2,55 | 11,3 / 12,5 | 8,6 / 7,0 |
| K14 | cemal süreya sk başı | 2 / 2 | 1 / 1 | 1,00 / 1,39 | 10,7 / 13,3 | 9,4 / 10,5 |
| K15 | kilaptancı sk baş | 2 / 2 | 2 / 2 | 1,62 / 1,91 | 11,2 / 13,1 | 8,2 / 8,9 |
| K17 | moda cd | 4 / 4 | 5 / 4 | 4,60 / 3,76 | 14,1 / 14,6 | 4,4 / 5,8 |
| K20 | ağabey | 2 / 2 | 2 / 2 | 2,17 / 1,71 | 13,9 / 15,5 | 8,8 / 11,3 |
| K21 | muratbey | 1 / 1 | 2 / 2 | 1,70 / 1,82 | 17,1 / 14,1 | 12,5 / 9,9 |
| K22 | neşe | 2 / 2 | 1 / 2 | 1,34 / 1,92 | 16,1 / 13,6 | 13,0 / 9,2 |
| K24 | sivastopol | 2 / 2 | 1 / 1 | 1,31 / 1,36 | 10,7 / 12,5 | 8,6 / 9,9 |
| K25 | kağnı | 3 / 3 | 2 / 2 | 2,13 / 2,35 | 13,1 / 14,0 | 8,3 / 8,4 |
| K28 | cemal süreya -2 | 3 / 2 | 2 / 2 | 1,78 / 1,94 | 16,7 / 13,8 | 11,9 / 9,3 |
| K29 | Dr Şakirpaşa | 1 / 1 | 2 / 2 | 1,64 / 2,27 | 15,4 / 13,1 | 11,4 / 8,0 |
| K30 | Hacı Hüssam | 3 / 3 | 2 / 2 | 2,06 / 2,36 | 16,8 / 12,8 | 11,0 / 7,6 |
| K31 | Zuhal | 3 / 3 | 2 / 1 | 1,55 / 1,00 | 11,9 / 13,8 | 8,9 / 12,6 |

**Tavan:** sürücü iki yöne 14 sokağın 12'sinde (%86) aynı puanı verdi; Claude'un
puanı sürücününkiyle 31 geçişin 10'unda (%32) aynı. Uyumun düşüklüğünü sürücünün
tutarsızlığı açıklamıyor.

**Geliştirme (aynı gün aynı sokak):**

| Gün | Kesit | Geçiş | Sürücü puanları | Claude puanları | Claude ondalık |
|---|---|---|---|---|---|
| 20261125 | K01 | 2 | 2, 2 | 2, 2 | 1,78, 2,21 |
| 20261128 | K01 | 3 | 2, 2, 2 | 3, 3, 3 | 2,69, 2,58, 2,92 |
| 20261128 | K02 | 3 | 4, 4, 4 | 4, 4, 4 | 3,99, 3,97, 4,09 |
| 20261128 | K05 | 3 | 1, 1, 1 | 2, 1, 2 | 1,81, 1,34, 1,73 |
| 20261128 | K07 | 3 | 1, 2, 2 | 1, 1, 1 | 1,00, 1,00, 1,28 |
| 20261128 | K10 | 3 | 5, 5, 5 | 5, 5, 4 | 4,64, 5,00, 4,22 |

## Okuma

- **Kıyas:** Claude'un puanı sokakları kabaca doğru sıralıyor: karesel ağırlıklı kappa 0,50, ±1 içinde
  rastgele karıştırmadan iyi (p 0,003), sokak düzeyinde Spearman 0,49. Ama tam uyumu
  rastgeleden iyi değil (10 / 31; rastgele beklenen 10,3) ve her geçişe 2 demek
  ortalama farkta daha iyi (0,61 / 0,74). Geliştirmede de sürücünün en sık puanı 2
  idi: cevabı bilmeyen biri de "hep 2" diyebilirdi. Tezde "±1 içinde %94" tek başına
  yazılmamalı.
- **Sıralama mı, ölçek mi:** İkisi de var, ama asıl sorun indekste. İndeks tek düzgün sokağı (K17 Moda Cad., sürücü puanı
  4) ayırıyor, ama sürücünün 1, 2 ve 3 verdiği sarsıntılı sokakları ayıramıyor (indeks ortancaları yukarıdaki çizelgede).
  Testteki sokakların çoğu sarsıntılıydı ve sürücü puanları 1-3'te toplandı; geliştirmede 1'den 5'e yayılıyordu. Bu
  yüzden testte puan ile indeks arasındaki eğim geliştirmedekinin yaklaşık yarısı (−1,69 / −3,43). Yuvarlama da
  bilgi kaybettiriyor (Spearman 0,45 → 0,38).
- **Tutarlılık:** Claude aynı sokağın iki yönüne sürücüden daha sık farklı puan veriyor (9 / 14'e karşı
  12 / 14). Bu fark hızdan gelmiyor (Spearman 0,08): hız düzeltmesi işini görüyor. Fark, iki yönde
  ölçülen sarsıntının farklı çıkmasından; gidiş ve dönüş yolun farklı yanlarından geçiyor, sürücü ise sokağı bir bütün
  olarak puanlıyor.
- **2.0 için yön (sınanmadı):** sürücünün sarsıntılı sokaklar arasındaki ayrımı genel sarsıntı düzeyinden başka bir şeye,
  örneğin tek tek sert darbelerin sayısına dayanıyor olabilir (4. öneriyle bakılabilir). Sokak puanı iki yönün
  ortalamasından verilirse daha kararlı olur. Her öneri ancak yeni bir test gecesiyle sınanabilir; Algoritma 1.0 değişmez.

Grafik: `grafikler/konfor_puani.png` (`analiz/konfor_puani_grafik.py`).
