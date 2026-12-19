# Hocaya mesaj: sokak giriş ve çıkışındaki fazladan noktalar (19 Aralık 2026)

Hocanın sorusuna (FP'lerin kaçı sokak başına / sonuna yakın; öngörü: giriş-çıkıştaki frenleme) kısa cevap. Kullanıcının
isteği: hem uçlarda FP'nin gerçekten fazla olduğu hem de yükselişin sürücünün az basmasından geldiği söylensin. Sayılar
`uc_fazladan_20261201-02.md`'den. Türkçe doğal yazım tarayıcısından geçti (resmî yazışma: 0 hata, 0 dikkat).

**Gönderildi (19 Aralık 2026), son paragraf olmadan.** Kullanıcı şu paragrafı çıkardı: "Geliştirme sürüşlerinde
algoritma da çıkışta biraz fazla nokta koymuştu. Sayılar küçük ve farklar istatistiksel olarak anlamlı çıkmadı, bu
yüzden bunu tezde yön gösteren bir bulgu olarak yazmayı düşünüyoruz. Uygun görürseniz sonuç bölümüne bu şekilde
ekleyeceğiz." Yani hocaya giden metinde istatistik çekincesi ve geliştirme verisindeki fark yok; tezde yazılmalı
(çıkışta sürücü 9, beklenen 13,6, p 0,24; Claude 15, beklenen 13,9, p 0,77; geliştirmede Claude çıkışta 12, beklenen 9,3).
Aşağıda gönderilen metin.

---

Merhaba hocam,

Sokak giriş ve çıkışlarındaki fazladan noktalara (FP) baktık. Her geçişin hareketli kısmının ilk ve son 5 saniyesini giriş ve çıkış saydık.

Öngördüğünüz gibi FP'ler sokak uçlarında daha sık. Test gecesindeki 37 FP'nin 14'ü (%38) girişte ya da çıkışta. Oysa bu iki dilim hareket süresinin %28'ini tutuyor, doğru eşleşen noktaların (TP) da yalnız %27'si orada. Fazlalık çoğunlukla çıkışta: 14 noktanın 9'u sürücü yavaşlayıp dururken.

Bu fazlalığın kaynağı sürücünün çıkışta daha az basması. Algoritma girişte 16, çıkışta 15 nokta koydu. Süreye göre ikisinde de 14 civarı beklenirdi. Sürücü ise girişte 16, çıkışta yalnız 9 kez bastı. Yani algoritma çıkışta olağan sayıda darbe buluyor, ama sürücü dururken bunların bir kısmını işaretlemiyor. Eşi olmayan noktalar da fazladan sayılıyor. Sürücünün dikkati o anda durmaya yönelmiş olabilir.

İyi çalışmalar.
