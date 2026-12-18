# Ön kayıttaki ek analizler: test gecesi 1-2 Aralık 2026

Kurallar `ON_KAYIT.md`'de. O dosya 1 Aralık'ta, sürücünün işaretleri görülmeden, tahminlerle aynı gönderimde yazıldı.
Birincil sonuç `karsilastirma_raporu.md`'dedir; bu iki analiz onun yerini almaz, yanına konur. `algoritma/karsilastir.py`
bu iki analizi yapmaz.

Hesaplama: QGIS 4.2.3'te, "Kaan Usta – QGIS'te karşılaştırma rehberi"nin Adım 9'uyla (18 Aralık; kullanıcıya
`test_karsilastirma.zip` olarak verildi). A ayrıca `karsilastir.eslestir` ile yeniden hesaplandı, sonuç aynı çıktı. İki
analiz, ayrı bir ajanın kör denetiminde kendi hesabıyla da doğrulandı. Eşleştirme kuralı birincil analizle aynı: aynı kayıt,
bire bir, eşik içinde.

## A. Geliştirmeyle ilişkili sokaklar hariç (K11, K16, K17)

| Eşik | İşaret | Claude | Doğru | Kaçırılan | Fazladan | Duyarlılık | Kesinlik |
|---|---|---|---|---|---|---|---|
| 5 m | 87 | 86 | 49 | 38 | 37 | %56,3 | %57,0 |
| **10 m** | 87 | 86 | 53 | 34 | 33 | %60,9 | %61,6 |
| 15 m | 87 | 86 | 56 | 31 | 30 | %64,4 | %65,1 |

Konfor puanı: 27 geçiş, tam uyum 8, ±1 içinde 26, ortalama mutlak fark 0,74 puan.

## B. Geliştirme izine 15 m'den yakın noktalar hariç

Tanım: 25 ve 28 Kasım geliştirme kayıtlarının GPS izi (`kayitlar` çizgileri) çevresinde, EPSG:5254'te 15 m'lik tampon
çizilir. Tampona düşen işaretler ve Claude noktaları çıkarılır; etkilenen geçişlerde eşleştirme yeniden yapılır.

Sonuç: tampona hiç işaret ya da Claude noktası düşmüyor. Geliştirme izine en yakın işaret 52,1 m, en yakın Claude noktası
21,7 m uzakta. Ön kayıtta ölçülen bölge doğru: K11 (`20261201_224141`) geçişinin 53 GPS noktasından 10'u ve K21 gidişin
(`20261201_233638`) 47 GPS noktasından 10'u bu bölgede. Ama bu kısımlarda nokta yok. Bu yüzden B'nin sonucu birincil
sonuçla aynı: 10 m'de doğru 63, kaçırılan 35, fazladan 37.
