# Konfor puanı: puanı ne belirliyor, hız etkisi, ISO 2631-1 (test gecesi 1-2 Aralık 2026)

Keşif amaçlı, ön kayıtta yok; konfor puanı incelemesinin (`konfor_puani_20261201-02.md`) 4, 5 ve 6. önerileri. Kurallar
sonuçlardan önce yazılıp ayrı commit'le gönderildi: `konfor_oneriler_kurallar.md` (commit `58f0356`; kurallardan önce
görülen sayılar orada yazılı). Betik: `analiz/konfor_oneriler.py`; geçiş başına değerler: `konfor_oneriler_20261201-02.csv`.
Algoritma 1.0 değişmedi; hız, RMS ve indeks donmuş kodla ham dosyadan yeniden hesaplandı, 31 test geçişinin hepsinde
Claude dosyasıyla aynı çıktı.

**Yeni test sürüşü yapılmayacak.** Bu yüzden buradaki hiçbir bulgu bağımsız veriyle doğrulanamaz: hepsi tezde hipotez ve
tartışma olarak yazılır. Hiçbir sonuca göre üs, eşik ya da formül değiştirilmedi.

Test gecesi: 31 geçiş, 17 sokak. Bir sokağın değeri geçişlerinin ortalaması. Permütasyon ve bootstrap 10000
tekrar, tohum 1.

## Öneri 4: sürücünün puanını ne belirliyor?

Dört ölçü önceden sabitlendi. Sürücü puanı büyüdükçe sokak rahat; ln indeks, işaret ve sert darbe büyüdükçe sarsıntılı.
Bu yüzden beklenen ilişki eksi işaretlidir.

| Ölçü | Spearman (17 sokak) | %95 aralık | p (iki yönlü) | p (Holm) | Spearman, K17 hariç (16) | %95 aralık | p (iki yönlü) | p (Holm) |
|---|---|---|---|---|---|---|---|---|
| (a) ln indeks (hıza göre düzeltilmiş sarsıntı) | −0,49 | −0,85 ile 0,08 | 0,047 | 0,173 | −0,39 | −0,82 ile 0,23 | 0,132 | 0,522 |
| (b) Sürücü işareti / 100 m | 0,32 | −0,26 ile 0,72 | 0,205 | 0,410 | 0,38 | −0,23 ile 0,76 | 0,155 | 0,522 |
| (c) Sert darbe / 100 m (≥ 30 m/s², 1 sn ayrık) | −0,50 | −0,87 ile 0,05 | 0,043 | 0,173 | −0,40 | −0,82 ile 0,18 | 0,131 | 0,522 |
| (d) Ortalama hız, km/h | 0,21 | −0,27 ile 0,63 | 0,406 | 0,410 | 0,19 | −0,33 ile 0,65 | 0,480 | 0,522 |

- **Kısmi Spearman (ln indeks sabit tutularak, betimleme):** Sürücü işareti / 100 m 0,40 (K17 hariç 0,43); Sert darbe / 100 m (≥ 30 m/s², 1 sn ayrık) −0,15 (K17 hariç −0,10).
- **Ölçüler arası ilişki (17 sokak, Spearman):** hız ile işaret / 100 m −0,20; hız ile ln indeks −0,40; hız ile sert darbe / 100 m −0,18; işaret / 100 m ile ln indeks 0,05; işaret / 100 m ile sert darbe / 100 m 0,07; ln indeks ile sert darbe / 100 m 0,92.
- Bootstrap'te sürücü puanları ya da ölçü tek değere düşen örnekler atlandı (en çok 0 / 10000).

**Sokaklar (sürücü puanına göre):**

