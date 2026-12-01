# Claude'un analizi: test gecesi 1-2 Aralık 2026 (algoritma 1.0)

Tahminler sürücünün işaret / puan dosyaları görülmeden üretildi ve GitHub'a gönderildi (commit `cceb8e8`, 1 Aralık
21:31 UTC; algoritma dondurma commit'i `a1b3b50`, 30 Kasım). Sürücünün işaretleriyle karşılaştırma henüz yapılmadı.

## 1. Test tahminleri (sokak başına)

Nokta: Claude'un bulduğu çukur / ani sarsıntı sayısı. Puan: 1 çok sarsıntılı … 5 çok rahat (parantezde ondalık).
İndeks: 15 km/h'e göre düzeltilmiş dikey sarsıntı (m/s²); puan bundan hesaplanır.

| Kesit | Sokak | Geçiş | Uzunluk (m) | Hız (km/h) | Nokta | Puan | İndeks |
|---|---|---|---|---|---|---|---|
| K11 | Rızapaşa | gidiş | 247 | 17,5 | 7 | 5 (4,98) | 4,2 |
| K12 | Fırıldak Sk. Başı | gidiş / dönüş | 103 / 102 | 10,4 / 14,1 | 3 / 3 | 1 / 2 | 14,0 / 10,1 |
| K13 | Gürbüztürk Sk. başı | gidiş / dönüş | 112 / 115 | 11,1 / 12,5 | 5 / 4 | 2 / 3 | 11,5 / 8,5 |
| K14 | Cemal Süreya Sk. başı | gidiş / dönüş | 103 / 108 | 10,7 / 13,4 | 3 / 2 | 1 / 1 | 13,4 / 11,9 |
| K15 | Kilaptancı Sk. başı | gidiş / dönüş | 110 / 105 | 11,2 / 13,2 | 1 / 1 | 2 / 2 | 11,1 / 10,2 |
| K16 | Mühürdar Karakolu | gidiş | 252 | 12,9 | 2 | 1 (1,29) | 12,3 |
| K17 | Moda Cd. | gidiş / dönüş | 106 / 105 | 14,1 / 15,2 | 3 / 2 | 5 / 4 | 4,7 / 6,0 |
| K19 | Leylek | gidiş | 277 | 12,4 | 11 | 3 (3,28) | 6,9 |
| K20 | Ağabey | gidiş / dönüş | 151 / 140 | 13,9 / 16,0 | 3 / 2 | 2 / 2 | 9,5 / 10,9 |
| K21 | Muratbey | gidiş / dönüş | 169 / 155 | 17,2 / 14,2 | 2 / 0 | 2 / 2 | 10,9 / 10,5 |
| K22 | Neşe | gidiş / dönüş | 124 / 122 | 15,6 / 13,9 | 1 / 4 | 1 / 2 | 12,1 / 10,2 |
| K24 | Sivastopol | gidiş / dönüş | 154 / 158 | 11,1 / 12,3 | 5 / 5 | 1 / 1 | 12,2 / 12,0 |
| K25 | Kağnı | dönüş / gidiş | 103 / 110 | 14,0 / 13,1 | 1 / 4 | 2 / 2 | 9,0 / 9,6 |
| K28 | Cemal Süreya -2 | gidiş / dönüş | 221 / 219 | 17,0 / 13,8 | 2 / 4 | 2 / 2 | 10,6 / 10,1 |
| K29 | Dr. Şakirpaşa | gidiş / dönüş | 221 / 224 | 15,4 / 13,3 | 4 / 5 | 2 / 2 | 11,1 / 9,2 |
| K30 | Hacı Hüssam | gidiş / dönüş | 113 / 118 | 16,8 / 12,5 | 2 / 3 | 2 / 2 | 9,8 / 9,0 |
| K31 | Zuhal | gidiş / dönüş | 77 / 72 | 12,3 / 13,2 | 2 / 4 | 2 / 1 | 11,4 / 13,8 |

Toplam 31 geçiş, ~4,5 km, 100 Claude noktası.

