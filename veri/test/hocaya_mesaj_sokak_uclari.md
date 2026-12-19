# Hocaya mesaj: sokak giriş ve çıkışındaki fazladan noktalar (19 Aralık 2026)

Hocanın sorusuna (FP'lerin kaçı sokak başına / sonuna yakın; öngörü: giriş-çıkıştaki frenleme) kısa cevap. Kullanıcının
isteği: hem uçlarda FP'nin gerçekten fazla olduğu hem de yükselişin sürücünün az basmasından geldiği söylensin. Sayılar
`uc_fazladan_20261201-02.md`'den. Türkçe doğal yazım tarayıcısından geçti (resmî yazışma: 0 hata, 0 dikkat). Henüz
gönderilmedi (kullanıcı gönderecek).

---

Merhaba hocam,

Sokak giriş ve çıkışlarındaki fazladan noktalara (FP) baktık. Her geçişin hareketli kısmının ilk ve son 5 saniyesini giriş ve çıkış saydık.

Öngördüğünüz gibi FP'ler sokak uçlarında daha sık. Test gecesindeki 37 FP'nin 14'ü (%38) girişte ya da çıkışta. Bu iki dilim hareket süresinin %28'ini tutuyor, doğru eşleşen noktaların (TP) da yalnız %27'si orada. Fazlalık çoğunlukla çıkışta: 14 noktanın 9'u sürücü yavaşlayıp dururken.

Bu yükselişin kaynağı ise sürücünün çıkışta daha az basması. Algoritma girişte 16, çıkışta 15 nokta koymuş. Süreye göre ikisinde de 14 civarı beklenirdi. Sürücü girişte 16 kez basmış, çıkışta yalnız 9 kez. Yani algoritma çıkışta olağan sayıda darbe buluyor, ama sürücü dururken bunların bir kısmını işaretlemiyor ve eşi olmayan noktalar fazladan sayılıyor. Sürücünün dikkati o anda durmaya yönelmiş olabilir.

Sayılar küçük ve farklar istatistiksel olarak anlamlı çıkmadı. Geliştirme sürüşlerinde algoritmanın çıkışta biraz fazla nokta koyması da katkı yapmıştı. Bu yüzden tezde yön gösteren bir bulgu olarak yazmayı düşünüyoruz. Uygun görürseniz sonuç bölümüne bu şekilde ekleyeceğiz.

İyi çalışmalar.
