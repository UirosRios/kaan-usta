# Hocaya mesaj taslağı (19 Aralık 2026)

Kullanıcı hocaya önce yalnız kabul edilen dört grafiği onay için gönderecek: `grafikler/tampon_10m_1_dogru_sade.png`,
`tampon_10m_2_kacirilan_sade.png`, `tampon_10m_3_fazladan_sade.png`, `sema_kacirilan_fazladan.png`. Aşağıdaki metin
kullanıcıyla birlikte yazıldı (giriş: Gemini'nin temel hatası anılır, testin kuralları anlatılmaz; sade dil). Türkçe
doğal yazım tarayıcısından geçti (resmî yazışma: 0 hata, 0 dikkat). Henüz gönderilmedi (kullanıcı gönderecek).

Not: şemanın fazladan satırındaki "zemin biraz sarsıntılı" yazısı veriyle desteklenmedi; kaldırılması önerildi, cevap yok.

---

Merhaba hocam,

1-2 Aralık test gecesinin sonuçlarını düzelterek yeniden hazırladık. Size daha önce ilettiğimiz %82 kesinlik ve %73,5 duyarlılık, Gemini'nin hatalı eşleştirmesinden çıkmıştı:
- Gemini her noktayı en yakın noktayla eşledi, ama aynı geçiş içinde kalmadı. Bu yüzden bir sokaktaki Claude noktası, aynı sokağın başka bir geçişindeki işaretle eşlenebildi. Doğru sayılan 82 noktanın 13'ü böyleydi.
- Eşleştirme bire bir de değildi: tek bir işaret birden çok Claude noktasının doğru sayılmasını sağlayabiliyordu.

Aynı geçiş içinde ve bire bir eşleştirince sonuç şöyle: 63 doğru (TP), 35 kaçırılan (FN), 37 fazladan (FP). Duyarlılık %64,3, kesinlik %63,0. Aynı sayıda nokta rastgele konsaydı beklenen doğru sayısı 35 olurdu, yani sonuç şansın belirgin biçimde üstünde.

Onayınıza dört grafik sunuyoruz. İlk üçü bu üç grubu ayrı ayrı gösteriyor, dördüncüsü hataların olası nedenini anlatan bir şema. Üç grafikte yatay eksen saniyeleri gösteriyor: 0, sürücünün bastığı (fazladan grafiğinde Claude'un nokta koyduğu) saniye. Eksi değerler ondan önceki, artı değerler sonraki saniyeler.

1. Doğru eşleşen işaretler (TP): Her doğru işaretin çevresine 10 m'lik bir daire çizdik ve içindeki GPS noktalarına baktık. Çubuklar her saniyedeki tipik sarsıntıyı gösteriyor. Sarsıntı basıştan hemen önce ve basış anında belirgin bir tepe yapıyor (37-38 m/s²), dört saniye önce 8 m/s²'ye iniyor. Yeşil yıldızlar algoritmanın koyduğu noktalar. Çoğu 0'ın biraz solunda, çünkü sürücü darbeden ortalama yarım saniye kadar sonra basıyor.

2. Kaçırılan işaretler (FN): Aynı grafik, algoritmanın bulamadığı 35 işaret için. Burada da bir tepe var ama daha alçak (33-34 m/s²) ve yanlardaki saniyeler de yüksek kalıyor (28-29 m/s²). Yani sarsıntı çevresinden belirgin biçimde ayrılmıyor. Algoritma bir darbeyi ancak çevresindeki olağan sarsıntıdan açıkça sıyrılırsa sayıyor. Bu işaretlerin çoğu bu yüzden kaçırıldı.

3. Fazladan Claude noktaları (FP): Bu kez dairenin merkezi, algoritmanın koyduğu ama sürücünün basmadığı 37 nokta. Algoritmanın saniyesinde kısa ve tek bir tepe var (38 m/s²), bir önceki saniyede 24. Bu darbeler doğru eşleşenlerden daha küçük: en büyüğü 57 m/s², doğrularda 86'ya kadar çıkıyor. Sürücünün hissetmediği ya da önemsemediği küçük, ani sarsıntılar olduğunu düşünüyoruz.

4. Neden kaçırılan, neden fazladan: Bu bir ölçüm değil, sürücünün açıklamasını gösteren bir çizim. Birinci satır geniş, yumuşak bir çöküş: vücut aşağı iner, sürücü hisseder ve basar, ama değişim yavaş olduğu için telefon küçük bir sarsıntı ölçer ve algoritma bulmaz. İkinci satır zaten sarsıntılı bir yoldaki küçük çukur: sarsıntı sınırı aşar ama çevresinden ayrılmaz. Üçüncü satır dar, keskin bir çatlak: algoritma ani tepeyi görür, ama vücut etkilenmediği için sürücü basmaz. Veriyle karşılaştırdığımızda kaçırılan 35 işaretin 19'u ikinci satıra, 7'si birinci satıra uyuyor. Birinci satırdaki yavaş hareketi bu telefon verisiyle ayrıca doğrulayamadık.

Değerlendirmenizi bekliyoruz. İyi çalışmalar.
