# Sokak girişi / çıkışındaki fazladan noktalar: fren mi, yoldaki bir nesne mi? Kurallar

19 Aralık 2026. Bu kurallar sınamaların sonuçları görülmeden yazıldı ve sonuçlardan önce ayrı bir commit'le GitHub'a
gönderildi. Keşif amaçlıdır, ön kayıtta yoktu. Yöntemi ayarlamak için yalnız doğru eşleşen noktalara (TP) bakıldı;
fazladan noktaların (FP) hiçbirinde bu iki ölçü hesaplanmadı. Betik: `analiz/uc_nedeni.py`.

**Olaylar:** `uc_fazladan_20261201-02.md` ile aynı. Giriş / çıkış, geçişin hareketli kısmının (GPS hızı ≥ 3 km/h) ilk /
son 5 sn'si; gruplar karşılaştırmanın 10 m sonucundan. Asıl veri test gecesi (1-2 Aralık); geliştirme verisi (25 ve
28 Kasım) aynı kurallarla ikinci kez bakmak için yanına konur.

**Dikey sarsıntı:** algoritmanın kullandığı sinyal (`ortak.dikey_sarsinti`, 125 Hz, mutlak değer). Konum ve hız her
ivme örneği için GPS izinde doğrusal ara değerle (`konum_at` kuralı); yalnız hızın 3 km/h'i aştığı örnekler kullanılır.

## Sınama 1: aynı yer mi, aynı evre mi?

Her geçiş aynı noktalarda başlayıp biter. Gidişin frenleyip durduğu uç, dönüşün kalkış yaptığı uçtur. Yoldaki bir nesne
(kaldırım rampası, ızgara) yerinde durur; fren ise her geçişin sonunda, hangi uçta bitiyorsa oradadır.

- Uçtaki her olay için (A geçişinde, uca yol boyu uzaklığı d) aynı kesitin ters yönlü geçişlerine (B) bakılır. Ters
  yönlü geçişi olmayan kesitteki olay sınamaya girmez.
- **Aynı yer:** B'de olayın konumuna 10 m'den yakın örneklerin en büyük dikey sarsıntısı. B bu yerden ters evrede geçer
  (A çıkışta frenliyorsa B orada kalkış yapar).
- **Aynı evre:** B'de kendi ilgili ucuna (olay girişteyse B'nin başlangıcına, çıkıştaysa B'nin duruşuna) yol boyunca
  d uzaklıktaki noktanın 10 m çevresi; en büyük dikey sarsıntı. Bu, sokağın öbür ucudur.
- **Darbe var:** en büyük dikey sarsıntı ≥ 30 m/s² (algoritmanın tepe eşiği). Birden çok B varsa (geliştirmede dönüş
  geçişleri için iki gidiş) herhangi birinde darbe olması yeter.
- **Sınıf:** yalnız aynı yerde darbe → "yer" (nesneye uyar); yalnız aynı evrede → "evre" (frene / kalkışa uyar); ikisinde
  de → "ikisi"; hiçbirinde → "hiçbiri". Ayrıca B'de 10 m içinde Claude noktası ve sürücü işareti olup olmadığı yazılır.
- **Karşılaştırma:** uçtaki FP'ler; olumlu denetim olarak uçtaki TP Claude noktaları (sürücünün onayladığı gerçek
  darbeler, "yer" beklenir).
- **Okuma:** "yer", "evre"den belirgin çoksa nesne açıklaması güçlenir; "evre" çoksa fren / kalkış açıklaması. "Hiçbiri"
  ve "ikisi" ayırt etmez. B geçişi nesnenin yanından geçmiş olabilir (başka şerit çizgisi, GPS 3-7 m), bu yüzden "yer"
  çıkmaması nesneyi dışlamaz.

## Sınama 2: ön tekerlek - arka tekerlek çift vuruşu

Yoldaki bir kenara önce ön, sonra arka tekerlek çarpar; iki vuruş arasındaki yol tekerlekler arası uzaklıktır. Fren
böyle bir iz bırakmaz.

- **Ayar (yalnız TP'lerle yapıldı):** test gecesinin 63 TP darbesinde ana tepenin çevresindeki ikincil tepeler. Ana
  tepeden **önceki 0,70-1,05 m**'de (yol = süre × GPS hızı) ana tepenin ≥ %40'ı kadar bir tepe 63 TP'nin %73'ünde var;
  ana tepeden sonraki aynı aralıkta %46, önceki 1,05-1,40 m ve 1,40-1,75 m'de %32. Yorum: büyük vuruş çoğunlukla arka
  tekerleğin; ön tekerleğin vuruşu ~0,7-1,05 m önce geliyor (Hop scooter).
- **Ölçü:** ana tepe = olay anının ±0,02 sn'si içindeki en büyük dikey sarsıntı; v = o andaki GPS hızı (en az 3 km/h).
  **Yakın pencere:** ana tepeden 1,05 / v ile 0,70 / v sn önce arası. **Uzak pencere (denetim):** 1,75 / v ile
  1,40 / v sn önce arası. Pencerede ana tepenin ≥ %40'ı kadar bir örnek varsa "iz var".
- **Değerlendirilemez:** uzak pencere hareketli kısmın başından (GPS hızının 3 km/h'i ilk aştığı an) önceye taşıyorsa
  (kalkıştan hemen sonraki olaylar).
- **Karşılaştırma:** her grupta yakın ve uzak penceredeki "iz var" oranı: TP (hepsi), ortadaki FP, uçtaki FP (giriş,
  çıkış). Geliştirme verisinde aynı kural; geliştirme TP'leri ayardan bağımsız bir denetimdir (test TP'lerinin oranı
  ayarla seçildiği için iyimserdir).
- **Okuma:** uçtaki FP'lerde yakın oran uzak orandan belirgin büyükse ve TP'lerinkine yakınsa, bu noktalar iki tekerleğin
  bir nesneyi aşmasına benziyor; yakın oran uzak orana yakınsa çift vuruş izi yok (fren ya da sürücünün hareketi gibi
  açıklamalara uyar). Uçta 14 FP var; sonuçlar nokta nokta yazılır, sayı küçük olduğu için kesin hüküm verilmez.

## Kurallar gönderilmeden önce yalnız TP'lerle yapılan deneme

Kod yalnız TP'lerle çalıştırıldı (`--yalniz-tp`); kurallar bundan sonra değiştirilmedi.

- Sınama 2: yakın pencerede iz test TP'lerinin 46 / 61'inde (%75), uzak pencerede 20 / 61'inde (%33); ayardan bağımsız
  geliştirme TP'lerinde 28 / 42 (%67) ve 9 / 42 (%21). Çift vuruş izi iki veri setinde de görünüyor.
- Sınama 1 (olumlu denetim): uçtaki 17 test TP'sinin 2'sinde ters geçiş yok; kalan 15'in 4'ü "yer", 3'ü "evre", 2'si
  "ikisi", 6'sı "hiçbiri". Geliştirmede 11 TP'nin 10'u değerlendirildi: 1 yer, 3 evre, 6 ikisi. Yani bu sınama
  sürücünün onayladığı gerçek darbeleri de "yer" olarak ayıramıyor. Olası neden: gidiş ve dönüş sokağın farklı
  şeritlerinden geçiyor, bir çukur yalnız birinin yolunda kalabilir. Sınama 1'in sonucu bu yüzden zayıf kanıt sayılır.

## Değişmeyenler

Algoritma 1.0 ve 10 m sonucu değişmez. Bu sınamalar yalnız fazladan noktaların nedenini anlamak içindir.
