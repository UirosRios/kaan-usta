# Uyum istatistikleri, bağımsız doğrulama ve Android konum doğruluğu (ikinci tur)

Okuma durumu etiketleri: **[tam]** = tam metin / resmî sayfa okundu; **[özet]** = yalnız özet (Crossref ya da yayıncı sayfası); **[künye]** = yalnız Crossref üstverisiyle DOI / künye doğrulandı, içerik okunmadı ("ikincil, doğrulanmadı"). Bütün DOI'ler api.crossref.org ile doğrulandı.

## 1. ICC, ağırlıklı kappa, Bland-Altman ve Spearman: seçim ve yorum eşikleri

### Takeaway
ICC için en çok atıf alan pratik kılavuz Koo & Li (2016): eşikler < 0,5 zayıf, 0,5-0,75 orta, 0,75-0,9 iyi, > 0,90 mükemmel; yorum nokta kestirime değil %95 güven aralığına dayanmalı, en az 30 örnek ve 3 değerlendirici önerilir. Kappa için Landis & Koch (1977) bantları yaygın, ama "yüksek uyum, düşük kappa" paradoksu ve sınıf dağılımına duyarlılık belgelenmiş. Bu yüzden "hep modu söyle" tabanı ve güven aralığı birlikte raporlanmalı.

