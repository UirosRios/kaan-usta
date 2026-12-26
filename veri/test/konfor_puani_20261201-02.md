# Konfor puanı incelemesi (test gecesi 1-2 Aralık 2026)

Keşif amaçlı, ön kayıtta yok. Kurallar sonuçlardan önce yazılıp ayrı commit'le gönderildi: `konfor_puani_kurallar.md`
(commit `3ec780b`; kurallardan önce görülen birkaç sayı orada yazılı). Betik: `analiz/konfor_puani.py`; geçiş başına
değerler: `konfor_puani_20261201-02.csv`. Algoritma 1.0 değişmedi; ortalama hız ve RMS donmuş kodla ham dosyadan yeniden
hesaplandı, indeks ve ondalık puan 31 geçişin hepsinde Claude dosyasıyla aynı çıktı.

**Bağımsız denetim (19 Aralık, ayrı bir yapay zekâ ajanı, salt okuma):** ajan bütün sayıları kendi koduyla ham veriden
yeniden buldu, puan formülünü algoritmanın koduna bakmadan yazdı ve 50 geçişte aynı sonucu aldı. Yorumların bir kısmını
abartılı ya da yanlış kurulmuş buldu; bu sürüm onun bulgularıyla düzeltildi. **Denetimden sonra eklenenler kurallarda
yoktu (sonradan bakılan):** K17'siz ve 9A değerleri, sokakları blok olarak karıştıran ve iki yönlü p'ler, sokak bootstrap
aralıkları, indeksin tekrarlanabilirliği (ICC), K17'siz eğim, ham RMS farkı ile hız farkının ilişkisi. Kurallar
dosyasındaki "önceden görülen" Spearman p'si (0,033) iki yönlüydü; ilk rapordaki 0,019 tek yönlüydü. Bu sürümde ilişki
ölçülerinin (kappa, Spearman) p'leri iki yönlü.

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
| p, geçişler karıştırılarak | 0,642 | 0,003 | 0,035 | | 0,004 | 0,039 |
| p, sokaklar blok olarak karıştırılarak | 0,814 | 0,012 | 0,118 | | 0,024 | 0,098 |

Rastgele karıştırma 10000 tekrar, tohum 1. Tam uyum, ±1 ve ortalama fark için p tek yönlüdür (karıştırılmış
puanların en az Claude kadar iyi çıkma payı); kappa ve Spearman için iki yönlüdür. Aynı sokağın iki geçişi bağımsız
olmadığı için "sokaklar blok olarak karıştırılarak" satırı daha dürüsttür: bir sokağın geçişleri birlikte taşınır, iki
geçişli sokaklar kendi aralarında, tek geçişliler kendi aralarında.

Claude'un ortalama mutlak farkı her geçişe 2 demekten 0,13 puan büyük; sokakları yeniden örnekleyen
bootstrap'te bu farkın %95 aralığı −0,20 ile 0,41. Yani Claude "hep 2"den daha
isabetli değil, ama "hep 2"nin daha iyi olduğu da kesin değil.

**Çapraz çizelge (geçiş sayısı):**

| Sürücü ↓ / Claude → | 1 | 2 | 3 | 4 | 5 | Toplam |
|---|---|---|---|---|---|---|
| 1 | 1 | 5 | · | · | · | 6 |
| 2 | 6 | 7 | 1 | · | · | 14 |
| 3 | 1 | 6 | 1 | · | 1 | 9 |
| 4 | · | · | · | 1 | 1 | 2 |
| 5 | · | · | · | · | · | 0 |
| Toplam | 8 | 18 | 2 | 1 | 2 | 31 |

**Sokak düzeyi (17 sokak, geçişlerin ortalaması):** Spearman 0,49 (iki yönlü permütasyon p 0,047;
sokak bootstrap %95 aralığı −0,08 ile 0,85); sürücü ortalaması ile Claude ondalık ortalaması
arasındaki ortalama mutlak fark 0,68 puan (her sokağa 2 demek: 0,65).

**Duyarlılık: sıralamanın tek bir sokağa bağımlılığı.** K17 (Moda Cad.) sürücünün 4 verdiği tek sokak ve indeksi en düşük
olanlardan. 9A, ön kayıtta önceden bildirilen dışlamadır.

