# Claude'un algoritması ve karşılaştırma

Bu klasör, telefonun ham dosyasından (`*_ham.gpkg`) Claude'un çukur noktalarını ve kesit puanlarını üretir
(`*_claude.gpkg`) ve bunları sürücünün işaret ve puanlarıyla (`*_insan.gpkg`) karşılaştırır. Yalnızca Python'un standart
kütüphanesi kullanılır (Python 3.9+; Windows'ta düz Python ile de çalışır).

**Durum (30 Kasım 2026):** algoritma **sürüm 1.0**, geliştirme verisiyle (veri/gelistirme: 25 ve 28 Kasım; 19 geçiş,
8 sokak, 51 işaret) `ayar.py` ile ayarlandı ve 30 Kasım'da donduruldu (GitHub'a gönderim zamanı git geçmişinde; test
dosyalarındaki `baslangic_yerel` sürüşlerin zamanını gösterir). Test günleri bu sürümle değerlendirilir; algoritma bir
test gününe bakılarak değiştirilmez (değişirse yeni sürüm ve yeni test verisi). Yeni geliştirme günü de 1.0'ı değiştirmez:
`ayar.py` 1.0'ın günlerine sabittir (`--tum` yeni sürüm içindir).
Kararlar (kullanıcı, 29 Kasım, hiçbir mesafe sonucu görülmeden): eşik 10 m, basış gecikmesi payı yok, raporda şans düzeyi.

## Hocanın düzeni

1. **Geliştirme:** 5-6 sokak sürülür; ham ve insan dosyaları birlikte `veri/gelistirme/<gün>/` klasörüne konur.
   Algoritma bunlarla kurulup ayarlanır, sonra sürüm adıyla dondurulur.
2. **Test:** başka sokaklar. `veri/test/<gün>/` klasörüne önce **yalnızca ham dosya** konur. Claude dosyası üretilip
   GitHub'a gönderilir (mühür). İnsan dosyası ancak bundan sonra eklenir.
