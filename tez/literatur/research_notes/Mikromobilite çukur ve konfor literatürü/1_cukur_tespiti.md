# Akıllı telefon / ivmeölçer ile çukur ve yol anomalisi tespiti (araba, bisiklet, e-scooter)

Not: Bu tur ~15 araç çağrısıyla sınırlı kaldı. Kaynak başına "okuma düzeyi" açıkça yazıldı. Kapsam hedefi (15-25 kaynak) KARŞILANMADI: aşağıda 11 kaynak var, yalnız 4'ünün tam metnine/PDF'ine bakıldı. Atıf bilgisi (cilt, sayfa, DOI) yalnız gördüğüm sayfada yazıyorsa verildi; yazmıyorsa "doğrulanmadı".

## 1. Temel çalışmalar nedir ve ne bildirdiler?

### Takeaway
Klasik çalışmalar (Pothole Patrol 2008, Nericell 2008, Mednis 2011) araba içindeki cihazlarda eşik / basit öğrenme kullandı; hepsi etiketli yol kesitlerinde yüksek, ama hız ve yerleşime duyarlı sonuç bildirdi. Ortak nokta: doğru-tespit tanımı (mesafe/zaman toleransı, bire bir eşleme) çoğunda tam açık değil ve "yanlış pozitif oranı" paydaları birbirinden farklı (örn. iyi yol pencereleri, tespit sayısı, bump sayısı).