| Veri | Geçiş | Sokak | Tam uyum: Claude / hep 2 | Ortalama mutlak fark: Claude / hep 2 | Kappa | Spearman (geçiş) | Spearman (sokak) |
|---|---|---|---|---|---|---|---|
| Bütün geçişler | 31 | 17 | 10 / 14 | 0,74 / 0,61 | 0,50 | 0,38 | 0,49 |
| K17 hariç | 29 | 16 | 9 / 14 | 0,76 / 0,52 | 0,25 | 0,21 | 0,39 |
| 9A (K11, K16, K17 hariç; ön kayıttaki dışlama) | 27 | 14 | 8 / 14 | 0,74 / 0,48 | 0,05 | 0,06 | 0,23 |

## 2. Sıralama mı, ölçek mi?

- **Sıralama:** sürücü puanı ile sarsıntı indeksi (yuvarlanmamış; büyük indeks = sarsıntılı) arasında Spearman, geçiş
  düzeyinde 0,45, sokak düzeyinde 0,49. Yuvarlanmış Claude puanıyla geçiş düzeyinde
  0,38. Sokak düzeyindeki değer 1. bölümdekiyle aynı ölçüdür (ondalık puan indeksin tekdüze bir işlevi),
  ayrı bir kanıt değildir.
- **Tekrarlanabilirlik:** iki geçişli sokaklarda ln(indeks)'in gidiş-dönüş uyumu (ICC(1,1)) 14 sokakta
  0,73, K17 hariç 13 sokakta 0,23. Sarsıntılı sokaklar arasındaki indeks farkı,
  aynı sokağın iki geçişi arasındaki fark kadar.
- **Ölçek:** sürücü puanlarının yayılımı (standart sapma) 0,83, Claude ondalık puanlarınınki 0,94;
  geliştirmede sürücü puanlarının yayılımı 1,41. Test geçişlerinin 23'i 2 ya da 3 puan aldı, sürücü 4'ü tek
  sokağa verdi, 5'i hiç vermedi.
- **Doğrular (yalnız betimleme):** geliştirmedeki çeviri puan = 9,89 − 3,43 × ln I
  (geliştirme verisine en küçük kareler bu betikte de 9,89 − 3,43 × ln I veriyor); test verisinde
  6,09 − 1,69 × ln I, K17 hariç eğim −1,08. Puanlar dar bir aralıkta toplanınca eğim kendiliğinden
  küçülür; bu, çevirinin yanlış olduğunu göstermez.
- **İndeks aralığı:** testte 4,2-14,0 m/s² (ortanca 10,5),
  geliştirmede 4,1-14,5 m/s² (ortanca 8,2).

| Sürücünün puanı | Geçiş | Claude ondalık puanı: ortanca (en az-en çok) | İndeks, m/s²: ortanca (en az-en çok) |
|---|---|---|---|
| 1 | 6 | 1,67 (1,29-2,27) | 11,0 (9,2-12,3) |
| 2 | 14 | 1,67 (1,00-2,55) | 11,0 (8,5-14,0) |
| 3 | 9 | 2,13 (1,00-4,98) | 9,6 (4,2-13,8) |
| 4 | 2 | 4,18 (3,76-4,60) | 5,3 (4,7-6,0) |

## 3. Tutarlılık

İki geçişli 14 sokakta gidiş ve dönüş: sürücü 12 sokakta aynı puanı verdi (±1 içinde 14); Claude
9 sokakta (±1 içinde 14). Claude ondalık puanının gidiş ile dönüş arasındaki ortalama mutlak farkı
0,47 puan.

- Ham sarsıntının (RMS) iki yön arasındaki farkı büyük ölçüde hızdan geliyor: hız farkıyla Pearson 0,82.
- Hız düzeltmesinden sonra kalan farkın (ondalık puan, dönüş − gidiş) hız farkıyla Spearman'ı 0,08: kalan fark
  hızla ilişkisiz. Bu, düzeltmenin doğru olduğunu kanıtlamaz; çiftlerdeki hız farkları küçük (−4,0 ile
  3,3 km/h).
- Kalan farkın yönden mi (iki yön yolun farklı yanlarından geçer) yoksa geçişten geçişe oynaklıktan mı geldiği bu veriyle
  ayrılamaz: testte aynı yönde tekrar yok.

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