3. **Karşılaştırma:** Claude noktası ile sürücünün işareti arasındaki mesafe eşiğin altındaysa "doğru" sayılır. Eşiği
   kullanıcı ve arkadaşı geliştirme sürüşlerinden sonra, GPS doğruluğuna bakarak belirler ve `veri/test/esik.json`'a
   yazar (testten önce GitHub'a).

## Komutlar

```bash
python3 algoritma/uret.py veri/gelistirme            # klasördeki her *_ham.gpkg için *_claude.gpkg
python3 algoritma/karsilastir.py veri/gelistirme     # rapor + her gün için *_karsilastirma.gpkg
python3 algoritma/karsilastir.py veri/gelistirme --esik 6
python3 algoritma/ayar.py                           # ayar değerlerini geliştirme verisinden yeniden seçer + geliştirme raporu
python3 -m unittest discover -s algoritma/testler    # sınamalar
```

`uret.py` her dosya için bir içerik özeti (SHA-256) yazdırır: aynı ham dosya her zaman aynı özeti verir.

## Algoritma (sürüm 1.0, `tespit.py`)

Yalnızca ivmeölçer ve GPS (jiroskop kullanılmaz).

- **Çukur:** dikey sarsıntının (uygulamadaki `dikeySarsinti` ile aynı) yerel tepeleri; 1 sn'den yakın tepeler aynı darbe
  sayılır, büyüğü kalır (uygulama da 1 sn içindeki ikinci basışı saymaz). Taban = tepenin ±5 sn çevresindeki |dikey|
  ortancası (kendi ±0,5 sn'si hariç). Çukur: **tepe ≥ 30 m/s² ve tepe / taban ≥ 7,5**, tepe anında GPS hızı ≥ 3 km/h.
  Nokta darbe anındadır (`konum_at`), gecikme payı yoktur. `guven` = 0,5 × (iki eşiğe göre küçük kat), en çok 1.
- **Konfor puanı:** hareket halindeki 1 sn'lik blokların dikey sarsıntı RMS'i; indeks = RMS × (15 / ortalama hız)^1,05;
  puan = 9,89 − 3,43 × ln(indeks), 1-5 arasına sıkıştırılır, yarım yukarı yuvarlanır.
- **Ayar (`ayar.py`):** iki çukur değeri ızgarada (tepe 10-60, oran 3-20), ölçüt karşılaştırmanın kendi bire bir
  eşleştiricisiyle 10 m'de F1. Hız üssü aynı sokağın farklı hızdaki geçişlerinden; puan doğrusu en küçük kareler. Her
  sokak, öteki sokaklarla seçilmiş değerlerle de sınanır (ayar değerleri her katmanda yeniden seçilir). Bu kestirim
  yalnız ayar değerleri için dürüsttür: sinyal türü, pencereler ve ızgara bütün veriye bakılarak seçildi, yani yine
  iyimserdir. Betik seçtiği değerlerin `tespit.PARAMETRELER` ile aynı olduğunu denetler (sınaması var). Yalnız
  `veri/gelistirme` okunur.
- Denenen ve bırakılan (hepsi geliştirme verisinde): hıza göre düzeltilmiş tepe (ızgarada seçilmedi; ilk çalıştırmadan
  sonra ızgaradan çıkarıldı), 0,1 sn RMS ve üç eksen vektörü (daha iyi değil), tabanı yalnız hareketli örneklerden
  hesaplamak (geçiş uçlarındaki fazladanlar için denendi; azaltmadı, daha kötü). Geliştirme raporu (sayılar) test
  sürüşlerinden sonra paylaşılır: sürücü referanstır, algoritmanın davranışına kör kalır.
- Bilinen sınır: fazladan noktalar geçişin ilk ve son 5 saniyesinde yoğunlaşıyor (kaldırım kenarı, frenleme, sokağa giriş
  gibi işaretlenmeyen gerçek darbeler olabilir).

## Kurallar

- **Bağımsızlık:** `uret.py` yalnızca ham dosyayı okur. Adında `_insan` geçen ya da içinde `insan_` katmanı bulunan
  dosyayı reddeder. İnsan dosyasını yalnızca `karsilastir.py` okur.
- **Konum:** İki nokta da aynı ham GPS izine aynı kuralla konur: t_s anına iki GPS noktası arasında doğrusal ara değer
  (`ortak.konum_at`, uygulamadaki `konumAt` ile aynı).
  - Claude noktası darbe anında, sürücünün noktası basış anındadır.
  - GPS gecikmesi hiçbir tarafa uygulanmaz. Aynı izde iki tarafa aynı kaydırma uygulamak mesafeyi değiştirmez; yalnızca
    insan noktasını telefonun yazdığı yerden uzaklaştırırdı.
  - `karsilastir.py`, dosyalardaki konumların bu kurala 1 cm içinde uyduğunu denetler, uymazsa durur. Böylece QGIS'te
    elle ölçülen mesafe rapordakiyle aynı olur.
- **Haritaya oturtma kullanılmaz** (karar 27 Kasım): bir tarafı sokağa çekmek mesafeye GPS'in yan sapmasını (1-6 m) ekler.
- **Eşleştirme:** aynı kayıt içinde, bire bir, mesafe ≤ eşik. Olabildiğince çok çift kurulur; aynı sayıda çift veren
  seçenekler arasında toplam mesafesi en küçük olan alınır (Macar yöntemi). 27 Kasım ikinci incelemesine kadar "en yakın çift önce"
  kuralı vardı; çukurlar sık olduğunda eşleşebilecek bir işareti kaçırılmış sayabildiği için değiştirildi (sayılar
  yalnızca artabilir).
  - Doğru: eşleşen işaret. Kaçırılan: eşleşmeyen işaret. Fazladan: eşleşmeyen Claude noktası.
  - Duyarlılık = doğru / işaret. Kesinlik = doğru / Claude noktası.
  - Ek tablo 5, 10 ve 15 m eşikleri için verilir.
  - **Şans düzeyi** (yalnız analiz, raporda): her kayıtta Claude'un nokta sayısı kadar nokta, o kaydın hareket halindeki
    GPS izi boyunca rastgele konur (1000 tekrar, tohum 1); beklenen doğru, düzeltilmiş duyarlılık (gözlenen − beklenen) /
    (işaret − beklenen) ve p. Çukuru sık sokaklarda geniş eşik tesadüfi eşleşmeye izin verdiği için.
- **Dışlananlar:** ekran ve telefon tuşu işaretleri basışta telefonu sarsar; algoritma basışın kendisini "çukur" diye
  bulabilir. Bu yüzden bu işaretler ve onlara 1 sn'den yakın Claude noktaları sayılmaz; sayıları raporlanır.
  Kumanda ve kulaklık işaretleri sayılır.
- **Eksik kayıt hatadır:** ham ve insan dosyalarındaki kayıtlar aynı olmalı; eksik kayıt sıfır sayılmaz.
- **Ne ölçülüyor:** işaret ve Claude noktası aynı GPS izinden konum aldığı için GPS'in kendi hatası büyük ölçüde sadeleşir.
  Mesafeyi çoğunlukla basış gecikmesi × hız belirler (ör. 0,5 sn × 15 km/h ≈ 2 m). Rapordaki "Eşik kararı için" bölümü
  GPS doğruluğunu, işaretlerin en yakın Claude noktasına uzaklığını ve zaman farklarını yan yana verir.

## Test verisi bekçileri (`veri/test/`)

- `uret.py` "0-" (yer tutucu) sürümle yazmaz ve var olan bir Claude dosyasının üstüne yazmaz (klasör verilince
  mühürlü günleri "atlandı" diye geçer).
- `karsilastir.py`:
  - Claude dosyası `origin/main`'dekiyle birebir aynı değilse durur (önce commit + push).
  - **Sıra:** Claude dosyasının ve `esik.json`'ın `origin/main`'deki son hâli, o günün insan dosyası GitHub'a ilk
    girmeden ÖNCEKİ bir commit'te olmalı; aynı commit'te ya da sonra değiştiyse durur. İnsan dosyası henüz GitHub'da
    değilse sıra bozulmamıştır. Sığ klonda (`git clone --depth`) geçmiş görünmediği için durur: `git fetch --unshallow`.
  - Eşiği komut satırından almaz; `veri/test/esik.json` dosyasından alır (`{"esik_m": 6.5}`; tırnaksız, nokta ile,
    sıfırdan büyük). Bu dosya da `origin/main`'de olmalı.
  - "0-" sürümü kabul etmez.
  - Test ve geliştirme günlerini aynı raporda karıştırmaz.
- Yollar karşılaştırılırken sembolik bağlantılar çözülür ve (Windows'ta) harf büyüklüğü eşitlenir; Windows'ta
  denenmedi.
- Klasör taranırken evde prova dosyaları (`test_` ile başlayan, sanal GPS) atlanır.
- Onaylı örnek klasörüne (`qgis/`) yazılmaz; örnekler `qgis/ornek_uret.py` ile üretilir.

## Karşılaştırma dosyası (`*_karsilastirma.gpkg`; biçim onaylandı, 27 Kasım)

Örnek: `qgis/ornek/ornek_20261120_karsilastirma.gpkg`.

| Katman | Geometri | İçerik |
|---|---|---|
| `eslesmeler` | çizgi (işaret → Claude noktası) | esik_m, kayit_no, kesit, kesit_adi, insan_t_s, claude_t_s, fark_s, mesafe_m, kaynak |
| `eslesmeyenler` | nokta | esik_m, kayit_no, kesit, kesit_adi, taraf (insan / claude), sonuc (kacirilan / fazladan), t_s, en_yakin_m, kaynak |
| `dislananlar` | nokta | kayit_no, taraf, t_s, kaynak, neden |
| `ozet` | tablo | esik_m, isaret, claude, dogru, kacirilan, fazladan, duyarlilik, kesinlik |
| `aciklamalar` | tablo | veri sözlüğü |

Her eşik için ayrı satırlar vardır. QGIS'te katmana sağ tık → Süz (Filter) → `"esik_m" = 10`. Henüz QGIS stili yok
(varsayılan görünüm).

## Dosyalar

- `ortak.py`: GeoPackage okuma, `konum_at`, `dikey_sarsinti` (uygulamadakiyle aynı), mesafe, saat, yüzdelik.
- `okuma.py`: ham, insan ve Claude dosyalarını okur (alanlar adıyla; 2.0 dosyalarındaki fazla alanlar yok sayılır).
- `tespit.py`: algoritma (sürüm adı, parametreler, `hesapla`).
- `ayar.py`: ayar değerlerini geliştirme verisinden seçer, geliştirme raporunu yazar.
- `birlestir.py`: birkaç GeoPackage'ı QGIS'te bakmak için tek dosyada birleştirir (gösterim; karşılaştırma gün dosyalarıyla).
- `uret.py`, `karsilastir.py`: komutlar.
- `testler/`: sınamalar. `testler/veri/dart21_*` uygulamanın (Dart, 2.1) yazdığı yapay bir gün (`test/donusturucu_test.dart`,
  "çeviri" testi; boyut için jiroskop satırları silindi): konum kuralının Dart ile Python'da aynı olduğunu sınar.
- Katman alanları ve veri sözlüğü: `qgis/sozluk.py` (örnek üreticiyle ortak). Uygulamanın sözlüğüyle (`lib/katmanlar.dart`)
  aynılığı `qgis/sozluk.json` üzerinden sınanır: sözlük değişince `python3 qgis/sozluk.py` (JSON'u yeniden yazar); Python
  testi JSON'un güncel, `test/sozluk_test.dart` uygulamanın aynı olduğunu denetler.