### Cited Findings
- **Pothole Patrol (P2).** Eriksson, J., Girod, L., Hull, B., Newton, R., Madden, S., Balakrishnan, H. (2008). "The Pothole Patrol: Using a Mobile Sensor Network for Road Surface Monitoring." MobiSys '08, 17-20 Haziran 2008, Breckenridge, Colorado, ACM. (Sayfa aralığı ve DOI sayfada görülmedi, doğrulanmadı.) **Tam metin okundu (PDF, pdftotext).** — [PDF](https://people.cs.rutgers.edu/~badri/553dir/papers/sensor/mobisys08.pdf)
  - Donanım: 7 taksi (Boston), GPS 1 Hz + 380 Hz 3 eksenli ivmeölçer; GPS konum hatası tipik 5 m ortanca (çukur boyutundan büyük, yazarlar bunu yanlış-negatif yorumunda belirtiyor); sabit çubuk deneyinde konum standart sapması 3,3 m.
  - Süzgeçler: hız (hareketsiz/çok yavaş pencereler atılır), yüksek geçiren süzgeç, z-tepe (tz), xy-oranı (tx), hız/z-oranı (ts: hız arttıkça z eşiği yükselir). Eşikler (tz, tx, ts) eğitim verisinde skor en yüksek olacak şekilde seçildi (ızgara). Tespitler konuma göre kümelendi.
  - Etiketli veriden rastgele eğitim/test bölmesi, 100 tekrarın ortalaması: gerçek çukur sınıfı "çukur" raporlandı oranı %88,9 (ek gevşek-etiketli eğitimden önce) → %92,4 (sonra). Tablo 3'te "raporlanan çukurların yanlışı" (örn. genleşme derzi %2,7 → %0,3, demiryolu geçidi %8,1 → %7,3, rögar %0,3 → %0,0). Yazarlar bu tablodan 7,6 % yanlış pozitif çıkacağını, ama etiketli veride demiryolu vb. oranının gerçek yol dağılımını yansıtmadığını söylüyor.
  - Gevşek etiketli iyi yollarda tespit oranı: Storrow Dr. 3/1865 pencere (%0,16), Memorial Dr. 2/1781 (%0,12), I-93 5/2877 (%0,17), Binney St. 25/6887 (%0,63), Beacham St. (çok çukurlu) 231/1643 (%14). Özet iddia: iyi yollarda üst sınır %0,15; özet "iyi yol parçalarını %0,2'den az yanlış çukur sayıyor".
  - Kontrolsüz taksi verisi: 10 gün, 9730 km (2492 benzersiz km), 1,4 milyon pencere, 4131 "ciddi" tespit → kümelemeyle 2709 benzersiz çukur segmenti; en yüksek güvenli 48 tespit elle denetlendi; özette "raporlanan çukurların %90'ından fazlası onarım gerektiren anomali içeriyor".
  - Önemli yöntem notu: yazarlar duyarlılığı (yanlış negatif) hesaplayamayacağını söylüyor (sürücü çukurlardan kaçınır, GPS hatası, çukura tekerleğin değip değmediği bilinemez). Bire bir eşleme yok; değerlendirme pencere sınıflaması ve kümeleme sonrası el denetimi. Proje sayfası ayrıca "insan gözlemcinin kötü dediği yüzey koşullarının %75'i tespit, yanlış pozitif <%5, yanlışlar rögar/ızgara/döşeli yol" diyor (farklı bir değerlendirme; paydalar uyuşmaz, tam metinde doğrulanmadı: [proje sayfası](https://people.csail.mit.edu/hari/nmsweb/projects.ia/cartel/doku.php@id=p2_pothole_patrol.html)).
- **Nericell.** Mohan, P., Padmanabhan, V. N., Ramjee, R. (2008). "Nericell: Rich Monitoring of Road and Traffic Conditions using Mobile Smartphones." ACM SenSys '08, Raleigh NC, Kasım 2008. DOI 10.1145/1460412.1460444 (URL'den, sayfa no doğrulanmadı). **Yalnızca yazarlardan 39 sayfalık slayt (Ramjee 2009) okundu; asıl makale okunmadı.** — [slaytlar](https://microsoft.com/en-us/research/wp-content/uploads/2016/02/ramjee-nericellkaistmar2009.pdf), [özet sayfası](https://www.microsoft.com/en-us/research/project/nericell/)
  - Sanal yeniden yönlendirme (virtual reorientation): telefon yönü kestirilip araç eksenine çevriliyor; fren tespitinde iyi yönlü telefon yanlış negatif %11 / yanlış pozitif %16, yeniden yönlendirilmiş %11 / %18.
  - Çukur/tümsek: eğitim 5 km (44 tümsek), test 35 km (101 tümsek). Hız < 25 km/sa için z-sus (sürekli düşüş; 0,8 g, 20 ms): yanlış negatif %37, yanlış pozitif %14; hız ≥ 25 km/sa için z-peak (ani tepe): 1,45 g eşiğiyle yanlış negatif %3, yanlış pozitif %49; 1,75 g ile %41 / %8. Slayt, düşük hızda z-peak için de satırlar veriyor (%65/%21 ve %83/%0). "Yanlış pozitif %136" gibi değerler kesirler 100'ü aşıyor: payda tümsek sayısı (yani yanlış alarm / gerçek tümsek) görünüyor; bu payda yorumu slayttan çıkarımdır, makaleden doğrulanmadı.
  - Konumlama: GPS yerine GSM kule eşleşmesi önerildi (medyan hata 130 m, %90'lık dilim 610 m); bu çukur konumu için çok kaba.
  - Wu vd. (2020) Nericell'i "yanlış pozitif %5-10, yanlış negatif %20-30" diye özetliyor (ikincil, slaytlardaki sayılarla birebir uyuşmuyor: [Wu 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7583950)).
- **Mednis vd.** Mednis, A., Strazdins, G., Zviedris, R., Kanonirs, G., Selavo, L. (2011). "Real Time Pothole Detection using Android Smartphones with Accelerometers." DCOSS 2011 çalıştayı (yer/sayfa/DOI bu turda doğrulanmadı; yazar listesi ve venue **bellekten**, kaynaktan doğrulanmadı). **Makale okunmadı**: yalnızca arama özeti (EDI slaytlarından alıntı) ve ikincil atıflar. — [PDF (SciSpace/typeset, erişilemedi)](https://typeset.io/pdf/real-time-pothole-detection-using-android-smartphones-with-149ajgpnzc.pdf), [EDI slayt](https://www.edi.lv/wp-content/uploads/2019/07/MobiSensor.AM_.03.pdf) (404)
  - Dört algoritma: Z-THRESH, Z-DIFF, STDEV(Z), G-ZERO (serbest düşüş: tüm eksenlerde ~0 g; telefonun yönünden bağımsız çalışabilir).
  - Arama özetinde aktarılan slayt sayıları (doğrulanmadı): Z-DIFF doğru-pozitif %92 (0,2 g), STDEV(Z) %81 (0,2 g, pencere 20), Z-THRESH %78 (0,4 g); düşük hızlı kavşaklardaki çukurlar kaçıyor; küçük çukurların %50'si 10 tur boyunca tespit edildi. Wu vd. G-ZERO için en iyi doğru-pozitif oranı "%90" diye aktarıyor ([Wu 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7583950)). İki ikincil aktarım birbirinden farklı algoritmayı "en iyi" gösteriyor; asıl makale okunmadan hangisinin doğru olduğu söylenemez.
  - Başka bir ikincil yorum: Z-THRESH ve G-ZERO tepe değerine duyarlı, daha çok yanlış pozitif üretir ([arXiv 2511.11643 arama özeti](https://arxiv.org/pdf/2511.11643)).
- **Perttunen vd.** Perttunen, M., Mazhelis, O., Cong, F., Kauppila, M., Leppänen, T., Kantola, J., Collin, J., Pirttikangas, S., Haverinen, J. (2011). "Distributed Road Surface Condition Monitoring Using Mobile Phones." UIC 2011, Springer LNCS 6905, s. 64-78. DOI 10.1007/978-3-642-23641-9_8 (URL'den). **Yalnız arama özeti görüldü; sonuç sayıları okunmadı.** Araçlara yerleştirilmiş telefon verisiyle yol anomalisi için örüntü tanıma sistemi geliştirmeyi amaçlıyor. (Görevdeki tanımdaki yazar listesi yanlıştı; yukarıdaki liste PDF başlığından.) — [Springer](https://link.springer.com/doi/10.1007/978-3-642-23641-9_8)
- **RoADS (Seraj vd.).** Seraj, F., van der Zwaag, B. J., Dilo, A., Luarasi, T., Havinga, P. (2016). "RoADS: A Road Pavement Monitoring System for Anomaly Detection Using Smart Phones." SenseML 2014 çalıştayı, Springer LNCS 9546, Bölüm 7 (yaklaşık 2016). DOI 10.1007/978-3-319-29009-6_7 (URL'den). Dalgacık ayrışması + SVM; "araç tipi ve yer fark etmeksizin ağır anomalilerde yaklaşık %90 tutarlı doğruluk". Hassasiyet (sensitivity) sayısı bulunamadı; sayfa numarası, test protokolü okunmadı. **Yalnız özet/aktarım.** — [Twente kaydı](https://research.utwente.nl/en/publications/roads-a-road-pavement-monitoring-system-for-anomaly-detection-usi/), [Unpaywall](https://unpaywall.org/10.1007%2F978-3-319-29009-6_7)

### Inferences
- Çukur tespitinde "tespit oranı" paydaları üç farklı şeydir: etiketli pencere sınıflaması (P2), tümsek başına yanlış alarm (Nericell), pencere/olay başına TP (Mednis). Yüzdeler doğrudan karşılaştırılamaz; tez karşılaştırırken "bire bir 10 m eşleme + şans düzeyi" gibi daha sıkı bir protokol kullandığını vurgulayabilir.
- P2 ve Nericell, hız arttıkça eşiğin yükseltilmesi / hıza göre farklı detektör kullanılması gerektiğini bulmuş; tezin sabit 30 m/s² + 7,5 kat taban oranı tek tip kuralı bu bakımdan literatürle çelişmez ama hız bağımlılığını ayrı sınamamıştır.

### Gaps
- Mednis vd. tam metni, Nericell makalesi, Perttunen ve RoADS sonuç tabloları okunamadı (PDF erişimi/kopyalanamayan akış). Sayıları bu yüzden "ikincil, doğrulanmadı" olarak işaretlendi.
- Seraj vd. için "sensitivity" sayısı yok.

## 2. Bisiklet, e-scooter ve diğer mikromobilite

### Takeaway
Bisiklet için birkaç çalışma bulundu (eksenel izdüşüm, tutucu/cep/sırt çantası yerleşimleri); e-scooter için bulunan tek akıllı telefon IMU çalışması çukur değil zemin türü (yol/kaldırım) sınıflıyor. Doğrudan e-scooter çukur tespiti raporlayan hakemli çalışma bu turda bulunamadı.

### Cited Findings
- **Zang vd. 2018 (bisiklet, gidon).** Zang, K., Shen, J., Huang, H., Wan, M., Shi, J. (2018). "Assessing and Mapping of Road Surface Roughness based on GPS and Accelerometer Sensors on Bicycle-Mounted Smartphones." Sensors 18(3), 914. DOI 10.3390/s18030914. **Tam metin okundu (PMC).** — [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC5876687/)
  - Telefon gidon ortasında; ivmeölçer 100 Hz, GPS 1 Hz. Yönelim: telefon >5 sn hareketsizken ortalama ivme vektörü (1 g'ye normalize) referans alınıp ivme bu vektöre izdüşürülüyor (tezle aynı fikir: yerçekimi yönüne izdüşüm); 0,5 Hz yüksek geçiren süzgeç (tezin 0,4 Hz'ine yakın).
  - Çukur/tümsek: dikey ivmede eşik δa = 2 g üstü tepeler, çukur başına ≥ 2 tepe (ön ve arka tekerlek), aralarındaki süre δt = L/v (L = 1 m, v = 15,5 km/sa → ≈0,23 s) eşiğini aşmalı. Bu "ön-arka çift vuruş" fikri tezin çift vuruş sınamasıyla (CLAUDE.md) örtüşür.
  - Doğrulama: IRI için araç üstü lazer tarayıcı (Pearson r = 0,893, n = 9, p = 0,001); çukur/tümsek için İHA kamerası görüntüsü; 7 kesitte yalnız bir küçük çatlak (~0,7 cm) hariç tüm bisikletin geçtiği öğeler tespit edildi. **Duyarlılık/kesinlik/sayı raporlanmamış.** Test/ayar verisi ayrımı belirtilmemiş.
- **Wijerathne vd. 2017 (bisiklet, yerleşimden bağımsız).** Wijerathne, N., Viswanath, S. K., Hasala, M. S., Beltran, V., Yuen, C., Lim, H. (2017). "Towards Comfortable Cycling: A Practical Approach to Monitor the Conditions in Cycling Paths." arXiv:1712.05545 [cs.CY], 15 Aralık 2017. Yayınlandığı dergi/konferans doğrulanmadı. **PDF'in ilk sayfaları ve anahtar kelime taraması okundu; sonuç sayıları okunmadı.** Telefon rastgele yön/yerleşimde (gidonda, ön çantada, elde, sırt çantasında); sanal yeniden yönlendirme, Euler açılarıyla (Nericell tarzı), dalgacık tabanlı gürültü giderme (eşik ölçeği 0,6745), 50 Hz kullanılmış; bump tespiti için Z-eşik algoritmasının geliştirilmiş sürümü. — [arXiv](https://arxiv.org/pdf/1712.05545)
- **BikeVibes (ORNL / IWCTS 2022).** Telefon ivmeölçeriyle bisiklet yolu pürüzlülüğünü kitle kaynaklı toplar; IRI'nin bisikletçi hissini yansıtmayabileceğini savunur. Yazar listesi/sayılar okunmadı. — [bildiri](https://cusg.ornl.gov/workshops/IWCTS2022/proceeding/papers/paper2.pdf) (yalnız arama özeti)
- **E-scooter yüzey tanıma.** Eweida, A., Segol, N., Freydin, M., Sfaradi, N., Or, B. (2023). "Surface Recognition for e-Scooter Using Smartphone IMU Sensor." arXiv:2302.12720 (4 sayfa); ilişkili yayın DOI 10.1109/ICSIP57908.2023.10270978 (ICSIP 2023; venue adı sayfada açık değil). Yol / kaldırım ikili sınıflaması, derin ağlar ve klasik ML karşılaştırması. **Yalnız özet sayfası okundu**; özet nitel, sayı verilmiyor. — [arXiv](https://arxiv.org/abs/2302.12720)
- **E-scooter engel tespiti (kamera + IMU).** "Real-Time Roadway Obstacle Detection for Electric Scooters Using Deep Learning and Multi-Sensor Fusion", arXiv:2504.03171 (2025); IMU yüzey titreşimiyle hedef sınıfları seçip kamera (YOLO) engeli tespit ediyor. **Yalnız arama özeti**, yazarlar/sayılar kayıt dışı. — [arXiv](https://arxiv.org/abs/2504.03171)
- Bisikletle ilgili ek başlıklar (yalnız arama sonucu başlığı olarak görüldü, okunmadı): sırt çantasındaki telefon çalışması (IEEE, [belge 10460796](https://ieeexplore.ieee.org/document/10460796/keywords)), Springer bölümü 10.1007/978-3-030-22666-4_25 ([bağlantı](https://link.springer.com/10.1007/978-3-030-22666-4_25)).

### Inferences
- Zang vd. (gidon, 100 Hz, izdüşüm + ~0,5 Hz yüksek geçiren, çift vuruş) tezin sinyal hazırlığına en yakın yayındır; ancak eşik 2 g (≈19,6 m/s²) ham tepe, tezdeki 30 m/s² ve yerel taban oranı ise farklı tasarım. Duyarlılık/kesinlik vermedikleri için sonuç kıyası yapılamaz.
- E-scooter için çukur-duyarlılık literatürü bu turda boş çıktı: tezin bu alandaki yeniliği iddiası için bu "boşluk" ancak daha kapsamlı arama (Scopus/WoS) ile kanıtlanabilir.

### Gaps
- E-scooter / mikromobilite çukur tespiti (duyarlılık, kesinlik) yayınları bulunamadı; var olabilir.
- Wijerathne vd. sonuç sayıları, yayın yeri; BikeVibes yazarları okunamadı.

## 3. Yönelim, örnekleme hızı, hız bağımlılığı, montaj

### Takeaway
Yaygın yaklaşım: yerçekimi (sakin ortalama) ya da Euler açılarıyla araç eksenine yeniden yönlendirme; 50-380 Hz örnekleme; hıza göre eşik değiştirme. Tezin 0,4 Hz yüksek geçiren + yerçekimi izdüşümü literatürle uyumlu.

### Cited Findings
- Wu vd. 2020: telefon araç arka koltuğunda, ~30 ± 5 km/sa; ivmeölçer 50 Hz istendi, gerçekte ~43-47 örnek/sn, B-spline ile 50 Hz'e yeniden örneklendi; GPS 1 Hz. İki adımlı yeniden yönlendirme (önce yerçekimi, sonra fren/ivmelenme olaylarıyla Euler açıları); 11. derece Butterworth yüksek geçiren 2 Hz; pencere 64 örnek, %50 örtüşme (~1,28 sn ≈ 10 m yol); hız < 3 m/s, RMS toplamı < 1,2 m/s², RMSx/RMSz < 0,25 pencereleri reddediliyor. — [Wu vd. 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7583950)
- P2: ivmeölçer yerleşimi (merkez, sağ, torpido gözü) z-sinyalini değiştiriyor (Şekil 4); hız/z oranı süzgeci yüksek hızda eşiği yükseltiyor. — [Eriksson vd. 2008](https://people.cs.rutgers.edu/~badri/553dir/papers/sensor/mobisys08.pdf)
- Nericell: düşük hızda (<25 km/sa) z-sus, yüksek hızda z-peak; yön kestirimi sanal yeniden yönlendirmeyle (yukarıda). — [slaytlar](https://microsoft.com/en-us/research/wp-content/uploads/2016/02/ramjee-nericellkaistmar2009.pdf)
- Sattar vd. 2018 incelemesi: akıllı telefon sensörleri düşük frekansta örnekler, eksik örnekleme doğruluğu düşürür; eşik, ML ve DTW yöntemlerinin hiçbiri araç, hız ve yerleşimde sağlam değil; jiroskop/doğrusal ivme ile sensör füzyonu ve yeniden yönlendirme yerleşim duyarlılığını azaltır; yöntemleri karşılaştırmak zor (veri/algoritma paylaşılmıyor, eşik belirleme belirsiz). — [Sattar vd. 2018](https://www.mdpi.com/1424-8220/18/11/3845)
- Wijerathne vd.: farklı telefonlar aynı olayı farklı ölçer; yerleşim bump algısını değiştirir (ikincil okuma, sayısız). — [arXiv](https://arxiv.org/pdf/1712.05545)

### Inferences
- Tezin 125 Hz / 0,4 Hz yüksek geçiren / yerçekimi izdüşümü kombinasyonu Zang (100 Hz, 0,5 Hz) ile çok benzer; P2 ve Wu'daki hıza bağlı eşik ya da hız penceresi (3 m/s altı reddi) tezin hız ≥ 3 km/sa koşuluyla kıyaslanabilir ama farklı birimdedir (3 km/sa ≈ 0,83 m/s; Wu 3 m/s ≈ 10,8 km/sa).

### Gaps
- Gidon / cep / torpido karşılaştırmasını sayısal veren ayrı çalışma bu turda okunamadı.

## 4. Raporlanan duyarlılık/kesinlik ve doğru-pozitif tanımları, bağımsız test

### Takeaway
Okunan çalışmalardan yalnız Wu vd. (2020) açıkça duyarlılık/kesinlik/F1 verir ama rastgele pencere bölmesiyle (aynı yollar, tekrarlar) ve konum tabanlı bire bir eşleme olmadan; P2 rastgele bölme + ayrı gevşek etiketli veri kullanır; kaçırılan (yanlış negatif) hesabı yok. Bağımsız, bire bir mesafe eşlemesiyle şans düzeyi düzeltmeli rapor bu turda bulunmadı.

### Cited Findings
- Wu vd. 2020 (Sensors 20(19), 5564, DOI 10.3390/s20195564; tam metin okundu): Hangzhou, 3 rota (51,8 km iyi, 29,4 km kötü, 25,7 km çok kötü); gerçek değer video ile elle pencere etiketleme (normal / enine / çukur); son küme 4088 pencere (3061 normal, 474 çukur, 13 enine); rastgele 70:30 bölme × 100 tekrar. Rastgele orman (zaman + frekans özellikleri): çukur kesinlik 0,885, duyarlılık 0,750, F1 0,812, test doğruluğu 0,957; lojistik regresyon 0,851 / 0,734 / 0,788; SVM 0,908 / 0,642 / 0,752. Veri kümeleri arası: tüm veriyle eğitip kötü yol verisinde test: duyarlılık 0,260, F1 0,396; yalnız kötü yolla eğit-test F1 0,551; "çok kötü" yol verisiyle F1 0,853 → yol türüne özgü model gerekiyor. — [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC7583950)
  - Aynı çalışma literatür sayılarını aktarıyor: Nericell yanlış pozitif %5-10 / yanlış negatif %20-30; Mednis G-ZERO en iyi doğru pozitif %90; TERM hız tümseklerinin %90'ı, çukurların %85'i; Singh vd. DTW %88,7 çukur; Pothole Patrol %92,4 doğruluk (ikincil, birbirleriyle aynı ölçüte dayanmıyor).
- Eriksson vd. 2008: aynı-veri rastgele bölme (100 tekrar) + ayrı 10 günlük kontrolsüz veri (yalnız yanlış pozitif tahmini ve el denetimi). — [PDF](https://people.cs.rutgers.edu/~badri/553dir/papers/sensor/mobisys08.pdf)
- Nericell: eğitim 5 km / test 35 km ayrı sürüşler (slayt; kendi verisi). — [slaytlar](https://microsoft.com/en-us/research/wp-content/uploads/2016/02/ramjee-nericellkaistmar2009.pdf)
- Zang vd. 2018: bisiklet; çukur için duyarlılık/kesinlik yok, İHA görüntüsü doğrulama. — [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC5876687/)
- Derin öğrenme tarafı: "ETLNet: An Efficient TCN-BiLSTM Network for Road Anomaly Detection Using Smartphone Sensors", Ansari, M. F., Sandilya, R., Javed, M., Doermann, D., arXiv:2412.04990 (6 Aralık 2024); PVS veri kümesi (3 araç, 9 veri kümesi), pencere boyutları (200-500 örnek), farklı araçlar arası genelleme deneyi; ayrıca özette F1 değeri bildirilen cümle var ama sayı okunmadı. Önceki çalışmalar için aktardığı doğruluk değerleri %75 - %98,59 aralığında (ikincil). **PDF'in giriş ve deney bölümü okundu, ana sonuç tabloları okunmadı.** — [arXiv](https://arxiv.org/pdf/2412.04990)
- Lee vd. 2021 "Detection of Road-Surface Anomalies Using a Smartphone Camera and Accelerometer", Sensors (PMC7830004); 2020 "Abnormal Road Surface Recognition Based on Smartphone Acceleration Sensor", Sensors (PMC7013573; arama özeti: çukur doğruluğu %96,03, tümsek %94,12); Dapeng Dong vd. 2021 (Maynooth; arama özeti: k-means, ortalama doğruluk %84). Bunlar yalnız arama özetidir, okunmadı. — [PMC7013573](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7013573/), [PMC7830004](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7830004/), [Maynooth PDF](https://mural.maynoothuniversity.ie/18614/1/DapengDongSmart2021.pdf)

### Inferences
- Okunan çalışmaların hiçbiri "şansla beklenen eşleşme"yi (tezdeki ~%35) raporlamıyor; tezin %64 / %63 sonucu mutlak sayı olarak P2 / Wu'nun yüksek değerlerinden düşük görünür, ama onlar pencere sınıflaması / rastgele bölme (sızıntı riski) olduğu için aynı ölçütte değil.
- Wu vd.'nin tüm veriyle eğitip kötü yolda test sonucu (duyarlılık 0,26) bağımsız/farklı koşulda büyük düşüş örneğidir; geliştirme → test gecesinde (%82 → %64) düşüş bu örüntüyle uyumlu.

### Gaps
- Bire bir mesafe (≤ 10 m) eşlemesiyle çukur duyarlılık/kesinlik bildiren bağımsız-test çalışması bulunamadı; olabilir, aranmadı yeterince.

## 5. Derleme / anket makaleleri

### Takeaway
Sattar vd. (2018) ana kaynak derleme; ayrıca arama sonuçlarında 2020 sonrası derleme ve veri kümesi çalışmaları göründü ama okunmadı.

### Cited Findings
- Sattar, S., Li, S., Chapman, M. (2018). "Road Surface Monitoring Using Smartphone Sensors: A Review." Sensors 18(11), 3845. DOI 10.3390/s18113845. **Tam metnin ilk ~100 000 karakteri okundu.** Boru hattı: algılama, ön işleme, özellik çıkarma, son işleme, değerlendirme. Yöntem aileleri: eşik, DTW, ML. Sonuçlar: hibrit eşik+ML önerisi; gerçek zamanlı telefon üstü işleme az test edilmiş; kitle kaynaklı birleştirmede GPS/hücresel konum hatası on metreleri bulabilir; yöntemler karşılaştırılamıyor. Bir alıntı: Chen vd. (CRSM) %90 doğruluk, yanlış alarm neredeyse sıfır; Fox vd. ≥ 10 araç, 50 km/sa ile %90 doğruluk. Tablo 4 sayıları okunamadı. — [MDPI](https://www.mdpi.com/1424-8220/18/11/3845), [PMC6263868](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6263868/)
- Ek (yalnız başlık/özet, okunmadı): "Smartphone Sensing of Road Surface Condition and Defect Detection" ([PMC8401562](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8401562/)); 2019 Springer derlemesi s12544-019-0380-6 ([bağlantı](https://link.springer.com/10.1186/s12544-019-0380-6)), ~130 çalışmayı kapsadığı söylenen derleme (arama özeti); "Harnessing Smartphone Sensors for Enhanced Road Safety: A Comprehensive Dataset and Review" arXiv:2411.07315 ([bağlantı](https://arxiv.org/pdf/2411.07315)); "Intelligent Pothole Detection and Road Condition Assessment" arXiv:1710.02595 ([bağlantı](https://arxiv.org/pdf/1710.02595)).

### Inferences
- Sattar vd.'nin "yöntemler karşılaştırılamıyor, veri/eşikler belirsiz" tespiti, tezin donmuş kod + ön kayıtlı eşik + açık eşleme kuralı yaklaşımını yöntemsel katkı olarak çerçeveler.

### Gaps
- Sattar Tablo 4 ve 2019 sonrası derlemelerin ayrıntısı okunmadı; iki sonraki derleme için tam atıf (yazar, cilt, sayfa) eksik.