### Cited Findings
- ICC eşikleri: < 0,5 zayıf, 0,5-0,75 orta, 0,75-0,9 iyi, > 0,90 mükemmel; yazarlar "kabul edilebilir güvenilirlik için standart değer yoktur" der. — Koo & Li 2016 [tam], [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4913118/), DOI 10.1016/j.jcm.2016.02.012
- Güvenilirlik düzeyi ICC nokta kestirimine değil %95 GA'ya göre değerlendirilmeli (nokta kestirim "yalnızca gerçek ICC'nin beklenen değeri"). — Koo & Li 2016 [tam], [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4913118/)
- Öneri: en az 30 heterojen örnek ve mümkünse en az 3 değerlendirici. — Koo & Li 2016 [tam], [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4913118/)
- Model seçimi: her denek farklı değerlendirici kümesiyle puanlanıyorsa tek yönlü rastgele; değerlendiriciler rastgele örneklem ve genelleme isteniyorsa iki yönlü rastgele; yalnız o değerlendiriciler ilgiliyse iki yönlü karma. Tür: tek ölçüm mü ortalama mı kullanılacak. Tanım: mutlak uyum mu tutarlılık mı; test-tekrar test çalışmalarında mutlak uyum tanımı önerilir. — Koo & Li 2016 [tam], [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4913118/)
- Koo & Li'nin düzeltme notu var (erratum): [Crossref](https://doi.org/10.1016/j.jcm.2017.10.001) (J Chiropr Med 16(4):346) [künye]; içeriği okunmadı, atıf öncesi bakılmalı.
- ICC'nin altı biçimi (ICC(1,1), ICC(2,1), ICC(3,1) ve ortalama biçimleri) ve ICC(1,1)'in "her denek farklı rastgele değerlendiricilerce puanlanır" tasarımı için kuruluşu: Shrout & Fleiss 1979, Psychological Bulletin 86(2):420-428, DOI 10.1037/0033-2909.86.2.420 [künye; içerik bilgisi ikincil, doğrulanmadı] — [DOI](https://doi.org/10.1037/0033-2909.86.2.420)
- McGraw & Wong 1996: ICC biçimlerini (tutarlılık / mutlak uyum, tek / ortalama) ve güven aralıklarını genişletir; aynı dergide düzeltme notu var (Psychological Methods 1(4):390, DOI 10.1037/1082-989x.1.4.390). Psychological Methods 1(1):30-46, DOI 10.1037/1082-989x.1.1.30 [künye] — [DOI](https://doi.org/10.1037/1082-989x.1.1.30)
- Bland & Altman 1986 (Lancet 327(8476):307-310): korelasyonun yöntemler arası uyumu ölçmek için uygunsuz olduğunu savunan ve fark-ortalama grafiği ile uyum sınırlarını (ort. ± 1,96 SS) öneren özgün makale; DOI 10.1016/s0140-6736(86)90837-8 [künye; içerik ikincil, doğrulanmadı] — [DOI](https://doi.org/10.1016/s0140-6736(86)90837-8). Aynı makalenin IJNS yeniden basımı: 47(8):931-936, DOI 10.1016/j.ijnurstu.2009.10.001 [künye].
- Bland & Altman 1999 (Stat Methods Med Res 8(2):135-160) ayrıntılı yöntem açıklaması: DOI 10.1177/096228029900800204 [künye] — [DOI](https://doi.org/10.1177/096228029900800204). Crossref aynı makale için ikinci bir DOI da (10.1191/096228099673819272) gösteriyor; atıfta birini seçin.
- Kappa'nın özgün tanımı: Cohen 1960, Educ Psychol Meas 20(1):37-46, DOI 10.1177/001316446002000104 [künye] — [DOI](https://doi.org/10.1177/001316446002000104). Ağırlıklı kappa ("ölçekli uyuşmazlık için kısmi puan"): Cohen 1968, Psychol Bull 70(4):213-220, DOI 10.1037/h0026256 [künye] — [DOI](https://doi.org/10.1037/h0026256).
- Fleiss & Cohen 1973: kareli ağırlıklı kappa ile ICC'nin (belirli koşullarda) eşdeğerliği; Educ Psychol Meas 33(3):613-619, DOI 10.1177/001316447303300309 [künye; eşdeğerlik içeriği başlıktan, ayrıntı doğrulanmadı] — [DOI](https://doi.org/10.1177/001316447303300309)
- Kappa bantları: Landis & Koch 1977, Biometrics 33(1):159-174 (Crossref sayfa alanı yalnız "159" veriyor), DOI 10.2307/2529310 [künye]. Bantların (< 0 zayıf, 0-0,20 hafif, 0,21-0,40 orta-düşük "fair", 0,41-0,60 orta, 0,61-0,80 önemli, 0,81-1 neredeyse mükemmel) bu makaleden geldiği bilgisi **bu oturumda doğrulanmadı** (ikincil, doğrulanmadı); tezde atıf yapmadan önce özgün metin / Sim & Wright 2005'ten kontrol edilmeli. — [DOI](https://doi.org/10.2307/2529310)
- Sim & Wright 2005: kappa'nın kullanımı, yorumu ve örneklem büyüklüğü; Phys Ther 85(3):257-268, DOI 10.1093/ptj/85.3.257 [künye; başlıktan] — [DOI](https://doi.org/10.1093/ptj/85.3.257)
- "Yüksek uyum, düşük kappa" paradoksu (sınıf dağılımı çarpık olunca kappa düşer): Feinstein & Cicchetti 1990, J Clin Epidemiol 43(6):543-549, DOI 10.1016/0895-4356(90)90158-l; çözüm önerileri: Cicchetti & Feinstein 1990, aynı cilt 551-558, DOI 10.1016/0895-4356(90)90159-m [künye; başlıklardan] — [DOI](https://doi.org/10.1016/0895-4356(90)90158-l). Gwet 2008, Br J Math Stat Psychol 61(1):29-48, DOI 10.1348/000711006x126600: yüksek uyumda uyum katsayısı ve varyansı [künye] — [DOI](https://doi.org/10.1348/000711006x126600).
- Uyum ile güvenilirlik ayrımı (ölçüm hatası mutlak birimde mi, bireyleri ayırt etme mi): de Vet, Terwee, Knol & Bouter 2006, J Clin Epidemiol 59(10):1033-1039, DOI 10.1016/j.jclinepi.2005.10.015 [künye] — [DOI](https://doi.org/10.1016/j.jclinepi.2005.10.015)
- Raporlama denetim listesi: Kottner, Audigé, Brorson, Donner, Gajewski, Hróbjartsson, Roberts, Shoukri & Streiner 2011 (GRRAS), J Clin Epidemiol 64(1):96-106, DOI 10.1016/j.jclinepi.2010.03.002 [künye] — [DOI](https://doi.org/10.1016/j.jclinepi.2010.03.002). (Crossref'te aynı başlıkla IJNS 48(6):661-671 kopyası da var, DOI 10.1016/j.ijnurstu.2011.01.016.)
- Spearman / küçük örneklem: Bonett & Wright 2000, Psychometrika 65(1):23-28, DOI 10.1007/bf02294183, Pearson, Kendall ve Spearman için güven aralığı amaçlı örneklem büyüklüğü [künye; başlıktan, içerik okunmadı] — [DOI](https://doi.org/10.1007/bf02294183). Kısıtlı aralık (restricted range) uyarısı için doğrulanmış bir kaynak bulunamadı (Gaps).

### Inferences
- Tezin ICC(1,1) = 0,73 değeri tek başına "iyi" bandına (0,75'in hemen altı, "orta") denk gelir; ama Koo & Li'ye göre %95 GA ile yorumlanmalı, 14 sokakla GA geniş olur. K17'siz 0,23'e düşmesi "zayıf" banda girer ve sonucun tek sokağa dayandığını gösterir. (Eşik yorumu Koo & Li bantlarının uygulamasıdır; GA'nın genişliği hesaplanmadı.)
- 31 geçişle puan analizi Koo & Li'nin "≥ 30 örnek" ölçütünün sınırında; ama sürücü sayısı 1 ve geçişler sokak içinde bağımlı, yani etkin örneklem daha küçük.
- "Hep 2" tabanında tam uyum 14/31 > Claude'un 10/31: kappa paradoksu literatürü (Feinstein & Cicchetti; Gwet) dağılım çarpık olduğunda tam uyum ve kappa'nın yanıltıcı olabileceğini söylüyor; mod-tahmin tabanıyla birlikte raporlamak savunulabilir.

### Gaps
- Landis & Koch bantlarının özgün metinden doğrulanması yapılmadı (yalnız künye).
- Bland-Altman'ın sıralı (1-5) veriye uygulanmasının sınırları ve "uyum sınırları ±1 puan" gibi klinik kabul ölçütünün kaynağı bulunmadı; Bland & Altman'ın kendisi kabul sınırını araştırmacının klinik/uygulamalı kararına bırakıyor (bu cümle ikincil, doğrulanmadı).
- Spearman'ın küçük n ve kısıtlı aralıkta düşmesi için standart bir tek atıf bulunamadı.
- Kareli ağırlıklı kappa ile ICC eşdeğerliğinin hangi koşulda geçerli olduğu (Fleiss & Cohen) okunmadı.

## 2. Geliştirme verisinde iyimserlik, bağımsız test, sızıntı ve ön kayıt

### Takeaway
Hiperparametre / eşik ayarında kullanılan aynı çapraz doğrulama kestirimi gerçek hatanın ciddi biçimde iyimser kestirimi olur (Varma & Simon 2006; Cawley & Talbot 2010; Ambroise & McLachlan 2002); çözüm ayarlamadan tamamen bağımsız test verisi ya da iç içe doğrulamadır. Nosek ve ark. (2018) tahmin ile sonradan açıklamayı (postdiction) ayırmak için analiz planının sonuçlardan önce yazılmasını (ön kayıt) önerir.

### Cited Findings
- Optimize edilen sınıflandırıcının CV hata kestirimi bağımsız veride beklenen gerçek hatanın "önemli ölçüde yanlı" kestirimidir: sınıflar arasında hiçbir fark olmayan "boş" verilerde bile, parametreler CV hatasını en aza indirerek seçilince Shrunken Centroid için CV hatası %18,5 simüle eğitim kümesinde %30'un altında çıktı; iç içe CV (iç döngü ayar, dış döngü hata kestirimi) bu yanlılığı gidermek için denendi. — Varma & Simon 2006, BMC Bioinformatics 7:91, [Crossref özeti](https://doi.org/10.1186/1471-2105-7-91) [özet]
- Model seçimi sırasında aşırı uyum, performans değerlendirmesinde seçim yanlılığı yaratır; bu etki çoğu zaman öğrenme algoritmaları arasındaki performans farkı kadar büyüktür; bazı yaygın değerlendirme uygulamaları bu yanlılığa açıktır. — Cawley & Talbot 2010, J Mach Learn Res 11:2079-2107, [JMLR](https://jmlr.org/papers/v11/cawley10a.html) [özet]. (JMLR sayfası resmî; Crossref'te DOI doğrulanamadı, atıfta JMLR URL'si kullanın.)
- Özellik seçimi dahil tüm ayarlama adımları dışarıda tutulmazsa hata oranı yapay olarak düşük çıkar ("selection bias"): Ambroise & McLachlan 2002, PNAS 99(10):6562-6566, DOI 10.1073/pnas.102102699 [künye; başlıktan, özet çekilemedi] — [DOI](https://doi.org/10.1073/pnas.102102699)
- Hawkins 2004: aşırı uyum (overfitting) genel anlatımı; J Chem Inf Comput Sci 44(1):1-12, DOI 10.1021/ci0342472 [künye; içerik okunmadı] — [DOI](https://doi.org/10.1021/ci0342472)
- Kapoor & Narayanan 2023: makine öğrenmesi temelli bilimde veri sızıntısı ve tekrarlanabilirlik; Patterns 4(9):100804, DOI 10.1016/j.patter.2023.100804 [künye; ilk turda kapsandığı için içerik tekrar okunmadı] — [DOI](https://doi.org/10.1016/j.patter.2023.100804)
- Ön kayıt: "Hipotez üretmek mevcut gözlemlerle, hipotez sınamak yeni gözlemlerle yapılır; bu ayrım pratikte gözetilmez. Postdiction üretimini tahmin sınamasıyla karıştırmak bulguların güvenilirliğini azaltır; geriye dönük önyargı gibi sıradan insan yanlılıkları bunu önlemeyi zorlaştırır; çözüm araştırma sorusunu ve analiz planını sonuçları görmeden tanımlamaktır." — Nosek, Ebersole, DeHaven & Mellor 2018, PNAS 115(11):2600-2606, DOI 10.1073/pnas.1708274114 [özet, Crossref], [DOI](https://doi.org/10.1073/pnas.1708274114)
- Hardwicke & Wagenmakers 2023: ön kayıt yanlılığı azaltır, şeffaflığı artırır, güveni kalibre eder; Nat Hum Behav 7(1):15-26, DOI 10.1038/s41562-022-01497-2 [künye; başlıktan] — [DOI](https://doi.org/10.1038/s41562-022-01497-2)
- Verinin yapısı (zamansal, mekânsal, hiyerarşik) varken rastgele CV iyimser sonuç verir; yapıya duyarlı blok CV önerilir: Roberts ve ark. 2017, Ecography 40(8):913-929, DOI 10.1111/ecog.02881 [künye; başlıktan, yazar listesi Crossref'te kısaltılmış: Roberts, Bahn, Ciuti, Boyce, Elith, Guillera-Arroita, Hauenstein, Lahoz-Monfort ve diğerleri] — [DOI](https://doi.org/10.1111/ecog.02881). Zaman serisi için: Bergmeir & Benítez 2012, Inf Sci 191:192-213, DOI 10.1016/j.ins.2011.12.028 [künye] — [DOI](https://doi.org/10.1016/j.ins.2011.12.028).

### Inferences
- Tezin yapısı (30 Kasım'da dondurulan kod, 1-2 Aralık bağımsız test, ön kayıt dosyası, tek tek commit zaman damgaları) Nosek ve ark.'nın "tahmin / postdiction ayrımı" ilkesine doğrudan oturur; Varma & Simon ve Cawley & Talbot, geliştirme setindeki başarının (duyarlılık %82 → test %64) neden beklenen bir düşüş olduğunu açıklayan kaynaklardır.
- Test gecesinden sonraki keşif analizlerinin (konfor, FP uçları) ön kayıt dışı olduğu ve postdiction sayılacağı Nosek ve ark. çerçevesiyle doğrudan tutarlı: "hipotez / keşif" etiketi savunulabilir.
- Roberts ve ark. mantığı: sokak içi geçişler bağımlı olduğundan sokak bazlı (bloklu) yeniden örnekleme / dışarıda bırakma, geçiş bazlıdan daha dürüst.

### Gaps
- Leave-one-out'un (LOOCV) iyimserliği için Varma & Simon dışında doğrudan bir okuma yapılmadı (özet LOOCV'yi SVM için kullandığını söylüyor).
- Powers 2011 ve ön kayıt uygulama sorunları (ör. Claesen ve ark.) bu turda doğrulanamadı.
- Hastie ve ark. (Elements of Statistical Learning) kitabı Crossref'te var (10.1007/978-0-387-21606-5, 2001 ilk basım; yazarlar Hastie, Friedman, Tibshirani) ama ilgili bölüm (7. bölüm, test seti) okunmadı; sayfa atfı için ikincil, doğrulanmadı.

## 3. Android `Location.getAccuracy()` ve bildirilen doğruluğun gerçek hatayı yansıtması

### Takeaway
Android belgesi getAccuracy()'yi %68 güven düzeyinde yatay doğruluk yarıçapı olarak tanımlar (gerçek konumun bildirilen konumdan bu uzaklık içinde olma olasılığı %68). Bildirilen değerin gerçek hatayla uyumunu (kalibrasyonunu) doğrudan sınayan hakemli bir çalışma bu turda bulunamadı; elde edilenler yalnız gerçek hatayı ölçer.

### Cited Findings
- "Returns the estimated horizontal accuracy radius in meters of this location at the 68th percentile confidence level. This means that there is a 68% chance that the true location of the device is within a distance of this uncertainty of the reported location. Another way of putting this is that if a circle with a radius equal to this accuracy is drawn around the reported location, there is a 68% chance that the true location falls within this circle. This accuracy value is only valid for horizontal positioning, and not vertical positioning." Yalnız `hasAccuracy()` true ise geçerli; `LocationManager`'ın ürettiği bütün konumlar yatay doğruluk içerir. — [Android Location sınıfı](https://developer.android.com/reference/android/location/Location) [tam; getAccuracy bölümü okundu]
- Aynı sayfada dikey doğruluk, hız doğruluğu, yön doğruluğu da %68 düzeyinde tanımlı. — [Android Location sınıfı](https://developer.android.com/reference/android/location/Location) [tam]
- Zandbergen & Barbeau 2011 (J Navigation 64(3):381-399, DOI 10.1017/s0373463311000051): A-GPS'li cep telefonlarında statik dış mekân medyan yatay hata 5,0-8,5 m (düzenli otonom GPS'in 2-3 katı), en büyük dış mekân hatası 30 m'yi aşmadı, iç mekânda 100 m'yi aşmadı. Özette cihazın bildirdiği doğruluk tahmininin kalibrasyonu geçmiyor. — [DOI](https://doi.org/10.1017/s0373463311000051) [özet, Crossref]
- Merry & Bettinger 2019 (PLOS ONE 14(7):e0219890, DOI 10.1371/journal.pone.0219890): iPhone 6, altı kontrol noktası; GPS-yalnız RMSE yaklaşık 9,9 m (0,05-99,7 m); **bildirilen doğruluk değerleri incelenmiyor, yalnız gerçek hata ölçülüyor**. — [PLOS ONE](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0219890) [kısmen tam; özet düzeyinde okundu]
- Szot, Specht, Specht & Dąbrowski 2019 (PLOS ONE 14(4):e0215562): altı Samsung Galaxy modeli, 24 ve 12 saatlik statik ölçüm; 2B R95 en iyi 1,65 m (S4), en kötü DRMS 6,84 m (S6), yeni model her zaman iyi değil, tekrarlanabilirlik tutarsız (S5 DRMS %142 arttı); cihazın bildirdiği doğruluk değerlendirilmiyor; modelden tek cihaz. — [PMC6472772](https://pmc.ncbi.nlm.nih.gov/articles/PMC6472772) [özet düzeyinde okundu; DOI Crossref'te doğrulanmadı]
- Palathinkal ve ark. 2026 (arXiv:2603.26706, ön baskı, hakemli değil): SigCap Android uygulamasıyla kentsel / banliyö, sabit / yürüme / sürüş, iç / dış mekân ölçümleri; hata ortamla (iç mekân, yoğun kent) cihaz donanımından daha çok değişiyor. Kullanılan özet sayfasında %68 ile ölçülen hata karşılaştırması yer almıyor. — [arXiv](https://arxiv.org/abs/2603.26706) [yalnız özet]
- Ayrıca bir blog yazısı (hakemsiz, tek otopark, RTK referansı) bildirilen doğruluğun çoğu telefonda gerçek hatayı küçümsediğini iddia ediyor; **güvenilir kaynak sayılmaz**, yalnız araştırma ipucu: [Medium](https://medium.com/@importanttech/we-tested-mobile-gps-gnss-accuracy-and-found-some-surprising-results-b9ec35873e2e) [yalnız arama özeti, okunmadı].

### Inferences
- Android tanımı "bildirilen yarıçap, gerçek hatanın yaklaşık %68'ini kapsar" der; yani bildirilen değerin ortancası yaklaşık hata ortancasına denk gelmez (ortanca yarıçap ≈ %50 olasılıklı hata, 1σ yarıçaptan küçük). Tezde "%95'i ≤ 6 m → ≈ 9,7 m" gibi bir ölçeklemenin dayanağı bu tanımdır; ama ölçeklemenin varsaydığı normal / dairesel dağılım Android belgesinde belirtilmiyor (çıkarım).
- Ölçülen gerçek hatalar (5-10 m medyan düzeyi) bildirilen doğruluklarla aynı büyüklük sırasında; ama bu karşılaştırma bu kaynaklarda kurulmadı, yalnız gerçek-hata kaynaklarının büyüklük sırasını verir.

### Gaps
- Android `getAccuracy()` değerinin bilinen referansa karşı kalibrasyonunu ölçen hakemli bir çalışma bulunamadı; web aramasında bu soruyu sınadığı söylenen bir USP-barındırmalı belge çıktı ama içeriği ve hakem durumu doğrulanamadı, atıf verilmedi. Ayrı bir tur (Google Scholar'da "reported accuracy" / "estimated accuracy" "smartphone" "calibration") gerekir.
- Android'in doğruluk değerinin nasıl türetildiği (Fused / GNSS sağlayıcı) belgede yok; sağlayıcıya bağlı olduğu için tezde "sağlayıcıya göre değişir" demek güvenli.

## 4. Önemsiz taban çizgisi (çoğunluk sınıfı / mod) ve olay tespitinde şans düzeltmeli ölçüler

### Takeaway
Çoğunluk sınıfı tahminine göre kıyaslama, dengesiz verilerde doğruluk / F1 gibi ölçülerin şişmesine karşı standart öneridir; MCC ve kappa şansa göre düzeltilmiş ölçülerdir. Rastgele yerleştirme (permütasyon) tabanı için doğrudan bir tek kaynak bulunamadı; Cohen kappa'nın mantığı ve Chicco & Jurman ile birlikte savunulabilir.

### Cited Findings
- MCC'nin (Matthews korelasyon katsayısı) ikili sınıflandırmada F1 ve doğruluğa göre dengesiz veri kümelerinde daha bilgilendirici olduğu savunuluyor: Chicco & Jurman 2020, BMC Genomics 21:6 (Crossref'te sayfa/öğe numarası yok), DOI 10.1186/s12864-019-6413-7 [künye; başlıktan] — [DOI](https://doi.org/10.1186/s12864-019-6413-7). Chicco, Warrens & Jurman 2021, IEEE Access 9:78368-78381, DOI 10.1109/access.2021.3084050: MCC'nin Cohen kappa ve Brier skoruna göre daha bilgilendirici olduğu [künye; başlıktan] — [DOI](https://doi.org/10.1109/access.2021.3084050).
- Dengesiz verilerde precision-recall grafiği ROC'tan daha bilgilendiricidir: Saito & Rehmsmeier 2015, PLOS ONE 10(3):e0118432, DOI 10.1371/journal.pone.0118432 [künye; başlıktan] — [DOI](https://doi.org/10.1371/journal.pone.0118432)
- Kappa'nın tanımı şansla beklenen uyumu çıkarmaktır (Cohen 1960; bkz. bölüm 1). Çoğunluk sınıfı tahmininin kappa'sı 0 olur (kappa tanımından; kaynak metni okunmadı).
- Powers (informedness / markedness) için bu turda Crossref'te doğru kayıt bulunamadı; atıf verilmedi.

### Inferences
- Konfor puanında "hep 2" tabanı (14/31 tam uyum) kappa ile birlikte rapor edilirse, Claude puanının (10/31) tam uyumda tabandan düşük kalması ama kareli ağırlıklı kappa'nın 0,50 çıkması aynı tabloda açıklanabilir: tam uyum çarpık dağılımda yanıltıcıdır, kappa sıralamayı ve uzaklığı da hesaba katar. (Kappa'nın bu veriye uygulanması çıkarımdır.)
- Çukur tespitinde rastgele yerleştirme düzeyi + duyarlılık / kesinlik, MCC ve kappa mantığının "beklenen rastgele uyumu çıkar" ilkesine uygun; olay tespitinde gerçek negatif tanımsız olduğundan MCC / kappa doğrudan hesaplanamaz (çıkarım).

### Gaps
- Olay tespitinde (gerçek negatif belirsiz) şans düzeyi için standart bir atıf bulunamadı.
- Powers 2011 doğrulanamadı.

## Kaynak özet tablosu (künye doğrulaması: Crossref, 19 Aralık 2026)

| # | Kaynak | DOI | Durum |
|---|---|---|---|
| 1 | Koo, T. K., Li, M. Y. (2016) A Guideline of Selecting and Reporting Intraclass Correlation Coefficients for Reliability Research. J Chiropr Med 15(2):155-163 | 10.1016/j.jcm.2016.02.012 | tam |
| 2 | Shrout, P. E., Fleiss, J. L. (1979) Intraclass correlations: Uses in assessing rater reliability. Psychol Bull 86(2):420-428 | 10.1037/0033-2909.86.2.420 | künye |
| 3 | McGraw, K. O., Wong, S. P. (1996) Forming inferences about some intraclass correlation coefficients. Psychol Methods 1(1):30-46 | 10.1037/1082-989x.1.1.30 | künye |
| 4 | Bland, J. M., Altman, D. G. (1986) Statistical methods for assessing agreement between two methods of clinical measurement. Lancet 327(8476):307-310 | 10.1016/s0140-6736(86)90837-8 | künye |
| 5 | Bland, J. M., Altman, D. G. (1999) Measuring agreement in method comparison studies. Stat Methods Med Res 8(2):135-160 | 10.1177/096228029900800204 | künye |
| 6 | Cohen, J. (1960) A coefficient of agreement for nominal scales. Educ Psychol Meas 20(1):37-46 | 10.1177/001316446002000104 | künye |
| 7 | Cohen, J. (1968) Weighted kappa: Nominal scale agreement provision for scaled disagreement or partial credit. Psychol Bull 70(4):213-220 | 10.1037/h0026256 | künye |
| 8 | Landis, J. R., Koch, G. G. (1977) The measurement of observer agreement for categorical data. Biometrics 33(1):159-174 | 10.2307/2529310 | künye (bantlar doğrulanmadı) |
| 9 | Feinstein, A. R., Cicchetti, D. V. (1990) High agreement but low kappa: I. The problems of two paradoxes. J Clin Epidemiol 43(6):543-549 | 10.1016/0895-4356(90)90158-l | künye |
| 10 | Kottner, J. ve diğ. (2011) GRRAS. J Clin Epidemiol 64(1):96-106 | 10.1016/j.jclinepi.2010.03.002 | künye |
| 11 | Varma, S., Simon, R. (2006) Bias in error estimation when using cross-validation for model selection. BMC Bioinformatics 7:91 | 10.1186/1471-2105-7-91 | özet |
| 12 | Cawley, G. C., Talbot, N. L. C. (2010) On over-fitting in model selection and subsequent selection bias in performance evaluation. J Mach Learn Res 11:2079-2107 | (DOI doğrulanamadı) https://jmlr.org/papers/v11/cawley10a.html | özet |
| 13 | Ambroise, C., McLachlan, G. J. (2002) Selection bias in gene extraction on the basis of microarray gene-expression data. PNAS 99(10):6562-6566 | 10.1073/pnas.102102699 | künye |
| 14 | Nosek, B. A., Ebersole, C. R., DeHaven, A. C., Mellor, D. T. (2018) The preregistration revolution. PNAS 115(11):2600-2606 | 10.1073/pnas.1708274114 | özet |
| 15 | Roberts, D. R. ve diğ. (2017) Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure. Ecography 40(8):913-929 | 10.1111/ecog.02881 | künye |
| 16 | Zandbergen, P. A., Barbeau, S. J. (2011) Positional accuracy of assisted GPS data from high-sensitivity GPS-enabled mobile phones. J Navigation 64(3):381-399 | 10.1017/s0373463311000051 | özet |
| 17 | Merry, K., Bettinger, P. (2019) Smartphone GPS accuracy study in an urban environment. PLOS ONE 14(7):e0219890 | 10.1371/journal.pone.0219890 | kısmen tam |
| 18 | Android Developers, `Location.getAccuracy()` | https://developer.android.com/reference/android/location/Location | tam |
| 19 | Chicco, D., Jurman, G. (2020) The advantages of the Matthews correlation coefficient (MCC) over F1 score and accuracy in binary classification evaluation. BMC Genomics 21:6 | 10.1186/s12864-019-6413-7 | künye |
