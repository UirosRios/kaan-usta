# Konfor puanı, öneri 4-6: kurallar (19 Aralık 2026)

Keşif amaçlı, ön kayıtta yok. Kullanıcının isteği: konfor puanı incelemesinin 4, 5 ve 6. önerileri (7, harita, sonra).
**Yeni test sürüşü yapılmayacak:** buradan çıkacak her bulgu bu veriyle doğrulanamaz, yalnız hipotez ve tartışma
olarak yazılır. Algoritma 1.0 değişmez; hiçbir sonuca göre üs, eşik ya da formül değiştirilmez.

**Veri:** test gecesi (1-2 Aralık), 31 geçiş, 17 sokak. Bir sokağın değeri geçişlerinin ortalamasıdır (sürücü puanı ve
her ölçü). Sürücü puanı `insan_puanlar` (puanlandı), işaretler `insan_cukurlar`, geçiş uzunluğu `kayitlar.uzunluk_m`.
Hız, RMS ve indeks `tespit.hesapla`'nın donmuş koduyla ham dosyadan.

**Kurallar yazılmadan önce görülenler (bağımsız denetim ajanı, 19 Aralık; sürücü puanıyla ilişkiye bakılmadan):**
ölçüler arası ilişkiler: RMS ile %99'luk tepe ve Wk ağırlıklı RMS 0,96-0,98; işaret / 100 m ile RMS −0,08, ln indeks ile
0,18; Claude noktası / 100 m ile RMS −0,38. Öneri 5: çift içi hız üssü 1,02 (bootstrap %95 0,50-1,55). Öneri 6: Wk
ağırlıklı ivme 2,3-6,0 m/s² (hepsi 2 m/s²'nin üstünde), ham RMS ile sıra ilişkisi 0,98, gücün ortanca %65'i 30-63 Hz.

## Öneri 4: sürücünün puanını ne belirliyor?

- **Ölçüler (en çok dört, önceden sabit):**
  (a) ln indeks (algoritmanın hıza göre düzeltilmiş sarsıntısı);
  (b) sürücü işareti / 100 m (o geçişteki işaret sayısı ÷ uzunluk × 100);
  (c) sert darbe / 100 m: hareketli kısımda (GPS hızı ≥ 3 km/h) |dikey| tepesi ≥ 30 m/s² olan ve birbirinden en az 1 sn
  ayrık tepeler (`tespit.tepeler`, en az 30, ayrım 1 sn; algoritmanın tepe / zemin koşulu yok) ÷ uzunluk × 100;
  (d) ortalama hız (km/h).
- **Sınama:** her ölçü için sokak düzeyinde sürücü puanıyla Spearman; iki yönlü permütasyon p (10 000 tekrar, tohum 1);
  sokakları yeniden örnekleyen bootstrap %95 aralığı (10 000, tohum 1); dört p'ye Holm düzeltmesi. (b) ve (c) için ln
  indeks sabit tutulmuş kısmi Spearman (betimleme). Birincil: 17 sokak; duyarlılık: K17 hariç 16 sokak.
- **Model kurulmaz.** (b) puanla aynı kişiden geldiği için "sürücünün puanını darbe belirliyor" kanıtı sayılmaz; (c)
  algoritmanın sürücüsüz görebileceği ölçüdür.

## Öneri 5: hız etkisi

- **Çift içi hız üssü:** iki geçişli 14 sokakta y = ln(RMS dönüş / RMS gidiş), x = ln(hız dönüş / hız gidiş); orijinden
  geçen en küçük kareler eğimi Σxy / Σx²; çiftler üstünden bootstrap %95 aralığı (10 000, tohum 1). 14 ve K17 hariç 13
  sokak. Karşılaştırma için geliştirmede aynı yöntem, aynı gün aynı sokağın bütün geçiş çiftleriyle.
- **Okuma:** aralık algoritmanın 1,05'ini içeriyorsa üs bu veriyle reddedilmez. Üs değiştirilmez.

## Öneri 6: ISO 2631-1

- **Ağırlıklı ivme a_w:** algoritmanın dikey sarsıntı sinyaline ISO 2631-1 Wk frekans ağırlığı frekans alanında uygulanır
  (bant sınırlama 0,4-100 Hz; f3 = f4 = 12,5 Hz, Q4 = 0,63; f5 = 2,37 Hz, Q5 = 0,91; f6 = 3,35 Hz, Q6 = 0,91); hareketli
  örneklerin RMS'i. Ağırlık 4, 8, 16, 31,5 ve 63 Hz'de standardın çizelge değerleriyle denetlenir. Hıza göre
  düzeltilmez: sürücünün o hızda yaşadığı titreşimdir.
- **Karşılaştırma:** standardın Ek C'sindeki yaklaşık konfor tepkileri (< 0,315; 0,315-0,63; 0,5-1; 0,8-1,6; 1,25-2,5;
  > 2 m/s²); sokak başına a_w. Sürücü sokak puanıyla Spearman, üç ölçü yan yana (betimleme): a_w, ham RMS (hıza göre
  düzeltilmemiş) ve indeks (düzeltilmiş). a_w ile ham RMS arasındaki ilişki.
- **Sınırlar (önceden):** telefon gidonda, standart ise gövdeye iletilen titreşim için; 125 Hz örnekleme 62,5 Hz'in
  üstünü göremez, Wk 80 Hz'e kadar tanımlı; el-kol titreşimi (ISO 5349) bu örneklemeyle hesaplanamaz.
