# YÖK Ulusal Tez Merkezi taraması (19 Aralık 2026)

## Yöntem

- Arama tez.yok.gov.tr'nin kendi arama formuyla (SearchTez) bu oturumdan yapıldı. Tarayıcı kullanılmadı.
- 47 arama "Tümü" alanında, "kelimenin içinde geçsin" seçeneğiyle (tek terim ya da iki terim VE ile).
- 34 arama yalnız "Özet" alanında, iki terim VE ile.
- Toplam 331 farklı kayıt çıktı. Başlıklar elle elendi; 32 tezin künyesi, danışmanı ve özeti YÖK'ün kendi
  kayıt sayfasından (tezBilgiDetay) alındı. En yakın üç tezin açık erişimli tam metni (PDF) okundu.
- Sınırlar: YÖK'te yalnız lisansüstü tezler var, lisans bitirme çalışmaları yok. "Tümü" alanının hangi
  alanları kapsadığı sitede yazmıyor. Türkçe ekler "kelimenin içinde" aramayla ancak kısmen karşılandı.
  Bildiri kitapları (TUFUAB, HKMO kurultayı, Ulusal CBS Kongresi) taranmadı.

Sıfır sonuç veren aramalardan bazıları: "çukur" + "ivme"; "yol yüzeyi" + "ivmeölçer" (özet);
"pürüzlülük" + "akıllı telefon"; "bisiklet" + "ivme"; "scooter" + "konfor" / "comfort" / "yüzey" /
"surface" (özet); "mikromobilite" + "titreşim" (özet); "büyük dil modeli" + "harita" / "coğrafi" /
"algoritma" / "sensör" (özet); "large language model" + "GIS"; "ChatGPT" + "harita" / "coğrafi".

## A. Doğrudan ilgili üç tez (tam metin okundu)

### 1. Özoğlu (2024), doktora, YTÜ Harita Mühendisliği

- Künye: Özoğlu, F., (2024). Kara yolu yüzeyindeki bozuklukların akıllı telefon titreşim verileri
  kullanılarak evrişimli sinir ağı yardımıyla belirlenmesi. Doktora tezi, Yıldız Teknik Üniversitesi,
  Fen Bilimleri Enstitüsü, İstanbul. Tez No 859885. Danışman: Prof. Dr. Türkay Gökgöz.
- Ozoglu ve Gökgöz makalesinin (raporda [19]) dayandığı doktora tezi. Model adı GESAM.
- Özette: CNN bu amaçla "ilk kez bu çalışmada" kullanıldı; doğrulama doğruluğu %93,24; test ve
  doğruluk analizine göre bozuklukları %80-87 aralığında doğru tespit ediyor; çukurla kasisi ayırmak
  sonraki çalışmaya bırakıldı.