**Sürücünün tutarlılığı:** sürücünün iki yöne 14 sokağın 12'sinde aynı puanı vermesi bağımsız bir tekrar
ölçümü sayılmaz: dönüşü birkaç dakika sonra, gidişe verdiği puanı hatırlayarak puanladı. Algoritma için doğru kıyas kendi
tutarlılığıdır: Claude iki yöne 9 / 14 sokakta aynı puanı verdi. Algoritma kendi kendisiyle bu kadar
uyumluyken sürücüyle çok daha yüksek tam uyum beklenemez.

**Geliştirme (aynı gün aynı sokak):**

| Gün | Kesit | Geçiş | Sürücü puanları | Claude puanları | Claude ondalık |
|---|---|---|---|---|---|
| 20261125 | K01 | 2 | 2, 2 | 2, 2 | 1,78, 2,21 |
| 20261128 | K01 | 3 | 2, 2, 2 | 3, 3, 3 | 2,69, 2,58, 2,92 |
| 20261128 | K02 | 3 | 4, 4, 4 | 4, 4, 4 | 3,99, 3,97, 4,09 |
| 20261128 | K05 | 3 | 1, 1, 1 | 2, 1, 2 | 1,81, 1,34, 1,73 |
| 20261128 | K07 | 3 | 1, 2, 2 | 1, 1, 1 | 1,00, 1,00, 1,28 |
| 20261128 | K10 | 3 | 5, 5, 5 | 5, 5, 4 | 4,64, 5,00, 4,22 |

## Sınırlar

- Tek gece, tek sürücü, 17 sokak; aynı sokağın geçişleri bağımsız değil.
- Sürücü puanları dar aralıkta (23 / 31 geçiş 2 ya da 3; 4 tek sokak, 5 yok): bu test gecesi 1-5 çevirisini sınamaya
  elverişli değildi.
- Geliştirmedeki uyum iyimserdir (çeviri o veriye uyduruldu).
- 3 test geçişinde ondalık puan sınıra kırpıldı (K12 gidiş, K14 gidiş, K31 dönüş);
  sokak ortalamalarını biraz etkiler.
- Geç gelen GPS: K11 (20261201_224141): ilk GPS konumu 17. saniyede, doğruluğu 31,5 m. Donmuş kod ilk konumdan önceki saniyeleri (başlangıçtaki duruş dahil) ilk konumun hızıyla
  "hareketli" sayıyor; bu geçişte indeks etkisi önemsiz (denetimde 4,17 / 4,18).

## Okuma

- **Kıyas:** algoritma tek düzgün sokağı (K17) ayırıyor; sarsıntılı sokaklar arasında sürücünün sıralamasını izlediği
  gösterilemedi. K17 çıkınca kappa 0,50 → 0,25, Spearman
  0,38 → 0,21; 9A'da 0,05 ve 0,06.
  Claude her geçişe 2 demekten daha isabetli değil (ortalama fark 0,74 / 0,61); bunun
  tersi de kesin değil. Tezde "±1 içinde %94" tek başına yazılmamalı: her geçişe 2 demek
  de aynı oranı veriyor.
- **Sıralama mı, ölçek mi:** asıl sorun indeksin tekrarlanabilirliğinde: K17 dışında aynı sokağın iki geçişi arasındaki
  indeks farkı, sokaklar arasındaki fark kadar (ICC 0,23). 1-5 çevirisi bu veriyle sınanamadı: sürücü 4 tek
  sokak, 5 yok; testteki eğimin küçük çıkması K17'ye ve dar puan aralığına bağlı.
- **Tutarlılık:** Claude iki yöne 9 / 14 sokakta aynı puanı verdi. Ham sarsıntı farkı büyük ölçüde hızdan;
  hız düzeltmesinden sonra kalan fark hızla ilişkisiz, ama yön etkisi mi oynaklık mı ayrılamıyor.
- **Hipotez ve sonrası:** sürücü sarsıntılı sokakları genel sarsıntı düzeyinden başka bir şeyle, örneğin tek tek sert
  darbelerle ayırıyor olabilir. Bu, konfor puanının 4. önerisinde sınandı ve desteklenmedi: sert darbe sayısı indeksle aynı
  bilgiyi taşıyor (`konfor_oneriler_20261201-02.md`). Yeni test sürüşü yapılmayacak; tekrarlanabilirliği ve yön etkisini
  ayırmak için gereken (daha çok düzgün sokak, her sokakta aynı yönde en az iki geçiş) tezde öneri olarak yazılır.
  Algoritma 1.0 değişmez.

Grafik: `grafikler/konfor_puani.png` (`analiz/konfor_puani_grafik.py`).
