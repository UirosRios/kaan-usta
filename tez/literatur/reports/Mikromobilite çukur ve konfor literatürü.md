# Çukur ve konfor literatürü tezin yerini gösteriyor

## Kısa özet

Akıllı telefonla çukur tespiti 2008'den beri çalışılıyor, ama alan neredeyse bütünüyle otomobil üzerinde gelişti. Taranan çalışmaların bildirdiği başarı oranları çoğunlukla %80 ile %95 arasında. Bu oranların çoğu pencere sınıflamasından, eşiklerin aynı veriyle ayarlanmasından ya da aynı yolların rastgele bölünmesinden geliyor ve derlemeler sonuçların birbiriyle karşılaştırılamadığını açıkça yazıyor [1-5]. Bisiklet ve e-scooter çalışmaları çoğunlukla yüzey türünü ya da genel pürüzlülüğü sınıflıyor [6-8]. E-scooter'da sürücünün işaretini referans alıp ayrık çukurları bire bir eşleştirerek duyarlılık ve kesinlik bildiren bir çalışma bu taramada bulunamadı. Konfor tarafında bisiklet çalışmaları ölçülen titreşimle bisikletlilerin değerlendirmesi arasında güçlü ilişkiler aktarıyor, ama bu ilişkiler çok sürücülü ve güzergâh ya da sokak düzeyinde ortalanmış verilerden geliyor [9, 10]. E-scooter'ın tabanında ISO 2631-1'e göre ağırlıklandırılmış titreşim asfaltta da parke taşında da 2 m/s² ya da üstünde bildiriliyor [11, 12]. Sürücünün gövdesinde ölçüldüğünde ise asfaltta 0,5-1,3 m/s²'ye iniyor, kilit parkede 2,6-3,4 m/s² kalıyor [13]. Yani tezdeki 17 sokağın hepsinin en üst sınıfa düşmesi hem aracın hem de ölçümün gidonda yapılmasının sonucu olabilir. Değerlendirme yöntemi için en yakın dayanak zaman serisinde olay tespiti yazınından geliyor: toleranslı eşleştirme başarıyı şişirir, bu yüzden şansla beklenen düzey hesaplanmalıdır [14, 15]. Ayarın yapıldığı veride ölçülen başarı iyimserdir, bağımsız test ve sonuçlardan önce yazılmış bir analiz planı gerekir [16, 17]. Büyük dil modellerinin kodunu ölçen kıyaslamalar gerçekçi bilimsel görevlerde düşük başarı bildiriyor, CBS kıyaslamaları ise kodu uzman iş akışına benzerliğiyle ölçüyor [18, 19]. Bir dil modelinin tasarlayıp yazdığı sensör algoritmasını insan referansına karşı sahada sınayan bir çalışma taramada çıkmadı. Türkiye'den en yakın çalışma tezin kendi bölümünden: Ozoglu ve Gökgöz otomobildeki telefonun titreşim verisiyle çukurları evrişimli sinir ağıyla bulmuş ve yeni güzergâhlarda sınamıştır. Çalışma Özoğlu'nun doktora tezine dayanıyor [20, 21]. Türkçe e-scooter yazını çoğunlukla kullanım, güvenlik ve düzenleme üzerine [22, 23]. YÖK Ulusal Tez Merkezinde e-scooter titreşimini ISO 2631-1'e göre ölçen iki yüksek lisans tezi var, ama ikisinde de çukur tespiti ya da sürücü puanı yok [13, 24]. Bu tablo içinde tez küçük (tek sürücü, tek test gecesi, 17 sokak) ama sıkı kurulmuş bir vaka olarak duruyor: kod test öncesinde donduruldu, test ayrı sokaklarda yapıldı, eşleştirme bire bir kuruldu ve sonuç şans düzeyiyle birlikte raporlandı. Tezin sayıları literatürdeki oranlardan düşük görünür, fakat aynı şeyi ölçmezler.

## Bu rapor neye dayanıyor

Rapor dokuz araştırma notuna (dokuzuncusu sonradan yapılan YÖK taraması) ve kaynak doğrulama dosyasına dayanıyor. Notlarda geçen 191 kaynağın künyesi Crossref, arXiv ya da kaynağın kendi sayfasıyla denetlendi: 147'si doğrulandı, 11'inde yazar, yıl ya da dergi düzeltildi, 17'si Crossref dışında ama sayfası açıldı, 10'u doğrulanamadı, 6'sı bulunamadı. Metinde yalnız ilk üç gruptan kaynaklara atıf var. Künyenin doğrulanması içeriğin de doğrulandığını göstermiyor: sayıların bir kısmı tam metinden, bir kısmı yalnız özetten, bir kısmı da başka bir kaynağın aktarımından alındı. Bu yüzden her sayının yanında parantez içinde okuma düzeyi yazıyor: (tam metin), (özet) ya da (ikincil). Hakemli sürümü bulunamayan arXiv kayıtları "hakemsiz ön baskı" diye işaretlendi. Taramalar sınırlıydı: Scopus ve Web of Science taranmadı. YÖK Ulusal Tez Merkezi sonradan ayrıca tarandı: 81 arama yapıldı, 331 kayıt elendi, 32 tezin özeti ve en yakın üçünün tam metni okundu. YÖK'ten eklenen tezlerin künyesi YÖK'ün kendi kaydından alındı. Bu taramada doğrulanamayan iki kaynak (Süleyman Demirel ve ODTÜ tezleri) bulundu. YÖK'te lisans bitirme çalışmaları yer almıyor. Raporda "bulunamadı" her yerde "bu taramada bulunamadı" demektir, literatürde olmadığını göstermez. Kaynak numaraları bu raporda ilk geçiş sırasına göre verildi. Tezde kaynaklar tezin kendi sırasına göre yeniden numaralanmalı.

## 1. Çukur tespiti: yüksek oranlar, gevşek ölçütler

### Literatür ne diyor

Alanın başlangıcı sayılan Pothole Patrol çalışmasında Boston'da yedi taksiye 380 Hz'lik ivmeölçer ve 1 Hz'lik GPS konmuş, hızla birlikte yükselen bir dikey ivme eşiği dâhil birkaç süzgeç kullanılmış, eşikler eğitim verisinde ızgara taramasıyla seçilmiştir [1]. Etiketli veri 100 kez rastgele bölündüğünde gerçek çukurların **%92,4'ü** çukur diye sınıflanmış, iyi yollarda pencerelerin %0,2'sinden azı yanlış alarm vermiştir (tam metin). Yazarlar kaçırılan çukur oranını hesaplayamadıklarını açıkça yazar: sürücüler çukurlardan kaçınır, tekerleğin çukura değip değmediği bilinmez ve GPS'in ortanca konum hatası (yaklaşık 5 m) çukurun boyutundan büyüktür. Nericell aynı yıl araç içindeki telefonda düşük hız (25 km/sa altı) ve yüksek hız için ayrı dedektörler kullanmıştır [25]. Bu çalışmanın sayıları yalnız yazarlardan birinin konferans slaytlarından okunabildi: 25 km/sa altında kaçırma %37, yanlış alarm %14 (hakemsiz sunum) [26]. Bazı oranların %100'ü aşması, paydanın tümsek sayısı olduğunu düşündürüyor. Bu sayılar makalenin kendisi okunmadan teze konmamalı. Mednis ve ark. dört basit eşik algoritmasını aynı gün aynı yolda yapılan 10 turla ayarlamış ve yine aynı veriyle değerlendirmiştir (tam metin) [2]. Yer gerçeğine 15 m'den yakın olan ve 10 turun en az 4'ünde bulunan çukur doğru sayılmış, en iyi algoritma (Z-DIFF) %92 doğru pozitif oranına ulaşmış, ayrı bir test kümesi kullanılmamıştır. Perttunen ve ark. 38 Hz'lik telefon verisinde hızdan bağımsız özniteliklerle destek vektör makinesi eğitti ve aynı çukurun hem eğitime hem teste düşmemesi için çapraz doğrulama katlarını ardışık pencerelerden kurdu (tam metin). En iyi sonuç %3 yanlış pozitif ve %18 yanlış negatif oranıdır [27]. RoADS ve yapay sinir ağıyla yapılan bir başka çalışma yaklaşık %90 başarı bildirir (ikisi de özet) [28, 29].

Sonraki çalışmalar makine öğrenmesine yöneldi. Wu ve ark. otomobilin arka koltuğundaki telefonla toplanan ve videodan etiketlenen pencereleri rastgele ormanla sınıfladı ve rastgele 70:30 bölmede çukur için kesinlik 0,885, duyarlılık 0,750, F1 0,812 buldu (tam metin) [3]. Aynı çalışmada bütün veriyle eğitilen model kötü yol verisinde sınandığında duyarlılık 0,260'a düşmüş ve yazarlar her yol türü için ayrı model gerektiği sonucuna varmıştır. Dong ve Li 16 Hz'lik veride denetimsiz kümelemeyle çalışıp tespitleri ±4,9 m'lik GPS toleransıyla elle etiketlenmiş bloklarla eşledi (tam metin). Duyarlılık %87 iken kesinlik yalnız %46'da kaldı. Yazarlar tek yol, tek araç ve tek telefon kullanıldığını genellemenin sınırı olarak yazar [30].

Tezin yapıldığı bölümden (YTÜ Harita Mühendisliği) Ozoglu ve Gökgöz aynı soruyu otomobilde ve derin öğrenmeyle ele almıştır (tam metin) [20]. Çalışmada araca sabitlenen bir iPhone 7'nin üç eksenli ivmeölçer ve jiroskop verisi ile konumu bir iOS uygulamasıyla kaydedildi. Ölçümler tek sürücüyle, kuru asfaltta ve en çok 50 km/sa hızla yapıldı. Çukurları araçtaki ikinci bir kişi başka bir telefonla elle işaretledi, iki cihaz da QR koduyla eşlenip zamanda hizalandı. Yani referans, tezdeki gibi, insanın işaretidir. Altı oturumda yaklaşık iki saatlik veri toplanmıştır. İstenen 100 Hz'lik örnekleme gerçekte saniyede 85-90 örnek olduğu için sinyal saniyede 1000 örneğe ara değerle çıkarılmıştır. Her işaretin çevresindeki 4 sn'lik bölgenin altı bileşenli sinyali 6 × 4000 piksellik bir görüntüye çevrilip evrişimli sinir ağıyla sınıflandı. Beş model ve on deneyin sonunda, 1132 örneğin 70/30 bölünmesiyle en iyi doğrulama doğruluğu %93,24 bulundu (Model 5). Model daha sonra tamamen yeni üç güzergâhta, 187 veri noktasında, iki aşamalı olarak (modelin etiketi ve saha gözlemi) sınanmıştır. Makalenin Çizelge 5'indeki "tahmin doğruluğu", modelin çukur dediği yerlerden (A) sahada çukur (C) ya da kasis (D) olarak doğrulananların payıdır, yani (C+D)/A. Bu oran güzergâhlarda %86,2 (25/29), %87,5 (21/24) ve %80,0 (12/15) çıkmıştır. Aynı çizelgeden hesaplanan toplam 58/68 (%85,3), yalnız çukurlar sayılırsa 45/68 (%66,2) eder. Bu iki toplam makalede yazmıyor, çizelgeden hesaplandı. Bu ölçü tezdeki kesinliğe yakındır. Çalışmanın amacı doğrultusunda "çukur değil" etiketli veriler ayrıntılı incelenmediği için kaçırılan çukurların oranı (duyarlılık) raporlanmamıştır. Yazarlar modelin bazı kasisleri çukur sayabildiğini, yalnız tekerleğin değdiği çukurları bulabileceğini ve farklı çevre koşullarına genellemenin sonraki çalışmalara kaldığını belirtir. Makale Özoğlu'nun aynı bölümde Gökgöz danışmanlığında yaptığı doktora tezine dayanıyor (tam metin) [21]. Tezde aynı çizelgenin yanında bir hata matrisi de var: hassasiyet (kesinlik) 0,80-0,88, duyarlılık üç güzergâhta 1, doğruluk 0,84-0,89. Üçüncü güzergâhın hassasiyeti metinde 0,85 yazıyor, çizelgeden 12/15 = 0,80 çıkıyor. Matris yalnız modelin 0,5 ve üstü değer verdiği, sahada bakılan noktaları içeriyor: çizelgeden yeniden hesaplandığında doğru negatifler 0,5-0,95 aralığında olup sahada çukur çıkmayan noktalardır. 0,5'in altındaki noktalara ve modelin hiç işaretlemediği yerlere sahada bakılmadığı için duyarlılığın 1 çıkması güzergâhta kaçırılan çukur olmadığını göstermez. Tezde bu durum bir eleştiri olarak değil, iki değerlendirme düzeninin farkı olarak anlatılmalı.

Derlemelerin ortak tespiti, sonuçların karşılaştırılamadığıdır. Sattar ve ark. eşik, dinamik zaman bükmesi ve makine öğrenmesi yöntemlerinin hiçbirinin araç, hız ve telefonun yerleşimi değişince sağlam kalmadığını, veri ve algoritmalar paylaşılmadığı ve eşik seçimi belirsiz olduğu için yöntemlerin kıyaslanamadığını yazar (tam metnin büyük kısmı) [4]. Carlos ve ark. en yaygın eşik sezgisellerini ilk kez ortak bir veri kümesinde yan yana koymuş, STDEV(Z)'yi en iyi sezgisel, öznitelikleri birleştiren destek vektör makinesini hepsinden iyi bulmuştur (özet) [31]. 173 makaleyi inceleyen Manoni ve ark. eşik yöntemlerini basit, gerçek zamana uygun ve yüksek doğruluk bildiren yöntemler olarak tanımlar. Ama bu yöntemler farklı bozulma türlerini ayıramaz ve tekrarlanabilirlik için sık sık yeniden kalibrasyon ister. Aynı derleme titreşim verisinde veri toplama ve ön işleme standardı olmadığını, açık veri kümelerinin az olduğunu vurgular (tam metin) [5]. Sayıların el değiştirirken nasıl bozulduğuna dair küçük bir örnek de bu taramada çıktı: Wu ve ark. Mednis ve arkadaşlarının en iyi algoritmasını G-ZERO (%90) diye aktarırken tam metinde en iyi algoritma Z-DIFF'tir (%92) [2, 3].

Mikromobilitede yazın incedir. Tezin sinyal hazırlığına en yakın yayın Zang ve arkadaşlarının bisiklet çalışmasıdır (tam metin) [6]. Telefon gidonun ortasındadır, ivmeölçer 100 Hz, GPS 1 Hz örnekler. İvme, telefon durgunken ölçülen yerçekimi yönüne izdüşürülür ve 0,5 Hz'lik yüksek geçiren süzgeçten geçirilir. Çukur ya da tümsek için 2 g'yi aşan en az iki tepe (ön ve arka tekerlek) ve aralarında, tekerlekler arası uzaklığın hıza bölümünden uzun bir süre aranır. Doğrulama İHA görüntüsüyle yapılmış, yedi kesitte küçük bir çatlak dışında bisikletin geçtiği bütün öğeler bulunmuş, ama duyarlılık ve kesinlik sayı olarak verilmemiştir. E-scooter çalışmaları ise çukur değil yüzey türü sınıflıyor. Eweida ve ark. telefonun ataletsel ölçüm biriminin (IMU) verisiyle yol ile kaldırımı ayırır, özette sayı yoktur [7]. Pérez-Zuriaga ve ark. e-scooter için düşük maliyetli bir veri toplama düzeni kurmuş, ayrık çukur tespiti yapmamış, dikey ivme tepelerinin bozulmaları gösterebileceğini yalnız önermiştir (tam metin) [8]. Cafiso ve ark. bisikleti ve e-scooter'ı yol izleme aracı olarak kullanır. Aktarıldığına göre dikey ivmenin RMS değeri orta şiddetteki çatlaklarla ilişkilidir (ikincil) [32].

