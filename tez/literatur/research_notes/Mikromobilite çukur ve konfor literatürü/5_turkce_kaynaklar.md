# Türkiye'den ve Türkçe kaynaklar: yol yüzeyi, çukur tespiti, konfor, mikromobilite

Not: Arama aracı yalnızca özet düzeyinde sonuç döndürdü; her kaynağın doğrulama düzeyi kaynağın yanında yazıldı. "Sayfa okundu" = DergiPark / MDPI künye + özet sayfası bu oturumda açıldı (tam metin değil). "PDF başı okundu" = PDF'nin ilk sayfaları metne çevrilip okundu. "İkincil, doğrulanmadı" = yalnızca arama özetinde ya da başka bir yerde atıf olarak görüldü; künye eksik olabilir, teze konmadan önce DergiPark'tan kontrol edilmeli. Tez (YÖK) araması bu oturumda yapılamadı (tez.yok.gov.tr taranmadı).

## 1. Türkiye'de akıllı telefon / ivmeölçer / araç ile çukur ve yol düzgünsüzlüğü tespiti

### Takeaway
Doğrudan akıllı telefon sensörüyle çukur tespiti yapan en güçlü yerli kaynak YTÜ Geomatik Mühendisliği'nden (Ozoglu ve Gökgöz, 2023, Sensors): araç içinde iPhone, CNN, doğrulama %93,24, saha %80-87. Bunun dışında Türkçe literatürde ivmeölçerli çalışma az görünüyor (Soytürk vd. 2014 bildirisi, kamera tabanlı Kaya ve Çodur 2024); e-skuter veya bisiklet üzerinde yapılmış bir ivmeölçer çalışması bulunamadı.

