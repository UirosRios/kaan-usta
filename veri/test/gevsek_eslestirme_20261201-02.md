# Gevşek eşleştirme: geçiş sınırı ve bire bir koşulu olmadan (test gecesi 1-2 Aralık 2026)

Keşif analizi, ön kayıtta yok. Betik: `analiz/gevsek_eslestirme.py`. Veri: `veri/test/20261201` ve `20261202` (ham, algoritma ve sürücü dosyaları, `karsilastir.py` ile aynı okuma ve dışlama).

Amaç: danışmana ilk iletilen %82 kesinlik ve %73,5 duyarlılık, aşağıdaki gevşek kuralla hesaplanmıştı. Bu rapor o sayıları depodaki veriden yeniden üretir ve aynı kuralın şansla ne verdiğini gösterir. Tezde eşleştirme kuralının sonucu ne kadar değiştirdiğine örnek olarak anılır.

## Tanımlar

- **Gevşek:** algoritmanın bir noktası, iki günün bütün işaretleri arasında en yakın işarete eşik ya da daha yakınsa doğru sayılır (geçiş ayrımı yok). Bir işaret, bütün algoritma noktaları arasında en yakın noktaya eşik ya da daha yakınsa bulunmuş sayılır. Bire bir değildir: bir işaret birden çok noktayı doğru saydırabilir. Kesinlik = doğru nokta / bütün noktalar, duyarlılık = bulunmuş işaret / bütün işaretler.
- **Resmî** (`karsilastir.py`, ön kayıtlı): aynı geçiş içinde, bire bir, olabildiğince çok çift, eşitlikte toplam uzaklık en küçük (Macar yöntemi).
- **Şansla beklenen:** her geçişte algoritmanın o geçişteki nokta sayısı kadar nokta, geçişin hareket hâlindeki GPS izi boyunca rastgele (1000 tekrar, tohum 1); aynı rastgele noktalar iki yönteme de uygulandı. İşaretsiz geçişlerin noktaları da kondu (gevşek yöntemde başka geçişin işaretiyle eşleşebilirler). Resmî şans düzeyi `karsilastirma_raporu.md`'dedir; buradaki resmî satır aynı tanımın başka rastgele sayılarla yinelenmesidir.

İşaret 98, algoritma noktası 100.

## 10 m'de

| | Gevşek | Resmî |
|---|---|---|
| Doğru sayılan algoritma noktası | 82 | 63 |
| Fazladan nokta | 18 | 37 |
| Bulunmuş işaret | 72 | 63 |
| Kaçırılan işaret | 26 | 35 |
| Kesinlik | %82,0 | %63,0 |
| Duyarlılık | %73,5 | %64,3 |
| Şansla beklenen doğru nokta | 56,5 (%56,5) | 34,7 (%34,7) |
| Şansla beklenen bulunmuş işaret | 53,8 (%54,9) | 34,7 (%35,4) |
| Kesinlikte şansın üstündeki fark (yüzde puanı) | 25,5 | 28,3 |
| Duyarlılıkta şansın üstündeki fark (yüzde puanı) | 18,6 | 28,9 |
| Düzeltilmiş duyarlılık | %41,2 | %44,7 |

Düzeltilmiş duyarlılık = (bulunmuş − beklenen) / (işaret − beklenen); resmî yöntem için tezdeki denklem (2.10) ile aynı.

- Gevşek yöntemde doğru sayılan 82 noktanın 13'ünde en yakın işaret başka bir geçişteydi (aynı sokağın öbür yönü ya da öbür geçişi).
- 13 işaret birden çok noktanın en yakın işaretiydi; bu işaretler toplam 28 noktayı doğru saydırdı.
- Rastgele yerleştirmenin gevşek yöntemde gözlenen kadar ya da daha çok doğru nokta verme oranı p = 0,001, bulunmuş işaret için p = 0,001.

## Eşiklere göre

Gevşek yöntemin bütün satırları keşiftir. Resmî yöntemde 5, 10 ve 15 m ön kayıtlı, 7,5, 12,5 ve 20 m keşif. Parantez içinde sayılar: gevşekte doğru nokta ve bulunmuş işaret, resmîde çift.

| Eşik (m) | Gevşek kesinlik | Gevşek duyarlılık | Başka geçişle doğru | Gevşek şansla (kesinlik / duyarlılık) | Resmî kesinlik | Resmî duyarlılık | Resmî şansla beklenen çift |
|---|---|---|---|---|---|---|---|
| 5 | %67,0 (67) | %62,2 (61) | 6 | %29,6 / %28,3 | %58,0 (58) | %59,2 | 20,7 |
| 7,5 (keşif) | %75,0 (75) | %69,4 (68) | 10 | %44,2 / %42,4 | %60,0 (60) | %61,2 | 28,4 |
| 10 | %82,0 (82) | %73,5 (72) | 13 | %56,5 / %54,9 | %63,0 (63) | %64,3 | 34,7 |
| 12,5 (keşif) | %83,0 (83) | %83,7 (82) | 13 | %66,0 / %64,8 | %64,0 (64) | %65,3 | 40,0 |
| 15 | %86,0 (86) | %86,7 (85) | 14 | %73,2 / %72,1 | %66,0 (66) | %67,3 | 44,6 |
| 20 (keşif) | %90,0 (90) | %90,8 (89) | 16 | %83,0 / %82,7 | %67,0 (67) | %68,4 | 52,0 |

## Okuma

- Gevşek kuralla 10 m'de kesinlik %63,0 yerine %82,0, duyarlılık %64,3 yerine %73,5 çıkıyor. Ama aynı kural rastgele konan noktalara da %56,5 kesinlik ve %54,9 duyarlılık veriyor; resmî kuralda şansla beklenen 34,7 çift, yani yaklaşık %35.
- Şansın üstündeki pay gevşek kuralda artmıyor: kesinlikte 25,5 puan (resmî 28,3), duyarlılıkta 18,6 puan (resmî 28,9). Yükseliş algoritmadan değil kuraldan geliyor: aynı sokak birkaç kez sürüldüğü için noktaların yakınında başka geçişlerin işaretleri de var ve bir işaret birden çok noktayı doğru saydırabiliyor.
- Eşik büyüdükçe gevşek kuralın şansla verdiği değer hızla yükseliyor (20 m'de rastgele noktalar %80'in üstünde); resmî kuralda yükseliş daha yavaş.