**Çizelge 1.** Taranan çukur tespiti çalışmaları ve bu tez. Satırlar aynı şeyi ölçmez: payda, referans ve test düzeni farklıdır.

| Çalışma | Araç ve sensör | Referans | Doğru sayılma kuralı | Test düzeni | Bildirilen sonuç | Okuma |
|---|---|---|---|---|---|---|
| Pothole Patrol [1] | 7 taksi, 380 Hz ivme, 1 Hz GPS | Etiketli yol kesitleri, el denetimi | Pencere sınıflaması, bire bir eşleştirme yok | Aynı veriden 100 kez rastgele bölme; ayrı 10 günlük veride yalnız yanlış alarm | Çukurların %92,4'ü bulundu; kaçırma hesaplanamadı | Tam metin |
| Nericell [25, 26] | Araç içi telefon | Slaytta açık değil | Slaytta açık değil | Eğitim 5 km, test 35 km | 25 km/sa altında kaçırma %37, yanlış alarm %14 | Yalnız slayt |
| Mednis ve ark. [2] | Otomobil, 4 Android telefon | Aynı gün elle işaretleme | 15 m içinde ve 10 turun en az 4'ünde | Eşikler değerlendirilen veriyle ayarlandı | Z-DIFF %92 doğru pozitif | Tam metin |
| Perttunen ve ark. [27] | Telefon, 38 Hz ivme, 1 Hz GPS | Etiketli pencereler | Pencere sınıflaması | Ardışık katlı 5 katlı çapraz doğrulama | %3 yanlış pozitif, %18 yanlış negatif | Tam metin |
| Wu ve ark. [3] | Otomobil, telefon yaklaşık 50 Hz | Videodan pencere etiketi | Pencere sınıflaması | Rastgele 70:30 bölme, 100 tekrar; yol türleri arası sınama | F1 0,812; başka yol türünde duyarlılık 0,260 | Tam metin |
| Dong ve Li [30] | Otomobil, telefon 16 Hz | Elle etiketli bloklar | ±4,9 m GPS toleransı | 16 sürüş birbirine karşı | Duyarlılık %87, kesinlik %46 | Tam metin |
| Ozoglu ve Gökgöz [20]; Özoğlu [21] | Otomobil, iPhone 7, 85-90 Hz | Araçtaki ikinci kişinin işareti | İşaret çevresinde 4 sn'lik bölge; testte modelin işaretlediği yerlerde saha gözlemi | 70/30 bölme; tamamen yeni üç güzergâh | Doğrulama %93,24; yeni güzergâhlarda (C+D)/A %80,0-87,5; doktora tezinde duyarlılık 1 (yalnız sahada bakılan noktalar) | Tam metin |
| Zang ve ark. [6] | Bisiklet gidonu, telefon 100 Hz | İHA görüntüsü | Sayı verilmemiş | Ayar ve test ayrımı yok | Bir küçük çatlak dışında hepsi bulundu | Tam metin |
| Bu tez | E-scooter gidonu, telefon 125 Hz, 1 Hz GPS | Sürücünün kumandayla basışı | Aynı geçişte bire bir, 10 m (Macar yöntemi) | Geliştirme verisiyle ayar, kod donduruldu, ayrı sokaklarda test gecesi | Test: duyarlılık 0,64, kesinlik 0,63; şansla beklenen 0,35 | (kendi verisi) |

### Bizim çalışmamızla ilişkisi

Tezin sinyal hazırlığı Zang ve arkadaşlarınınkine çok yakın: gidonda telefon, yerçekimi yönüne izdüşüm, 0,4 Hz'lik yüksek geçiren süzgeç (onlarda 0,5 Hz) ve 125 Hz örnekleme (onlarda 100 Hz) [6]. Karar kuralı ise farklı. Zang ve ark. sabit bir eşik (2 g, yaklaşık 19,6 m/s²) ve ön-arka tekerlek çift vuruşu kullanır. Tez ise 30 m/s²'lik mutlak eşiğin yanına, tepenin çevresindeki ±5 sn'lik zeminin ortancasına göre bir belirginlik koşulu (en az 7,5 kat) ekler. Tezde sonradan yapılan çift vuruş sınaması Zang ve arkadaşlarının kuralındaki izi arıyordu ve bir keşif analizi olarak yazılmalı. Pothole Patrol ve Nericell eşiği hıza göre değiştirir ya da hıza göre ayrı dedektör seçer [1, 25]. Tezde hız yalnız "hız en az 3 km/sa" koşuluna giriyor, tespitin hıza bağlılığı ayrıca sınanmadı. Tezin sınırları arasında bu da anılabilir.

Çizelge 1'deki oranlar tezin test sonucuyla (duyarlılık **0,64**, kesinlik **0,63**) aynı ölçekte okunmamalı, çünkü dört şey farklı. Payda farklı: çoğu çalışma pencere ya da blok sınıflar, tez olay sayar. Test düzeni farklı: Mednis ve ark. eşikleri değerlendirdikleri veriyle ayarlamış, Wu ve ark. aynı yolların pencerelerini rastgele bölmüştür, yani komşu pencereler hem eğitime hem teste düşebilir. Perttunen ve arkadaşlarının bunu önlemek için ardışık katlar kullanması riskin bilindiğini gösteriyor [2, 3, 27]. Eşleştirme kuralı farklı: Mednis ve arkadaşlarının 15 m ve "10 turun en az 4'ü" kuralı bire bir değildir, bir yer gerçeği birden çok tespiti doğru saydırabilir. Referans farklı: video, elle işaretleme ya da araçtaki ikinci kişi yerine tezde referans sürücünün kendi basışıdır. Ölçüt sabit tutulduğu için anlamlı olan karşılaştırma tezin kendi içindeki düşüştür: ayarın yapıldığı geliştirme verisinde duyarlılık 0,82, kesinlik 0,68 (F1 0,74) iken bağımsız test gecesinde 0,64 ve 0,63. Bu düşüşün yönü Wu ve arkadaşlarının başka yol türünde gördüğü düşüşle ve Manoni ve arkadaşlarının "eşik yöntemleri yeniden kalibrasyon ister" tespitiyle uyumlu [3, 5]. Eşleştirme kuralının ne kadar belirleyici olduğu tezin kendi verisinde de görüldü: daha önce denenen, geçiş sınırı olmayan ve bire bir olmayan bir en yakın komşu eşleştirmesi aynı veride %73,5 ve %82 gibi oranlar veriyordu.

Ozoglu ve Gökgöz ile Özoğlu'nun doktora tezi bu tezin en yakın yerli öncülü [20, 21]. Problem aynı (titreşimle çukur), referans mantığı aynı (insanın işareti), bölüm aynı. Farklar yöntemin kendisinde: otomobil yerine e-scooter gidonu, öğrenmeye dayalı evrişimli ağ yerine bir dil modelinin tasarladığı kurala dayalı algoritma, araçtaki ikinci kişinin işareti yerine sürücünün kendi işareti, (C+D)/A biçiminde bir kesinlik yerine bire bir 10 m eşleştirmeyle duyarlılık, kesinlik ve şans düzeyi. Onların yeni güzergâhlarda yaptığı sınama da tezdeki bağımsız test gecesiyle aynı mantığı taşıyor. Duyarlılıktaki fark düzenden geliyor: onlarda yalnız modelin işaretlediği yerlere sahada bakıldı, tezde ise sürücünün bütün işaretleri referans olduğu için kaçırılan darbeler de sayılabiliyor. Bu yüzden iki çalışmanın sayıları doğrudan kıyaslanmamalı. Tez bu çalışmayı bölümün araştırma çizgisinde bir öncül olarak anabilir ve kendi katkısını mikromobiliteye geçiş ile değerlendirme düzeni olarak tarif edebilir.

Testte kaçırılan 35 işaretin 19'unda tepe 30 m/s²'yi aştığı hâlde zemine oranı 7,5'e ulaşmadı (keşif analizi). Literatürdeki "eşik yeni koşulda yeniden ayar ister" uyarısının bu veride nerede ortaya çıktığını bu sayı gösteriyor. Ama eşik sonradan değiştirilemez: değişiklik ancak yeni bir sürüm ve yeni bir test verisiyle sınanabilir. Pothole Patrol'un kaçırma oranını hesaplayamaması, sürücü referansının hem değerini hem sınırını gösterir [1]. Tez kaçırılanları sayabiliyor, çünkü sürücünün her geçişteki işaretleri var. Ama sürücünün işareti yer gerçeği değil bir referanstır: sürücü bazı darbelere basmamış ya da geç basmış olabilir (bkz. bölüm 3), dolayısıyla "fazladan" sayılan noktaların bir kısmı gerçek darbeler olabilir.

### Bulunamayanlar

E-scooter'da sürücünün düğme işaretini referans alarak ayrık çukur tespitinin duyarlılığını ve kesinliğini birlikte bildiren bir çalışma bu taramada, YÖK Ulusal Tez Merkezi dâhil, bulunamadı. Tespitleri insan işaretleriyle metre eşikli ve bire bir eşleştirip şansla beklenen eşleşmeyi raporlayan bir yol anomalisi çalışması da bulunamadı. Mesafe eşiğini tarayarak duyarlılık analizi yapan bir örnek görülmedi. Yeni güzergâhta ya da ayrı sürüşte yapılan test Ozoglu ve Gökgöz ile Nericell'de var. Ama yöntemi önceden dondurup sonuçları görülmeden kaydedilmiş bir planla, hem kaçırma hem fazladan tespit üzerinden düşüşü raporlayan bir ataletsel çukur çalışması taramada çıkmadı [20, 26]. Telefonun gidonda, cepte ya da torpidoda durmasının etkisini sayıyla karşılaştıran bir çalışma okunamadı. Enstrümanlı bisikletle anomali tespiti yapan iki yeni çalışmanın künyesi doğrulandı ama yöntemleri ve başarımları okunamadı (bkz. "Tam metni istenecek kaynaklar"). Sırt çantasındaki telefonla yapıldığı söylenen bir bisiklet çalışması (IEEE belge 10460796) bulunamadı.

## 2. Titreşim ve konfor: bisiklette güçlü ilişki, e-scooter'da her sokak en üst sınıfta

### Literatür ne diyor

Ölçülen titreşimi sürücünün değerlendirmesiyle karşılaştıran çalışmaların neredeyse hepsi bisiklet üzerine. Bíl ve ark. ivmeölçer ve GPS'ten hesapladıkları bir konfor indeksini (DCI) 43 bisikletlinin anket yanıtlarıyla karşılaştırmış ve **r = −0,94** bildirmiştir. Bu sayı yalnız bir arama özetinden okunabildi (özet) [9]. Gao ve ark. Şian'da 46 yol kesitinde titreşimi ISO 2631'e göre işlemiş, 17 gönüllünün anketiyle bir "kabul edilebilirlik oranı" tanımlamış ve titreşimin hızla arttığını bildirmiş, ama özette bir ilişki katsayısı vermemiştir (özet) [33]. Ahmed ve ark. Hasselt'te 14 sokakta gidondaki telefonla (100 Hz) ve iki akıllı bisiklet lambasıyla ölçüm yapmış, DCI, RMS ve lambanın puanını 1-5 ölçeğine çevirip yöntemler arasında anlamlı bir fark bulmamıştır (tam metin) [10]. Bu çalışmada sürücülerden 13-15 km/sa hızı korumaları istenmiş, hız düzeltmesi yapılmamış ve yeni bir öznel değerlendirme toplanmamıştır. Lamba puanıyla öznel konfor arasındaki r = 0,91 yazarların önceki bir çalışmasından aktarılır (ikincil). O çalışma bu taramada bulunamadı. Niska ve ark. İsveç ve Norveç'te bir telefon uygulamasının konfor göstergesini bisikletlilerin anketleriyle karşılaştırmış ve lazerle ölçülen uluslararası pürüzlülük indeksinin (IRI) bisikletli konforu için uygun bir ölçü olmadığı sonucuna varmıştır (özet) [34]. Kitle kaynaklı veride Karakaya ve ark. Berlin'deki yaklaşık 90.000 sürüşten 10 m²'lik hücrelere 1-5 arası sarsıntı sınıfı atamış ve bunu yalnız sekiz kesitte OpenStreetMap yüzey etiketleriyle nitel olarak denetlemiştir. Kesitlerin dördü tutarlı, dördü karışık ya da çelişkili çıkmıştır (ön baskının tam metni; hakemli sürümü IEEE IC2E 2023) [35].

E-scooter için ölçülmüş titreşim değerleri az sayıda gruptan geliyor. Cano-Moreno ve ark. süspansiyonsuz bir e-scooter'ın gövde tabanına 200 Hz'lik bir sensör koymuş, iki sürücüyle parke taşı ve asfaltta ölçüm yapmıştır (tam metin) [11]. Ağırlıklı RMS ortalamaları parke taşında **3,6-4,5 m/s²**, asfaltta **2,0-3,0 m/s²** çıkmıştır ve hepsi ISO 2631-1'in konfor ölçeğinde en üst sınıfa ("aşırı rahatsız edici", 2 m/s² üstü) düşer. Yazarlar enerjinin 30-40 Hz'e kadar uzandığını yazıp en az 80 Hz'lik örnekleme önerir. Aynı grup sağlık açısından yaptığı ikinci çalışmada, günde 30 dakikalık maruziyet varsayımıyla 3,6 m/s²'nin üstündeki verinin payını parke taşında %61,85, asfaltta %12,96 bulmuş, el-kol titreşimini ise Avrupa Birliği'nin uyarı bölgesinin altında görmüştür (tam metin) [36]. Üçüncü çalışma bir benzetimdir: hız konforu en çok etkileyen değişken çıkmış, 25 km/sa'te ağırlıklı ivme 3,26 m/s² bulunmuştur (tam metin) [12]. Bu makale başka grupların e-scooter değerlerini de aktarır: Ventura ve ark. için 10-15 km/sa'te 2,62-3,37 m/s² (ikincil). Ventura ve arkadaşlarının özetine göre e-scooter e-bisikletten daha çok titreşime maruz kalır ve yüzey, sensörün yeri, sürücünün cinsiyeti, boyu ve hız belirleyici etkenlerdir (özet) [37]. Virin ve ark. bir e-scooter'a bağlanan telefonla (100 Hz) dört yüzeyi %98-99 doğrulukla sınıflamış, ama 80/20 bölme ve ortanca süzgeçle başarı %45-46'ya inmiştir. Makalede konfor puanı yoktur ve metinle çizelge arasında sayı tutarsızlıkları vardır (tam metin) [38]. Cafiso ve arkadaşlarının çalışmasından aktarıldığına göre IRI modeli düşük hızlı kent yollarında ve bisiklet, e-scooter gibi az sönümlü araçlarda sınırlıdır (ikincil) [32].

Türkiye'de iki yüksek lisans tezi e-scooter titreşimini ISO 2631-1'e göre ölçmüştür (tam metin) [13, 24]. Çelik Samsun'da asfalt, beton ve kilit parke yolların her birinde iyi, orta ve kötü durumdaki kesitlerde, 10, 15 ve 20 km/sa'te ölçüm yapmıştır. Ölçer (Svantek SV 100A) sürücünün üst gövdesine yerleştirilmiştir [13]. Ortalama a_w asfaltta 0,47-1,33, betonda 1,01-2,22, kilit parkede 2,64-3,41 m/s² çıkmış ve her yüzeyde hızla ve yüzeyin bozulmasıyla artmıştır. Birhan fayans kaplı bir parkurun sonundaki kauçuk kasisten 5, 10 ve 15 km/sa'te geçen on sürücüde, güvertedeki (ayak) ve avuçtaki ölçerlerle tüm vücut ve el-kol titreşimini ISO 2631-1 ve ISO 5349-1'e göre değerlendirmiş, kasisten 5 km/sa'te geçişin bile rahatsız edici titreşim ürettiğini bulmuştur [24]. Çelik'in gövdedeki asfalt değerleri Cano-Moreno ve arkadaşlarının aracın tabanında ölçtüğü değerlerin (2,0-3,0 m/s²) belirgin biçimde altında. Araç ve hız da farklı olduğu için farkın tamamı ölçerin yerine bağlanamaz, ama fark, ölçerin yerinin ISO sınıfını değiştirecek kadar önemli olabileceğini düşündürüyor [11, 13]. İki tezde de çukur tespiti yok ve metinlerinde sürücünün öznel puanı geçmiyor.