Gözlemler (yalnız Claude'un çıktısı; doğruluğu karşılaştırma gösterecek):

- Puan yayılımı dar: 31 geçişin 26'sı 1-2. Yalnız K11 Rızapaşa ve K17 Moda Cd. rahat (4-5), K19 Leylek orta (3).
  Geliştirmede 1 ile 5 arasında beş sokak vardı; test sokaklarının çoğu geliştirmedeki parke / Arnavut kaldırımı sokaklarla
  (indeks 8-14) aynı sarsıntı düzeyinde.
- Aynı sokağın iki geçişi genelde aynı puanı aldı (iki geçişli 14 sokağın 9'unda aynı, 5'inde 1 fark).
- K11 Rızapaşa: düz zemin (puan 5) ama 7 nokta; ayrıca bu geçişte GPS doğruluğu bir yerde 31,5 m'ye düştü (öteki geçişler
  en kötü 4-8 m). QGIS'te bu geçişin noktalarına ayrıca bakın.
- K19 Leylek: en çok nokta (11, 277 m).

## 2. QGIS'te karşılaştırma

Dosyalar: `birlesik/mikromobilite_20261201-02_birlesik.gpkg` (güzergâh, GPS noktaları, Claude noktaları ve puanları) ve
kendi `*_insan.gpkg` dosyalarınız.

- Ölçüt (kararlaştırılan): işaret ile Claude noktası aynı geçişte (`kayit_no` aynı) ve 10 m içindeyse "doğru"; her işaret ve her
  Claude noktası en çok bir kez eşleşir. Eşleşmeyen işaret "kaçırılan", eşleşmeyen Claude noktası "fazladan".
- Gidiş ve dönüş ayrı geçişlerdir: bir işareti öbür geçişin Claude noktasıyla eşleştirmeyin.
- QGIS'te mesafe: Vektör → Analiz Araçları → "Uzaklık matrisi" ya da ölçüm aracı. Elle ölçülen mesafe programın
  hesabıyla aynıdır (iki nokta da aynı GPS izine aynı kuralla konur).
- İsterseniz işaret dosyalarını sonra gönderin: `karsilastir.py` aynı karşılaştırmayı otomatik yapar (eşleşme çizgileri,
  kaçırılan / fazladan katmanı, şans düzeyi, ön kayıttaki ek analizler).

## 3. Geliştirme sonuçları (25 ve 28 Kasım; algoritma bunlarla ayarlandı)

Ayrıntı: `veri/gelistirme/ayar_raporu.md` ve `veri/gelistirme/karsilastirma_raporu.md`.

- 19 geçiş, 8 sokak, 51 işaret; Claude 62 nokta. 10 m'de doğru 42, kaçırılan 9, fazladan 20: duyarlılık %82, kesinlik %68.
  Bu iyimser bir sayıdır (algoritma bu veriyle ayarlandı).
- Her sokak öteki sokaklarla ayarlanmış algoritmayla sınandığında: duyarlılık %82, kesinlik %62 (yine biraz iyimser).
- Şans düzeyi: Claude noktaları aynı sayıda rastgele konsaydı 10 m'de 23,5 işaret tesadüfen eşleşirdi (%46). Şansa göre
  düzeltilmiş duyarlılık %67; rastgele yerleştirmelerin hiçbiri 42'ye ulaşmadı (p ≤ 0,001). Çukuru sık sokaklarda 10 m
  geniş bir pay; test sonucunu yorumlarken düzeltilmiş sütuna bakın.
- 5 m'de doğru 35 (%69), 15 m'de 42 (10 m ile aynı).
- Basış zamanı: işaretler darbeden ortanca 0,75 sn sonra (%90'ı 1,2 sn içinde); 13 km/h'te ~3 m.
- Referansın tutarlılığı: aynı sokağın iki geçişindeki işaretlerinizin 10 m içinde eşleşme oranı %53. İnsan işareti de
  geçişten geçişe değişiyor; algoritmanın ulaşabileceği tavanı bu sınırlar.
- Konfor puanı: 19 geçişin 10'unda tam uyum, hepsi ±1 içinde (sokak dışarıda bırakılınca 8 tam, 19 ±1).
- Bilinen sınır: fazladan noktaların yarısı geçişin ilk ya da son 5 saniyesinde (kaldırım kenarı, frenleme, sokağa giriş
  gibi işaretlenmemiş gerçek darbeler olabilir).

## 4. Ön kayıt

Ek analizlerin kuralları `ON_KAYIT.md`'de (tahminlerle aynı gönderimde): K11, K16, K17 hariç tutulan analiz ve geliştirme
izlerine 15 m'den yakın noktaların hariç tutulduğu analiz.
