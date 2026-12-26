# Basit eşik ve değerlendirme kuralı kıyasları: kurallar (26 Aralık 2026, hesaptan önce)

Test sonrası inceleme; önceden yazılan planda yok. Kullanıcı istedi (26 Aralık): jürinin "%63 iyi mi?" sorusuna basit bir eşikle
kıyas, literatürle karşılaştırma paragrafına kendi verimizden örnek. Bu dosya hesaptan önce, ayrı bir commit'le gönderildi.

**Önceden bilinenler:** algoritmanın testteki sonucu (10 m'de 63 doğru, 35 kaçırılan, 37 fazladan) ve eğitimdeki sonucu (42 / 9 / 20);
gevşek eşleştirmenin testteki sonucu (%82,0 / %73,5). `konfor_oneriler` incelemesinde 30 m/s²'yi aşan darbelerin kesit başına sayısı
vardı, ama bunların sürücü işaretleriyle eşleşmesi hiç hesaplanmadı. Basit eşiğin eğitimdeki ve testteki sonucu bilinmiyor.

## 1. Basit eşik

Soru: Dil modelinin algoritması (tepe ≥ 30 m/s² **ve** tepe / taban ≥ 7,5), yalnız tek bir sarsıntı eşiği kullanan basit bir kuraldan
daha mı başarılı?

- **Basit kural:** dikey sarsıntının mutlak değerindeki tepe ≥ E ise çukur. Geri kalan her şey aynı: sinyal hazırlığı, 1 saniyelik tepe
  ayrımı, hız ≥ 3 km/sa koşulu, konum kuralı, bire bir eşleştirme. Tek fark oran koşulunun olmaması.
- **E'nin seçimi:** yalnız eğitim verisinden (25 ve 28 Kasım), algoritmayla aynı ızgara (10-60 m/s², 2'şer) ve aynı ölçütle (10 m'de en
  yüksek F1; eşitlikte daha çok doğru, sonra daha küçük E). Seçilen E testte bir kez çalıştırılır.
- **Ölçüler:** doğru, kaçırılan, fazladan, kesinlik, duyarlılık, F1 (10 m; yanında 5 ve 15 m) ve şansla beklenen eşleşme (aynı yöntem,
  1000 tekrar, tohum 1).
- **Belirsizlik:** F1 farkının (algoritma − basit eşik) %95 aralığı, 17 kesit yeniden örneklenerek (10 000 tekrar, tohum 1).
- **Okuma:** aralık bütünüyle sıfırın üstündeyse "algoritma basit eşikten daha başarılı"; sıfırı içeriyorsa "daha başarılı olduğu
  gösterilemedi"; bütünüyle altındaysa "daha başarısız".
- **Şekil için, seçime girmeden:** testte bütün E değerlerinin kesinlik ve duyarlılığı. Testin kendisinde en iyi F1'i veren E ayrıca
  yazılır ve "basit eşiğin lehine, iyimser" diye etiketlenir.

## 2. Değerlendirme kuralı başarıyı ne kadar değiştirir?

Aynı algoritma, aynı işaretler; yalnız değerlendirme değişir. Amaç, literatürdeki oranların neden doğrudan kıyaslanamayacağını kendi
verimizde göstermek. Hiçbiri çalışmanın sonucu değildir.

- Bu çalışmanın kuralı, test ve eğitim (biliniyor).
- Gevşek eşleştirme (`gevsek_eslestirme.py`'deki tanım: geçiş sınırı ve bire bir koşulu yok), test (biliniyor) ve eğitim (yeni); 10 m ve
  15 m.
- Pencere doğruluğu (accuracy), test: her geçişin hareketli kısmı 1, 2 ve 4 saniyelik pencerelere bölünür; pencerede sürücü işareti varsa
  gerçek, algoritma noktası varsa tahmin olumludur; doğruluk = (olumlu uyum + olumsuz uyum) / pencere sayısı. Basış gecikmesi
  düzeltilmez. Yanında hiç nokta koymayan bir kuralın aynı pencerelerdeki doğruluğu.

## Raporlama

Sonuç ne çıkarsa çıksın rapor bu depoda kalır (`basit_esik_20261201-02.md`). Teze girip girmeyeceğine yazar ve sürücü karar verir.