Hız bağımlılığı hemen her çalışmada anılıyor ama modellenmiyor. Çalışmaların çoğu hızı sabit tutmayı ya da düşük hızları atmayı seçmiş: Ahmed ve ark. 13-15 km/sa istemiş, Zang ve ark. yaklaşık 15,5 km/sa varsaymış, Karakaya ve ark. 5 km/sa altını atmıştır [6, 10, 35]. Sayısal hız düzeltmesi yapan tek çalışma Lee ve arkadaşlarınınki (tam metin) [39]. Yazarlar 100 m'lik kesitte dikey ivme değişiminin ortalamasını 25 km/sa'e göre bir düzeltme çarpanıyla ölçekler. Çarpan 6 km/sa'te 4,25, 42 km/sa'te 0,59'dur. Bu iki uç değerden araştırma notunda yapılan hesaba göre çarpan hızın yaklaşık −1,01'inci kuvvetiyle değişiyor, yani ölçülen büyüklük hızla aşağı yukarı doğrusal artıyor. Bu üssü yazarlar vermiyor, iki uç değerden çıkarıldı. Cano-Moreno ve arkadaşlarının iki hız kipi arasındaki artışlarından (yaklaşık 20 ve 28 km/sa varsayılarak) aynı notta 0,38 ile 1,06 arasında kaba üsler hesaplandı. Bunlar da yazarların sayısı değil [11]. Lee ve arkadaşlarının indeksi ne IRI'ye ne de sürücü değerlendirmesine karşı doğrulanmıştır.

ISO 2631-1'in metni bu taramada okunmadı, ölçeğin tanımı Cano-Moreno ve arkadaşlarının aktarımından geliyor [11]. Buna göre 0,315 m/s²'nin altı "rahatsız edici değil", 2 m/s²'nin üstü "aşırı rahatsız edici" sayılır ve aradaki bantlar birbirine biner. Standart oturan ya da ayakta duran insanın tüm vücut titreşimi içindir. Gidondaki telefon ise elden ve koldan geçen titreşimi ölçer (bunun standardı ISO 5349'dur). Cano-Moreno ve arkadaşlarının sensörü gövde tabanındadır ve yazarlar ayakkabının sönümlemesini hesaba katmadıkları için değerlerini en kötü durum sayar. Geçişten geçişe tekrarlanabilirliği bir istatistikle ölçen çalışma bulunamadı. Zang ve ark. yalnız aynı düzende tekrarlanan sürüşler arasındaki ortalama IRI farkını veriyor (0,66-0,76 m/km; farklı düzenler arasında 1,80 m/km) [6].

**Çizelge 2.** E-scooter ve bisiklette bildirilen titreşim düzeyleri. Sensörün yeri, ağırlıklandırma ve hız çalışmadan çalışmaya değişir.

| Çalışma | Araç ve sensörün yeri | Hız | Bildirilen değer | Okuma |
|---|---|---|---|---|
| Cano-Moreno ve ark. 2022 [11] | E-scooter, gövde tabanı, 200 Hz | Yaklaşık 20 ve 28 km/sa | Ağırlıklı RMS: parke taşı 3,6-4,5, asfalt 2,0-3,0 m/s² | Tam metin |
| Cano-Moreno ve ark. 2023 [36] | Aynı düzen | Aynı | 3,6 m/s² üstündeki veri payı: parke taşı %61,85, asfalt %12,96 | Tam metin |
| Cano-Moreno ve ark. 2024 [12] | Benzetim | 25 km/sa | 3,26 m/s²; Ventura ve ark. için 2,62-3,37 m/s² (10-15 km/sa) aktarımı | Tam metin (Ventura değeri ikincil) |
| Ahmed ve ark. 2024 [10] | Bisiklet gidonu, telefon 100 Hz | 13-15 km/sa | ISO 2631-1 sınıflarına konan RMS: asfalt 0,25, Arnavut kaldırımı 1,70-2,24 m/s² | Tam metin |
| Pérez-Zuriaga ve ark. 2022 [8] | E-scooter ön yapısı, 10 Hz IMU | Yaklaşık 20 km/sa | Dikey ivme aralığı: asfalt ±0,5 g, beton ±1,0 g, parke taşı ±1,5 g | Tam metin |
| Çelik 2026 [13] | E-scooter, sürücünün üst gövdesi, Svantek SV 100A | 10, 15, 20 km/sa | a_w: asfalt 0,47-1,33, beton 1,01-2,22, kilit parke 2,64-3,41 m/s² (iyi, orta, kötü durum; üç hız) | Tam metin |
| Birhan 2025 [24] | E-scooter, güverte (ayak) ve avuç, Svantek SV106 | 5, 10, 15 km/sa | Fayans parkurda kasis geçişi; kasise kadar düz zeminde 10 km/sa'te yaklaşık 0-0,6 m/s² | Özet ve yöntem |
| Bu tez | E-scooter gidonu, telefon 125 Hz | Sürücünün hızı | Wk ağırlıklı a_w sokak başına 2,5-5,2 m/s², 17 sokağın hepsi 2 m/s² üstünde | (kendi verisi) |

### Bizim çalışmamızla ilişkisi

Tezde ISO 2631-1'in Wk ağırlığıyla hesaplanan ağırlıklı ivme (a_w) sokak başına **2,5-5,2 m/s²** ve 17 sokağın hepsi en üst sınıfta. Bu değerler Cano-Moreno ve arkadaşlarının aracın tabanında ölçtüğü değerlerle ve aktardıkları başka gruplarınkiyle aynı büyüklükte [11, 12]. Çelik'in sürücünün gövdesinde kilit parkede ölçtüğü 2,6-3,4 m/s² de tezin alt ucuyla örtüşüyor; tezin 17 sokağının 11'i OSM'de parke diye etiketli [13]. Ama aynı tezde asfaltın gövdedeki değeri 0,5-1,3 m/s². Demek ki ölçeğin bu araçta sokakları ayıramaması bir ölçüm hatası gibi görünmüyor, ama kısmen ölçerin gidonda olmasından gelebilir. Gidonu ve sürücünün gövdesini aynı sürüşte birlikte ölçen bir e-scooter çalışması bulunamadı. Tezde a_w'nin ham RMS ile ilişkisi 0,98, a_w / RMS oranı 0,43-0,54 ve gücün ortanca %65'i 30 Hz'in üstünde. Yani Wk ağırlığı yüksek frekansları bastırıyor ama sokakların sırasını değiştirmiyor. Tezin 125 Hz'lik örneklemesi Cano-Moreno ve arkadaşlarının önerdiği 80 Hz'in üstünde. a_w / RMS oranını bildiren bir çalışma bulunamadı. Ölçüm gidonda yapıldığı için ISO 2631-1'in bantları tasarlandıkları durumun dışında kullanılıyor. Tezde bu durum açıkça yazılmalı.

Tezin algoritması hızı (15/v)^1,05 çarpanıyla düzeltiyor. 1,05 geliştirme verisindeki geçiş çiftlerinden kestirildi, test verisinde ise çift içi üs **1,02** (aralık 0,51-1,55) çıktı. Bu değer literatürden çıkarılan kaba "yaklaşık 1" değeriyle uyumlu, ama o değerler yazarların değil araştırma notunun hesabı [11, 39]. Hız düzeltmesi yapan çalışmanın az olması, tezin bu adımı ayrıntılı anlatmasını gerektiriyor.

Bisiklet çalışmalarındaki yüksek ilişkiler (r = −0,94 ve 0,91) tezin geçiş başına Spearman katsayısıyla (**0,38**) yan yana konmamalı [9, 10]. O çalışmalarda çok sürücünün değerlendirmesi güzergâh ya da sokak düzeyinde ortalanmış ve yüzeyler asfalttan Arnavut kaldırımına kadar uzanıyor. Tezde tek sürücü var, puan geçiş başına veriliyor ve puanlar dar bir aralıkta toplanmış: 31 geçişin 23'ü 2 ya da 3, 5 hiç yok, 4 yalnız bir sokakta (K17). Dar aralık ilişkiyi düşürür. Sokak düzeyinde bile Spearman 0,49 (iki yönlü p 0,047, bootstrap %95 aralığı −0,08 ile 0,85) ve K17 çıkarılınca 0,39'a iniyor. Tezin sonucu literatürle çelişmiyor, aynı soruyu daha zor bir düzende soruyor.