- Tablo 4.1 (s. 75): makaledeki Çizelge 5'in aynısı. Burada sütun adları A = 0,5 ≤ TD < 0,95
  ("çukur-değil" etiketli), B = 0,95 ≤ TD ≤ 1 ("çukur" etiketli), C = sahada çukur, D = sahada kasis,
  E = çelişik; oran (C+D)/B. Rota 1: A 9, B 29, C 22, D 3, E 4 → 25/29 (%86,2). Rota 2: A 3, B 24,
  C 15, D 6, E 3 → 21/24 (%87,5). Rota 3: A 4, B 15, C 8, D 4, E 3 → 12/15 (%80,0).
  (Makalede B'ye "A" denmiş, harfler farklı; sayılar aynı.)
- Metin (s. 74-75): "Çukur-değil" etiketli veriler (TD < 0,5) için saha çalışması yapılmadı. 0,5-0,95
  aralığındakiler sahada incelendi, "hemen hemen tamamında" çukur yok (bazıları yaya geçidi çizgisi).
- Tablo 4.2 ve hata matrisi (s. 76-78): hassasiyet (precision) Rota 1 0,8621, Rota 2 0,8750, Rota 3
  "0,85"; duyarlılık (recall) üç rotada 1; F1 0,9259 / 0,9333 / 0,8889; doğruluk 0,8947 / 0,8889 /
  0,8421.
- Bu sayılar tablodan yeniden hesaplandı: TP = C+D, FP = E, TN = A (0,5-0,95 bandında sahada
  bakılıp çukur bulunmayanlar), FN = 0. Örneğin Rota 1: (25+9) / (29+9) = 0,8947. Yani hata matrisi
  yalnız modelin 0,5 ve üstü değer verdiği, sahada bakılan noktaları kapsıyor. Rotada modelin hiç
  işaretlemediği (TD < 0,5) çukurlara bakılmadığı için duyarlılığın 1 çıkması kaçırılan çukur
  olmadığını göstermiyor; yalnız 0,5-0,95 bandında çukur çıkmadığını gösteriyor.
- Rota 3'te hassasiyet metinde 0,85 yazıyor, tablodan 12/15 = 0,80 çıkıyor. F1 0,8889 da 0,80 ile
  tutarlı (duyarlılık 1 iken).
- Tezde mikromobilite, bisiklet ya da e-scooter geçmiyor (anahtar sözcük araması).
- Tez için not: bu doktora tezi makaleyle birlikte anılmalı. Sayılar kıyaslanırken yöntem farkı
  (modelin işaretlediği noktaların sahada denetlenmesi ile sürücünün bütün işaretlerinin referans
  alınması) saygılı bir dille anlatılmalı; "duyarlılıkları yanlış" gibi bir ifade kullanılmamalı.

### 2. Çelik (2026), yüksek lisans, Ondokuz Mayıs Üniversitesi İnşaat Mühendisliği

- Künye: Çelik, B., (2026). Mikromobilite taşıtlarında maruz kalınan titreşimlerin farklı yol
  üstyapıları açısından değerlendirilmesi. Yüksek lisans tezi, Ondokuz Mayıs Üniversitesi, Lisansüstü
  Eğitim Enstitüsü, Samsun. Tez No 1026292. Danışman: Prof. Dr. Ufuk Kırbaş (raporda [72]'nin yazarı).
- Elektrikli skuter, Samsun. Üç üstyapı (asfalt, beton, kilit parke), her biri iyi / orta / kötü
  (9 yüzey); 10, 15, 20 km/sa. Ölçer Svantek SV 100A, sürücünün üst gövdesine yerleştirilmiş
  (tezde "ISO 2631-1 gereğince sürücünün üst gövde bölgesi referans alınarak"). Telefon kullanılmamış.
- Ortalama a_w (m/s², Tablo 4.10-4.12; iyi / orta / kötü):
  - 10 km/sa: asfalt 0,470 / 0,769 / 0,952; beton 1,007 / 1,321 / 1,854; kilit parke 2,640 / 2,877 / 3,097
  - 15 km/sa: asfalt 0,744 / 0,944 / 1,071; beton 1,405 / 1,708 / 1,940; kilit parke 2,819 / 2,988 / 3,280
  - 20 km/sa: asfalt 1,028 / 1,313 / 1,331; beton 1,554 / 2,094 / 2,222; kilit parke 3,065 / 3,272 / 3,413
- Sonuç: hız arttıkça bütün yüzeylerde a_w artıyor; en düşük asfalt, en yüksek kilit parke; aynı
  üstyapıda bozulma arttıkça a_w artıyor.
- Metinde sürücünün öznel konfor puanına rastlanmadı (anahtar sözcük araması: puan, anket, öznel).
  Çukur tespiti yok.
- Tez için önemi: Türkiye'de e-scooter titreşimini yüzey türüne göre ölçen en yakın çalışma. Gövdede
  asfalt a_w değerleri 2 m/s²'nin altında. Tezdeki 2,5-5,2 m/s² gidondaki telefondan; ölçüm yeri farkı
  (gidon ile gövde) değerleri doğrudan kıyaslanamaz yapıyor. Kilit parke değerleri (2,6-3,4) tezin
  alt ucuyla aynı büyüklükte (tezin 17 sokağının OSM'deki zemin etiketi: 11 parke, 3 asfalt, 3 etiketsiz).

### 3. Birhan (2025), yüksek lisans, Atatürk Üniversitesi Makine Mühendisliği

- Künye: Birhan, M. S., (2025). Elektrikli scooter ve sürücüsünün titreşim maruziyetlerinin
  incelenmesi. Yüksek lisans tezi, Atatürk Üniversitesi, Fen Bilimleri Enstitüsü, Erzurum.
  Tez No 986136. Danışman: Prof. Dr. Ömer Gündoğdu.
- Düzenek: 200 m fayans kaplı parkur, sonunda 500 × 400 × 45 mm kauçuk kasis; 10 katılımcı (5 kadın,
  5 erkek); 5, 10, 15 km/sa, her hızda 3 deneme. Ölçerler güvertede (ayak) ve sürücünün avucunda
  (Svantek SV106). ISO 2631-1:1997 ve ISO 5349-1:2001, tek yönlü ANOVA.
- Bulgular (özetten): kasisten 5 km/sa'te geçiş bile rahatsız edici titreşim üretiyor; titreşim hızla
  artıyor; kasise gelene kadar düz zeminde düzey düşük (10 km/sa'te yaklaşık 0-0,6 m/s²).
- Tez için önemi: e-scooter'da el-kol titreşimini ISO 5349-1'le ölçen Türkçe kaynak; sokak ölçümü değil.

## B. Yakın tezler (özet okundu)

- Tecimer, A. A., (2012). Akıllı telefonlar yardımıyla yol ve sürüş kalitesinin değerlendirilmesi.
  Yüksek lisans tezi, YTÜ Bilgisayar Mühendisliği. Tez No 322635. Danışman: Yrd. Doç. Dr. A. Gökhan
  Yavuz. Android telefonun ivmeölçer, jiroskop ve manyetometresiyle yol sorunları ve sürücü
  davranışları; yol ve sürüş olaylarını %91 başarıyla sınıflandırma; telefonun sabit yönelimde
  durması gerekmiyor.
- Uzun, M. Z., (2013). Karayolları üstyapı profil verilerinin mobil cihaz ile konuma bağlı elde
  edilmesi. Yüksek lisans tezi, Süleyman Demirel Üniversitesi. Tez No 353543. Danışman: Doç. Tuncay
  Aydoğan. GPS ve ivme sensörlü mobil cihaz, DBSCAN ve ağırlıklı ortalamayla bozukluk konumu, IRI ve
  RN. Raporda künyesi doğrulanamayan SDÜ 2013 tezi bu.
- Orhan, F., (2013). A multimodal sensor analysis framework for vehicular mobile applications.
  Yüksek lisans tezi, ODTÜ Enformatik Enstitüsü. Tez No 343104. Danışman: Yrd. Doç. Dr. Pekin Erhan
  Eren. İvmeölçerle çukur / kasis tespiti, kamerayla görüntü, yakındaki sürücülere uyarı. Raporda
  "bulunamadı" denen kayıt bu.
- Arpınar Avşar, P., (2009). Vibration transmission to bicycle and rider: A field and a laboratory
  study. Doktora tezi, ODTÜ. Tez No 250680. Bisiklette titreşim (yol bisikletinde 25 m/s² rms'e kadar),
  yol bozuldukça etkin frekans 15-30 Hz'e iniyor, vücuda iletim 3-12 Hz'te en yüksek.
- Rizelioğlu, M., (2022). Tekerlek-yol etkileşimine dayalı PVDF sensörleriyle uluslararası
  düzgünsüzlük indeksinin belirlenmesi. Doktora tezi, Bursa Uludağ Üniversitesi. Tez No 770615.
  Dağ bisikletinin ön tekerleğinde 6 PVDF sensör + GPS; referans lazer profilometre; aynı yol 13 kez;
  10-100 m kesitlerde IRI kestirimi (destek vektör regresyonu).
- Karakılıç, O. E., (2026). Akıllı telefonlarda ve saatlerde GNSS ile konum belirleme doğruluğunun
  incelenmesi. Yüksek lisans tezi, Konya Teknik Üniversitesi Harita Mühendisliği. Tez No 1027745.
  Statik ölçüm, üç nokta.
- Gül, C., (2022). Akıllı telefon ataletsel sensörleri ve jeodezik GNSS alıcısı entegrasyonu ile
  harmonik ve sismik yer değiştirmelerin kestirimi. Yüksek lisans tezi, YTÜ Harita Mühendisliği.
  Tez No 748272. Danışman: Doç. Dr. Taylan Öcalan. (Raporda [74] Gül, Doğan, Öcalan 2021 ile aynı grup.)
- Arıkan, H., (2026). Hafif raylı sistem araçlarında yolcuların seyahat sırasında maruz kaldıkları
  titreşimin değerlendirilmesi: Samsun örneği. OMÜ, Tez No 1027661, danışman Ufuk Kırbaş (ISO 2631-1,
  tramvay; yalnız yöntem benzerliği).

## C. Büyük dil modelleri

Bulunan tezlerin hepsi dil modelinin ürettiği kodu hazır problemlere, test kümelerine, simülasyona ya
da kod kalitesi ölçülerine karşı değerlendiriyor:

- Kaynarpınar, H., (2025). Üretken yapay zeka modellerinin temel algoritma problemleri üzerindeki
  etkinliğinin analizi. Sivas Cumhuriyet Ünv., Tez No 970644. ChatGPT, Gemini, Claude, Copilot;
  20 C# problemi, ilk yanıtlar, karmaşıklık ve kenar durumlar.
- Uçar, B. M., (2025). Doğal dil ile SQL ve görselleştirme koduna dönüşümde büyük dil modellerinin
  karşılaştırmalı analizi. İTÜ, Tez No 945118 (GPT-4o, Claude 3.5 Sonnet, LLaMA 3.1 ...).
- Akkuş, S., (2024). Can AI code like a human. ODTÜ, Tez No 866026 (GPT-3.5, HumanEval).
- Gökmenoğlu, F., (2024). Comparative analysis of large language models for code generation
  implications for ROS and Gazebo simulations. Ankara Ünv., Tez No 903875.
- Atmaca, H. F., (2024). Otonom ajanlar ile yazılım geliştirmede tekrarlı iyileştirme isteği ile kod
  kalitesinin artırılması. YTÜ, Tez No 911380.
- 2026: Sevimli (FreeCAD, Tez No 1026893), Büzgülü (çoklu ajan, 995840), Koyuncu (SelAI, 1032559).

Dil modelinin tasarlayıp yazdığı bir sensör algoritmasının sahada insan referansına karşı sınandığı
bir tez bulunamadı. CBS ya da harita ile dil modeli birlikte geçen bir tez bulunamadı.

## D. Görüntüyle yol kusuru (yalnız liste)

Hekimoğlu 2026 (OMÜ, 1025039, görüntüyle çukur ve konum), Ateş 2019 (ODTÜ, 546712, asfalt
görüntülerinde CNN), Kaya 2023 (Erzurum Teknik doktora, 843997, YOLO, danışman Çodur; raporda [69]
Kaya ve Çodur ile aynı grup), Akkoç 2026 (SDÜ, 1018321, İHA videosu, çukur / kasis / rögar), Ilgaz
2026 (Konya Teknik, 998398, YOLOv8), Deveci 2022 (Fırat, 732366, yol görüntüsü ve hareket duyargası),
Sadak 2025 (İTÜ, 933271), Er 2023 (Çankaya, 993421), Yıldızlı 2022 (Hacettepe, 798219, İHA).

## E. Mikromobilite (davranış, güvenlik, altyapı; ölçüm yok)

Örnekler: Kurtuluş Kün 2022 (Sakarya, 729896, Türkiye'deki bisiklet ve e-skuter altyapısı), Ünal 2022
(Doğuş, 876573, akıllı kent ve mikromobilite: Kadıköy), Şirin 2023 (Kocaeli Jeodezi ve Jeoinformasyon,
892853, e-scooter için Python ile en uygun yol), Doğanay 2024 (ODTÜ, 917483, Ankara'da vatandaş bilimi),
YTÜ'den paylaşımlı e-skuter tezleri (811483, 819369, 964017, 1015157). Ayrıca acil servis ve kaza
tezleri (tıpta uzmanlık).

## Sonuç

- Bu YÖK taramasında e-scooter'da çukur tespiti yapan, sürücünün işaretini referans alan ya da
  titreşimi sürücünün konfor puanıyla karşılaştıran bir tez bulunamadı.
- Türkiye'de e-scooter titreşimini ISO 2631-1 ile ölçen iki tez var (Çelik 2026, Birhan 2025).
  Raporun "Türkiye'de e-scooter ya da bisiklet üzerinde titreşim ölçen bir çalışma bulunamadı"
  cümlesi artık doğru değil.
- Telefonla yol bozukluğu tespitinde Türkiye'de birden çok tez var (Tecimer 2012, Uzun 2013, Orhan
  2013, Özoğlu 2024); hepsi otomobilde.
- Dil modeliyle geliştirilen algoritmanın saha sınaması için bir eşi bulunamadı.