| Kesit | Ad | Geçiş | Sürücü puanı | ln indeks | İşaret / 100 m | Sert darbe / 100 m | Hız, km/h | Ham RMS, m/s² | a_w, m/s² |
|---|---|---|---|---|---|---|---|---|---|
| K17 | moda cd | 2 | 4,0 | 1,67 | 1,9 | 2,4 | 14,4 | 5,1 | 2,7 |
| K11 | Rızapaşa | 1 | 3,0 | 1,43 | 1,6 | 2,8 | 16,9 | 4,7 | 2,5 |
| K19 | leylek | 1 | 3,0 | 1,93 | 1,8 | 4,0 | 12,4 | 5,6 | 2,9 |
| K25 | kağnı | 2 | 3,0 | 2,23 | 1,4 | 4,6 | 13,5 | 8,3 | 3,9 |
| K30 | Hacı Hüssam | 2 | 3,0 | 2,24 | 2,2 | 5,7 | 14,8 | 9,3 | 4,2 |
| K31 | Zuhal | 2 | 3,0 | 2,53 | 6,1 | 10,9 | 12,8 | 10,7 | 5,2 |
| K28 | cemal süreya -2 | 2 | 2,5 | 2,34 | 3,0 | 8,2 | 15,2 | 10,6 | 5,1 |
| K20 | ağabey | 2 | 2,0 | 2,32 | 2,1 | 6,6 | 14,7 | 10,0 | 4,8 |
| K15 | kilaptancı sk baş | 2 | 2,0 | 2,37 | 2,8 | 4,7 | 12,1 | 8,5 | 3,9 |
| K22 | neşe | 2 | 2,0 | 2,41 | 2,0 | 8,9 | 14,8 | 11,1 | 5,0 |
| K12 | Fırıldak Sk. Başı | 2 | 2,0 | 2,47 | 1,0 | 6,8 | 12,0 | 9,3 | 4,6 |
| K24 | sivastopol | 2 | 2,0 | 2,49 | 4,8 | 9,3 | 11,6 | 9,3 | 4,4 |
| K14 | cemal süreya sk başı | 2 | 2,0 | 2,54 | 1,4 | 9,5 | 12,0 | 10,0 | 4,7 |
| K13 | Gürbüztürk sk. baş | 2 | 1,5 | 2,29 | 3,1 | 4,9 | 11,9 | 7,8 | 3,8 |
| K29 | Dr Şakirpaşa | 2 | 1,0 | 2,31 | 1,1 | 7,0 | 14,3 | 9,7 | 4,6 |
| K21 | muratbey | 2 | 1,0 | 2,37 | 0,9 | 8,9 | 15,6 | 11,2 | 5,0 |
| K16 | Mühürdar Karakolu | 1 | 1,0 | 2,51 | 1,2 | 9,5 | 12,8 | 10,4 | 5,1 |

**Okuma:**

- **İndeks ve sert darbe aynı bilgiyi taşıyor.** İkisi sürücü puanıyla aynı güçte ilişkili (−0,49 ve
  −0,50; düzeltmesiz p 0,047 ve 0,043), ama Holm
  düzeltmesinden sonra hiçbiri anlamlı değil (0,173) ve K17 çıkınca ikisi de zayıflıyor
  (−0,39 ve −0,40; p 0,132 ve
  0,131). İkisi birbiriyle 0,92 ilişkili; indeks sabit
  tutulunca sert darbenin sürücü puanıyla ilişkisi −0,15'e iniyor. Konfor puanı raporunda
  hipotez olarak yazılan "sürücü sarsıntılı sokakları tek tek sert darbelerle ayırıyor olabilir" bu ölçüyle desteklenmedi.
  ln indeksin −0,49'u, konfor puanı raporundaki sokak düzeyi ilişkiyle (0,49) aynı ölçüdür
  (ondalık puan indeksin tekdüze bir işlevi; işaret ters).
- **Sürücü işareti beklenenin tersi yönde.** Çok işaret alan sokaklara daha iyi puan verilmiş (0,32;
  indeks sabit tutulunca 0,40), anlamlı değil. Sürüş kuralına uyuyor olabilir: sürekli pürüzlü
  zeminde (Arnavut kaldırımı gibi) her taşa değil, yalnız zeminden belirgin ayrılan sarsıntıya basılıyor. En düşük puanlı
  sokaklarda (K16 Mühürdar Karakolu, K21 muratbey, K29 Dr Şakirpaşa; puan 1) 100 m'de 0,9-1,2
  işaret var; en çok işaret alan K31 (6,1; puan 3) ve K24 (4,8; puan 2). Yani işaret sayısı sokağın genel sarsıntısını değil, zeminden ayrılan darbeleri
  gösteriyor gibi; algoritmanın tepe / zemin koşulu da aynı mantıkta. Bu da yalnız hipotez: işaret ve puan aynı kişiden.
- **Hız ilişkisiz** (0,21). Sürücü sarsıntılı sokakta biraz yavaş gitmiş (hız ile ln indeks
  −0,40), ama hız puanı ayrıca açıklamıyor.
- **Sonuç:** dört ölçüden hiçbiri sürücünün puanını indeksin açıkladığından fazla açıklamıyor. Sürücünün sarsıntılı
  sokakları neye göre ayırdığı bu veriyle bulunamadı; 17 sokakla yalnız büyük etkiler görülebilirdi.

## Öneri 5: hız etkisi (çift içi hız üssü)