İndeksin sokak içi tekrarlanabilirliği için (ln indeksin ICC(1,1) değeri 14 sokakta 0,73, K17'siz 0,23) literatürde karşılaştırma değeri bulunamadı. Tezde sonradan yapılan bir keşif analizinde sürücünün 100 m'deki çukur işareti sayısı konfor puanıyla beklenenin tersi yönde ilişkili çıktı: en kötü puanlı sokaklarda az işaret vardı. Bu gözlem, Niska ve arkadaşlarının genel pürüzlülük ölçüsünün konforu iyi yansıtmadığı yorumuyla aynı aileden [34]. Çukur sıklığı ile konfor puanını doğrudan ilişkilendiren bir çalışma bulunamadı, bu yüzden tezde hipotez olarak yazılmalı.

### Bulunamayanlar

E-scooter'da geçiş başına ölçülen titreşimi sürücünün 1-5 puanıyla karşılaştıran bir çalışma bu taramada, YÖK dâhil, bulunamadı. Türkçe iki e-scooter tezi de konforu yalnız ISO 2631-1 sınıflarıyla değerlendiriyor [13, 24]. Gidon ivmesi için hızın kuvveti olarak açık bir üs (RMS ∝ v^k) bildiren hakemli bir çalışma da bulunamadı. Konfor indekslerinin geçişten geçişe tekrarlanabilirliğini ICC gibi bir istatistikle ölçen bir çalışma görülmedi. Arnavut kaldırımında bisiklet ya da e-scooter titreşimi ölçen Türkçe bir çalışma çıkmadı; kilit parke için Çelik'in ölçümleri var (bkz. bölüm 5) [13]. ISO 2631-1 ile ISO 5349-1'in TS karşılıkları doğrulanamadı. Baskı yılları Birhan'ın tezinde 1997 ve 2001 diye geçiyor (ikincil) [24]. Notlarda geçen üç kaynak bulunamadı: e-scooter titreşimi üzerine Antoniazzi ve Davoli (yalnız Cano-Moreno ve arkadaşlarının aktarımıyla biliniyor), lamba puanıyla öznel konfor arasında r = 0,91 bildiren önceki çalışma ve adı bilinmeyen bir TU Delft tezi.

## 3. Değerlendirme: toleranslı eşleştirme şişirir, ayar verisi iyimserdir

### Literatür ne diyor

#### Telefonun konum hatası

Android belgesine göre getAccuracy() değeri, gerçek konumun %68 olasılıkla içinde kaldığı yatay dairenin yarıçapıdır ve yalnız yatay konum için geçerlidir (belge okundu) [40]. Bildirilen bu değerin gerçek hatayla ne kadar uyuştuğunu bilinen bir referansla sınayan hakemli bir çalışma bulunamadı. Gerçek hatayı ölçen çalışmalar geniş bir aralık veriyor (Çizelge 3). Zandbergen ve Barbeau statik dış mekân ölçümlerinde A-GPS'li telefonların ortanca yatay hatasını 5,0-8,5 m bulmuştur (özet) [41]. Merry ve Bettinger kentte bir iPhone 6 ile ortalama 7-13 m ölçtü, ama telefonun bildirdiği doğruluk değerlerine bakmadı (özet, kısmen tam metin) [42]. Schipperijn ve ark. telefon değil ayrı bir GPS alıcısı kullanmış, bisikletle hareket hâlinde ortanca 2,0 m, kentsel kanyonda 5,2 m hata bulmuş, noktaların %78,7'sini 10 m içinde görmüştür (özet) [43]. Bu çalışmada referans şeridin çokgenidir, yani yol boyunca oluşan hata ölçülmez. Shinghal ve Bisnath'a göre telefonun kendi konum çözümü gerçekçi koşullarda onlarca, hatta yüzlerce metre hatalı olabilir (özet) [44].

**Çizelge 3.** Telefon ve GPS alıcılarında ölçülen yatay hata.

| Kaynak | Cihaz ve koşul | Hata | Okuma |
|---|---|---|---|
| Zandbergen ve Barbeau [41] | A-GPS'li telefonlar, statik, dış mekân | Ortanca 5,0-8,5 m; en büyük 30 m'nin altında | Özet |
| Merry ve Bettinger [42] | iPhone 6, kent, statik kontrol noktaları | Ortalama 7-13 m; yalnız GPS ile RMSE yaklaşık 9,9 m | Özet, kısmen tam metin |
| Schipperijn ve ark. [43] | Ayrı GPS alıcısı, Kopenhag, hareket hâlinde | Bisiklette ortanca 2,0 m; kentsel kanyonda 5,2 m; noktaların %78,7'si 10 m içinde | Özet |
| Shinghal ve Bisnath [44] | Telefonun kendi çözümü, gerçekçi ortam | Onlarca ile yüzlerce metre | Özet |
| Bu tez (geliştirme) | Telefonun bildirdiği doğruluk (Android, %68 yarıçap) | Ortanca 4,0 m; %95'lik dilim 6,0 m; en çok 9,0 m | (kendi verisi) |

#### Eşleştirme ve şans düzeyi

Yol anomalisi çalışmaları eşleştirme kuralını çoğunlukla ayrıntılandırmıyor. Kuralı açıkça tartışan çalışmalar, zaman serisinde olay tespiti yazınında. Ward ve ark. standart kesinlik ve duyarlılığın olayların bölünmesini, birleşmesini ve zaman kaymalarını yakalayamadığını gösterip olay temelli sayımlar (eklenen, silinen, bölünen, birleşen olaylar) önerir (özet) [14]. Reis ve ark. tespitleri olaylarla ilişkilendirme sorununu iki parçalı çizgede eşleştirme olarak kurar ve Macar algoritmasıyla çözer (özet) [45]. Scharwächter ve Müller zaman toleransıyla hesaplanan kesinlik ve duyarlılığın dedektörün başarısını abarttığını benzetimle gösterir. Önerdikleri çözüm, sonucu sıfır dağılımlarıyla, yani rastgele tespitlerin alacağı puanla karşılaştırmaktır (özet, hakemsiz ön baskı) [15]. Mednis ve arkadaşlarının 15 m'lik ve tur sayısına dayalı kuralı ile Dong ve Li'nin ±4,9 m'lik blokları, yol anomalisi yazınında görülen iki somut örnek [2, 30].

#### Sürücünün basış gecikmesi

Sürücü tepki süresi için yazın 0,5 ile 10 sn arasında değişen değerler veriyor (özet) [46]. Parmet ve ark. tehlike görüldükten sonra düğmeye basma sürelerinin sağa çarpık dağıldığını, hiç basılmayan durumların sansürlü veri olarak ele alınması gerektiğini ve bunun için sağkalım analizinin kullanılabileceğini gösterir (özet) [47]. Bu çalışmalar otomobil sürücüleriyle yapılmıştır.

#### Ayar verisinin iyimserliği ve ön kayıt

Ayarı yapılan bir modelin aynı veride ölçülen başarısı iyimserdir. Varma ve Simon, sınıflar arasında hiçbir fark olmayan yapay verilerde bile, parametreleri çapraz doğrulama hatasını küçültecek biçimde seçilen sınıflandırıcının hatasını olduğundan çok düşük gösterdiğini bulmuştur (özet) [16]. Cawley ve Talbot'a göre model seçimindeki bu yanlılık çoğu zaman algoritmalar arasındaki farklar kadar büyüktür (özet) [48]. Kapoor ve Narayanan 17 alanda yapılmış 22 incelemenin toplam 294 makalede veri sızıntısı bulduğunu derlemiş, sızıntının sekiz türünü tanımlamış ve hatalar düzeltilince karmaşık modellerin üstünlüğünün kaybolduğu bir vaka göstermiştir (tam metnin ilk bölümü) [49]. Nosek ve ark. hipotezin eldeki veriyle üretilip yeni veriyle sınanması gerektiğini, ikisi karıştırılınca bulguların güvenilirliğinin düştüğünü ve çözümün analiz planını sonuçları görmeden yazmak olduğunu savunur (özet) [17].

#### Sıralı puanların uyumu

Ağırlıklı kappa, kategoriler arasındaki uzaklığa göre kısmi puan veren bir uyum katsayısıdır [50]. Schuster'e göre ağırlıklı kappa bir mutlak uyum ölçüsüdür ve iki puanlayıcının ortalamaları farklıysa düşer (özet) [51]. de Raadt ve ark. sıralı ölçeklerde yedi katsayıyı karşılaştırmış, incelenen verilerde dört korelasyon katsayısının ve karesel ağırlıklı kappanın hemen hep aynı sonuca vardığını bulmuştur (özet) [52]. Feinstein ve Cicchetti "yüksek uyum, düşük kappa" çelişkisini, yani puanlar tek bir kategoride toplandığında ham uyumun yüksek, kappanın düşük çıkmasını tanımlar (yalnız künye ve başlık) [53]. Erdmann ve ark. rastgele olmayan örneklemenin yanlılık yarattığını ve kategoriler dengesiz dağıldığında kappanın güvenilmez hâle geldiğini yazar (özet) [54]. Warrens karesel ağırlıklı kappanın bazı koşullarda orta kategorideki uyumdan hiç etkilenmediğini gösterir (özet) [55]. Landis ve Koch'un kappa bantları çok kullanılır, ama bantların makalede nasıl gerekçelendirildiği bu taramada doğrulanmadı [56]. Koo ve Li sınıf içi korelasyon katsayısı (ICC) için 0,5'in altını zayıf, 0,5-0,75'i orta, 0,75-0,9'u iyi, üstünü mükemmel sayar. Yorumun nokta kestirime değil %95 güven aralığına dayanmasını, en az 30 örnek ve mümkünse üç puanlayıcı kullanılmasını önerir (tam metin) [57]. Bland ve Altman iki ölçüm yöntemi arasındaki uyumun korelasyonla ölçülemeyeceğini savunup farkların ortalamasını ve uyum sınırlarını önerir (künye doğrulandı, metin okunmadı) [58]. Kottner ve ark. uyum ve güvenilirlik çalışmalarının raporlanması için bir denetim listesi (GRRAS) önerir (künye) [59].

### Bizim çalışmamızla ilişkisi

**Konum hatası ve 10 m eşiği.** Tezin geliştirme verisinde telefonun bildirdiği doğruluk ortanca 4,0 m, %95'lik dilimde 6,0 m, en çok 9,0 m. Bu değerler literatürde ölçülen gerçek hatalarla aynı büyüklükte, ama bildirilen değer gerçek hata değildir ve ikisinin uyumunu sınayan bir kaynak bulunamadı [40-42]. 10 m'lik eşiğin "%95 güvenle yaklaşık 9,7 m" gerekçesi, %68'lik yarıçapın belirli bir dağılım varsayımıyla %95'e ölçeklenmesine dayanıyor ve bu varsayım Android belgesinde yok. Bu yüzden eşik tezde, test öncesinde geliştirme verisine bakılarak verilen ve sonra değiştirilmeyen bir karar olarak anlatılmalı. Literatürden türetilmiş bir değer gibi sunulmamalı. Tasarımın asıl gücü başka yerde: sürücünün işareti de algoritmanın noktası da aynı GPS izine aynı kuralla konuyor. GPS'in mutlak hatası bu yüzden büyük ölçüde sadeleşiyor ve test asıl olarak zaman uyumunu sınıyor. Bu akıl yürütmeyi destekleyen bir yayın bulunamadı, tezin kendi gerekçesi olarak yazılmalı. 15 km/sa hızda 10 m yaklaşık 2,4 sn'ye karşılık gelir.

**Eşleştirme ve şans düzeyi.** Tezin eşleştirmesi (aynı geçiş içinde, bire bir, olabildiğince çok çift, eşitlikte toplam uzaklığı en küçük olan çözüm, Macar yöntemi) Reis ve arkadaşlarının zaman serisindeki çözümüyle aynı ailedendir [45]. Aynı geçişte rastgele konan noktalarla hesaplanan şans düzeyi (10 m'de 98 işaretten beklenen 34,7 eşleşme, yani %35, düzeltilmiş duyarlılık %45, p 0,001) Scharwächter ve Müller'in sıfır dağılımlarının mekândaki karşılığıdır [15]. Mekânda böyle bir şans düzeyi kullanan yol anomalisi çalışması bulunamadı. "Düzeltilmiş duyarlılık" adı korunmalı: yapısı kappaya benzese de Cohen'in kappası değildir. 5, 10 ve 15 m'lik eşiklerin ve 3-20 m taramasının birlikte verilmesi, toleransın sonucu belirlediğini kabul eden bu yazınla uyumlu. Yol anomalisi yazınında benzer bir tarama görülmedi. Daha gevşek bir eşleştirmenin aynı veride oranları %73,5 ve %82'ye çıkarması, Ward ve arkadaşlarının tarif ettiği birleşme sorununun bu veride görülen hâlidir [14].

**Basış gecikmesi.** Tezde sürücünün basışı ile darbe arasındaki gecikmenin ortancası **0,59 sn**, basışların %68'i 0,83 sn içinde, ama %90'lık dilim 4,9 sn. Ortanca, önceden beklenen bir uyarana verilen basit tepkiye uyuyor. Uzun kuyruk da yazındaki geniş aralıkla ve sağa çarpıklıkla tutarlı [46, 47]. 15 km/sa hızda 0,6 sn yaklaşık 2,5 m, 4-5 sn ise 17-20 m eder, yani kuyruktaki basışlar 10 m eşiğinin dışına düşer. Testte kaçırılan 35 işaretin 3'ünde algoritma aynı darbeyi bulmuş, ama sürücü yaklaşık 4 sn geç bastığı için uzaklık 11-16 m olmuştur. Bu yazının tamamı otomobil sürücüsü üzerine. E-scooter'da Bluetooth kumandayla basmak ise farklı bir görev.

**Bağımsız test ve ön kayıt.** Tezde geliştirme sonucu (F1 0,74) eşiklerin seçildiği veride ölçüldü, dolayısıyla Varma ve Simon ile Cawley ve Talbot'un gösterdiği iyimserlik nedeniyle testte bir düşüş bekleniyordu [16, 48]. Kod test sürüşünden önce (30 Kasım) donduruldu. Test günlerinin ham dosyaları, algoritmanın çıktıları ve önceden bildirilen ek analizler (ON_KAYIT.md) sürücünün işaret dosyalarından önce GitHub'a kondu. Bu düzen Nosek ve arkadaşlarının tahmin ile sonradan açıklamayı ayırma ilkesini uyguluyor [17]. Ancak bu ön kayıt OSF gibi bir kayıt sitesinde yapılmadı, zaman damgalı commit'lere dayanıyor. Tezde "GitHub'da zaman damgasıyla mühürlenmiş ön kayıt" gibi doğru bir adla anılmalı. Test gecesinden sonraki bütün analizler (sokak uçlarındaki fazladan noktalar, konfor puanını belirleyenler, ISO 2631-1) bu çerçevede sonradan açıklamadır ve hipotez olarak yazılmalı. Geliştirme ve test sokaklarının ayrı olması aynı yerin hem ayarda hem testte kullanılmasını önler. Kapoor ve Narayanan'ın sızıntı tartışması bu ayrımın neden gerektiğini gösterir [49].

**Konfor puanının uyumu.** Tez konfor puanında birkaç ölçüyü birlikte raporluyor ve yazın bunun gerekçesini veriyor. Algoritmanın puanı 31 geçişin 10'unda sürücüyle tam aynı ve bu sayı puanların rastgele karıştırılmasıyla beklenen değerden (10,3) farklı değil. Her geçişe 2 diyen sabit bir tahmin ise 14 geçişte tutuyor. Sürücünün puanları 2 ve 3'te toplandığı için ham uyum sabit tahmini ödüllendiriyor: Feinstein ve Cicchetti'nin çelişkisi ve Erdmann ve arkadaşlarının dengesiz kategori uyarısı tam bu durumu anlatır [53, 54]. Sabit bir tahminin kappası tanım gereği sıfırdır, algoritmanın karesel ağırlıklı kappası ise **0,50**. Ama kappa da Spearman da (0,38) K17 çıkarılınca düşüyor (0,25 ve 0,21). de Raadt ve arkadaşlarına göre katsayılar çoğunlukla aynı sonuca vardığından buradaki sorun katsayı seçimi değil, sonucun tek sokağa dayanması [52]. Schuster'in uyarısı, algoritma ile sürücünün ortalama puanları farklıysa kappanın düşeceğini hatırlatır [51]. Warrens'in bulgusu, puanların çoğu orta kategorilerde (2-3) olduğu için oradaki uyumun kappaya yansımayabileceğini gösterir [55]. Koo ve Li'nin bantlarına göre ln indeksin ICC(1,1) değeri (0,73) orta bandın üst ucunda, K17'siz değer (0,23) ise zayıf. Ama 14 sokakla güven aralığı geniştir. Tek puanlayıcı ve 17 sokağa dağılmış 31 geçiş de Koo ve Li'nin önerdiği düzenin altında kalır [57]. Bland ve Altman'ın uyarısı korelasyonun yanında farkların dağılımının da verilmesini gerektirir. Tezdeki ortalama mutlak fark (0,74; sabit tahminde 0,61) bunun bir parçası [58]. Raporlamada GRRAS listesine uymak bu kararları denetlenebilir kılar [59].

**Harita mühendisliğinde eşleştirme (Materyal ve Yöntem için küçük bir not).** Tezin danışmanı Doç. Dr. Müslüm Hacar ile Türkay Gökgöz'ün yol ağı eşleştirmesi (conflation) üzerine ortak çalışmaları var [60-62]. Bu üç kaynağın yalnız künyesi Crossref'te doğrulandı, içerikleri okunmadı. Konuları iki farklı kaynaktaki yol çizgilerinin eşlenmesi, çukurla doğrudan ilgileri yok. Materyal ve Yöntem'deki eşleştirme adımında, "eşleştirme" kavramının harita mühendisliğindeki karşılığı olarak kısaca anılabilirler. Çukur tespiti literatürüne zorla bağlanmamalılar.

### Bulunamayanlar

Android'in bildirdiği doğruluğun gerçek hatayla uyumunu ölçen hakemli bir çalışma bu taramada bulunamadı. Bisiklet ya da e-scooter gidonundaki telefonla, 1 Hz'de, kentte konum hatası ölçen bir çalışma da bulunamadı. GPS izinde olayları Macar yöntemiyle eşleştiren ve rastgele yerleştirmeyle şans düzeyi hesaplayan bir yol anomalisi çalışması görülmedi. Bisiklet ya da e-scooter sürerken düğmeyle olay işaretlemenin gecikmesini ölçen bir çalışma, insanların yol anomalisi işaretlerinin kendi aralarındaki uyumunu (iki gözlemcinin aynı yolu işaretlemesi) inceleyen bir çalışma ve sıralı uyum ölçülerinde "hep en sık puanı söyle" tabanını ele alan bir kaynak taramada çıkmadı. Dar aralığın Spearman katsayısını düşürdüğünü gösteren standart bir atıf da bulunamadı. Sürücü tepki süresi için notlarda geçen iki kaynak (Triggs ve Harris 1982 ile Hugemann 2002) doğrulanamadığı için kullanılmadı.

## 4. Büyük dil modelleri: kıyaslamalar kodu sınıyor, sahayı değil

### Literatür ne diyor

Büyük dil modellerinin bilimsel kod yazma başarısını ölçen kıyaslamalar gerçekçi görevlerde düşük sonuçlar bildiriyor. Bilim insanlarının hazırladığı SciCode'da 16 doğa bilimi alt alanından 80 ana problem var. En iyi model (Claude 3.5 Sonnet) en gerçekçi kurguda problemlerin **%4,6'sını** çözebilmiştir (özet) [18]. Ajan temelli 500 veri bilimi görevinden oluşan DA-Code'da en iyi modeller %30,5 doğrulukta kalmıştır (özet) [63]. EvalPlus, yaygın bir kod kıyaslamasının testlerini yaklaşık 80 kat genişletince 26 modelin başarısının %19,3-28,9'a varan oranlarda düştüğünü göstermiştir: zayıf testler yanlış kodu doğru gösterir (özet) [64]. Cui ve Alexander aynı istemi aynı ayarlarla on kez çalıştırınca veri analizi sonuçlarının belirgin biçimde değiştiğini bulmuş ve analizin birden çok kez çalıştırılmasını önermiştir (özet, hakemsiz ön baskı) [65]. Bu sayılar ölçüldükleri dönemin modellerine ait. Bugünkü modellerin aynı kıyaslamalarda nerede durduğu bu taramada incelenmedi.

Jeouzamsal tarafta Li ve Ning, GPT-4 ile çalışan LLM-Geo adlı bir "özerk CBS" prototipi sunmuş ve sistemde kayıt tutma ile kod sınama modüllerinin eksik olduğunu kendileri yazmıştır (özet) [66]. QGIS'e gömülü GIS Copilot, üç zorluk düzeyindeki 100'den fazla görevin temel ve orta düzeylerinde başarılı, ileri düzeyde tam özerklikte sorunlu bulunmuştur (özet) [67]. Uzmanların onayladığı 50 Python görevinden oluşan GeoAnalystBench'te GPT-4o-mini iş akışlarının %95'ini geçerli kurmuş, ama üretilen kodun uzman koduna benzerliği (CodeBLEU) 0,39'da kalmıştır. En zor görevler mekânsal ilişki ve en uygun yer seçimi olmuştur (özet) [19]. Bu çalışmaların ölçütü kodun çalışması ve uzman iş akışına benzemesidir, üretilen sonucun sahadaki gerçeğe yakınlığı ölçülmez.

Sensör verisi tarafında Hota ve arkadaşlarının, GPT-4'ün ivmeölçer imzalarını anladığını ama etkinlik sınıflarını ayırmada başarısız kaldığını bildirdiği aktarılıyor (ikincil) [68]. Bir dil modelinin ivmeölçer ya da IMU için algoritma tasarlayıp insan referansına ya da saha gerçeğine karşı sınandığı bir çalışma taramada çıkmadı.

Riskler tarafında Walters ve Wilder, ChatGPT'nin ürettiği 636 kaynaktan GPT-3.5'inkilerin %55'inin, GPT-4'ünkilerin %18'inin uydurma olduğunu, gerçek kaynakların da %43'ünde ve %24'ünde en az bir esaslı hata bulunduğunu göstermiştir (özet) [69]. Yayınevleri yapay zekâyı yazar saymıyor ve kullanımın beyan edilmesini istiyor. Elsevier'in Aralık 2026'da güncellenen dergi politikası kaynakçanın hemen önünde ayrı bir beyan bölümü ister. Bu bölümde aracın adı, kullanım amacı ve insan gözetiminin düzeyi yazılır. Yalnız dil bilgisi ve yazım denetimi beyan gerektirmez (sayfa okundu) [70]. IEEE yapay zekâyla üretilen metin, şekil ve kodun teşekkür bölümünde, sistemin adı ve kullanıldığı bölümlerle birlikte beyan edilmesini ister, yalnız dil düzeltmesi içinse beyanı önerir (sayfa okundu) [71].

### Bizim çalışmamızla ilişkisi

Tez dil modelini başka bir yerde kullanıyor. Kıyaslamalar modelin ürettiği kodu birim testlere ya da uzman çözümüne karşı sınıyor. CBS ajanları ise modeli çalışma anında, her soruda yeniden kod üretmek için kullanıyor. Tezde model (Anthropic'in Claude modeli) algoritmayı bir kez tasarladı, kodunu yazdı ve geliştirme verisiyle ayarladı. Kod sonra donduruldu ve çıktısı, tasarım sırasında hiç kullanılmamış sokaklarda insan referansına karşı sınandı. Bu düzende bir çalışma taramada bulunamadı. Tezin cevapladığı soru bu yüzden "dil modelleri çukur bulabilir mi" olamaz. Cevaplanan soru "bir dil modelinin geliştirdiği bu algoritma bağımsız bir sınamada ne kadar tutuyor" sorusudur ve sonuç tek bir tasarım sürecinin tek bir ürünü için geçerlidir. Cui ve Alexander'ın gösterdiği koşudan koşuya değişkenlik, dondurma sayesinde çalışma anında ortadan kalkar ama tasarım anında kalır: aynı modelle açılan başka bir oturum başka bir algoritma yazabilirdi ve bu tezde sınanmadı [65].

EvalPlus'ın dersi tezin değerlendirme kararlarıyla örtüşüyor: ölçüt gevşedikçe kod daha iyi görünür [64]. Bire bir eşleştirme, şans düzeyi ve bağımsız test, algoritmanın başarısını şişirebilecek gevşekliklere karşı alınmış önlemler olarak anlatılabilir. Test gecesinden sonraki keşif analizlerinde kuralların sonuçlardan önce ayrı commit'lerle yazılması ve sayıların başka bir modelle kör denetimden geçirilmesi de aynı işi görüyor.

Walters ve Wilder'ın bulgusu bu literatür taramasının kendisi için de geçerli [69]. Notlardaki 191 kaynağın künyesi tek tek denetlendi: 6'sı bulunamadı, 11'inde yazar, yıl ya da dergi yanlış çıktı (örneğin bir makalenin ilk yazarı başka bir adla anılmıştı). Tezde dil modelinin önerdiği her kaynak DOI ile doğrulanmalı. Beyan için yayınevlerinin ortak ilkesi tezde de izlenebilir: Materyal ve Yöntem'de modelin adı ve sürümü, yaptığı işler (algoritmanın tasarımı, kodun yazımı, geliştirme verisiyle ayar, analiz betikleri, varsa metin yardımı) ve insanın neyi denetlediği açıkça yazılmalı [70, 71]. Algoritma kurala dayalı, sabit bir kod olduğu için "LLM algoritması" gibi bir ad yanıltıcı olur.

### Bulunamayanlar

Bir dil modelinin tasarladığı sensör, IMU ya da ulaşım algoritmasının insan ya da saha referansıyla doğrulandığı bir çalışma bu taramada bulunamadı. YÖK'te dil modelleriyle kod üretimini inceleyen tezler var, ama hepsi kodu hazır problemlere, test kümelerine ya da benzetime karşı değerlendiriyor. Örneğin Kaynarpınar ChatGPT, Gemini, Claude ve Copilot'un 20 C# problemine verdiği ilk yanıtları, Uçar doğal dilden SQL ve görselleştirme koduna dönüşümde GPT-4o ve Claude 3.5 Sonnet gibi modelleri karşılaştırmıştır (özet) [72, 73]. Dil modeliyle yazılmış kodun dondurulup ön kayıtlı biçimde değerlendirilmesini öneren bir kılavuz da bulunamadı. YTÜ'nün ya da YÖK'ün tezlerde yapay zekâ kullanımının beyanına dair bir yönergesi bulunamadı. Bu konu danışmana ve fakülteye sorulmalı. Künyesi doğrulanan dört yeni kaydın (Queen ve Zou 2026; Zheng ve ark. 2026, SensingAgents; Matter 2026; Hammad ve Nojiri 2026) notlarda onlara bağlanan içerik iddiaları başlıklarıyla örtüşmüyor ya da sınanamadı. Bu kayıtlar okunmadan kullanılmadı.

## 5. Türkiye: otomobilde çukur, e-scooter'da anket ve ilk titreşim ölçümleri

### Literatür ne diyor

Türkiye'den akıllı telefonla çukur tespitinde en güçlü kaynak, bölüm 1'de ayrıntısıyla anlatılan Ozoglu ve Gökgöz çalışması ile dayandığı Özoğlu doktora tezidir [20, 21]. YTÜ Harita Mühendisliği Bölümünden (makalede Department of Geomatic Engineering) çıkan bu çalışma otomobilde, insan işaretini referans alarak ve yeni güzergâhlarda sınanarak yapılmıştır. YÖK taraması telefonla yol bozukluğu bulmanın Türkiye'de daha eski tezlerde de çalışıldığını gösterdi, hepsi otomobilde (özetler okundu). Tecimer YTÜ Bilgisayar Mühendisliğinde Android telefonun ivmeölçer, jiroskop ve manyetometresiyle yol sorunlarını ve sürücü davranışlarını tanıyan bir sistem kurmuş, yol ve sürüş olaylarını %91 başarıyla sınıflamıştır [74]. Uzun Süleyman Demirel Üniversitesinde GPS ve ivme sensörlü mobil cihazla üstyapı bozukluklarının yerini DBSCAN kümelemesiyle bulmuş, IRI ve RN değerleri hesaplamıştır [75]. Orhan ODTÜ'de ivmeölçerle çukur ve kasis bulan, kamerayla görüntü kaydeden ve yakındaki sürücüleri uyaran çok sensörlü bir uygulama geliştirmiştir [76]. Kaya ve Çodur aynı çukuru farklı hızlarda videoya alıp YOLO modelleriyle tespit etmiş, hız ile tespit başarısı arasında belirgin bir ilişki bulmamıştır. Bu çalışmada ivmeölçer yerine kamera kullanılmıştır (makale sayfası okundu) [77]. Soytürk ve ark. araç içine konan üç eksenli ivme sensörü ve GPS ile çukur ve tümseklerin yerini ve büyüklüğünü kestiren bir sistem sunmuştur (yalnız kurum kaydındaki özet) [78]. Aydın ve ark. Roadroid uygulamasıyla telefonun ivmeölçeri ve GPS'inden yol pürüzlülüğünün Türkiye'de kestirilmesini incelemiştir (ikincil) [79]. Kırbaş ve Karaşahin üstyapı durum indeksi ile taşıt içinde ölçülen titreşimden hesaplanan sürüş konforu arasındaki ilişkiyi ISO 2631'e göre modellemiştir (ikincil, makale açılmadı) [80].

Bisiklete en yakın Türkçe titreşim kaynağı ODTÜ'de yürütülmüş bir TÜBİTAK projesidir. Projede ele iletilen titreşim, bisiklet ve sürücüden oluşan bir el-kol titreşim modeli ve yüzeyin yarattığı titreşimin büyüklüğü sahada ve laboratuvarda incelenmiştir (raporun başı okundu, sayısal bulgular okunmadı) [81]. ODTÜ'de yapılan bir doktora tezinde Arpınar Avsar bisiklet ve sürücüye iletilen titreşimi sahada ve laboratuvarda ölçmüş: yol bisikletinde titreşim 25 m/s² rms'e kadar çıkmış, yol bozuldukça etkin frekans 15-30 Hz'e inmiş, vücuda iletim 3-12 Hz'te en yüksek bulunmuştur (özet) [82]. Rizelioğlu bir dağ bisikletinin ön tekerleğine yerleştirdiği PVDF sensörler ve GPS ile IRI'yi kestirmiş, referans olarak lazer profilometreyi kullanmıştır (özet) [83]. E-scooter için iki yeni tez bölüm 2'de anlatıldı: Çelik üç üstyapıda ve üç hızda sürücünün gövdesinde, Birhan bir kasis geçişinde ayakta ve avuçta ölçmüştür [13, 24]. Telefon GNSS'i için tezin kendi bölümünden Gül, Doğan ve Öcalan, akıllı telefonlardan alınan çift frekanslı ham GNSS gözlemleriyle hassas nokta konumlamanın (PPP) başarımını araştırmıştır (künye doğrulandı, içerik yalnız arama özetinden) [84]. Karakılıç akıllı telefon ve saatlerin GNSS konum doğruluğunu üç noktada, referans alıcıya karşı statik olarak ölçmüştür (özet) [85].

E-scooter'lar Türkiye'de Elektrikli Skuter Yönetmeliği ile düzenlenmiştir (Resmî Gazete, 14.04.2021, sayı 31454) ve yönetmelik 2 Aralık 2025'te değiştirilmiştir [86, 87]. Polat ve arkadaşlarının İstanbul anketine göre paylaşımlı e-scooter'lar Türkiye'ye 2019'da girmiş, kullanmama nedenlerinin başında güvenlik kaygısı (%14) gelmekte, en çok istenen iyileştirme ise ayrı bir e-scooter şeridi (%35) olmaktadır (makale sayfası okundu) [22]. Öztaş Karlı İstanbul'da katılımcı gözlemle altyapı eksiklerinin ve teknik arızaların güvenlik algısını düşürdüğünü göstermiştir (makalenin başı okundu) [88]. Okudan ve Dündar Türkiye'deki sekiz çalışmayı ve sekiz haberi inceleyerek en sık görülen yaralanmanın üst ekstremitede olduğunu ve kask kullanımının düşük kaldığını raporlamıştır (makale sayfası okundu) [23]. İTÜ'de yapılan bir yüksek lisans tezi İstanbul'da e-scooter kullanma niyetini teknoloji kabul modeliyle incelemiştir (kayıt sayfası okundu) [89]. Bu çalışmaların hiçbiri yol yüzeyini ölçmüyor. "Altyapı" sözcüğü bu yazında şerit, trafik ve park anlamında kullanılıyor.

Türkçe jeomatik yazınında büyük dil modelleri üzerine iki makale bulundu. Taktak ChatGPT'nin jeomatikte veri doğruluğu, iş akışı ve proje yönetimine katkısını vaka çalışmalarıyla niteliksel olarak tartışır (özet) [90]. Güney "üretken uzamsal zekâ" kavramını ve dil modellerinin belirli alanlarda işe yaraması için ince ayar ile bilgi çizgelerinin gerektiğini ele alır (ikincil) [91]. İkisinde de nicel bir sınama yok.

### Bizim çalışmamızla ilişkisi

Ozoglu ve Gökgöz tezin en yakın yerli komşusu ve aynı bölümden olduğu için literatür özetinde ayrı bir paragrafı hak ediyor [20]. Benzerlikler ve farklar bölüm 1'de verildi. Tez, bölümde otomobil için kurulan titreşimle çukur bulma çizgisini mikromobiliteye taşıyor ve değerlendirmeye duyarlılığı, bire bir eşleştirmeyi ve şans düzeyini ekliyor. Onların %80-87'lik saha sonucu ile tezin %64 ve %63'ü aynı ölçü değildir. Türkçe e-scooter yazını çoğunlukla davranış, güvenlik ve düzenleme üzerine [22, 88]. Yüzeyi ölçen iki tez var, ama ölçer sürücünün gövdesinde ya da ayağında, ölçüm seçilmiş kesitlerde ya da bir kasiste yapılmış ve sürücünün öznel puanı kullanılmamış [13, 24]. Tezin katkısı burada telefonla, gidonda, sıradan sokaklarda ve sürücü puanıyla birlikte yapılan ölçüm olarak tarif edilebilir. "Türkiye'de ilk e-scooter titreşim ölçümü" denemez. Kırbaş ve Karaşahin ile Aydın ve ark. pürüzlülük ve konfor ilişkisini otomobil için kuruyor, tez aynı soruyu mikromobilite için ve sürücü puanıyla soruyor [79, 80]. Gül ve ark. konum doğruluğu tartışmasında aynı bölümden bir kaynak olarak kullanılabilir, ama ölçüm koşulu (ham gözlemle PPP) tezin kullandığı telefonun kendi konum çözümünden farklı [84]. Taktak ve Güney'in kavramsal tartışmasının ve kodu hazır problemlerle ölçen YÖK tezlerinin yanında tez, bir dil modelinin ürününü önceden kayda geçirilmiş nicel bir testle ölçüyor [72, 73, 90, 91]. Taramada, YÖK dâhil, Türkçe bir benzeri bulunamadı. YÖK'te lisans bitirme çalışmaları yer almadığı için yine de "ilk" denmemeli.

### Bulunamayanlar

YÖK Ulusal Tez Merkezi sonradan tarandı (dokuzuncu not). İlk sürümde künyesi doğrulanamayan Süleyman Demirel Üniversitesi tezi Uzun'un 2013 tarihli yüksek lisans tezi çıktı [75]. Türkiye'de e-scooter'da çukur bulan, sürücünün işaretini referans alan ya da titreşimi sürücünün konfor puanıyla karşılaştıran bir tez bulunamadı. YÖK'te lisans bitirme çalışmaları yer almıyor. İstanbul sokaklarında hareket hâlindeki telefonun GNSS doğruluğunu ölçen ya da yol yüzeyi ile e-scooter kazaları arasındaki ilişkiyi sınayan bir çalışma da bulunamadı. TUFUAB, HKMO kurultayları ve Ulusal CBS Kongresi bildiri kitapları taranmadı. Tuncel ve Baybura'nın (2011) kinematik GPS ve ivmeölçerle yol geometrisi üzerine olduğu söylenen makalesi bulunamadı, notta verilen bağlantı da başka bir makaleye gidiyor. İstanbul UKOME kararları için yalnız haberler bulundu.

## Tezin literatürdeki yeri ve boşluk

Taranan literatür üç ayrı damardan oluşuyor: otomobilde telefonla çukur tespiti, bisiklette titreşim ve konfor, dil modelleriyle kod ve CBS. Tez bu üçünün kesiştiği yerde duruyor ve katkısı yeni bir sinyal işleme yönteminden çok değerlendirmenin nasıl kurulduğunda. Çizelge 4 her katkıyı taramada görülen en yakın örnekle ve tezde dürüstçe yazılması gereken çekinceyle birlikte veriyor.

**Çizelge 4.** Tezin katkıları, literatürdeki en yakın örnekler ve çekinceler.

| Tezin yanı | Bu taramada görülen | Çekince |
|---|---|---|
| Kod test öncesinde donduruldu, test ayrı sokaklarda yapıldı | Çoğu çalışmada ayar ve değerlendirme aynı veride ya da rastgele bölmeyle [1-3]; yeni güzergâhta sınama Ozoglu ve Gökgöz'de var, ayrı test sürüşü Nericell slaytında [20, 26] | Tek gece, tek sürücü, 31 geçiş, 17 sokak; yeni test sürüşü yapılmayacak |
| Sonuçtan önce GitHub'da mühürlenen dosyalar ve ek analiz planı | Ön kayıt ilkesi genel bilim yazınında [17]; yol anomalisi yazınında görülmedi | Resmî bir kayıt sitesi değil; test sonrasındaki analizler keşif |
| Şansla beklenen eşleşme ve düzeltilmiş duyarlılık | Zaman serisinde sıfır dağılımı önerisi [15]; yol anomalisi yazınında görülmedi | "Düzeltilmiş duyarlılık" tezin kendi tanımı, Cohen'in kappası değil |
| Aynı geçişte bire bir 10 m eşleştirmesi ve eşik taraması | Gevşek, bire bir olmayan kurallar [2]; Macar eşleştirmesi zaman serisinde [45] | 10 m bir karar; mutlak GPS hatası değil zaman uyumu sınanıyor |
| E-scooter gidonunda sürücünün kendi işaretiyle referans | Bisiklette sayı verilmemiş [6]; e-scooter'da yüzey sınıflaması [7, 38]; otomobilde ikinci kişinin işareti [20] | Sürücü işareti yer gerçeği değil; geç ya da hiç basılmayan darbeler var |
| Dil modelinin tasarlayıp dondurduğu algoritmanın saha sınaması | Kıyaslamalar kodu testlere karşı sınıyor [18, 64]; CBS ajanları kendi görevleriyle değerlendiriliyor [19, 67] | Tek tasarım sürecinin tek ürünü; dil modelleri hakkında genelleme yapılamaz |
| Konfor puanında sabit tahmin tabanı; ISO 2631-1'in sokakları ayıramadığının gösterilmesi | Yüksek ilişkiler toplulaştırılmış ve çok sürücülü [9, 10]; aracın tabanında e-scooter değerleri 2 m/s² üstünde [11], sürücünün gövdesinde asfaltta altında [13] | Puanlar dar aralıkta, sonuç tek sokağa (K17) dayanıyor; 1-5 çevirisi bu veriyle sınanamadı |
| Kadıköy'de telefonla, gidonda mikromobilite yüzey ölçümü, Türkçe | Türkçe yazın çoğunlukla kullanım ve güvenlik üzerine [22, 23]; titreşimle çukur tespiti otomobilde [20, 21, 74-76]; e-scooter titreşimi gövdede ve kasiste ölçülmüş [13, 24] | Türkiye'de ilk e-scooter titreşim ölçümü değil; YÖK'te lisans bitirme çalışmaları yok |

Bu tablo tezin dilini de belirliyor. "İlk" ya da "literatürde yoktur" denmemeli. Doğru ifade "bu taramada eşleşen bir çalışma bulunamadı" olur. Tezin test sonuçları literatürdeki oranlardan düşük görünüyor, ama bu düşüklük kısmen ölçütün sıkılığından geliyor: pencere yerine olay, gevşek tolerans yerine bire bir eşleştirme, aynı veri yerine ayrı sokaklar ve şansla beklenen düzeyin açıkça verilmesi. Literatürün ortak şikâyeti sonuçların karşılaştırılamaması olduğu için, tezin en savunulabilir katkısı, sonucu kontrol edilebilir biçimde raporlanmış bir algoritmadır. "Daha iyi bir algoritma" iddiası bu veriyle kurulamaz. Geliştirmeden teste düşüş (0,82 ve 0,68'den 0,64 ve 0,63'e) bu katkının bir parçası olarak saklanmadan yazılmalı.

Test gecesinden sonraki bulguların (sokak uçlarındaki fazladan noktalar, sürücünün işaret sıklığı ile konfor puanı arasındaki ters ilişki, ISO 2631-1'in ayırt edememesi, hız üssü) yeri Sonuçlar ve Öneriler bölümünün tartışma ve öneri kısmı. Literatür bunlar için de yön gösteriyor: daha çok sürücü ve sokak, her sokakta aynı yönde en az iki geçiş, hissin türünü ayıran ikinci bir tuş, tespitin hıza bağlılığının sınanması ve gidon için ISO 5349'a göre değerlendirme.

## 1.2 Literatür Özeti için önerilen iskelet

Aşağıdaki iskelet sekiz paragraf öneriyor, her biri 120-200 sözcük olabilir. Numaralar bu raporun numaraları, tezde ilk geçiş sırasına göre yeniden verilmeli. Literatür özeti bir yöntem ders kitabına dönmemeli: istatistik ve standart kaynaklarının (ICC, kappa, Bland-Altman, ISO 2631-1) çoğu Materyal ve Yöntem'de, kullanıldıkları yerde anılmalı. Kılavuz 1.1 Amaç'ı 1.2'den önce koyduğu için son paragraf amaca geri bağlanmalı.

1. **Mikromobilite ve yol yüzeyi.** E-scooter'ın Türkiye'deki yasal ve kentsel durumu, kullanıcıların güvenlik kaygısı ve kazalar [22, 23, 86, 88]. E-scooter'ın küçük tekerlek ve süspansiyonsuz gövde nedeniyle titreşime açık olduğu [11, 37]. Paragrafın sonu: yüzey kalitesinin ölçülmesi gerekiyor ve telefon ucuz, yaygın bir sensör.
2. **Telefonla çukur tespitinin kökeni.** Pothole Patrol, Nericell, Mednis ve ark., Perttunen ve ark. [1, 2, 25, 27]; eşikten öğrenmeye geçiş [3, 28-30]. Türkiye'den Ozoglu ve Gökgöz ile Özoğlu'nun doktora tezi ayrı birkaç cümleyle, ardından telefonla yol bozukluğu üzerine daha eski tezler (Tecimer, Uzun, Orhan), Soytürk ve ark. ile Kaya ve Çodur [20, 21, 74-78].
3. **Derlemelerin uyarısı.** Sonuçlar karşılaştırılamıyor, eşikler yeniden ayar istiyor, açık veri az [4, 5, 31]. Ayar ve testin aynı veride yapılması ya da rastgele bölme [2, 3]. Bu paragraf tezin değerlendirme düzeninin gerekçesini hazırlar.
4. **Mikromobilitede tespit.** Bisiklette telefonla çukur ve pürüzlülük, e-scooter'da yüzey sınıflaması ve veri toplama düzenleri [6-8, 32, 38]. Son cümle: e-scooter'da sürücü referansıyla ayrık çukur tespiti bu taramada bulunamadı.
5. **Titreşim ve konfor.** Bisiklette ölçülen titreşim ile öznel konfor [9, 10, 33-35]; e-scooter ve ISO 2631-1 [11, 12, 36, 37]; hızın etkisi ve düzeltilmesi [39]; Türkiye'den otomobil için konfor ve pürüzlülük, bisiklet için titreşim ve e-scooter için iki yeni tez [13, 24, 79-82]. ISO 2631-1'in kendisi künyesi doğrulandıktan sonra buraya eklenmeli.
6. **İnsan referansıyla değerlendirme.** Telefonun konum hatası ve Android'in doğruluk tanımı [40-44, 84]; olay eşleştirme ve şans düzeyi [14, 15, 45]; sürücünün tepki süresi [46, 47]; ayar verisinin iyimserliği ve ön kayıt [16, 17, 48, 49]. Uyum istatistiklerinin ayrıntısı [50-59] ve yol ağı eşleştirmesi [60-62] Materyal ve Yöntem'e.
7. **Büyük dil modelleri.** Bilimsel ve veri bilimi kodunda başarı ve tekrarlanabilirlik [18, 63-65]; CBS'de dil modelleri [19, 66, 67]; sensör verisi [68]; uydurma kaynak ve sızıntı riski [49, 69]; Türkçe jeomatik yazınından iki örnek ve YÖK'teki kod üretimi tezleri [72, 73, 90, 91]. Yayınevlerinin beyan kuralları [70, 71] burada kısaca, ayrıntısı Materyal ve Yöntem'de.
8. **Boşluk ve bu çalışmanın yeri.** Çizelge 4'ün kısa bir düzyazı hâli: bağımsız ve önceden mühürlenmiş test, şans düzeyi, bire bir eşleştirme, e-scooter gidonunda sürücü referansı ve dil modelinin geliştirdiği donmuş algoritma; hepsi "bu taramada eşleşen çalışma bulunamadı" diliyle. Son cümle 1.1'deki amaca bağlanır.

## Tam metni istenecek kaynaklar

Aşağıdaki kaynakların bu raporda kullanılan sayıları yalnız özetten, slayttan ya da başka bir kaynağın aktarımından okundu. Kütüphane erişimiyle alınmaları önerilir (önem sırasıyla).

1. Mohan, Padmanabhan, Ramjee (2008), Nericell [25], DOI 10.1145/1460412.1460444. Hıza göre ayrı dedektörler ve tümsek başına yanlış alarm yalnız slayttan okundu.
2. Bíl, Andrášik, Kubeček (2015) [9], DOI 10.1016/j.trc.2015.05.007. r = −0,94 yalnız arama özetinden okundu, oysa konfor tartışmasının ana dayanağı bu sayı.
3. Gao ve ark. (2018) [33], DOI 10.1016/j.jclepro.2018.04.275. Titreşimin hızla artışı ve kabul edilebilirlik oranı için gerekli, özette katsayı yok.
4. Ventura ve ark. (2024) [37], DOI 10.1016/j.ijtst.2023.10.010. Hız, yüzey ve sensör yerinin etkisi, hız üssü tartışması için.
5. Carlos ve ark. (2018) [31], DOI 10.1109/tits.2017.2773084. Eşik yöntemlerini ortak veride karşılaştırıyor, eşleştirme tanımı tam metinden alınmalı.
6. Zandbergen ve Barbeau (2011) [41], DOI 10.1017/s0373463311000051. 10 m eşiği tartışmasındaki hata dağılımı yalnız özetten.
7. Schuster (2004) [51], DOI 10.1177/0013164403260197. Kappanın ortalama ve varyans farkına duyarlılığı.
8. Landis ve Koch (1977) [56], DOI 10.2307/2529310. Kappa bantlarının bu makalede nasıl verildiği.
9. Kyriakou, Christodoulou, Dimitriou (2019) [29], DOI 10.1061/(asce)is.1943-555x.0000489. Değerlendirme düzeni ve genelleme sınırı.
10. Seraj ve ark. (2016) [28], DOI 10.1007/978-3-319-29009-6_7. Duyarlılık ve test düzeni okunmadı, çalıştay adı ve LNCS cilt numarası da buradan alınmalı.

Açık erişimli olup yalnız özeti okunanlar (kütüphane gerekmez): Scharwächter ve Müller (2020) [15], arXiv:2008.05788; Ward ve ark. (2011) [14], UCL deposunda taslak PDF (https://discovery.ucl.ac.uk/1535339/1/WLG10-draft.pdf); Reis ve ark. (2024) [45], DOI 10.5753/sbbd.2024.243275; Niska ve ark. (2024) [34], DOI 10.1016/j.jtte.2023.05.010; Varma ve Simon (2006) [16], DOI 10.1186/1471-2105-7-91; Cafiso ve ark. (2022) [32], DOI 10.1016/j.cscm.2022.e00889; Gül, Doğan, Öcalan (2021) [84], DOI 10.9733/jgg.2021r0009.t.

İçeriği yalnız ikincil bir aktarımdan bilinenler: Kırbaş ve Karaşahin (2022) [80], DOI 10.21923/jesd.1035486 (DergiPark); Aydın ve ark. (2018) [79], DOI 10.12739/nwsa.2018.13.3.1a0416; Hota ve ark. (2025) [68], DOI 10.1145/3696461 (ön baskısı arXiv:2403.01133 açık).

YÖK'te tam metni açık olup okunanlar: Özoğlu (2024), Çelik (2026) ve Birhan (2025) [13, 21, 24]. Tecimer, Uzun ve Orhan tezlerinin tam metni de YÖK'te açık ama okunmadı [74-76].

Künyesi doğrulanan ama içeriği hiç okunmayan, okunması önerilenler: Ho, Qiu, Zhang, Ren (2024), "A Generic Deep Learning-Based Computing Algorithm in Support of the Development of Instrumented Bikes", ASCE OPEN 2(1), 04024003, DOI 10.1061/aomjah.aoeng-0025; Mehta, George, Gooneratne (2026), "Bicycle Sensor Platform (BSP) for Road Anomaly Detection Using a Physics-Based and Machine Learning-Aided Approach", IEEE Sensors Journal 26(3), 5050-5061, DOI 10.1109/jsen.2025.3645900; Hacar ve Gökgöz'ün üç eşleştirme makalesi [60-62]. Koo ve Li (2016) için düzeltme notu var (DOI 10.1016/j.jcm.2017.10.001); atıftan önce bakılmalı.

## Elle aranması gerekenler

### YÖK Ulusal Tez Merkezi (tarandı)

Tarama sitenin kendi arama formuyla yapıldı: 47 arama başlık, anahtar kelime ve konu alanlarında ("Tümü"), 34 arama özetlerde. 331 kayıt elendi, 32 tezin özeti ve en yakın üçünün tam metni okundu. Arama sözcükleri, sıfır sonuç veren aramalar ve tezlerin künyeleri dokuzuncu notta. Taranmayanlar: HKMO Türkiye Harita Bilimsel ve Teknik Kurultayı, TUFUAB ve Ulusal CBS Kongresi bildiri kitapları ile Harita Teknolojileri Elektronik Dergisi (Tuncel ve Baybura 2011 için). YÖK'te lisans bitirme çalışmaları yer almıyor, benzer bir bitirme çalışması varsa bölümlerin kendi arşivinden sorulabilir.

### Bulunamayan kaynaklar

Bu kaynaklar bulunmadan teze konmamalı. Notlarda onlara bağlanan iddialar da kullanılmadı. Notlarda türü ve yazarı bilinmeyen "A multimodal sensor analysis framework for vehicular mobile applications" kaydı YÖK taramasında Orhan'ın ODTÜ yüksek lisans tezi olarak bulundu ve listeden çıkarıldı [76].

- IEEE belge 10460796: bisiklette sırt çantasındaki telefonla yapıldığı söylenen çalışma. Başlık, yazar ve yıl yok.
- Adı ve yazarı bilinmeyen TU Delft tezi: titreşim kaynaklı güç kaybının hızla karesel arttığı (350 W'a kadar) iddiası, bağlantı 404 veriyor.
- Antoniazzi ve Davoli: 25 km/sa'te 1,95-4,76 m/s² e-scooter titreşimi (yalnız Cano-Moreno ve ark. 2024'ün aktarımı). Benzer konulu ama başka bir çalışma var: Asperti, Antoniazzi, Vignati, Crispino, Cheli (2025), Vehicle System Dynamics 64(8), DOI 10.1080/00423114.2025.2483344. Aktarılan kaynak bu olamaz.
- SEE.SENSE lamba puanıyla öznel konfor arasında r = 0,91 bildiren önceki çalışma. Tezde yalnız Ahmed ve ark. (2024) üzerinden, ikincil diye yazılabilir.
- Tuncel ve Baybura (2011), "Gerçek Zamanlı Kinematik GPS ve İvmeölçer Yardımı ile Bazı Yol Geometrik Standartlarının Trafik Kazalarına Etkisinin Araştırılması": notta verilen DergiPark dosyası (511756) aslında Aydın ve ark. (2018).

### Künyesi doğrulanamayan kaynaklar

Bu kaynaklar Crossref'te yok ve sayfaları açılamadı. İlk sürümdeki on kaynaktan Süleyman Demirel Üniversitesi tezi YÖK'te bulundu ve listeden çıkarıldı [75]. Tezde gerekenler katalogdan doğrulanmalı.

- ISO 2631-1 (tüm vücut titreşimi) ve ISO 5349-1 (el-kol titreşimi): baskı yılları ve TSE'deki TS EN ISO karşılıkları TSE kataloğundan alınmalı. Birhan'ın tezinde ISO 2631-1:1997 ve ISO 5349-1:2001 diye geçiyor (ikincil) [24]. Tezde konfor sınıflarının Türkçe adları için resmî Türkçe metne bakılmalı.
- Triggs ve Harris (1982) ile Hugemann (2002): sürücü tepki süresi üzerine, yayın yerleri doğrulanamadı.
- Nature dergilerinin yapay zekâ politikası: notta verilen npj sayfası 404 veriyor. Güncel genel politika https://www.nature.com/nature-portfolio/editorial-policies/ai adresinde, metni okunmadı.
- Çevre, Şehircilik ve İklim Değişikliği Bakanlığı "Bisiklet Yolları Kılavuzu" (2019): bağlantı açılmadı, bakanlık sitesinden indirilmeli.
- USDOT / PacTrans "Development of Instrumented Bikes" raporu (rosap.ntl.bts.gov/view/dot/67561): erişim engelli.
- IET haberi (kiralık e-scooter'lara yol pürüzlülüğü sensörü) ve Medium'daki telefon GNSS doğruluğu yazısı: haber ve blog, teze konmamalı.

### Bağlantı ve künye düzeltmeleri

- Resmî Gazete: notlardaki 20210414-1.htm adresi başka bir yönetmeliği gösteriyor. Elektrikli Skuter Yönetmeliğinin doğru adresi https://www.resmigazete.gov.tr/eskiler/2021/04/20210414-3.htm (14.04.2021, sayı 31454). 2025 değişikliği: https://www.resmigazete.gov.tr/eskiler/2025/12/20251202-3.htm (02.12.2025, sayı 33095).
- Elsevier'in eski politika adresi artık kitaplar için olan politikaya yönleniyor. Dergi politikası https://www.elsevier.com/about/policies-and-standards/generative-ai-policies-for-journals adresinde.
- Notlarda yanlış yazılan künyeler bu raporda düzeltilmiş hâliyle kullanıldı: Bíl ve ark. (2015) üçüncü yazarı Kubeček; Perttunen ve ark. (2011) on bir yazarlı. Notlardaki "Vetturi 2022" aslında Boglietti ve ark. (2022); "Das 2025" ilk yazarı Skat-Rørdam; "Hu ve ark." diye anılan AIRepr makalesinin ilk yazarı Zeng; "Karaçor (ODTÜ)" makalesi Güldür, Karaçor, Hatipoğlu ve Çubuk (Gazi Üniversitesi, 2022); notta "İTÜ'den" denen GNSS makalesi YTÜ'den Gül, Doğan ve Öcalan (2021). Bunlar teze girerse düzeltilmiş künyeyle girmeli.
- LNCS cilt numaraları Crossref'te yok: Perttunen ve ark. için 6905 olduğu söyleniyor, Seraj ve ark. için bilinmiyor. Springer sayfalarından bakılmalı.
- Carlos ve ark. (2018) başlığındaki uzun tire Kaynaklar'da iki noktaya çevrildi. Tezde özgün başlık istenirse dergideki yazımına bakılmalı.
- Türkçe dergilerin Crossref'teki adları İngilizce (Gazi Journal of Engineering Sciences, Journal of Geodesy and Geoinformation, Afyon Kocatepe University Journal of Sciences and Engineering). Kaynaklar'da Türkçe adları yazıldı.

### Android belgesi

getAccuracy() tanımı (%68 olasılıklı yatay yarıçap) https://developer.android.com/reference/android/location/Location sayfasından okundu. Sayfa 17 Aralık 2026'da güncellenmiş. Belge değişebileceği için tezde erişim tarihiyle anılmalı ve sayfanın bir kopyası saklanmalı. Belgede değerin nasıl hesaplandığı ve konum sağlayıcısına göre değişip değişmediği yazmıyor. Uygulama GPS_PROVIDER kullandığı için LocationManager.GPS_PROVIDER sayfasına da bakılmalı. %68'lik yarıçapın %95'e ölçeklenmesi (tezdeki "yaklaşık 9,7 m") belgede yok, tezde varsayım olarak yazılmalı.

### Okunmadan kullanılmaması gerekenler

- Queen ve Zou (2026, arXiv:2612.14811), Zheng ve ark. (2026, SensingAgents, arXiv:2605.04608), Matter (2026, arXiv:2612.11415), Hammad ve Nojiri (2026, DOI 10.1088/2632-2153/aec5b9): notlarda onlara bağlanan iddialar doğrulanmadı.
- MIT CarTel proje sayfasındaki %75 / %5'ten az sayıları makaleyle uyuşmuyor. Nericell slaytlarındaki sayılar makaleyle karşılaştırılmadı.
- PsyPost haberi (uydurma atıflar) ve Penn State haberi (GIS Copilot için %86) haber olduğu için tezde özgün çalışma kullanılmalı.
- İstanbul UKOME kararları için NTV haberi: tezde karar tutanağının numarası ve tarihi verilmeli.

### Diğer

- YTÜ'nün ya da YÖK'ün tezlerde yapay zekâ kullanımının beyanına dair yönergesi danışmana ve fakülteye sorulmalı.
- Springer Nature'ın genel editoryal politika sayfası açılıyor, ama notlardaki "dil modeli Yöntemler bölümünde belgelenir" cümlesi o sayfada aranmadı.
- Künyesi olmayan ipuçları: Uludağ Üniversitesinde PVDF sensörlerle IRI belirleme çalışması, İstanbul Üniversitesinin bisiklet yolu koşulları dosyası, Bakırköy-Yenikapı bisiklet yolu üzerine bir DergiPark çalışması, DergiPark dosyaları 3270118 ve 4197911. Bunlardan biri teze girecekse önce künyesi bulunmalı.

## Kaynaklar

Kaynaklar metinde ilk geçiş sırasıyla numaralandı. Türkçe dergilerin adı Türkçe yazıldı.

[1] Eriksson, J., Girod, L., Hull, B., Newton, R., Madden, S., Balakrishnan, H., (2008). The pothole patrol: using a mobile sensor network for road surface monitoring. Proceedings of the 6th International Conference on Mobile Systems, Applications, and Services (MobiSys '08), 29-39. DOI: 10.1145/1378600.1378605

[2] Mednis, A., Strazdins, G., Zviedris, R., Kanonirs, G., Selavo, L., (2011). Real time pothole detection using Android smartphones with accelerometers. 2011 International Conference on Distributed Computing in Sensor Systems and Workshops (DCOSS), 1-6. DOI: 10.1109/dcoss.2011.5982206

[3] Wu, C., Wang, Z., Hu, S., Lepine, J., Na, X., Ainalis, D., Stettler, M., (2020). An Automated Machine-Learning Approach for Road Pothole Detection Using Smartphone Sensor Data. Sensors, 20(19), 5564. DOI: 10.3390/s20195564

[4] Sattar, S., Li, S., Chapman, M., (2018). Road Surface Monitoring Using Smartphone Sensors: A Review. Sensors, 18(11), 3845. DOI: 10.3390/s18113845

[5] Manoni, L., Orcioni, S., Conti, M., (2024). Recent Advancements in Deep Learning Techniques for Road Condition Monitoring: A Comprehensive Review. IEEE Access, 12, 154271-154293. DOI: 10.1109/access.2024.3481649

[6] Zang, K., Shen, J., Huang, H., Wan, M., Shi, J., (2018). Assessing and Mapping of Road Surface Roughness based on GPS and Accelerometer Sensors on Bicycle-Mounted Smartphones. Sensors, 18(3), 914. DOI: 10.3390/s18030914

[7] Eweida, A., Segol, N., Freydin, M., Sfaradi, N., Or, B., (2023). Surface Recognition for e-Scooter Using Smartphone IMU Sensor. 2023 8th International Conference on Signal and Image Processing (ICSIP), 1107-1111. DOI: 10.1109/icsip57908.2023.10270978

[8] Pérez-Zuriaga, A. M., Llopis-Castelló, D., Just-Martínez, V., Fonseca-Cabrera, A. S., Alonso-Troyano, C., García, A., (2022). Implementation of a Low-Cost Data Acquisition System on an E-Scooter for Micromobility Research. Sensors, 22(21), 8215. DOI: 10.3390/s22218215

[9] Bíl, M., Andrášik, R., Kubeček, J., (2015). How comfortable are your cycling tracks? A new method for objective bicycle vibration measurement. Transportation Research Part C: Emerging Technologies, 56, 415-425. DOI: 10.1016/j.trc.2015.05.007

[10] Ahmed, T., Pirdavani, A., Wets, G., Janssens, D., (2024). Evaluating Bicycle Path Roughness: A Comparative Study Using Smartphone and Smart Bicycle Light Sensors. Sensors, 24(22), 7210. DOI: 10.3390/s24227210

[11] Cano-Moreno, J. D., Cabanellas Becerra, J. M., Arenas Reina, J. M., Islán Marcos, M. E., (2022). Analysis of E-Scooter Vibrations Risks for Riding Comfort Based on Real Measurements. Machines, 10(8), 688. DOI: 10.3390/machines10080688

[12] Cano-Moreno, J. D., Arenas Reina, J. M., Parra Lanillos, V. D. C., Islán Marcos, M. E., (2024). Sensitivity of Mass Geometry Parameters on E-Scooter Comfort: Design Guide. Sensors, 24(2), 399. DOI: 10.3390/s24020399

[13] Çelik, B., (2026). Mikromobilite taşıtlarında maruz kalınan titreşimlerin farklı yol üstyapıları açısından değerlendirilmesi. Yüksek lisans tezi, Ondokuz Mayıs Üniversitesi, Lisansüstü Eğitim Enstitüsü, Samsun. YÖK Ulusal Tez Merkezi, Tez No: 1026292

[14] Ward, J. A., Lukowicz, P., Gellersen, H. W., (2011). Performance metrics for activity recognition. ACM Transactions on Intelligent Systems and Technology, 2(1), 1-23. DOI: 10.1145/1889681.1889687

[15] Scharwächter, E., Müller, E., (2020). Statistical Evaluation of Anomaly Detectors for Sequences. arXiv ön baskısı, arXiv:2008.05788 (hakemsiz; arXiv kaydına göre KDD MiLeTS 2020 çalıştayına kabul edildi).

[16] Varma, S., Simon, R., (2006). Bias in error estimation when using cross-validation for model selection. BMC Bioinformatics, 7(1), 91. DOI: 10.1186/1471-2105-7-91

[17] Nosek, B. A., Ebersole, C. R., DeHaven, A. C., Mellor, D. T., (2018). The preregistration revolution. Proceedings of the National Academy of Sciences, 115(11), 2600-2606. DOI: 10.1073/pnas.1708274114

[18] Tian, M., Gao, L., Zhang, S., Chen, X., Fan, C., Guo, X., Haas, R., Ji, P., Krongchon, K., Li, Y., Liu, S., Luo, D., Ma, Y., Tong, H., Trinh, K., Tian, C., Wang, Z., Wu, B., Xiong, Y., Yin, S., Zhu, M., Lieret, K., Lu, Y., Liu, G., Du, Y., Tao, T., Press, O., Callan, J., Huerta, E., Peng, H., (2024). SciCode: A Research Coding Benchmark Curated by Scientists. Advances in Neural Information Processing Systems, 37, 30624-30650. DOI: 10.52202/079017-0963 (ön baskı: arXiv:2407.13168)

[19] Zhang, Q., Gao, S., Wei, C., Zhao, Y., Nie, Y., Chen, Z., Chen, S., Su, Y., Sun, H., (2025). GeoAnalystBench: A GeoAI Benchmark for Assessing Large Language Models for Spatial Analysis Workflow and Code Generation. Transactions in GIS, 29(7), e70135. DOI: 10.1111/tgis.70135 (ön baskı: arXiv:2509.05881)

[20] Ozoglu, F., Gökgöz, T., (2023). Detection of Road Potholes by Applying Convolutional Neural Network Method Based on Road Vibration Data. Sensors, 23(22), 9023. DOI: 10.3390/s23229023

[21] Özoğlu, F., (2024). Kara yolu yüzeyindeki bozuklukların akıllı telefon titreşim verileri kullanılarak evrişimli sinir ağı yardımıyla belirlenmesi. Doktora tezi, Yıldız Teknik Üniversitesi, Fen Bilimleri Enstitüsü, İstanbul. YÖK Ulusal Tez Merkezi, Tez No: 859885

[22] Polat, A., Adalıoğlu, İ., Ceyhan Erdoğan, M., Bozatlı, S., Sarısoy, G., (2023). Paylaşımlı Elektrikli Skuter Kullanımının Araştırılması: İstanbul İli Örneği. Gazi Mühendislik Bilimleri Dergisi, 9(2), 360-379. DOI: 10.30855/gmbd.0705077

[23] Okudan, B., Dündar, S., (2024). Analysis and Comparison of Electric Scooter Crashes: A Review of Crash Characteristics and Health Outcomes in Türkiye. Journal of Transportation and Logistics, 9(2), 353-364. DOI: 10.26650/jtl.2024.1385128

[24] Birhan, M. S., (2025). Elektrikli scooter ve sürücüsünün titreşim maruziyetlerinin incelenmesi. Yüksek lisans tezi, Atatürk Üniversitesi, Fen Bilimleri Enstitüsü, Erzurum. YÖK Ulusal Tez Merkezi, Tez No: 986136

[25] Mohan, P., Padmanabhan, V. N., Ramjee, R., (2008). Nericell: rich monitoring of road and traffic conditions using mobile smartphones. Proceedings of the 6th ACM Conference on Embedded Network Sensor Systems (SenSys '08), 323-336. DOI: 10.1145/1460412.1460444

[26] Ramjee, R., (2009). Nericell [sunum slaytları, KAIST, Mart 2009; hakemsiz]. Microsoft Research. https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/ramjee-nericellkaistmar2009.pdf (erişim 19.12.2026)

[27] Perttunen, M., Mazhelis, O., Cong, F., Kauppila, M., Leppänen, T., Kantola, J., Collin, J., Pirttikangas, S., Haverinen, J., Ristaniemi, T., Riekki, J., (2011). Distributed Road Surface Condition Monitoring Using Mobile Phones. Hsu, C.-H., Yang, L. T., Ma, J., Zhu, C. (ed.), Ubiquitous Intelligence and Computing, Lecture Notes in Computer Science, Springer, 64-78. DOI: 10.1007/978-3-642-23641-9_8

[28] Seraj, F., van der Zwaag, B. J., Dilo, A., Luarasi, T., Havinga, P., (2016). RoADS: A Road Pavement Monitoring System for Anomaly Detection Using Smart Phones. Atzmueller, M., Chin, A., Janssen, F., Schweizer, I., Trattner, C. (ed.), Big Data Analytics in the Social and Ubiquitous Context, Lecture Notes in Computer Science, Springer, 128-146. DOI: 10.1007/978-3-319-29009-6_7

[29] Kyriakou, C., Christodoulou, S. E., Dimitriou, L., (2019). Smartphone-Based Pothole Detection Utilizing Artificial Neural Networks. Journal of Infrastructure Systems, 25(3), 04019019. DOI: 10.1061/(asce)is.1943-555x.0000489

[30] Dong, D., Li, Z., (2021). Smartphone Sensing of Road Surface Condition and Defect Detection. Sensors, 21(16), 5433. DOI: 10.3390/s21165433

[31] Carlos, M. R., Aragon, M. E., Gonzalez, L. C., Escalante, H. J., Martinez, F., (2018). Evaluation of Detection Approaches for Road Anomalies Based on Accelerometer Readings: Addressing Who's Who. IEEE Transactions on Intelligent Transportation Systems, 19(10), 3334-3343. DOI: 10.1109/tits.2017.2773084

[32] Cafiso, S., Di Graziano, A., Marchetta, V., Pappalardo, G., (2022). Urban road pavements monitoring and assessment using bike and e-scooter as probe vehicles. Case Studies in Construction Materials, 16, e00889. DOI: 10.1016/j.cscm.2022.e00889

[33] Gao, J., Sha, A., Huang, Y., Hu, L., Tong, Z., Jiang, W., (2018). Evaluating the cycling comfort on urban roads based on cyclists' perception of vibration. Journal of Cleaner Production, 192, 531-541. DOI: 10.1016/j.jclepro.2018.04.275

[34] Niska, A., Sjögren, L., Andrén, P., Weber, C., de Jong, T., Fyhri, A., (2024). Determination of riding comfort on cycleways using a smartphone application. Journal of Traffic and Transportation Engineering (English Edition), 11(4), 747-760. DOI: 10.1016/j.jtte.2023.05.010

[35] Karakaya, A.-S., Thomas, L., Koljada, D., Bermbach, D., (2023). A Crowdsensing Approach for Deriving Surface Quality of Cycling Infrastructure. 2023 IEEE International Conference on Cloud Engineering (IC2E), 212-219. DOI: 10.1109/ic2e59103.2023.00031 (ön baskı: arXiv:2305.01712)

[36] Cano-Moreno, J. D., Cabanellas Becerra, J. M., Arenas Reina, J. M., Islán Marcos, M. E., (2023). Analysis of E-Scooter Vibrations from Health Perspective: A Case Study. Machines, 11(7), 761. DOI: 10.3390/machines11070761

[37] Ventura, R., Ghirardi, A., Vetturi, D., Maternini, G., Barabino, B., (2024). Comparing the vibrational behavior of e-kick scooters and e-bikes: Evidence from Italy. International Journal of Transportation Science and Technology, 16, 68-86. DOI: 10.1016/j.ijtst.2023.10.010

[38] Virin, A., Khongsomchit, L., Kaewunruen, S., (2025). Deep learning application to roughness classification of road surface conditions through an e-scooter's ride quality. Frontiers in Built Environment, 11, 1497331. DOI: 10.3389/fbuil.2025.1497331

[39] Lee, D.-Y., Yoo, H.-J., Lee, J.-Y., Jeong, G.-O., (2025). Development of a Bicycle Road Surface Roughness and Risk Assessment Method Using Smartphone Sensor Technology. Sensors, 25(11), 3520. DOI: 10.3390/s25113520

[40] Android Developers, (2026). Location: getAccuracy() [API başvuru belgesi]. https://developer.android.com/reference/android/location/Location (erişim 19.12.2026)

[41] Zandbergen, P. A., Barbeau, S. J., (2011). Positional Accuracy of Assisted GPS Data from High-Sensitivity GPS-enabled Mobile Phones. Journal of Navigation, 64(3), 381-399. DOI: 10.1017/s0373463311000051

[42] Merry, K., Bettinger, P., (2019). Smartphone GPS accuracy study in an urban environment. PLOS ONE, 14(7), e0219890. DOI: 10.1371/journal.pone.0219890

[43] Schipperijn, J., Kerr, J., Duncan, S., Madsen, T., Klinker, C. D., Troelsen, J., (2014). Dynamic Accuracy of GPS Receivers for Use in Health Research: A Novel Method to Assess GPS Accuracy in Real-World Settings. Frontiers in Public Health, 2, 21. DOI: 10.3389/fpubh.2014.00021

[44] Shinghal, G., Bisnath, S., (2021). Conditioning and PPP processing of smartphone GNSS measurements in realistic environments. Satellite Navigation, 2(1), 10. DOI: 10.1186/s43020-021-00042-2

[45] Reis, M., Salles, R., Xexéo, G., Coutinho, R., Ogasawara, E., (2024). Matching Detections to Events in Time Series. Anais do XXXIX Simpósio Brasileiro de Banco de Dados (SBBD 2024), 785-791. DOI: 10.5753/sbbd.2024.243275

[46] Muttart, J., (2004). Estimating Driver Response Times. Handbook of Human Factors in Litigation, CRC Press, bölüm 14 (s. 14-1 ile 14-25). DOI: 10.1201/9780203490297.ch14

[47] Parmet, Y., Meir, A., Borowsky, A., (2014). Survival analysis: A fresh approach for analyzing response times in driving-related hazard perception paradigms. Transportation Research Part F: Traffic Psychology and Behaviour, 25, 98-107. DOI: 10.1016/j.trf.2014.05.007

[48] Cawley, G. C., Talbot, N. L. C., (2010). On Over-fitting in Model Selection and Subsequent Selection Bias in Performance Evaluation. Journal of Machine Learning Research, 11(70), 2079-2107. https://jmlr.org/papers/v11/cawley10a.html

[49] Kapoor, S., Narayanan, A., (2023). Leakage and the reproducibility crisis in machine-learning-based science. Patterns, 4(9), 100804. DOI: 10.1016/j.patter.2023.100804

[50] Cohen, J., (1968). Weighted kappa: Nominal scale agreement provision for scaled disagreement or partial credit. Psychological Bulletin, 70(4), 213-220. DOI: 10.1037/h0026256

[51] Schuster, C., (2004). A Note on the Interpretation of Weighted Kappa and its Relations to Other Rater Agreement Statistics for Metric Scales. Educational and Psychological Measurement, 64(2), 243-253. DOI: 10.1177/0013164403260197

[52] de Raadt, A., Warrens, M. J., Bosker, R. J., Kiers, H. A. L., (2021). A Comparison of Reliability Coefficients for Ordinal Rating Scales. Journal of Classification, 38(3), 519-543. DOI: 10.1007/s00357-021-09386-5

[53] Feinstein, A. R., Cicchetti, D. V., (1990). High agreement but low Kappa: I. The problems of two paradoxes. Journal of Clinical Epidemiology, 43(6), 543-549. DOI: 10.1016/0895-4356(90)90158-l

[54] Erdmann, T. P., De Mast, J., Warrens, M. J., (2015). Some common errors of experimental design, interpretation and inference in agreement studies. Statistical Methods in Medical Research, 24(6), 920-935. DOI: 10.1177/0962280211433597

[55] Warrens, M. J., (2012). Some Paradoxical Results for the Quadratically Weighted Kappa. Psychometrika, 77(2), 315-323. DOI: 10.1007/s11336-012-9258-4

[56] Landis, J. R., Koch, G. G., (1977). The Measurement of Observer Agreement for Categorical Data. Biometrics, 33(1), 159-174. DOI: 10.2307/2529310

[57] Koo, T. K., Li, M. Y., (2016). A Guideline of Selecting and Reporting Intraclass Correlation Coefficients for Reliability Research. Journal of Chiropractic Medicine, 15(2), 155-163. DOI: 10.1016/j.jcm.2016.02.012

[58] Bland, J. M., Altman, D. G., (1986). Statistical methods for assessing agreement between two methods of clinical measurement. The Lancet, 327(8476), 307-310. DOI: 10.1016/s0140-6736(86)90837-8

[59] Kottner, J., Audigé, L., Brorson, S., Donner, A., Gajewski, B. J., Hróbjartsson, A., Roberts, C., Shoukri, M., Streiner, D. L., (2011). Guidelines for Reporting Reliability and Agreement Studies (GRRAS) were proposed. Journal of Clinical Epidemiology, 64(1), 96-106. DOI: 10.1016/j.jclinepi.2010.03.002

[60] Hacar, M., Gökgöz, T., (2019). A New, Score-Based Multi-Stage Matching Approach for Road Network Conflation in Different Road Patterns. ISPRS International Journal of Geo-Information, 8(2), 81. DOI: 10.3390/ijgi8020081

[61] Hacar, M., Gökgöz, T., (2021). A new approach for matching road lines using efficiency rates of similarity measures. International Journal of Engineering and Geosciences, 6(3), 146-156. DOI: 10.26833/ijeg.791324

[62] Hacar, M., Gökgöz, T., (2018). Usage of variance in determination of sinuosity intervals for road matching. Selçuk Üniversitesi Mühendislik, Bilim ve Teknoloji Dergisi, 6(Özel sayı), 779-786. DOI: 10.15317/scitech.2018.167

[63] Huang, Y., Luo, J., Yu, Y., Zhang, Y., Lei, F., Wei, Y., He, S., Huang, L., Liu, X., Zhao, J., Liu, K., (2024). DA-Code: Agent Data Science Code Generation Benchmark for Large Language Models. Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing, 13487-13521. DOI: 10.18653/v1/2024.emnlp-main.748 (ön baskı: arXiv:2410.07331)

[64] Liu, J., Xia, C. S., Wang, Y., Zhang, L., (2023). Is Your Code Generated by ChatGPT Really Correct? Rigorous Evaluation of Large Language Models for Code Generation. Advances in Neural Information Processing Systems, 36, 21558-21572. DOI: 10.52202/075280-0943 (ön baskı: arXiv:2305.01210)

[65] Cui, J., Alexander, R., (2026). Same Prompt, Different Outcomes: Evaluating the Reproducibility of Data Analysis by LLMs. arXiv ön baskısı, arXiv:2602.14349 (hakemsiz).

[66] Li, Z., Ning, H., (2023). Autonomous GIS: the next-generation AI-powered GIS. International Journal of Digital Earth, 16(2), 4668-4686. DOI: 10.1080/17538947.2023.2278895 (ön baskı: arXiv:2305.06453)

[67] Akinboyewa, T., Li, Z., Ning, H., Lessani, M. N., (2025). GIS Copilot: towards an autonomous GIS agent for spatial analysis. International Journal of Digital Earth, 18(1), 2497489. DOI: 10.1080/17538947.2025.2497489 (ön baskı: arXiv:2411.03205)

[68] Hota, A., Chatterjee, S., Chakraborty, S., (2025). Evaluating Large Language Models as Virtual Annotators for Time-Series Physical Sensing Data. ACM Transactions on Intelligent Systems and Technology, 16(6), 1-25. DOI: 10.1145/3696461 (ön baskı: arXiv:2403.01133)

[69] Walters, W. H., Wilder, E. I., (2023). Fabrication and errors in the bibliographic citations generated by ChatGPT. Scientific Reports, 13(1), 14045. DOI: 10.1038/s41598-023-41032-5

[70] Elsevier, (2026). Generative AI policies for journals [yayınevi politikası]. https://www.elsevier.com/about/policies-and-standards/generative-ai-policies-for-journals (erişim 19.12.2026)

[71] IEEE, (2024). Author Guidelines for Artificial Intelligence (AI)-Generated Text [yayınevi yönergesi]. IEEE Open. https://open.ieee.org/author-guidelines-for-artificial-intelligence-ai-generated-text/ (erişim 19.12.2026)

[72] Kaynarpınar, H., (2025). Üretken yapay zeka modellerinin temel algoritma problemleri üzerindeki etkinliğinin analizi. Yüksek lisans tezi, Sivas Cumhuriyet Üniversitesi, Fen Bilimleri Enstitüsü, Sivas. YÖK Ulusal Tez Merkezi, Tez No: 970644

[73] Uçar, B. M., (2025). Doğal dil ile SQL ve görselleştirme koduna dönüşümde büyük dil modellerinin karşılaştırmalı analizi. Yüksek lisans tezi, İstanbul Teknik Üniversitesi, Lisansüstü Eğitim Enstitüsü, İstanbul. YÖK Ulusal Tez Merkezi, Tez No: 945118

[74] Tecimer, A. A., (2012). Akıllı telefonlar yardımıyla yol ve sürüş kalitesinin değerlendirilmesi. Yüksek lisans tezi, Yıldız Teknik Üniversitesi, Fen Bilimleri Enstitüsü, İstanbul. YÖK Ulusal Tez Merkezi, Tez No: 322635

[75] Uzun, M. Z., (2013). Karayolları üstyapı profil verilerinin mobil cihaz ile konuma bağlı elde edilmesi. Yüksek lisans tezi, Süleyman Demirel Üniversitesi, Fen Bilimleri Enstitüsü, Isparta. YÖK Ulusal Tez Merkezi, Tez No: 353543

[76] Orhan, F., (2013). A multimodal sensor analysis framework for vehicular mobile applications. Yüksek lisans tezi, Orta Doğu Teknik Üniversitesi, Enformatik Enstitüsü, Ankara. YÖK Ulusal Tez Merkezi, Tez No: 343104

[77] Kaya, Ö., Çodur, M. Y., (2024). Investigating The Relationship Between Vehicle Speed and Pothole Detection by Using Mobile Phone. Afyon Kocatepe Üniversitesi Fen ve Mühendislik Bilimleri Dergisi, 24(1), 228-241. DOI: 10.35414/akufemubid.1328778

[78] Soytürk, M., Doğan, F., Saşmaz, E., Böyük, Ş., (2014). Detection and analysis of holes and bumps on road surfaces (Yol yüzey bozuklarının tespit ve analizi). 2014 22nd Signal Processing and Communications Applications Conference (SIU), 1897-1901. DOI: 10.1109/siu.2014.6830625

[79] Aydın, M. M., Yıldırım, M. S., Forslof, L., (2018). The Use of Smart Phones to Estimate Road Roughness: A Case Study in Turkey. NWSA Academic Journals, 13(3), 247-257. DOI: 10.12739/nwsa.2018.13.3.1a0416

[80] Kırbaş, U., Karaşahin, M., (2022). Üstyapı Durum İndeksi ve Sürüş Konforu Arasındaki İlişkilerin Modellenmesi. Mühendislik Bilimleri ve Tasarım Dergisi, 10(3), 878-890. DOI: 10.21923/jesd.1035486

[81] Birlik, G., Sezgin, Ö. C., Soylu, A. R., Arpınar Avşar, P., (2008). Ele İletilen Titreşim ve Submaksimal Kuvvet Üretiminin El-Kol Sisteminde Biodinamik Yanıt Üzerine Etkisinin İncelenmesi. TÜBİTAK proje sonuç raporu, Proje No 107M223, Orta Doğu Teknik Üniversitesi, Ankara. https://open.metu.edu.tr/bitstream/handle/11511/49725/T0RReE9EZz0.pdf

[82] Arpınar Avsar, P., (2009). Vibration transmission to bicycle and rider: A field and a laboratory study. Doktora tezi, Orta Doğu Teknik Üniversitesi, Sosyal Bilimler Enstitüsü, Ankara. YÖK Ulusal Tez Merkezi, Tez No: 250680

[83] Rizelioğlu, M., (2022). Tekerlek-yol etkileşimine dayalı PVDF sensörleriyle uluslararası düzgünsüzlük indeksinin belirlenmesi. Doktora tezi, Bursa Uludağ Üniversitesi, Fen Bilimleri Enstitüsü, Bursa. YÖK Ulusal Tez Merkezi, Tez No: 770615

[84] Gül, C., Doğan, A. H., Öcalan, T., (2021). Akıllı mobil telefonlardan elde edilen çift frekanslı ham GNSS gözlemleri ile PPP konum belirleme performansının araştırılması. Jeodezi ve Jeoinformasyon Dergisi, 8(2), 120-130. DOI: 10.9733/jgg.2021r0009.t

[85] Karakılıç, O. E., (2026). Akıllı telefonlarda ve saatlerde GNSS ile konum belirleme doğruluğunun incelenmesi. Yüksek lisans tezi, Konya Teknik Üniversitesi, Lisansüstü Eğitim Enstitüsü, Konya. YÖK Ulusal Tez Merkezi, Tez No: 1027745

[86] Elektrikli Skuter Yönetmeliği, (2021). Resmî Gazete, 14.04.2021, Sayı: 31454. https://www.resmigazete.gov.tr/eskiler/2021/04/20210414-3.htm

[87] Elektrikli Skuter Yönetmeliğinde Değişiklik Yapılmasına Dair Yönetmelik, (2025). Resmî Gazete, 02.12.2025, Sayı: 33095. https://www.resmigazete.gov.tr/eskiler/2025/12/20251202-3.htm

[88] Öztaş Karlı, R. G., (2025). Paylaşımlı Elektrikli Skuterlerde Güvenlik Algısı: Risk Algısı Teorisi Perspektifi. Selçuk Üniversitesi Sosyal Bilimler Enstitüsü Dergisi, (57), 55-70. DOI: 10.52642/susbed.1617445

[89] Kaplan, S., (2024). A study on understanding potential users' intention to use micro-mobility vehicles: E-scooter systems in İstanbul. Yüksek lisans tezi, İstanbul Teknik Üniversitesi, Lisansüstü Eğitim Enstitüsü, İstanbul. http://hdl.handle.net/11527/26534

[90] Taktak, F., (2025). AI-Enhanced Geomatics Engineering: Innovative Solutions and Applications Using ChatGPT, an Advanced AI Language Model. International Journal of Engineering and Geosciences, 10(1), 36-45. DOI: 10.26833/ijeg.1510209

[91] Güney, C., (2024). Üretken uzamsal zekânın getirdiği paradigma değişimi. Jeodezi ve Jeoinformasyon Dergisi, 11(2), 116-148. DOI: 10.9733/jgg.2024r0009.t