### Cited Findings
- Ozoglu, F. ve Gökgöz, T. (2023). *Detection of Road Potholes by Applying Convolutional Neural Network Method Based on Road Vibration Data.* Sensors 23(22), 9023. DOI 10.3390/s23229023. Yazarlar YTÜ Geomatik Mühendisliği Bölümü, İstanbul. Araçta (Ford Fiesta, en çok 50 km/s, kuru asfalt) sabit bir iPhone 7: 3 eksen ivme + jiroskop + GPS; ikinci bir elle taşınan cihazla çukur işaretleme (QR ile eşleştirme); 6 oturum, yaklaşık 2 saat, nominal 100 Hz (gerçekte ~85-90 örnek/s, 1000'e ara değerlendirme); 6×4000 girdili CNN, her çukur 4 sn'lik bölge; en iyi doğrulama %93,24 doğruluk (Model 5, Deney 10); üç test güzergâhında 187 nokta, saha doğruluğu yaklaşık %80-87 (metin %80-90 diyor); kasisleri çukur sanabiliyor, yalnızca tekerleğin değdiği çukurları bulabiliyor. Doğrulama: sayfa okundu (tam metin değil). — [MDPI](https://www.mdpi.com/1424-8220/23/22/9023)
  - Teze katkısı: kendi bölümünüzden (YTÜ) benzer yöntem; sizinkinden farkı: dört tekerlekli araç, öğrenmeye dayalı model, işaret ikinci kişiyle; sizde sürücü kendisi işaretliyor ve kural tabanlı algoritma var.
- Kaya, Ö. ve Çodur, M. Y. (2024). *Investigating The Relationship Between Vehicle Speed and Pothole Detection by Using Mobile Phone* (Cep telefonu kullanılarak araç hızı ile çukur tespiti arasındaki ilişkinin araştırılması). Afyon Kocatepe Üniversitesi Fen ve Mühendislik Bilimleri Dergisi 24(1), 228-241. DOI 10.35414/akufemubid.1328778. Erzurum Teknik Üniversitesi. Aynı çukur farklı hızlarda videoya alınıp YOLOv7 ve YOLOv8 ile tespit edilmiş; hız ile tespit başarısı arasında kesin bir ilişki bulunamamış; YOLOv7 biraz daha iyi; ölçütler 1'e yakın. Ivmeölçer değil kamera. Doğrulama: sayfa okundu. — [DergiPark](https://dergipark.org.tr/en/pub/akufemubid/article/1328778)
- Soytürk, M., Doğan, F., Saşmaz, E. ve Böyük, S. (2014). *Yol yüzey bozuklarının tespit ve analizi* (Detection and analysis of holes and bumps on road surfaces). 22. Sinyal İşleme ve İletişim Uygulamaları Kurultayı (SIU 2014), Trabzon, 23-25 Nisan 2014, s. 1897-1901. DOI 10.1109/SIU.2014.6830625. Marmara Üniversitesi. Araç içi donanım: üç eksenli ivme sensörü + GPS; hız, ivme, sarsıntı şiddeti ve konum veritabanına aktarılıyor; çukur / tümsek konumu ve büyüklüğü kestirildiği bildirilmiş. Kapalı erişim; yalnızca Avesis kaydı özeti görüldü (ikincil, tam metin okunmadı). — [Marmara Avesis](https://avesis.marmara.edu.tr/publication/details/9204a090-e7ce-42fd-ac15-0dc17eedd51e/detection-and-analysis-of-holes-and-bumps-on-road-surfaces)
- Bir DergiPark makalesi (başlığı ve yazarları doğrulanamadı) üstyapı bozulmaları ile taşıt içi titreşim ilişkisini ISO 2631'e göre inceliyor ve yüzey düzgünsüzlüğünün sürüş konforuyla yüksek ilişkili olduğunu aktarıyor. İkincil, arama özeti; künye yok. — [DergiPark dosya](https://dergipark.org.tr/tr/download/article-file/2127689) (adres arama sonucundan, içerik açılmadı; bu dosyanın o makale olduğu doğrulanmadı)
- Uludağ Üniversitesi açık erişimde "Tekerlek-yol etkileşimine dayalı PVDF sensörleriyle uluslararası düzgünsüzlük indeksinin belirlenmesi" (PVDF sensörlerle IRI) başlıklı bir çalışma çıkıyor; yazar, tür, yıl bilinmiyor, açılmadı. İkincil, doğrulanmadı. — [Uludağ açık erişim](https://acikerisim.uludag.edu.tr/items/07354bf0-d427-409c-9bcf-b3755db4d4ba)
- Bir DergiPark makalesi ("Kent Dışı Otoyollardaki Hatalı Dever Tespiti") düşük maliyetli ivmeölçer ve jiroskopla enine eğim (dever) hatası buluyor; çukur değil. İkincil, künye çıkarılmadı. — [DergiPark dosya](https://dergipark.org.tr/en/download/article-file/1927773) (adres arama sonucundan; içerik doğrulanmadı)

### Inferences
- Türkiye çıkışlı çalışmalar araç (otomobil) merkezli; mikromobilite aracında telefon ivmesiyle çukur / konfor çalışması bulunmaması, tezin özgün katkısını destekleyen bir boşluk, ama "yok" demek yerine "bu taramada bulunamadı" denmeli (YÖK tez ve TUFUAB bildirileri taranmadı).
- Ozoglu ve Gökgöz (2023) yöntem açısından en yakın yerli kaynak; örnekleme (~85-90 Hz) ve işaretleme yöntemi tartışmaya konabilir.

### Gaps
- IRI / konfor (ISO 2631) ile akıllı telefon karşılaştıran Türkiye çalışması doğrulanabilir künyeyle bulunamadı.
- YÖK Ulusal Tez Merkezi'nde çukur / yol düzgünsüzlüğü tezleri taranamadı (tez numarası yok).
- TUFUAB, HKMO kurultayı bildirileri ve Teknik Dergi taranamadı.

## 2. Türkiye'de mikromobilite (paylaşımlı e-skuter, bisiklet): kullanım, güvenlik, altyapı, düzenleme

### Takeaway
İstanbul e-skuter kullanımı ve güvenlik algısı üzerine anket / gözlem çalışmaları ve Türkiye kaza incelemeleri var; yol yüzeyi kalitesini ölçen ya da yüzeyle kaza ilişkisini sınayan çalışma bulunamadı. Altyapı eksikliği genel olarak anılıyor, yüzey ayrıntısı yok.

### Cited Findings
- Polat, A., Adalıoğlu, İ., Ceyhan Erdoğan, M., Bozatlı, S. ve Sarısoy, G. (2023). *Paylaşımlı Elektrikli Skuter Kullanımının Araştırılması: İstanbul İli Örneği* (Investigation of the Shared Electric Scooter System Usage: A Case Study in İstanbul). Gazi Mühendislik Bilimleri Dergisi (GJES) 9(2), 360-379. Yalova Üniversitesi Ulaştırma Mühendisliği. DOI sayfada yok (izlik.org/JA42JG53UF). İstanbul'da çevrimiçi anket, ki-kare ve ağırlıklandırma; paylaşımlı e-skuterler Türkiye'ye 2019'da girmiş; kullanıcılarda erkek, genç, yüksek eğitimli ve yüksek ulaşım harcamalı oranı fazla; kullanım nedeni ağırlıkla eğlence (%30); kullanmama nedeni güvenlik kaygısı (%14); en çok istenen iyileştirme ayrılmış e-skuter şeridi (%35). Doğrulama: sayfa okundu. — [DergiPark](https://dergipark.org.tr/tr/pub/gmbd/article/1241654)
  - Arama özeti makalenin 2021 tarihli Elektrikli Skuter Yönetmeliği'ne atıf yaptığını söylüyor; yönetmeliğin madde ayrıntıları bu oturumda doğrulanmadı (ikincil).
- Öztaş Karlı, R. G. (2025). *Paylaşımlı Elektrikli Skuterlerde Güvenlik Algısı: Risk Algısı Teorisi Perspektifi* (Perception of Safety in Shared Electric Scooters: A Risk Perception Theory Perspective). Selçuk Üniversitesi Sosyal Bilimler Enstitüsü Dergisi (57), 55-70. DOI 10.52642/susbed.1617445. Bartın Üniversitesi. İstanbul'da katılımcı gözlem + tematik analiz; beş tema (güvenlik tehditleri, stratejiler, kullanıcı deneyimi, altyapı ve çevresel etkenler, teknolojik sorunlar); trafik, altyapı eksikleri ve teknik arızalar güvenlik algısını olumsuz etkiliyor; kullanıcılar hız kontrolü ve güvenli rota seçiyor. Doğrulama: PDF başı (ilk 2 sayfa, özet + giriş) okundu. — [DOI](https://doi.org/10.52642/susbed.1617445)
- Okudan, B. ve Dündar, S. (2024). *Analysis and Comparison of Electric Scooter Crashes: A Review of Crash Characteristics and Health Outcomes in Türkiye.* Journal of Transportation and Logistics 9(2), 353-364. DOI 10.26650/JTL.2024.1385128. İstanbul Üniversitesi-Cerrahpaşa ve İstanbul Okan Üniversitesi. Türkiye'deki sekiz çalışma ve sekiz medya haberinin anlatısal incelemesi; üst ekstremite yaralanmaları en sık, ardından alt ekstremite; kask kullanımı düşük; ölümler var; erkekler biraz fazla; sonuç: düzenleme sıkılaştırılmalı (kask, trafik kuralları, farkındalık). Doğrulama: sayfa okundu. — [DergiPark](https://dergipark.org.tr/tr/pub/jtl/article/1385128)
- "The characteristics of e-scooter accidents reported by police in Türkiye" (PubMed 39012933): arama özetine göre 2021 yılına ait 771 polis kaza raporu, 18 yaş altı sürücüler %32,5; sonuç olarak düzenlemelerin güçlendirilmesi öneriliyor. Yazar, dergi, yıl, sayfa doğrulanamadı (PubMed sayfası çerez engeline takıldı). İkincil, doğrulanmadı. — [PubMed](https://pubmed.ncbi.nlm.nih.gov/39012933/)
- İstanbul hastane çalışmaları (ortopedi, acil servis; ayrıntı doğrulanmadı): e-skuter yaralanmalarının arttığı, yetersiz altyapının sürücüleri kaldırıma ve araç şeridine ittiği, 534 hastalık Türk serisinde %80 oranında denge kaybı belirtildiği arama özetinde var. Yazar / künye çıkarılmadı. İkincil, doğrulanmadı. — [PMC10510217](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10510217/), [PMC11576001](https://pmc.ncbi.nlm.nih.gov/articles/PMC11576001)
- Karahan ve diğerleri, Journal of Intelligent Transportation Systems and Applications (JITSA): İstanbul e-skuter park modeli, konum analitiği, şehirde yaklaşık 30 bin e-skuter tahmini. Tam künye (yazarlar, yıl, cilt) alınamadı. İkincil, doğrulanmadı. — [DergiPark dosya](https://dergipark.org.tr/en/download/article-file/2275867)
- Yaprak ve diğerleri, "Navigating the E-Scooter Market in Türkiye" (nitel çalışma, sürdürülebilir iş modelleri); künye alınamadı. İkincil, doğrulanmadı. — [DergiPark dosya](https://dergipark.org.tr/en/download/article-file/4576352)
- Karaçor (ODTÜ İnşaat Müh.), paylaşımlı bisiklet ve skuter sistemlerini kentiçi ulaşım açısından ele alan makale; künye alınamadı. İkincil, doğrulanmadı. — [DergiPark dosya](https://dergipark.org.tr/en/download/article-file/2062091)

### Inferences
- Güvenlik literatürü (Polat vd. 2023; Öztaş Karlı 2025) "altyapı" kavramını geniş kullanıyor (şerit, trafik); zemin kalitesinin ölçülmediği tezde boşluk olarak gösterilebilir.
- 2021 e-skuter yönetmeliğinin içeriği için birincil kaynak (Resmî Gazete / ilgili bakanlık metni) ayrıca bulunmalı; bu notlardaki tek dayanak bir makale atıf özeti.

### Gaps
- Yönetmeliğin Resmî Gazete künyesi doğrulanmadı.
- Paylaşımlı bisiklet (İSBİKE vb.) ve İstanbul Kadıköy'e özgü mikromobilite çalışması bulunamadı.
- Kaza ve yol yüzeyi ilişkisi (çukur, parke) Türkiye verisiyle bulunamadı.

## 3. Bisiklet / e-skuter sürüş konforu, titreşim, yüzey (Arnavut kaldırımı, parke)

### Takeaway
Bu soruya doğrudan yanıt veren Türkçe çalışma bulunamadı. Yakın olanlar el-kol titreşimi (ODTÜ TÜBİTAK projesi) ve otomobil için ISO 2631 çalışmaları.

### Cited Findings
- Birlik, G., Sezgin, Ö. C., Soylu, A. R. ve Arpınar Avşar, P. (2008). *Ele İletilen Titreşim ve Submaksimal Kuvvet Üretiminin El-Kol Sisteminde Biodinamik Yanıt Üzerine Etkisinin İncelenmesi* (TÜBİTAK proje sonuç raporu, Proje No 107M223, ODTÜ Mühendislik Bilimleri, Ankara, Aralık 2008). Bisiklet eforu ve "bisiklet-sürücü el-kol titreşim modeli"; yüzey yapısının yarattığı titreşimin büyüklüğü ve frekansı alan ve laboratuvarda sorgulanıyor. Not: arama özetinde bu dosya "tez" diye gösterilmişti; PDF başı okunduğunda bir TÜBİTAK proje raporu olduğu görüldü. Anahtar kelimeler: titreşim iletimi, el-kol sistemi, EMG, bisiklet. Doğrulama: PDF başı okundu; sonuç sayıları okunmadı. — [ODTÜ açık erişim](https://open.metu.edu.tr/bitstream/handle/11511/49725/T0RReE9EZz0.pdf)
  - Raporun ilişkili doktora tezi (ODTÜ Beden Eğitimi ve Spor) olarak sunulacağı önsözde yazıyor; tezin kendisi bulunmadı.
- Bisiklet yolu fiziksel koşulları (yüzey, drenaj, aydınlatma) için bir İstanbul Üniversitesi çalışması ve Bakırköy-Yenikapı bisiklet yolu için bir DergiPark çalışması arama özetinde çıktı; künyeleri alınamadı. İkincil, doğrulanmadı. — [İstanbul Üniv. dosya](https://cdn.istanbul.edu.tr/file/JTA6CLJ8T5/9C4D7129BE84400B99701969D04F179A)
- Çevre, Şehircilik ve İklim Değişikliği Bakanlığı "Bisiklet Yolları Kılavuzu" (2019): tasarım ve yüzey ölçütleri için kaynak olabilir; içeriği okunmadı. — [Kılavuz PDF](https://webdosya.csb.gov.tr/db/meslekihizmetler/haberler/b-s-klet-yollari-kilavuzu-23.12.2019-20191223102511.pdf)

### Inferences
- Arnavut kaldırımı / parke yüzeyin e-skuter titreşimine etkisi Türkçe literatürde bu taramada görünmüyor; uluslararası kaynaklarla desteklenmeli.

### Gaps
- Arnavut kaldırımı, bazalt parke, kaplama taşı üzerinde titreşim ölçümü (bisiklet, skuter) bulunamadı.
- ODTÜ projesinin sayısal bulguları okunmadı.

## 4. Kitle kaynaklı akıllı telefon GNSS ve konum doğruluğu (Türkiye)

### Takeaway
Akıllı telefon GNSS'i üzerine Türkiye'den (YTÜ, İTÜ) yöntem çalışmaları var ama kentsel sokakta mutlak konum doğruluğunu ölçen ve doğrulanmış sayılı bir çalışma bulunamadı; kitle kaynaklı sürüş verisi hakkında Türkçe çalışma görülmedi.

### Cited Findings
- Altuntaş, C. ve Tunalıoğlu, N. (2025). *Assessment of GNSS-IR performance using multi-GNSS and multi-frequency SNR data from smartphones* (Akıllı telefonların çok frekanslı çoklu-GNSS SNR verilerinin GNSS-IR performansının değerlendirilmesi). Jeodezi ve Jeoinformasyon Dergisi 12(1), 1-19. DOI 10.9733/JGG.2025R0001.E. YTÜ. Samsung Galaxy Note 20 Ultra ve CHC i90 Pro jeodezik alıcı karşılaştırması; jeodezik alıcılar veri toplamada daha kararlı; en güvenilir telefon verisi GPS'ten. Konum doğruluğu çalışması değil (yansıma yüksekliği), yalnızca telefon GNSS donanımının sınırlarına atıf için. Doğrulama: sayfa okundu. — [DergiPark](https://dergipark.org.tr/en/pub/hkmojjd/article/1482350)
- Arama özetine göre, Türkçe bir DergiPark çalışması (İTÜ'den; künye alınamadı) telefon GNSS antenlerinin jeodezik antene göre daha çok çok yol (multipath) hatası taşıdığını ve kentsel vadilerde sorun olduğunu söylüyor. İkincil, doğrulanmadı. — [DergiPark dosya](https://dergipark.org.tr/en/download/article-file/1430791) (adres arama sonucundan, doğrulanmadı)
- Aynı arama, Android ham GNSS verisinin Android 7.0 ile açıldığını aktaran bir DergiPark kaynağına işaret ediyor (HKMO Jeodezi ve Jeoinformasyon Dergisi makalesi 835818 görünüyor); açılmadı. İkincil. — [DergiPark](https://dergipark.org.tr/en/pub/hkmojjd/article/835818)

### Inferences
- Tez içinde "konum doğruluğu ~3-7 m, eşik 10 m" tartışması Türkiye'den kaynak gerektiriyorsa Altuntaş ve Tunalıoğlu (2025) yalnızca telefon GNSS sınırları için kullanılabilir; sayısal doğruluk için uluslararası kaynak aranmalı.

### Gaps
- İstanbul sokaklarında telefon GNSS yatay doğruluğunu ölçen, künyesi doğrulanmış çalışma bulunamadı.
- Kitle kaynaklı (crowdsourced) telefon GNSS verisi kullanan Türkiye jeomatik tezleri bu oturumda taranmadı (YÖK erişilemedi).

## 5. Türkiye'de LLM / yapay zekâ ve jeomatik / inşaat mühendisliği

### Takeaway
Jeomatikte büyük dil modelleri üzerine iki DergiPark makalesi doğrulandı / belirlendi: Taktak (2025, IJEG) ve Güney (2024, Jeodezi ve Jeoinformasyon Dergisi). Hiçbiri LLM'in algoritma tasarlayıp kod yazması ve verisel değerlendirilmesini ele almıyor.

### Cited Findings
- Taktak, F. (2025). *AI-Enhanced Geomatics Engineering: Innovative Solutions and Applications Using ChatGPT, an Advanced AI Language Model.* International Journal of Engineering and Geosciences 10(1), 36-45. DOI 10.26833/ijeg.1510209. Uşak Üniversitesi. ChatGPT'nin jeomatikte veri doğruluğu, iş akışı ve proje yönetimine katkısı; vaka çalışmaları; öneriler (GIS / uzaktan algılama entegrasyonu, etik çerçeve). Doğrulama: sayfa okundu (özet). Çıkarımlar niteliksel; nicel değerlendirme sayfada yok. — [DergiPark](https://dergipark.org.tr/tr/pub/ijeg/article/1510209)
- Güney, C. (2024). *Üretken uzamsal zekânın getirdiği paradigma değişimi* (The paradigm shift brought by generative spatial intelligence). Jeodezi ve Jeoinformasyon Dergisi 11(2), 116-148. DOI 10.9733/JGG.2024R0009.T. İTÜ. Büyük dil modellerinin belirli alanlarda etkin olması için ince ayar ve bilgi çizgeleri gerektiği; "üretken uzamsal zekâ" kavramı. Doğrulama: arama özeti (sayfa açılmadı), ikincil. — [DergiPark](https://dergipark.org.tr/en/pub/hkmojjd/article/1463076)
- ChatGPT-4o'nun topografik harita yorumlamadaki başarısını yedi coğrafya lisans öğrencisiyle inceleyen DergiPark makalesi (TÜBİTAK 2209-A destekli; künye alınamadı): model coğrafi terimleri her zaman bağlama uygun kullanmıyor. İkincil, doğrulanmadı. — [DergiPark dosya](https://dergipark.org.tr/tr/download/article-file/5482385)

### Inferences
- Tezin "LLM ile geliştirilen algoritmanın değerlendirilmesi" konusu Türkçe jeomatik literatüründe niteliksel / kavramsal çalışmalarla çevrili; nicel, ön kayıtlı bir değerlendirme yok görünüyor (tarama sınırlı).

### Gaps
- İnşaat mühendisliğinde LLM (yol, ulaşım) çalışmaları taranmadı.
- Güney (2024) sayfası doğrudan okunmadı; DOI ve sayfa numaraları arama özetinden.

## Kullanılamaz / dışarıda bırakılanlar
- Arama sonuçlarındaki yalnızca dosya adresli DergiPark PDF'leri (başlığı bilinmeyenler) tez kaynağı olarak önerilmez; yukarıda "adres arama sonucundan" diye işaretlendi.
