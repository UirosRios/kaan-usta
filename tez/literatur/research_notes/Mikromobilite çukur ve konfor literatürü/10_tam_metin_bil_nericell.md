# Tam metin: Bíl ve ark. (2015) ve Nericell (Mohan ve ark., 2008)

19 Aralık 2026. İki makalenin PDF'ini kullanıcı gönderdi (dosyalar depoya konmadı, telif). Bu notta okunanlar sayfa
numarasıyla. Rapordaki ilgili paragraflar ([9], [25]) buna göre düzeltildi.

## Bíl, M., Andrášik, R., Kubeček, J. (2015)

How comfortable are your cycling tracks? A new method for objective bicycle vibration measurement. Transportation
Research Part C 56, 415-425. DOI 10.1016/j.trc.2015.05.007. Tam metin okundu (11 sayfa).

- Yer: Olomouc (Çekya) tarihî merkez (s. 417).
- Düzen (s. 417): GPS Garmin Oregon 550t, 1 Hz, gidonda. İvmeölçer MSR145s, 20 Hz, ön çatala bantla; yalnız dikey eksen
  kullanılmış; dağ bisikletinde amortisör kapatılmış (amortisörlü tekerlek titreşimi gidondakinden çok daha büyük).
- DCI (s. 418, denklem 1): DCI = (√((1/n) Σ a_i²))⁻¹, a_i ≥ 1 (yerçekiminden büyük ivme değerleri), n o saniyedeki
  bu değerlerin sayısı. 0-1 arası; büyük = düzgün yol. Saniyede bir değer, GPS noktasına zaman damgasıyla bağlanır.
- Hız (s. 418, Şekil 4): üç 100 m'lik kesit (düzgün asfalt, Arnavut kaldırımı, yıpranmış asfalt), 10 / 20 / 30 km/sa;
  DCI hız arttıkça düşüyor. Ölçüm hızı 15 km/sa sabit seçilmiş; hız düzeltmesi yok. Sınırlar bölümünde (s. 423) eğimde
  hız değiştiği için DCI'nın değişebileceği, DCI-hız ilişkisinin araştırılması gerektiği yazıyor.
- Öznel değerlendirme (s. 418-419): 11 kesit (Çizelge 1: 85-626 m; eski küçük / büyük granit Arnavut kaldırımı, yeni
  Arnavut kaldırımı, yıpranmış / bozuk asfalt, kilit beton parke, toprak yol, asfalt). 43 gönüllü (39 deneyimli, 4 ara
  sıra; 9 kadın, 34 erkek; 18-68 yaş; 5 yarış, 20 tur, 18 dağ bisikleti). Önerme: "The ride on the bicycle on the given
  surface was pleasant", altı seçenek (kesinlikle katılıyorum … kesinlikle katılmıyorum).
- Sonuç (s. 419): "The correlation coefficient between the median of DCI on the entire road and the median of track
  evaluation by respondents was −0.94"; y = 8,2196 − 8,3166x (denklem 2). Şekil 7: 11 kesit noktası, ortancanın %95
  güven aralıkları. Katsayının türü (Pearson / Spearman) yazmıyor. Yani n = 11 kesit ortancası.
- Bisiklet türü ve ölçer gürültüsü (s. 419): iki aynı tür ölçer ve üç bisiklet türü arasında DCI dağılımları iki örneklem
  Kolmogorov-Smirnov sınamasıyla anlamlı farklı değil (11 kesitin hepsinde).
- Tezle ilişki: tezin indeksindeki başvuru hızı da 15 km/sa (bağımsız seçildi, rastlantı). Tezde hız düzeltmesi var
  (üs 1,05), Bíl'de yok (sabit hız). Tezin sokak düzeyindeki Spearman 0,49 (n = 17, tek sürücü) ile −0,94 (n = 11, 43
  kişinin ortancası) aynı düzende değil.

## Mohan, P., Padmanabhan, V. N., Ramjee, R. (2008)

Nericell: Rich Monitoring of Road and Traffic Conditions using Mobile Smartphones. SenSys '08, 323-336. DOI
10.1145/1460412.1460444. Tam metin okundu (çukur ve fren bölümleri, s. 323-332).

- Donanım (s. 325): merkezde HP iPAQ hw6965 (Windows Mobile 5.0, GPS); ivmeölçer olarak Sparkfun WiTilt (Freescale
  MMA7260Q, 3 eksen, ±1,5-6 g, Bluetooth ile). Yani telefonun kendi ivmeölçeri değil. Örnekleme 310 Hz (s. 327).
  Araç Toyota Qualis; ölçer arka / orta koltukta, torpidoda, kolçakta (s. 326).
- Sanal yeniden yönlendirme (s. 327-329): yönü bilinmeyen ölçerin (ACL-3) eksenleri yerçekimi ve frenle kestiriliyor.
  ACL-1 ve ACL-2 iyi yönlendirilmiş ölçerler.
- Yer gerçeği (s. 331): elle işaretleme, iki üç kişinin uzlaşısı; bazı kesitlerde birkaç sürüşle uzlaşı. Tespitin
  olayla eşleşme kuralı (uzaklık / zaman) yazmıyor.
- Dedektörler (s. 331): ≥ 25 km/sa'te z-peak (Pothole Patrol'den: dikey ivme tepesi eşiği aşarsa), < 25 km/sa'te z-sus
  (dikey ivme eşiğin altında en az 20 ms süren çukur, 310 Hz'te ~7 örnek). Hız kaba GSM konumundan seçilecek.
- Veri ve sınama (s. 331): "bumpy road" yaklaşık 5 km, 44 tümsek ya da çukur; "mixed road" yaklaşık 30 km, 101 olay.
  z-sus eşiği (T = 0,8 g) bumpy road'da seçilip mixed road'da sınanmış. z-peak eşiği her hız aralığına ayrı ayrı en iyi
  değerine ayarlanmış ("best-case scenario").
- Sonuçlar (s. 332, Çizelge 5; kalın = karma yaklaşım):
  - Bumpy road < 25 km/sa (40 olay), z-sus: FN %25 / %30 / %23, FP %5 / %0 / %5 (ACL-1 / 2 / 3).
  - Mixed road < 25 km/sa (62 olay), z-sus: FN %29 / %37, FP %8 / %14 (ACL-1 / ACL-3).
  - Mixed road ≥ 25 km/sa (39 olay), z-peak 1,75 g: FN %51 / %41, FP %3 / %8.
  - z-peak 1,45 g'de FP %125-197: FP yüzdesinin paydası tümsek sayısı (kesinlik değil).
  - Yazarlar FN'nin yüksekliğini (%20-30) kısmen yer gerçeğinin zorluğuna bağlıyor.
- Fren dedektörü (s. 330): 75 dakikalık, 35 km'lik ayrı bir sürüş, 45 fren; GPS'ten türetilen yer gerçeği. Slayttaki
  "test 35 km" bu sürüş; çukur testi değil.
- Slaytla karşılaştırma: slayttaki %37 / %14 = mixed road < 25 km/sa, ACL-3 satırı. Wu ve ark. (2020)'nin aktardığı
  "yanlış pozitif %5-10, yanlış negatif %20-30" bumpy road satırlarına yakın.
- Tezle ilişki: hıza göre ayrı dedektör (tezde tek kural, hız yalnız ≥ 3 km/sa koşulu); ayar ve sınama sürüşü ayrı ama
  aynı şehirde, sonuç görülmeden dondurma ya da şans düzeyi yok; FP oranının paydası tezdeki kesinlikten farklı.