İki geçişli 14 sokakta, aynı sokağın gidişi ile dönüşü arasında: y = ln(RMS dönüş / RMS gidiş),
x = ln(hız dönüş / hız gidiş); orijinden geçen eğim Σxy / Σx². Bu, `ayar.py`'nin geliştirmede 1,05'i seçtiği yöntemle aynı
hesaptır (sokak içi ortalamadan sapmalar; iki geçişte ikisi birebir aynı).

| Veri | Çift | Hız üssü | %95 aralık |
|---|---|---|---|
| Test, iki geçişli bütün sokaklar | 14 | 1,02 | 0,51 ile 1,55 |
| Test, K17 hariç | 13 | 1,00 | 0,48 ile 1,51 |
| Geliştirme, aynı gün aynı sokağın bütün çiftleri | 16 (6 sokak) | 1,05 | 0,77 ile 1,32 |
| Algoritma 1.0 (geliştirmeden seçildi, donmuş) | | 1,05 | |

Testte aralık çiftler, geliştirmede sokaklar yeniden örneklenerek (bir sokağın çiftleri aynı geçişleri paylaşır).
Geliştirmede bütün çiftlerin eğimi üç geçişli sokaklara biraz daha çok ağırlık verir (`ayar.py` sokak içi sapmaları alıyor);
sonuç yine 1,05: aynı veri, aynı sonuç.

| Kesit | Ad | Hız gidiş / dönüş, km/h | RMS gidiş / dönüş, m/s² | ln hız oranı | ln RMS oranı |
|---|---|---|---|---|---|
| K12 | Fırıldak Sk. Başı | 10,4 / 13,6 | 9,5 / 9,1 | 0,274 | −0,039 |
| K13 | Gürbüztürk sk. baş | 11,3 / 12,5 | 8,6 / 7,0 | 0,097 | −0,200 |
| K14 | cemal süreya sk başı | 10,7 / 13,3 | 9,4 / 10,5 | 0,221 | 0,116 |
| K15 | kilaptancı sk baş | 11,2 / 13,1 | 8,2 / 8,9 | 0,164 | 0,088 |
| K17 | moda cd | 14,1 / 14,6 | 4,4 / 5,8 | 0,039 | 0,286 |
| K20 | ağabey | 13,9 / 15,5 | 8,8 / 11,3 | 0,114 | 0,253 |
| K21 | muratbey | 17,1 / 14,1 | 12,5 / 9,9 | −0,192 | −0,236 |
| K22 | neşe | 16,1 / 13,6 | 13,0 / 9,2 | −0,168 | −0,347 |
| K24 | sivastopol | 10,7 / 12,5 | 8,6 / 9,9 | 0,152 | 0,144 |
| K25 | kağnı | 13,1 / 14,0 | 8,3 / 8,4 | 0,070 | 0,011 |
| K28 | cemal süreya -2 | 16,7 / 13,8 | 11,9 / 9,3 | −0,192 | −0,248 |
| K29 | Dr Şakirpaşa | 15,4 / 13,1 | 11,4 / 8,0 | −0,166 | −0,357 |
| K30 | Hacı Hüssam | 16,8 / 12,8 | 11,0 / 7,6 | −0,274 | −0,376 |
| K31 | Zuhal | 11,9 / 13,8 | 8,9 / 12,6 | 0,151 | 0,348 |

**Okuma:** testteki aralık algoritmanın üssünü (1,05) içeriyor: üs bu veriyle reddedilmiyor.
Aralık geniş, çünkü gidiş ile dönüş arasındaki hız farkı küçük (çiftlerde hız oranı en çok 1,32, hız farkı
ortanca 2,2 km/h): hız etkisini ayırmak için aynı sokakta bilerek farklı hızda geçiş
gerekirdi (geliştirmedeki "yavaş gidiş" bunun içindi). Ayrıca gidiş ile dönüş yolun farklı yanlarından geçer: y'nin
içinde hızdan başka fark da var. Üs değiştirilmedi.

## Öneri 6: ISO 2631-1 ağırlıklı ivme

Algoritmanın dikey sinyaline (yerçekimi yönüne izdüşüm, 0,4 Hz yüksek geçiren) ISO 2631-1'in Wk ağırlığı frekans
alanında uygulandı (bant sınırlama 0,4-100 Hz), hareketli örneklerin (algoritmanın konfor puanındakiyle aynı 1 sn'lik
bloklar) RMS'i alındı: a_w. Hıza göre düzeltilmedi: sürücünün o hızda yaşadığı titreşim. Örnekleme
125,0 Hz, örnekler arası en uzun aralık 0,020 sn.

**Ağırlığın denetimi:** en büyük fark 0,001.

| Frekans, Hz | Bu betik | Standardın çizelgesi | Fark |
|---|---|---|---|
| 4 | 0,967 | 0,967 | 0,000 |
| 8 | 1,036 | 1,036 | 0,000 |
| 16 | 0,769 | 0,768 | 0,001 |
| 31,5 | 0,405 | 0,405 | 0,000 |
| 63 | 0,186 | 0,186 | 0,000 |

**Sonuç:** sokak başına a_w 2,5-5,2 m/s² (ortanca 4,6).
Standardın Ek C'sindeki yaklaşık konfor tepkilerine göre: aşırı rahatsız edici: 17 sokak.
Ek C aralıkları: < 0,315 rahatsız edici değil; 0,315-0,63 biraz rahatsız edici; 0,5-1 oldukça rahatsız edici;
0,8-1,6 rahatsız edici; 1,25-2,5 çok rahatsız edici; > 2 aşırı rahatsız edici (m/s²; standartta da üst üste biniyor).

- a_w ile ham RMS (geçiş düzeyinde, Spearman) 0,98; a_w / ham RMS oranı 0,43-0,54.
  a_w ham RMS'e yeni bir sıralama bilgisi eklemiyor, yalnız ölçeği küçültüyor (yüksek frekansları kısıyor).
- Sürücünün sokak puanıyla Spearman (betimleme): a_w −0,40, ham RMS −0,46, indeks (hıza göre
  düzeltilmiş) −0,49. K17 hariç: −0,28, −0,36, −0,39.
- Hıza göre düzeltilmiş indeks sürücü puanını a_w'den ve ham RMS'ten biraz daha iyi izliyor; farklar küçük ve
  betimleme.

**Sonradan eklenen not (22 Aralık, standardın metni okununca):** Ek C bilgilendiricidir, sınır değer koymaz; toplu taşımada
beklenen yaklaşık tepkileri üç eksenin toplam değeri için verir. Buradaki a_w yalnız dikey eksendir. Üç eksenin toplamı ve
standardın ani tepeli titreşimde istediği ek ölçüler `iso_ek_olculer_20261201-02.md`'de; sonuç değişmiyor.

**Okuma:** bütün sokaklar Ek C'nin en üst aralığında; sürücünün en iyi puan verdiği sokak (K17) ve ölçüme göre en
düzgün sokak (K11) dahil: Ek C aralıkları bu veride
sokakları ayırmıyor. Sayılar gövdenin yaşadığı titreşim olarak okunmamalı:

- Telefon gidonda; standart ise koltuktan ya da ayaktan gövdeye iletilen titreşim için. Titreşim gidondan kollara,
  ayaklıktan bacaklara geçerken sönümlenir; gövdeye ulaşan daha küçüktür (bu veride ölçülmedi).
- 125 Hz örnekleme 62,5 Hz'in üstünü göremez; Wk 80 Hz'e kadar tanımlı.
- Dikey sinyalin gücünün ortanca %65'i 30 Hz'in üstünde (geçişlerde
  %45-%77; denetim ajanı önceden %65 bulmuştu). Wk bu bölgede 0,43'ten küçük; büyük
  bölümü telefonun ve gidonun kendi titreşimi olabilir. a_w'nin ham RMS'in yarısı kadar çıkması bundan.
- El-kol titreşimi (ISO 5349, 8-1000 Hz) bu örneklemeyle hesaplanamaz.
- Tezde bir paragraf yeter: "ISO 2631-1 ağırlıklı ivme hesaplandı; sokakların hepsi en üst aralıkta, ham RMS ile sıralama
  aynı; telefon gidonda olduğu için standardın yaklaşık tepki aralıklarıyla doğrudan karşılaştırılamaz."

## Sınırlar

- Tek gece, tek sürücü, 17 sokak; aynı sokağın geçişleri bağımsız değil, bu yüzden bütün sınamalar sokak düzeyinde.
- Sürücü puanları dar aralıkta (23 / 31 geçiş 2 ya da 3; 4 tek sokak, 5 yok).
- Kurallardan önce bazı ölçüler arası ilişkiler ve öneri 5-6'nın sonuçları bağımsız denetim ajanınca görülmüştü (kurallar
  dosyasında yazılı); sürücü puanıyla ilişkiler görülmemişti.
- Yeni test sürüşü yapılmayacağı için bu bulgular doğrulanamaz; algoritma 1.0 değişmez.
