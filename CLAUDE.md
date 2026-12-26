# KAAN USTA – Mikromobilite Veri Aracı (YTÜ Harita Mühendisliği tezi)

Scooter / bisiklet sürüşünde telefonun GPS'i ve ivmeölçeriyle hıza göre dikey sarsıntıyı ölçen sistem.
Tezin sahibi kullanıcının arkadaşı (YTÜ Harita Mühendisliği); kullanıcı geliştirmeye yardım ediyor ve sürüşleri kendisi yapıyor.
Bu dosya oturumlar arası kalıcı hafızadır: bulut oturumu her seferinde sıfırdan kurulur, `~/.claude` altındaki notlar kaybolur.
Önemli bir karar veya durum değişince burayı güncelle.

## Güncel durum (19 Aralık 2026, akşam) — yeni oturum buradan başlasın

- **KALDIĞIMIZ YER (19 Aralık sonu; ayrıntı aşağıdaki 18-19 Aralık maddelerinde):**
  - Test gecesi (1-2 Aralık) karşılaştırması bitti: 10 m'de 63 TP / 35 FN / 37 FP, duyarlılık %64,3, kesinlik %63,0,
    şansla beklenen 34,7. Gemini'nin hocaya giden %82 / %73,5'i geçiş sınırsız, bire bir olmayan eşleştirmedendi.
  - Grafikler: kabul edilen dört grafik (`tampon_10m_{1_dogru,2_kacirilan,3_fazladan}_sade.png` + `sema_kacirilan_
    fazladan.png`) ve Gemini'nin dokuz grafiğinin doğru veriyle yeniden çizimi (`hoca_1`…`hoca_9`, `analiz/hoca_grafikleri.py`),
    hepsi `veri/test/grafikler/`'de. Ortak dil: sınıf adlarında TP / FP / FN; renkler doğru yeşil #009E73, fazladan
    kırmızı #D55E00, kaçırılan turuncu #E69F00; haritalarda işaret üçgen, Claude yıldız; **grafiklerde Gemini
    düzeltmeleri ve hocadan söz yok** (grafikler teze girecek).
  - Hoca sayfası (https://claude.ai/artifact/SqpxQT2iuSkc5EXj9KBF9R, Claude Docs, rev 23) güncel; yalnız kullanıcıya açık.
  - **Hocanın cevabı geldi (19 Aralık):** grafikler ve mesaj (`veri/test/hocaya_mesaj_taslagi.md`) gönderildi; hoca
    sonuçları kabul etti ("bulgularla tezini yazabilirsin"). İsteği: FP'lerin kaçı sokak başına / sonuna yakın, sayıyı
    sonuç kısmına yorumla yaz (öngörü: giriş-çıkıştaki frenleme dikey ivmeyi etkiler). **Yapıldı (kullanıcı "ilk ikisini
    yap"):** `analiz/uc_fazladan.py` → `veri/test/uc_fazladan_20261201-02.md` + `.csv` (keşif). Tanım geliştirmedeki
    bulgununki: hareketli kısmın (GPS hızı ≥ 3 km/h ilk-son nokta) ilk / son 5 sn'si. **Test: 37 FP'nin 14'ü (%38) uçta,
    giriş 5 / çıkış 9; TP Claude 17 / 63 (%27); süre payı %28; Fisher p 0,27 (çıkış 9 / 37 vs 6 / 63, p 0,08); geliştirme
    10 / 20 vs 11 / 42, p 0,09.** Uçtaki 14: hepsi uca yol boyu ≤ 17,6 m; çıkışta hız hep düşüyor; C1 10, A 3 (A'nın 3'ü de
    uçta), B 1. **Düzeltme:** neden incelemesindeki fazladan C1 ("uçta 0") 5 sn'yi kaydın başından sayıyordu (sürücü
    beklerken hız < 3, algoritma nokta koymaz → hep 0); doğrusu C1 10 / C2 17. Grafik 8 A paneli (K21, girişte) yeniden
    çizildi; hoca sayfasına "Sokak girişi ve çıkışı" alt bölümü (Yavaş inip çıkma'dan sonra), fazladan tablosunda "(10'u
    sokak girişinde ya da çıkışında)", yeni Grafik 8, Dosyalar'a rapor + betik. Commit `9d9e0b5`.
  - **Fren mi, yoldaki nesne mi? (19 Aralık, kullanıcı "önce 1 ve 2"):** kurallar sonuçlardan önce ayrı commit'le
    (`b66d2d6`, `veri/test/uc_nedeni_kurallar.md`; yöntem yalnız TP'lerle ayarlandı), sonra `analiz/uc_nedeni.py` →
    `veri/test/uc_nedeni_20261201-02.md` + `.csv`. Sınama 1 (ters geçişte aynı yer / aynı evre, ≥ 30 m/s², 10 m):
    olumlu denetim zayıf (uçtaki 15 TP: 4 yer, 3 evre) → zayıf kanıt; test çıkış FP 8: 0 evre (2 yer, 5 ikisi, 1 hiçbiri),
    giriş FP 5: 3 evre; ters geçişte aynı yerde sürücü işareti çıkış FP'lerin 6 / 8'inde (öbür uçta 1 / 8; kısmen evre
    etkisi; **26 Aralık: rastgele bir yerde de 8'in 5,2'si beklenir, kanıt sayılmaz**, tezden çıkarıldı). Sınama 2 (ön-arka tekerlek çift vuruşu: ana tepeden 0,70-1,05 m önce ≥ %40 tepe, denetim 1,40-1,75 m):
    TP test 75 / 33, geliştirme 67 / 21 (iz gerçek); test çıkış FP 8 / 9 – 4 / 9 (nesneye benziyor), geliştirme çıkış
    5 / 6 – 5 / 6 (fark yok), giriş yalnız 3 değerlendirilebildi. Sonradan bakılan: Claude uçlara fazla nokta koymuyor
    (test %31 / süre %28; çıkışta Claude 15, sürücü 9; girişte 16 / 16). Okuma: çıkıştaki FP'ler frenden çok sokak
    ağzındaki gerçek darbelere + sürücünün dururken basmamasına uyuyor; girişteki birkaçı kalkışa (2'si ilk 1 m'de).
    Kesin değil. Hoca sayfasına konmadı (istenmedi).
  - **Algoritma mı, sürücü mü? (19 Aralık, kullanıcı "rapora ve sayfaya ekle"):** `uc_fazladan` raporuna bölüm (bölüm
    başına hareket süresi, Claude / işaret sayısı, payı, dakikadaki sıklığı, TP / FP / FN, binom). Test: süre 155 / 155 /
    805 sn (%14 / %14 / %72); Claude 16 / 15 / 69 (dakikada 6,2 / 5,8 / 5,1); sürücü 16 / 9 / 73 (6,2 / 3,5 / 5,4); çıkışta
    Claude beklenen 13,9 → 15 (p 0,77), sürücü 13,6 → 9 (p 0,24). Geliştirme: Claude çıkışta 12 (beklenen 9,3), sürücü iki
    uçta seyrek. Hoca sayfası rev 23: "Sokak girişi ve çıkışı" bölümüne tablo + paragraflar; "nedeni ayıramıyor" paragrafı
    "frenin ya da zemin penceresinin sahte sarsıntı ürettiğine dair iz yok; sürücü neden seyrek bastı ayrılamıyor" oldu.
    Hocaya kısa mesaj `veri/test/hocaya_mesaj_sokak_uclari.md` **gönderildi (19 Aralık), son paragraf olmadan**: geliştirme
    verisindeki fark, "istatistiksel olarak anlamlı değil" çekincesi ve "tezde yön gösteren bulgu" planı hocaya gitmedi.
    Tezde bu çekince yazılmalı (sürücü çıkışta 9, beklenen 13,6, p 0,24; Claude 15 / 13,9, p 0,77).
  - **Konfor puanı incelemesi (19 Aralık, kullanıcı "ilk üçüyle başla"):** kurallar sonuçlardan önce (`3ec780b`,
    `veri/test/konfor_puani_kurallar.md`), sonra `analiz/konfor_puani.py` → `veri/test/konfor_puani_20261201-02.md` + `.csv`;
    grafik `analiz/konfor_puani_grafik.py` → `grafikler/konfor_puani.png` (A indeks-puan, B 5 × 5 kabarcık, C gidiş-dönüş).
    Test 31 geçiş (sürücü 1: 6, 2: 14, 3: 9, 4: 2, 5: 0): Claude tam 10 (rastgele karıştırma beklenen 10,3, p 0,64), ±1 29
    (p 0,003), ortalama mutlak fark 0,74, karesel ağırlıklı kappa 0,50 (p 0,003), Spearman 0,38 (yuvarlanmamış indeksle
    0,45; sokak düzeyinde 0,49, p 0,024). **"Hep 2" (geliştirmenin de en sık puanı) tam 14, ±1 29, fark 0,61: tezde "±1
    %94" tek başına yazılmaz.** Sürücü 1 / 2 / 3 sokaklarının indeks ortancası 11,0 / 11,0 / 9,6 (indeks ayırmıyor), K17
    (4) ~5,3; eğim test −1,69, geliştirme −3,43 (geliştirmeye EKK aynen 9,89 / −3,43 çıktı). Tutarlılık: iki yöne aynı
    puan sürücü 12 / 14, Claude 9 / 14.
    **kör denetim (19 Aralık, salt okuma, kullanıcı istedi):** sayıların hepsi doğrulandı (formül bağımsız yazıldı, 50
    geçiş aynı); yorumlar düzeltildi, rapor + grafik yeniden üretildi (kullanıcı "Düzeltmeleri yap"). **Düzeltilmiş okuma:**
    sıralama tek sokağa (K17) dayanıyor: K17'siz kappa 0,25, Spearman 0,21 (sokak 0,39); 9A'da 0,05 / 0,06 (sokak 0,23).
    p'ler artık iki yönlü (kappa, Spearman) + sokaklar blok karıştırılarak (±1 0,012, fark 0,118, kappa 0,024, Spearman
    0,098); sokak Spearman 0,49 iki yönlü p 0,047, bootstrap %95 −0,08 / 0,85. Claude − hep 2 fark farkı +0,13, %95 −0,20 /
    0,41 → "daha isabetli değil", tersi de kesin değil. ln(indeks) ICC(1,1): 14 sokak 0,73, K17'siz 0,23 → asıl sorun
    indeksin tekrarlanabilirliği. Çeviri (1-5) bu veriyle sınanamadı (sürücü 4 tek sokak, 5 yok; 23 / 31 geçiş 2-3); K17'siz
    test eğimi −1,08. Tutarlılık: ham RMS iki yön farkı hızdan (Pearson 0,82), düzeltme sonrası kalan fark hızla ilişkisiz
    (0,08); yön etkisi mi oynaklık mı ayrılamaz ("farklı yanlar" açıklaması kaldırıldı). Sürücünün 12 / 14'ü bağımsız tekrar
    değil (dönüşü gidişi hatırlayarak puanladı); doğru kıyas Claude'un kendi tutarlılığı 9 / 14. K11: ilk GPS 17. sn
    (doğruluk 31,5 m), donmuş kod öncesini ilk konumun hızıyla hareketli sayıyor, etkisi önemsiz. 3 geçiş 1,00'e kırpık.
    "İki yönün ortalaması daha kararlı" iddiası kaldırıldı. Grafik C: iki tarafın yuvarlanmış puanı (yarım dolu = iki yön
    aynı). Denetim önerileri 4-7: (4) değerli ama 17 sokakla yalnız büyük etkiler; işaret / 100 m aynı kişiden → yalnız
    hipotez; en çok 4 önceden yazılmış ölçü, K17'li / K17'siz, model yok. (5) çift içi hız üssü 1,02 (0,50-1,55; ajan
    hesapladı, "önceden görülen"); raporlayıp kapat. (6) ISO 2631 Wk: değer düşük, her sokak en üst sınıfta (> 2 m/s²),
    Wk-RMS ham RMS ile 0,98, 125 Hz bandı sınırlı ("önceden görülen") → tezde bir paragraf. (7) harita: sunum değeri,
    zemin türü sonuçlara bakmadan yazılmalı.
  - **YENİ TEST SÜRÜŞÜ YAPILMAYACAK (kullanıcı, 19 Aralık).** Test gecesinden sonraki bütün keşif bulguları doğrulanamaz,
    tezde hipotez / tartışma / öneri olarak yazılır (daha çok düzgün sokak, her sokakta aynı yönde ≥ 2 geçiş: öneri).
  - **Konfor öneri 4-6 yapıldı (19 Aralık, kullanıcı "öneri 4-6 arasını yap, 7'yi en son yaparız"):** kurallar önce
    (`58f0356`, `veri/test/konfor_oneriler_kurallar.md`), sonra `analiz/konfor_oneriler.py` (numpy; grafikenv) →
    `veri/test/konfor_oneriler_20261201-02.md` + `.csv`; grafikler `analiz/konfor_oneriler_grafik.py` →
    `grafikler/konfor_belirleyenler.png`, `konfor_hiz_iso.png`. (4) sokak düzeyinde sürücü puanıyla Spearman (p iki yönlü,
    Holm 4): ln indeks −0,49 (p 0,047, Holm 0,17; K17'siz −0,39), sert darbe / 100 m (≥ 30, 1 sn ayrık, hareketli, oran
    koşulu yok) −0,50 (0,043; −0,40), ln indeksle 0,92 ilişkili, indeks sabit kısmi −0,15 → "sert darbeyle ayırıyor"
    hipotezi desteklenmedi; sürücü işareti / 100 m +0,32 (TERS yön, p 0,21; kısmi +0,40): en kötü puanlı K16 / K21 / K29
    100 m'de 0,9-1,2 işaret, K31 6,1 / K24 4,8 → işaret genel sarsıntıyı değil zeminden ayrılan darbeyi gösteriyor gibi
    (sürüş kuralına uyar; hipotez); hız +0,21. (5) çift içi hız üssü test 1,02 (0,51-1,55), K17'siz 1,00, geliştirme bütün
    çiftler 1,05 (0,77-1,32) → 1,05 reddedilmiyor, hız farkları küçük. (6) Wk ağırlığı standart çizelgeyle ≤ 0,001; a_w
    sokak 2,5-5,2 m/s², 17'si de "aşırı rahatsız" (> 2), ham RMS ile 0,98, a_w / RMS 0,43-0,54, gücün ortanca %65'i
    > 30 Hz; sürücüyle ρ a_w −0,40, RMS −0,46, indeks −0,49. `konfor_puani` raporunun son maddesi bu sonuca bağlandı.
    **Konfor grafikleri (19 Aralık, kullanıcı):** ayrı dizi, kalın başlık "Konfor Grafiği N · …" (çukur grafikleri 1-9;
    önce 10-12 yapıldı, kullanıcı "konfor ayrı bölüm, 1-3 olsun"): 1 `konfor_puani.png`, 2 `konfor_belirleyenler.png`,
    3 `konfor_hiz_iso.png` (dosya adları aynı). 2b: "Sürücünün çukur işareti". **Eğilim çizgisi YOK** (Theil-Sen denendi;
    kör denetim: puanlar 6 değer aldığı için hızda eğim tam 0, işarette tek çiftin yarısı; hiçbiri Holm'dan sonra
    anlamlı değil; kullanıcı "çizgisiz uygula"). Denetimin diğer düzeltmeleri uygulandı: 3B "en düzgün sokak (K17)"
    YANLIŞTI (ölçüme göre en düzgün K11: a_w 2,52, ln indeks 1,43; K17 sürücünün en iyi puanı) → grafikte ve
    `konfor_oneriler` raporunda düzeltildi; 1B "±1 (29)" → "açık bantla birlikte ±1 içinde (29)"; eksenlerde ondalık
    virgül; 1A kaydırma yalnız yakın aynı puanlı noktalara (eski sıra kuralı sahte eğim gösteriyordu), K17 çizgileri
    noktalara değiyor; 3A başlığı "Hız artınca sarsıntı ne kadar artıyor?", eksen / çizgi ±0,6 (veri en çok 0,51); 3B
    "puan = sürücünün sokak ortalaması", ISO Ek C adları "rahatsız edici değil / biraz / oldukça / rahatsız edici / çok /
    aşırı rahatsız edici" + aralıkları (< 0,315, > 2; resmî TS karşılığı doğrulanmadı); "dondurulmuş" → "donmuş";
    grafiklerdeki sayılar koddan hesaplanıyor (hız üssü ve aralıkları raporla aynı tohum: 1,02 / 0,51-1,55, 1,05 /
    0,77-1,32). Önerilip yapılmayan: tez için başlıksız sürüm (şekil yazısıyla çakışır), "Claude'un puanı" / "Algoritma
    1.0'ın puanı" adının teze göre seçimi (kullanıcı kararı), 1C satır aralığı.
    **Öneri 7 yapıldı (19 Aralık, kullanıcı "başla, son gönderdiğin dosyanın üstüne; zemin türü gerek yok; ilk harita
    gibi"):** QGIS projesine iki düzen: `tez_konfor_surucu`, `tez_konfor_claude` (`tez_mekansal_dogruluk`'un kopyası: A4
    yatay, 1:2250, aynı kapsam, altlık C, ölçek çubuğu / kuzey oku bağlı, OSM atfı; harita katman listesi sabit: yalnız
    puan katmanı + altlık). Veri: yeni `konfor_puan.gpkg` (katman `gecis_puan`; projedeki `puan_karsilastirma`
    çizgileri + depodaki `konfor_puani_20261201-02.csv`'den yön ve puanlar; 31 geçişin hepsi CSV ile aynı); projede kapalı
    "Konfor haritası" grubu (`konfor_surucu`, `konfor_claude`). 31 geçiş ayrı çizgi (ortalama yok), çizgi yolculuk yönüne
    göre 0,8 mm sağa kaydırılı (gidiş / dönüş yan yana); renk sıralı mavi 700 / 550 / 400 / 250 / 100 (1 en koyu = en
    kötü; ilk haritada koyu = sarsıntılı ile aynı dil), 1,2 mm + 1,7 mm koyu kenar (açık uçların gri zeminde görünmesi
    için; dataviz doğrulayıcısı açık uç kontrastı için FAIL verdi, kenar bunu karşılıyor). İlk denemedeki 700-300
    adımları ince çizgide ayrılmıyordu. Lejant: "Sürücünün / Claude'un konfor puanı (her çizgi bir geçiş; gidiş ve dönüş
    yan yana)", sınıf başına geçiş sayısı (sürücü 6 / 14 / 9 / 2 / 0, Claude 8 / 18 / 2 / 1 / 2). Zemin türü yok
    (kullanıcı: gerek yok; OSM'de 17 sokağın 14'ünde etiket var: 3 asfalt, 11 parke; kullanılmadı). PNG'ler depoda:
    `veri/test/grafikler/harita_konfor_surucu.png`, `harita_konfor_claude.png` (300 dpi, yazar üst verisi silindi).
    Denetim: eski 41 katmanın kaynağı birebir aynı, düzenler dışında yalnız ekleme (silinen satır 0); düzenin katman
    listesine QGIS tam yol yazıyordu (kimlikle bulur, yol yedek) → `./konfor_puan.gpkg` yapıldı; temiz klasörde 43 / 43
    katman açıldı, üç düzen çizildi. Kullanıcıya `.qgz` + `konfor_puan.gpkg` verildi (ikisi aynı klasöre); kullanıcı
    QGIS'inde açtı, iki düzen sorunsuz (19 Aralık).
    **Üç çukur haritası (19 Aralık, kullanıcı "ham veri, sadece Claude çukurları, sadece insan çukurları"):** aynı
    yöntemle (ilk haritanın kopyası, 1:2250, A4 yatay) düzenler `tez_ham_veri` (GPS noktaları, ilk haritadaki Blues
    `dikey_rms` sınıfları, lejant "GPS noktaları: dikey sarsıntı (m/s²) (saniyede bir nokta; 1481 nokta)"),
    `tez_claude_cukurlar` (100 nokta, kullanıcının `claude_cukurlar` biçimi: kırmızı yıldız, gölgeli), `tez_surucu_isaretleri`
    (98 işaret, `insan_5254` kaynağı, kullanıcının `insan_cukurlar` biçimi: pembe üçgen); üçünde de "Sürülen güzergâh (31
    geçiş)" (`kayitlar`, kahverengi ince çizgi). Projede kapalı "Çukur haritaları" grubu (yeni katman kopyaları
    `harita_claude`, `harita_surucu`, `harita_gps`, `harita_guzergah`; mevcut katmanların biçimi değişmedi; yeni veri
    dosyası yok). Claude / sürücü noktaları ilk haritadaki gibi etiket engeli 0,6. Denetim: eski 44 kaynak aynı, düzenler
    dışında silinen satır 0, oturum izi yok, temiz klasörde 47 / 47 katman, 6 düzen. PNG'ler depoda:
    `harita_ham_veri.png`, `harita_claude_cukurlar.png`, `harita_surucu_isaretleri.png` (300 dpi, yazar üst verisi
    silindi). Kullanıcı QGIS'inde açtı: üç düzen sorunsuz (19 Aralık).
  - **QGIS projesi son hâli (19 Aralık 18.52, kullanıcının zip'i; depoya konmaz, adını içerir):** renkler değişti: TP
    #1EC51F daire 3,5, FP #DB1E2A yıldız 4,5, FN #FF9100 üçgen 4,5 (ince koyu kenar), GPS noktaları Blues `dikey_rms` 5
    sınıf, altlık VersaTiles Graybeard (vector.openstreetmap.org; bulut oturumundan erişiliyor). Grafiklerdeki renklerden
    (#009E73 / #D55E00 / #E69F00) farklı; kullanıcı: farklı kalsın. Yeni düzen `tez_mekansal_dogruluk` (A4 yatay,
    harita 1:2200, sayfadan 2-3 mm taşıyor). **Düzeltildi (kullanıcı "scalebar bağlantılı değil, sen düzelt"):** ölçek
    çubuğu haritaya bağlı değildi, bölme 28,66 mm'de kalmıştı (çubuğun "150 m"si gerçekte 126 m); bağlandı, 2 × 75 m doğru
    uzunlukta (68 mm) Ağabey Sk. ucundaki noktaların üstüne bindiği için 2 × 50 m (22,73 mm; 300 dpi çıktıda ölçüldü);
    kuzey oku haritaya bağlandı, 1,07° eğikliği sıfırlandı (ızgara kuzeyi; gerçek kuzeyle fark 0,64°); ölçek, kuzey oku
    ve lejant sayfanın içine alındı (sağ alt / sağ üst / sol alt köşeye sabit; önce "150 m"nin "m"si, okun ucu ve lejantın
    son satırı kesiliyordu). Yöntem: .qgs'te yalnız üç `LayoutItem` satırı değiştirildi (QGIS'le başsız kaydetmek harita
    penceresi durumunu siliyor, kullanıcı adını yazıyor); QGIS 4.2.3'te açılıp çizildi.
    **Kullanıcı: renkler farklı kalabilir** (grafik ve harita ayrı ayrı rahat okunsun). **İkinci tur (kullanıcı istedi):**
    ölçek 1:2250, merkez 3 m kuzeye (en üstteki FN üçgeni 1:2200'de sayfadan taşıyordu; şimdi üst pay 2,0, alt 1,5 mm);
    lejant sol üst köşeye (64 mm boyundaki lejant sol altta 54 noktanın üstüne biniyordu; sol üst 80 × 70 mm boş), adlar
    "Doğru (TP), n = 63" / "Fazladan (FP), n = 37" / "Kaçırılan (FN), n = 35", + "GPS noktaları: dikey sarsıntı (m/s²)"
    (0-2,3 / 2,3-4,5 / 4,5-6,6 / 6,6-8,8 / 8,8 ve üstü); "Altlık: © OpenStreetMap katkıcıları" (8 pt, sağ altta, ölçek
    çubuğunun altında); ölçek çubuğuna yarı saydam beyaz zemin ("100 m" altlıktaki sokak adıyla çakışıyordu). Yöntem:
    değişiklikler QGIS API'siyle, özgün .qgs'e yalnız `<Layouts>` bölümü kondu (yeniden kaydetmede o bölümde yalnız yazı
    tipine bağlı boyut ve WKT yuvarlaması değişiyor). 50 m = 22,22 mm (ölçüldü 22,44 mm, kenar çizgisiyle).
    **Engelleme (kullanıcı "Engelleyici yap"):** TP / FP / FN etiket engeli (Blocking) yapıldı, ağırlık denendi (harita
    işleme işinin etiket sonuçlarıyla sayıldı): engelsiz 135 işaretin 65'ine sokak adı biniyor, 17 incelenen sokağın adı
    görünüyor; ağırlık ≤ 0,6'da 43 / 135, adlar 17 / 17; ≥ 0,65'te 0 / 135 ama adı görünen yalnız Fırıldak (ara değer
    yok). Kullanıcıya iki dosya + A / B / C görüntüsü verildi: B tam engel (ağırlık 2), C ara yol (ağırlık 0,6 + altlık
    adlarının beyaz halesi 1,06 → 0,3 mm, opaklık 0,8 → 0,6; işaretler soluklaşmıyor, adlar kalıyor). **Kullanıcı C'yi
    seçti.** Sonra (kullanıcı): altlıktan bar / kafe / mağaza gibi semboller projeden tümüyle kalksın → VersaTiles
    katmanının kaynak katmanı `pois` olan 7 çizim biçimi silindi (poi-amenity, -leisure, -tourism, -shop, -man_made,
    -historic, -emergency; 298 → 291; katman bölümünden yalnız 371 satır silindi). Yer adları (Kilise, Mühürdar, CAFERAĞA)
    ve durak sembolleri (etiket biçimleri) duruyor. Son dosya kullanıcıya "1-2 aralık projesi.qgz" adıyla verildi.
    **Harita PNG'si depoda (kullanıcı istedi):** `veri/test/grafikler/harita_mekansal_dogruluk_10m.png` (300 dpi, 3507 ×
    2480, bulut oturumunda QGIS 4.2.3'le dışa aktarıldı: Segoe UI yok, yazılar başka yazı tipiyle). **QGIS dışa aktarımı
    PNG'ye proje üst verisinden "Author: <kullanıcının tam adı>" yazıyor**: depoya konmadan silindi (yalnız IHDR / pHYs /
    IDAT / IEND kaldı). Kullanıcının kendi dışa aktarımlarında da aynı bilgi olur (Proje → Özellikler → Üst veri).
    Yöntem: değişen katmanların `<maplayer>` bölümleri QGIS'ten alınıp özgün .qgs'e kondu.
    **HATA (kullanıcı "unavailable layer" uyarısı aldı, düzeltildi):** C dosyası başka klasördeki projeden okunup başka
    klasöre geçici kaydedildiği için TP / FP / FN'nin yolu `../qgis_duzeltilmis2/sonuc_10m.gpkg` yazılmıştı (oturumda o
    klasör vardı, çizim çalıştı, hata görünmedi). Düzeltildi (`./sonuc_10m.gpkg`); 42 `<datasource>` özgünle birebir aynı,
    yalnız kullanıcının dosyalarının olduğu temiz klasörde 41 / 41 katman açıldı. Kullanıcı kendi QGIS'inde açtı: uyarı kalktı (19 Aralık). **Kural:** QGIS'le okuma ve geçici
    kaydetme aynı klasörde (veri dosyalarının yanında) yapılır; teslimden önce `<datasource>` listesi özgünle
    karşılaştırılır ve proje, `..` ile başka klasöre erişemeyen temiz bir klasörde açılıp geçersiz katman sayılır.
  - **Önerilip yapılmayan (kullanıcı seçmedi):** QGIS katmanı (giriş / çıkış dilimleri + FP'ler, elle saymak için) ve
    tezin sonuç bölümü için Türkçe paragraf. Açık soru: şemanın fazladan satırındaki "zemin biraz sarsıntılı" yazısı
    veriyle desteklenmiyor, kaldırılsın mı (cevap yok).
  - **Türkçe metinler:** `turkce-dogal-yazim` skill'i oturumda var (kullanıcı denetti); gönderilecek / yayımlanacak Türkçe
    metinler yazılıp `scripts/tara.py --kayit g|r|y|a` ile taranır, sonra verilir.
  - **Grafik ortamı:** sistem matplotlib'i bozuk olabilir; oturum klasöründe `python3 -m venv grafikenv &&
    grafikenv/bin/pip install matplotlib pyflakes`, sonra `grafikenv/bin/python analiz/hoca_grafikleri.py` (hepsi; `--grafik
    7 8 9` gibi seçilir), `analiz/tampon_grafikleri.py --sade`, `analiz/sema_kacirilan_fazladan.py`.
  - **Kullanıcıya açıklananlar (tekrar sorarsa):** daire grafiklerinde yatay eksen = saniye (GPS saniyede bir nokta; 0 =
    basış / Claude noktası saniyesi; n = o saniyede veri olan olay); algoritmanın zemini (taban) GPS özetlerinden
    (`dikey_rms` / `dikey_tepe`) DEĞİL ham ivmeden (125 Hz, 0,4 Hz yüksek geçiren + yerçekimi yönüne izdüşüm, mutlak
    değer; tepenin ±5 sn'si, kendi ±0,5 sn'si hariç, ~1100 ölçümün ortancası); 7,5 kat ve 30 m/s² `ayar.py` ızgarasıyla
    geliştirme verisinden (25 + 28 Kasım, 19 geçiş, 8 sokak, 51 işaret; tepe 10-60 / 2, oran 3-20 / 0,5; 10 m'de F1 en
    büyük; sokak dışarıda bırakmada 8'in 7'sinde aynı, K05'te 6,0) seçildi, 30 Kasım'da donduruldu; ±5 / ±0,5 sn
    ayarlanmadı. Testte FN'lerin 19'u bu koşulda takıldı; değişiklik ancak yeni sürüm + yeni test gecesiyle.

- **TEZ YAZIMI (19 Aralık 2026 başladı):** kılavuz: YTÜ İnşaat Fakültesi "Bitirme Çalışması Yazım Kılavuzu" (docx) ve örnek
  olarak sınıf arkadaşının bitirme tezi (PDF, derleme türü); ikisi de kullanıcının yüklemesi, **depoya konmaz**.
  Kullanıcının kararları: **bölüm (ana) başlıkları 13 punto, alt başlıklar 12 punto** (kılavuzdaki 12 / 13 çelişkisi kılavuz
  hatası); **Bölüm 3'ün adı "BULGULAR"**; **kapak: kılavuzun renkli kapağı**, örnek tezdeki gibi uyarlanır (İnşaat Fakültesi
  kalır, "HARİTA MÜHENDİSLİĞİ BÖLÜMÜ / LİSANS BİTİRME ÇALIŞMASI"). Kapak: **Kaan USTA**, danışman **Doç. Dr. Müslüm HACAR**;
  öğrenci numarası sohbette verildi, depoya yazılmadı (depo herkese açık; öğrenci numarası içeren tez dosyaları da
  depoya konmaz). Kılavuz kuralları: A4; kenar üst / alt / sağ 2,5 cm, sol 3,5 cm; Times New Roman ya da Cambria; metin
  11-12 punto (şekil / çizelge 9'a kadar); 1,5 satır, iki yana yaslı, paragraf başı girintisiz, paragraflar arası bir boş
  satır; her bölüm yeni sayfada; "BÖLÜM 1: GİRİŞ" sola dayalı, tamamı büyük, kalın; alt başlık "2.1.1 Sayfa Numaralandırma"
  (sözcük başları büyük, kalın); şekil yazısı şeklin altında, çizelge yazısı üstünde, ikisi ortalı, bölüm numarasıyla
  (Şekil 3.2); "çizelge" denir (tablo değil); hepsine metinde atıf; denklem satır sonunda (2.1), kaynaklı, ardından
  simgeler birimleriyle; kaynak metinde atıf sırasıyla [1], [2-6]; liste biçimi "Soyadı, A., (yıl). Başlık. Dergi cilt,
  sayfa."; özet: amaç, yöntem, sonuç; şekil / çizelge / kaynak yok, kısaltma parantezde açılır, **tam 4 anahtar kelime**,
  özet + anahtar kelime bir sayfayı geçmez (abstract aynı); sayfa no: kapak numarasız, ön sayfalar küçük Romen, metin
  1'den, altta ortalı. Sıra: kapak, önsöz, içindekiler, simge listesi, kısaltma listesi, şekil listesi, çizelge listesi,
  özet, abstract, Bölüm 1 Giriş (1.1 Amaç, 1.2 Literatür Özeti), Bölüm 2 Materyal ve Yöntem, Bölüm 3 Bulgular, Bölüm 4
  Sonuçlar ve Öneriler, Kaynaklar (+ varsa destek / yayın çizelgesi). Örnek tezin kılavuza uymayan yanları (tekrarlanmaz):
  özet / abstract içindekilerden önce, "tablo", çizelge yazısı altta ve sola dayalı, karışık başlık biçimi, 6 anahtar
  kelime, IEEE + alfabetik kaynakça, kılavuzda olmayan özgeçmiş. Grafiklerin içindeki büyük başlıklar tezde şekil yazısıyla
  çakışabilir: başlıksız sürümler gerekebilir. Literatür taraması henüz yapılmadı.
  **Literatür taraması (19 Aralık, kullanıcı "önce literatür taraması", deep-research; araştırmacı ajanlar):** notlar
  `tez/literatur/research_notes/Mikromobilite çukur ve konfor literatürü/` (8 konu notu + `0_kaynak_dogrulama.md`: 191
  kaynak Crossref / arXiv ile denetlendi: 147 doğrulandı, 11 düzeltildi, 17 Crossref dışı sayfa var, 10 doğrulanamadı, 6
  bulunamadı; yalnız ilk üç gruba atıf), rapor `tez/literatur/reports/Mikromobilite çukur ve konfor literatürü.md` (80
  numaralı kaynak, ilk geçiş sırasıyla; tezde yeniden numaralanır; her sayının yanında okuma düzeyi: tam metin / özet /
  ikincil; tara.py HATA 0). Ana çizgi: yüksek oranlar (%80-95) çoğu pencere sınıflaması / aynı veriyle ayar / rastgele
  bölmeden, karşılaştırılamaz; e-scooter'da sürücü işaretiyle bire bir eşleştirmeli çukur tespiti, mekânda şans düzeyi ve
  dil modelinin yazdığı algoritmanın saha sınaması "bu taramada bulunamadı" ("ilk" denmez, YÖK taranmadı); e-scooter'da
  ISO 2631-1 a_w hep ≥ 2 m/s². Bölüm "1.2 Literatür Özeti için önerilen iskelet" (8 paragraf) raporda.
  **Ozoglu & Gökgöz** (YTÜ Harita Müh.) tam metin okundu (MDPI açık erişim): otomobil, iPhone 7 ivme + jiroskop, araçtaki
  ikinci kişinin işareti, 85-90 Hz → 1000/s ara değer, 4 sn pencere, 6 × 4000 piksel CNN, 1132 örnek 70/30, doğrulama
  %93,24; yeni üç güzergâhta 187 nokta, Çizelge 5 "tahmin doğruluğu" = (C+D)/A (çukur + kasis / model çukur dedi): 25/29,
  21/24, 12/15 (%80-87,5); toplam 58/68 %85,3, yalnız çukur 45/68 %66,2 (makalede yok, çizelgeden hesaplandı); kesinliğe
  yakın, duyarlılık yok. Raporda "en yakın yerli öncül", saygılı "yöntem farkı" diliyle; sayılar tezle doğrudan
  kıyaslanmaz. Hacar & Gökgöz yol eşleştirme makaleleri: IJGI 2019 8(2):81 10.3390/ijgi8020081; IJEG 2021 6(3):146-156
  10.26833/ijeg.791324; Selçuk Üniv. 2018 6(Özel):779-786 10.15317/scitech.2018.167 (yalnız künye doğrulandı; Materyal ve
  Yöntem'de eşleştirme için kısaca). **YÖK taraması (19 Aralık, kullanıcı istedi; tez.yok.gov.tr bu oturumdan curl ile çalışıyor: SearchTez
  POST, sonuç tezSorguSonucYeni.jsp, ayrıntı tezBilgiDetay.jsp JSON, PDF getTezPdf.jsp → TezGoster):** 81 arama, 331
  kayıt, 32 özet, 3 tam metin; not `9_yok_tez_taramasi.md`, rapor güncellendi (91 kaynak, yeniden numaralandı; Ozoglu &
  Gökgöz artık [20], Özoğlu doktora [21]). Bulunanlar: Özoğlu (2024, YTÜ Harita doktora, Tez No 859885, danışman Gökgöz;
  makalenin dayandığı tez; hata matrisinde duyarlılık 1, doğruluk 0,84-0,89 ama matris yalnız modelin ≥ 0,5 dediği,
  sahada bakılan noktaları içeriyor: TN = 0,5-0,95 bandı, işaretlenmeyen yerlere bakılmadı; Rota 3 hassasiyeti metinde
  0,85, tablodan 0,80; tezde eleştiri değil düzen farkı olarak yazılmalı); Çelik (2026, OMÜ, 1026292, danışman Ufuk
  Kırbaş: e-scooter, Samsun, asfalt / beton / kilit parke × iyi / orta / kötü × 10-15-20 km/sa, ölçer sürücünün üst
  gövdesinde; a_w asfalt 0,47-1,33, beton 1,01-2,22, kilit parke 2,64-3,41); Birhan (2025, Atatürk, 986136: kasis
  geçişi, ayak + avuç, ISO 2631-1:1997 / 5349-1:2001); Tecimer 2012 (YTÜ), Uzun 2013 (SDÜ; raporda doğrulanamayan tez),
  Orhan 2013 (ODTÜ; raporda "bulunamadı" denen kayıt) — hepsi otomobil. **Özgünlük:** "Türkiye'de ilk e-scooter
  titreşim ölçümü" denemez; e-scooter'da çukur tespiti, sürücü işareti referansı, titreşim–sürücü puanı karşılaştırması
  ve dil modelinin yazdığı algoritmanın saha sınaması YÖK'te de bulunamadı (YÖK'te lisans bitirme tezleri yok). Tezdeki
  "17 sokağın hepsi en üst sınıfta" kısmen ölçerin gidonda olmasından gelebilir (Çelik'te gövdede asfalt < 2 m/s²).
  **Kullanıcıya kalan:** 8 tam metin (DOI'ler raporda; Nericell ve Bíl 2015 alındı, aşağıda), 6 bulunamayan kaynak, ISO 2631-1 / 5349-1 ve
  TS EN ISO karşılıkları, YTÜ / YÖK yapay zekâ beyan kuralı; tezde Claude model adı ve sürümü yazılmalı. Sıradaki önerim:
  Materyal ve Yöntem taslağı.
  **Tez yazım kararları (19 Aralık, kullanıcı onayladı):** sıra: (0) kararlar → (1) içindekiler iskeleti + şekil /
  çizelge planı (onay) → (2) Materyal ve Yöntem → (3) Bulgular (ön kayıtlı önce, keşif ayrı ve etiketli) → (4) Giriş
  (1.1 Amaç, 1.2 Literatür Özeti; raporun 8 paragraflık iskeleti) → (5) Sonuçlar ve Öneriler → (6) Özet / Abstract, önsöz,
  listeler → (7) Word şablonuna aktarma (başlıksız grafikler) → (8) sayı denetimi betikle + kör denetim + Türkçe tarama →
  danışman. Her bölüm: ana hat → onay → taslak → tara.py → kullanıcı ve Kaan okur → düzeltme. **Taslaklar bu açık depoya
  konmaz** (intihal taraması, öğrenci no); taslaklar özel depo **`UirosRios/kaan-usta-priv`**'de (19 Aralık açıldı;
  oturuma `add_repo` ile push erişimli eklenir, `/home/user/kaan-usta-priv`'e klonlanır, doğrudan `main`; kendi
  CLAUDE.md'si var; ilk commit `643ba56`: README, kurallar, `taslak/00_iskelet.md` = içindekiler iskeleti + şekil /
  çizelge planı, kullanıcının onayını bekliyor). Kaan'ı özel depoya kullanıcı ekler (ortak çalışan API'si bu
  oturuma kapalı). **Bölüm 2 taslak 1 yazıldı** (özel depoda `taslak/02_materyal_yontem.md`, kaynak anahtarları `kaynaklar/kaynaklar.md`; Kuhn 1955 Crossref'te
  doğrulandı, ISO 2631-1 doğrulanacak); sayılar `veri/veri_ozeti.md`'den (`analiz/veri_ozeti.py`, kesit başına özet).
  **Kullanıcının cevapları (19 Aralık):** scooter kiralık HOP; telefon HOP'un gidon ortasındaki kendi tutucusunda,
  ekran yukarı (kullanıcı tanıtım fotoğrafı gönderdi; teze girecekse kendi fotoğrafı daha iyi); test gecesi yol hafif
  ıslak (hava servisi yağmurlu, 5 °C); test kesitlerini Kaan seçti (scooter'ın sık kullanıldığı ara sokaklar, gözle);
  metinde "tek bir sürücü" yeterli; model adını kullanıcı doğrulayıp «MODEL_ADI» yerine yazacak. **Uygulamanın tezde
  geçen adı: "Mikromobilite Veri Aracı"** (görünen ad; depo adı kaan-usta). **Şekil 2.1 (akış) ve 2.4 (karar kuralı,
  28 Kasım Hüseyinbey gidişi 20261128_004515, A bütün geçiş, B 23,0 s tepesi: T 59,1, B 5,1, T/B 11,7; lejant altta)
  çizildi:** `tez/sekiller/tez_sekilleri.py` → `sekil_2_1_akis.png`, `sekil_2_4_sinyal.png` (grafikenv; noktalar Claude
  dosyasıyla aynı, betik denetler). **ISO / TSE (19 Aralık, TSE kataloğu bu oturumdan açılıyor, iso.org 403):** TS ISO
  2631-1 İngilizce metin, kabul 25.04.2013 (+ /A1, aynı tarih), iptal değil → resmî Türkçe metin yok, konfor sınıfı
  adları bizim çevirimiz; TS EN ISO 5349-1 kabul 27.12.2005. **iso.org (kullanıcının ekran görüntüsü):** ISO 2631-1:1997
  2. baskı, 2021'de onaylı, 1 değişiklik (Amd 1:2010; TSE'de ayrı belge TS ISO 2631-1/A1, 9 sayfa; ana belge 37 sayfa, değişikliği içermez), ISO/FDIS 2631-1 ile yakında yeni baskı bekleniyor (tezde
  kullanılan 1997 baskısı yazılır); ISO 5349-1:2001 1. baskı, 2026'da onaylı. YTÜ'den standart istenebiliyor:
  TS ISO 2631-1 + TS ISO 2631-1/A1 istenecek; bakılacaklar Wk ağırlığı, a_w tanımı, Ek C konfor sınırları ve adları,
  ayakta duran için ölçüm yeri, değişikliğin içeriği. TSE kapsam metni: ölçüm vücudu taşıyan yüzeyden (ayakta
  duranın ayakları), konfor 0,5-80 Hz → tezde çekince: ölçüm gidonda (standardın kapsamı dışında, el-kol = ISO 5349)
  ve 125 Hz örnekleme en çok 62,5 Hz'i görür. Bu depo açık kalır (mühür kanıtı, danışman bağlantıları). Taslağı Claude yazar, Kaan kendi diliyle
  sahiplenir; YTÜ / YÖK yapay zekâ beyan kuralı danışmana sorulacak. **Model adı hiçbir depoya yazılmaz** (Claude'un
  çalışma kuralı): taslakta yer tutucu, gerçek ad Word birleştirmesinde depoya girmeyen yerel bilgi dosyasından (öğrenci
  no gibi) ya da Kaan elle yazar. Kaynaklar taslakta yazar-yıl anahtarıyla, numaralar en sonda betikle ilk geçiş sırasına
  göre. **Terimler:** doğru / kaçırılan / fazladan (TP / FN / FP); kesinlik (precision, PPV) = TP / (TP + FP); duyarlılık
  (recall) = TP / (TP + FN); F1 puanı; şansla beklenen eşleşme; düzeltilmiş duyarlılık; İngilizceleri ilk geçişte
  parantezde. **Doğruluk (accuracy) ölçü olarak kullanılmaz** (TN tanımsız, parça boyuna bağlı); "doğruluk" yalnız GPS konum
  doğruluğu ve başkalarının aktarılan sonuçları için. **"Hassasiyet" kullanılmaz** (ML'de precision, tıpta sensitivity,
  haritacılıkta tekrarlanabilirlik); bir cümleyle "Özoğlu (2024) kesinlik için hassasiyet terimini kullanmıştır". **Karar (19 Aralık): tezde "algoritmanın puanı" / "algoritmanın noktası"** (grafik ve haritalardaki
  "Claude" etiketleri tez sürümlerinde değişecek); şemadaki "zemin biraz sarsıntılı" yazısı kalıyor. **Word:** özel depoda
  `betikler/word_aktar.py` (pandoc + şablon; denklemler Word denklemi; şablon stillerine w:lineRule="auto" ekler,
  yoksa LibreOffice resimleri kırpıyor); şablon `Kaan_Usta_bitirme_tezi_sablonu.docx` oturum klasöründe (öğrenci no,
  depoya girmez; yoksa tez/sablon betikleriyle ve kapaklarla yeniden üretilir). Denetim için LibreOffice'e
  `libreoffice-math` gerekir (apt). Bölüm 2 Word / PDF kullanıcıya verildi (31 sayfa). Kütüphane e-postası gitti,
  Kaan özel depoya eklendi.
  **Tam metinler (19 Aralık, kullanıcı gönderdi; PDF'ler depoya konmaz):** not `research_notes/.../10_tam_metin_bil_
  nericell.md`, rapor düzeltildi. Bíl 2015: r = −0,94 11 kesitin ortanca DCI'sı ile 43 kişinin ortanca değerlendirmesi
  arasında (n = 11, tür yazmıyor); ölçer ön çatalda 20 Hz, GPS gidonda; sabit 15 km/sa (tezin başvuru hızıyla aynı,
  rastlantı), hız düzeltmesi yok. Nericell: ölçer telefon değil, harici WiTilt (310 Hz, iPAQ'a Bluetooth); eşik 5 km'lik
  sürüşte (44 olay) seçilip 30 km'lik ayrı sürüşte (101 olay) sınandı; < 25 km/sa kaçırma %29 / %37, yanlış alarm %8 /
  %14 (iyi yönlendirilmiş / yeniden yönlendirilmiş ölçer); FP paydası tümsek sayısı; slayttaki "35 km" fren sürüşü.
  **Gevşek eşleştirme (19 Aralık, kullanıcı "bir iki cümle ile anabiliriz"):** `analiz/gevsek_eslestirme.py` →
  `veri/test/gevsek_eslestirme_20261201-02.md` + `.csv`. Danışmana ilk giden %82 / %73,5 10 m'de birebir çıktı (82 / 18,
  bulunmuş işaret 72 / 26; 82'nin 13'ü başka geçişle; 13 işaret 28 noktayı doğru saydırıyor). Aynı kural rastgele
  noktalara %56,5 kesinlik / %54,9 duyarlılık veriyor (resmî kuralda 34,7 çift ≈ %35); şansın üstündeki pay gevşekte
  kesinlikte 25,5, duyarlılıkta 18,6 puan, resmîde 28,3 / 28,9 → yükseliş kuraldan. Tezde 3.3.2'de bir iki cümle
  (Gemini ve danışmandan söz edilmez; "geçiş sınırı ve bire bir koşulu olmadan eşleştirilseydi").
  **Bölüm 2 anlam denetimi (19 Aralık, kullanıcı istedi; ayrı ajan, salt okuma, 28 bulgu + 6 eksik):** düzeltmeler
  uygulandı (özel depo). Kullanıcının kararları: (1) tezde sürücünün rolü yazılır, isimsiz: "tezin yazarı değil, geliştirme
  çalışmasına katıldı, değerlendirme kararlarını onayladı; başvuru kaynağı ile kararları onaylayan aynı kişi"; (2) **yazar ve
  sürücü bütün sonuçları denetleyip onayladı, QGIS'teki karşılaştırma / harita işinin bir kısmını kendileri yaptı** → tezde
  özellikle yazılır, "denetim tamamen yapay zekâ ajanlarının" denmez; (3) **Gemini tezde hiç anılmaz** (yapay zekâ beyanında
  da). Önemli düzeltmeler: "kurallarını insanlar koymuştur" → model algoritmayı tasarlayıp ayarladı, insanlar sınamayı
  belirledi; eşik dosyası dondurmadan 13 dk önce ayrı commit (`7e1b32e`); konfor kural dosyalarında bazı sonuçlar önceden
  görülmüştü, iki yönlü p / blok karıştırma / ICC sonradan; sürücü dosyası mühürsüz, 17 gün sürücüde kaldı, sürücü tahminleri
  gördü (destek: 31 puanın `puanlama_yerel`'i test gecesinde, uygulama puan değişince yeniliyor); ON_KAYIT'taki "18 kesit"
  tezde düzeltilir; 10 m = ortalama hızlarda 2,1-3,5 sn gecikme; ISO çekincesi (gidon, 62,5 Hz); test gecesi ıslak,
  geliştirme yağışsız. Şekil 2.1: "dil modeline verilmedi", "Sürücü dosyaları depoya eklendi", "bir kısmının kuralları
  önceden yazıldı". "Danışman" sözcüğü CLAUDE.md'nin eski kısımlarında (ör. "danışmanla planlandı", oturtma kararı) bir
  yapay zekâ danışmanı için kullanılmış olabilir; tezde bu kararlar tez danışmanına mal edilmez.
  **Bölüm 2 taslak 2 (20 Aralık; kullanıcı Word'de 2.4'e kadar düzeltti):** anlatıcı tez yazarı (Kaan); "insanlar"
  yerine yapan söylenmez ya da "tarafımca" (Kaan), "sürücüyle birlikte tarafımızca", "danışmanımın önerisiyle"; etken
  birinci şahıs fiil yok; Kaan bütün kararlarda sürücüyle birlikteydi (kullanıcı). Cümle sonu -mıştır %48 → %25; "-dı" ve
  "-mektedir" yok; noktalı virgül, iki nokta, "ise", çıplak "(2.4.1)" göndermesi azaltıldı (YTÜ örnek tezi: -mektedir
  %41, -dır %19, birinci şahıs 0). Ayrı ajan denetiminden sonra: kod denetimi insana mal edilmez (insanlar sonuçları
  denetleyip onayladı), "dört temel karar" + öteki ayrıntılar dil modelinin önerisi, konfor ve test denetimlerini yapay zekâ
  ajanlarının yaptığı beyanda. Kurallar özel deponun CLAUDE.md'sinde. Word: `word_aktar.py --bilgi <yerel json>` model
  adını Word'de doldurur (depoda yer tutucu kalır). Word / PDF kullanıcıya verildi (33 sayfa).
  **ISO 2631-1 metni geldi ve okundu (22 Aralık; TSE nüshası YTÜ'ye lisanslı: PDF ve çizelgeleri depoya konmaz):** Wk
  ağırlığı, Ek A değişkenleri, a_w tanımı ve Ek C aralıkları betikle aynı. Tezde dikkat: standart **sınır değer koymaz** (Ek C
  bilgilendirici: toplu taşımada yaklaşık tepkiler, üç eksenli toplam a_v için; bizimki yalnız dikey a_w); ayakta duranda ölçüm yeri
  ayakların bastığı yüzey, uzuvlara doğrudan iletilen titreşim kapsam dışı. Ani tepeli sinyalde ek ölçü ister (tepe çarpanı
  > 9, MTVV / a_w > 1,5, VDV oranı > 1,75). **Ek ölçüler (22 Aralık,
  kullanıcı onayladı; sonradan eklendi, keşif):** `analiz/iso_ek_olculer.py` → `veri/test/iso_ek_olculer_20261201-02.md` + `.csv`: 31
  geçişin 30'u en az bir koşulu aşıyor (tepe çarpanı 7, MTVV 30, VDV 5 geçiş); üç eksenli a_v sokak başına 2,9-6,1 m/s²: 17
  kesitin hepsi yine > 2. `konfor_oneriler` raporuna not eklendi, sayıları aynı. Tezde 2.5.6 paragrafı yenilendi. A1 nüshası 2009 taslağı
  (DAmd 1), hesabı etkilemiyor; TSE kapağındaki "1985" yanlış, metin 1997 baskısı.
  **Bölüm 2 taslak 3 (22 Aralık, kullanıcının ikinci Word turu işlendi, Word / PDF verildi):** sokak adları **tabelalardaki
  gibi** (Rızapaşa, Gürbüztürk, Kilaptancı, Muratbey, Dr. Şakirpaşa, Hacı Hüssam, Hüseyinbey; OSM yazımı kullanılmaz); K19 =
  Leylek Sk. ve Tuğlacı Eminbey Sk., K29 = Dr. Şakirpaşa Sk. ve İlter Ertüzün Sk. "Filtre" (süzgeç değil), "sürücü işareti", |d| =
  dikey sarsıntının mutlak değeri. **K16 yanlışı:** Mühürdar Karakolu Sokağı, Mühürdar Caddesi'nin (K10) parçası DEĞİL;
  `ON_KAYIT.md`'de öyle yazılı (mühürlü, değiştirilmez), tezde düzeltildi; "aynı cadde" yalnız K17 için doğru, sayılar değişmez.
  Word'de boş çıkan şekil / çizelge listelerinin nedeni Türkçe Windows'un liste ayracıydı (`TOC \t "Şekil Yazısı,1"`); özel depodaki
  `betikler/listeler.py` SEQ alanlarıyla kurup sayfa numaralarını dolu yazıyor (kullanıcının Word'ünde henüz görülmedi).
  **Danışman görüşmesi (23 Aralık):** istekler özel deponun `YAPILACAKLAR.md`'sinde; Bölüm 2'ye henüz işlenmedi. Ses kaydı ve
  dökümü hiçbir depoya konmaz. Hedef: tez bir haftada bitecek.
  **Bölüm 2 taslak 5 (23 Aralık, özel depo):** yeni sıra (çalışma alanı ve sürüşler önce), 12 terim değişikliği (eğitim verisi, kod
  dondurma, test sonrası incelemeler …; liste özel deponun CLAUDE.md'sinde), sadeleştirme, yeni Şekil 2.1 (`tez_sekilleri.py`), iki
  kesit çizelgesi (sayılar `analiz/veri_ozeti.py`: artık başlangıç saati, sürülen yol ve toplam satırı da yazar). Tezde eğitim kesitleri E1-E8:
  25 Kasım K01 Derici Zeynel Sk., K02 Mahmutbaba Sk., K03 İrfan Bey Sk. (kullanıcı söyledi, GPS iziyle eşleşti), 28 Kasım K01, K02, K05, K07, K10.
  Test verisinde K11, E8 (Mühürdar Cd.) ile kesişir; K21'in başı E7'ye 12,6 m (kesişmez). Kod boşlukları silinen geçişler (`ON_KAYIT.md`).
  **Bölüm 2 haritaları (23 Aralık, kullanıcı planı onayladı):** `tez/haritalar/haritalar.py` (QGIS 4.2.3, başsız) →
  `tez/sekiller/sekil_2_2_calisma_alani.png` (eğitim / test sokakları iki renk, köşede İstanbul), `sekil_2_3_egitim.png` (A Moda,
  B Söğütlüçeşme; konum noktaları + 51 işaret), `sekil_2_4_test.png` (aynı biçim, 98 işaret); telefon fotoğrafı Şekil 2.5, karar kuralı
  `sekil_2_6_sinyal.png`. Kenarda WGS84 enlem / boylam, projeksiyon EPSG:5254, sayfa 15 cm. Sürülen sokakların adı kesit koduyla ve
  tabeladaki yazımla (altlıktaki OSM yazımı gizli). Proje (`tez_haritalari.qgz` + `.gpkg` + `iller.geojson`) kullanıcıya verildi, depoda
  yok; betikle yeniden üretilir. Dersler: aynı gpkg katmanı iki süzgeçle açılınca QGIS "unable to open database file" veriyor (ayrı katman
  yaz); aynı işlemde art arda dışa aktarımda altlık boş kalıyor (her harita ayrı işlem); yeniden açılan projede Arial için
  `addFontFamilyReplacement` gerekir. İl sınırları geoBoundaries (CC BY-SA 2.0), şekil yazısında anılır.
  **Bölüm 2 taslak 6 (23 Aralık, özel depo):** ayrı ajan denetiminden sonra düzeltildi; Word / PDF verildi. Karar: bütün tez metnini Claude
  yazar, Kaan düzenler, kullanıcı ve Kaan denetler. Bulgu: K11'de ilk GPS konumu 17. saniyede geldiği için ondan önceki bir sürücü
  işareti (11,3 s) ile bir Claude noktası (10,4 s) aynı ilk konuma konmuş, 0 m ile eşleşmiş (10 m'deki 63 doğrunun biri; başka günlerde
  örneği yok; sayılar değişmez, tezde 2.5.2'de yazılı). Bölüm 3'te Şekil 3.1: sürücü ve algoritma noktaları aynı sayfada iki harita.
  **Bölüm 3 planı ve şekilleri onaylandı (23 Aralık); bölümün tamamı taslak 1 olarak yazıldı (11 şekil, 5 çizelge; kullanıcı ve Kaan sonda okuyacak):** metin özel depoda
  `taslak/03_bulgular.md`, sayılarını `betikler/bolum3_sayilar.py` bu depodaki raporlardan yeniden hesaplayıp denetler. Şekiller: plan özel deponun `taslak/00_iskelet.md`'sinde
  (bugün 13 şekil, 7 çizelge; önce plandaki sonuçlar 3.1-3.3, sonra test sonrası incelemeler 3.4-3.5), şekil yazıları
  `taslak/03_sekil_yazilari.md`. Haritalar (Şekil 3.1 işaret / nokta, 3.2 karşılaştırma, 3.5 konfor) `tez/haritalar/haritalar.py --sekil 3_`;
  grafikler (3.3, 3.4, 3.6-3.13) `tez/sekiller/bolum3_sekilleri.py` (grafikenv; hesap yok, `analiz/` fonksiyonları + CSV'ler, bilinen
  sonuçlar çizimden önce denetlenir). Şekil 3.6 üç sade daire grafiğinin birleşimi: her çubuk bir önceki konum noktasından beri geçen
  süreyi özetlediği için yıldızlar yarım birim sağa, kendi çubuklarının üstüne alındı (eski grafiklerde yarım saniye solda duruyordu; değerler
  aynı); −5…+3 dışındaki noktalar (%12) çizilmedi. Konfor belirleyenleri grafiği yerine Çizelge 3.5. QGIS dersi: geçici sembolden
  `symbolLayer(0).clone()` çökertiyor, sembol değişkende tutulur. Kılavuz şekil / çizelge yazısını en az 9 punto ister; şekil içi yazılar
  sayfada ~7-8 punto (açık soru).
  **Bölüm 1 taslak 1 yazıldı (23 Aralık, özel depo `taslak/01_giris.md`), sırada Bölüm 4 (önce ana hat):** amaç 1, literatür 2 sayfa, 17
  kaynak, alt başlıksız (danışmanın uzunluk sınırı). Raporda olmayan yeni kaynaklar: Qiao ve diğerleri 2025 (10.1088/1361-6501/adb641,
  e-bisiklet, rastgele bölme), Shen ve diğerleri 2025 AutoIOT (10.1145/3680207.3723486: dil modelinin yazdığı sensör programları hazır veri
  kümelerinde), Ji ve diğerleri 2024 HARGPT. Bu yüzden boşluk cümlesi dar: "dil modelinin yazdığı **çukur tespiti** algoritmasını kurulduğu
  sokakların dışında sınayan çalışma bulunamadı"; dil modeliyle sensör algoritması yazdırmak yeni değil. Düzeltme: Wu 2020'deki 0,26
  duyarlılık yeni yollarda değil, bütün veriyle eğitilen modelin şehir içi yol verisinde denenmesinden; rapordaki "GPT-4 ivmeölçer
  sınıflarında başarısız" aktarımı (Hota) makalenin özetiyle uyuşmuyor, tezde kullanılmadı.
  **Bölüm 1-3 okundu ve düzeltildi (25-26 Aralık):** kullanıcı ve Kaan 19 yeri değiştirdi, 20 bulgu yazdı; plan onaylandı (özel depoda
  `taslak/duzeltme_plani_2026-12-25.md`) ve işlendi (Bölüm 1 taslak 2, Bölüm 2 taslak 7, Bölüm 3 taslak 2; 11 şekil, 7 çizelge). Yeni adlar:
  sürücü işareti, algoritma noktası, GPS noktası, düzeltilmiş sarsıntı ("konfor indeksi" değil); şekil ve haritaların yazıları da
  yenilendi. Ek analizler alt bölümü (3.2.4) kaldırıldı, 2.5.1'de iki cümle kaldı. `neden_kacirilan_fazladan` raporuna kaçırılanların iki türü
  eklendi (oran koşuluna takılan 19: tepe 43,8, taban 6,8; tepe koşuluna takılan 7: hız 6,5 km/sa). "Yolun iki yanı" açıklaması yanlış:
  sokaklar tek şeritli, sürücü ortadan ya da uygun yerden gider. Ayrı ajan denetimi (26 Aralık): sayı hatası yok, 15 anlam düzeltmesi;
  Bölüm 4'te de geçerli olanlar: çıkıştaki fazlalık sürücünün az basmasına "uyar" ("kaynaklanır" değil, p = 0,24); plandaki üç kesit (K11,
  K16, K17) birlikte çıkınca kappa 0,05, Spearman 0,06; en düşük düzeltilmiş sarsıntı K11'de (sürücü 3 vermiş); 27 fazladanda "sürücünün aynı
  darbeye ait basışı yok" ("yakında basmadı" değil, 2'sinde 10 m içinde işaret var); Şekil 3.7 (c) tipik değil. Yeni Word (v2) kullanıcıda,
  Word'de kontrol ediliyor. **Bölüm 4 taslak 1 yazıldı (26 Aralık, özel depo `taslak/04_sonuclar_oneriler.md`, 4 sayfa; kullanıcı ana hattı ve
  hız paragrafını onayladı, "başla" dedi).** Ana mesaj başarıyı açık söyler; literatür oranlarının nasıl yükseldiği kendi verimizle, kimseyi suçlamadan;
  algoritma tek geliştirme turunda kuruldu, yeni sürüm etkili olabilir. **Basit eşik kıyası (26 Aralık, keşif; kurallar önce, commit `0d7e9d0`):**
  `analiz/basit_esik.py` → `veri/test/basit_esik_20261201-02.md` + `.csv`, `degerlendirme_kurali_20261201-02.csv`; tezde 3.4.4
  (Şekil 3.10) ve 3.4.5 (Şekil 3.11), konfor şekilleri 3.12-3.13 oldu (hepsi `bolum3_sekilleri.py`). Eğitimden seçilen 36 m/s²: testte 79 / 19 / 115, F1 %54,1;
  algoritma %63,6; fark 9,5 puan (%95 2,2-16,6). Aynı 63 işaret için basit eşik 57, algoritma 37 fazladan. Aynı algoritma eğitim verisinde ve gevşek
  eşleştirmeyle %88,7 / %98,0 görünürdü; 1 sn'lik pencerede hiç nokta koymayan kuralın doğruluğu %91,3, algoritmanınki %88,0; 4 sn'lik
  pencerede sıra tersine döner (%69,5 / %73,2), tezde ikisi de yazılı. Bağımsız denetimden sonra rapora eklendi: fark 40-46 m/s² eşiklerinde kesin değil (44'te 4,3 puan,
  %95 −6,0 / 14,9). Bölüm 4.4'ün önerileri testte denendi (yalnız cümleyi doğru yazmak için, yeni sürümün ayarında KULLANILMAZ): oran koşulu 7,0-5,5'e
  gevşetilince F1 %63,9-58,5, taban yalnız hareketli saniyelerden alınınca %59,8 → önerilmedi, yerine ön ve arka tekerlek ölçütü (Zang 2018). Sürücünün kendi
  tekrarı kıyası çıktı. **"Araç yavaş" açıklaması zayıf (kullanıcı sordu):** tepe koşuluna takılan 7 işaretin 4'ü < 7 km/sa; 5'i kalkıştan sonraki ilk 2,5
  sn'de, 1'i durmadan önce; 7 km/sa'in altında 10 işaretin 3'ü, üstünde 88'in 60'ı bulundu. Sonra (kullanıcı: "yavaş geçersem ivme de düşük"): `analiz/hiz_darbe.py` →
  `veri/test/hiz_darbe_20261201-02.md` + `.csv`: 98 işarette hız - darbe Spearman 0,55 (kesit farkı çıkınca 0,46; en yavaş / en hızlı üçte bir 35,8 / 48,5 m/s²), aynı yerden iki
  kat hızlı geçişte %31 sert (%12-59); 7 işaretin 5'i eşiğe 3 m/s²'den yakın, ters yönde geçilen 6 yerin 3'ünde darbe yine zayıf → hız "olası nedenlerden biri", ilişkinin
  veriden geldiği yazılır (tezde 3.4.2). **v4 (26 Aralık):** kullanıcı v3'ü okudu, 9 düzeltmesi işlendi; güven aralığı 2.5.6'da açıklandı
  (bootstrap, Efron 1979; üç aralık da 10.000 tekrar, birim kesit); 28 kaynak. **v5:** kullanıcı aralığın uygun olup olmadığını sordu; üç yolla daha
  sınandı (bir kesit çıkarma 7,7-11,1, jackknife 1,6-17,4, yer değiştirme p 0,030; `basit_esik` raporunda), tezde "benzer başka sokaklar … yaklaşık" (kesitler kurayla seçilmedi).
  **v6 (26 Aralık), sadeleştirme:** kullanıcı istatistik araçlarının çok yinelendiğini ve sonucun dil modelini değil sınamayı öne çıkardığını söyledi; dengeli plan
  (özel depoda `taslak/sadelestirme_plani_2026-12-26.md`) onaylandı ve işlendi. Bölüm 4'ün sırası: 4.1 Büyük Dil Modelinin Geliştirdiği Algoritma, 4.2 Çukur Tespiti,
  4.3 Konfor Puanı, 4.4 Öneriler; Çizelge 2.7 ve 3.7 çıktı, 3.4.4 "Oran Koşulunun Katkısı" oldu; 64 sayfa.
  **v7 (26 Aralık), ön sayfalar:** özet / abstract, simge ve kısaltma listeleri, önsöz taslağı eklendi (özel depoda `taslak/00_ozet.md`, `00_listeler.md`), "mikromobilite"
  1.1'de açıklandı.
  **v8 (26 Aralık):** kullanıcı ve Kaan v7'yi topluca okudu (22 düzeltme, üç kalın cümle, önsözdeki adlar; adlar depoya yazılmaz), taslağa işlendi. İstekleri: Şekil 2.1'e
  "Uygulamanın geliştirilmesi" kutusu (`tez_sekilleri.py`, aynı en-boy oranı). **v9:** özette sonuç sözle ("yaklaşık üçte ikisi"; yüzdeler denenip çıkarıldı, danışman öz sonuç istiyor). v8-v9 kullanıcının Word
  dosyası üzerinde yerinde düzeltildi; bundan sonra da öyle, taslak aynı anda güncellenir. **v10 (26 Aralık):** Şekil 2.5'e telefonun fotoğrafı kondu (kullanıcı dokuz fotoğraftan seçti;
  dosya özel depoda), tezde boş yer kalmadı, 64 sayfa.
  **Bitirme sunumu v1 (26 Aralık):** değerlendirme ölçütleri (kullanıcı gönderdi): hazırlık ve organizasyon, sayfa sayısı 10 ± 5, süre 10 ± 5 dakika, net konu ve amaç, ikna edici cevaplar.
  11 slayt + 4 yedek PowerPoint, konuşma metni notlarda (~1050 sözcük, 10 dakika), ayrı "Sunum notları" Word'ü (süre planı, 32 olası soru ve cevabı). Kaynaklar, betikler ve kararlar özel depoda
  `sunum/` (`plan.md`). Kaan düzeltip geri gönderirse kendi dosyası üzerinde düzeltilir. **v3 (26 Aralık):** kullanıcı ve Kaan v1'i PowerPoint'te düzeltti; asıl dosya artık o, yerinde
  düzeltilir (`sunum/yerinde.py`). "Sunum notları" Word'ü 3 sayfaya indi (kullanıcı: uzun, düz okunan metin istemiyor; maddeler ve kısa cevaplar). **v4 (26 Aralık):** yedek slaytlar (12-15) gösteride
  gizli; eşleştirme kuralının ne zaman belirlendiği sunumda hiç geçmez (kullanıcı; tezde yazılı, değişmez).
  **v5 (26 Aralık):** kapağa Kaan'ın logosu eklendi (kullanıcı); PowerPoint'te konuşma notu yok (dosya önceden danışmana gidiyor), konuşma metni bastırılıp okunmak üzere Word'de.
  **Tez başlığı (kullanıcı seçti, 19 Aralık):** "MİKROMOBİLİTE SÜRÜŞLERİNDE ÇUKUR TESPİTİ VE KONFOR PUANLAMASI İÇİN BÜYÜK
  DİL MODELİYLE GELİŞTİRİLEN ALGORİTMANIN DEĞERLENDİRİLMESİ"; kapakta yıl 2026. "LLM algoritması" denmez: algoritma kurala
  dayalı, sabit koddur; Claude (büyük dil modeli) tasarladı, yazdı, geliştirme verisiyle ayarladı (model adı Materyal ve
  Yöntem'de). **Word şablonu üretildi** (kullanıcı "Yalnız Word şablonu" dedi): resmî Harita Müh. Bölümü ön / arka kapağı
  (kullanıcı yükledi; "HARİTA MÜHENDİSLİĞİ BÖLÜMÜ" kapak resminde gömülü), kılavuz biçimleri, 15 sayfa; betikler
  `tez/sablon/` (README), üretilen docx depoda değil (öğrenci numarası). Doğrulayıcı geçti, LibreOffice'te çizildi;
  Word'de açılmadı; içindekiler / şekil / çizelge listeleri Word alanı (açılışta güncelleme sorar).
- **Uygulama:** 2.1 (pubspec `2.1.0+6`), telefonda kurulu ve kullanılan derleme **43** (27 Kasım). O günden beri `lib/` /
  `android/` değişmedi; yeni APK yok.
- **Algoritma 1.0 donmuş** (commit `a1b3b50`, 30 Kasım). Eşik 10 m, basış gecikmesi payı yok, oturtma yok, raporda şans düzeyi.
  Ayrıntı: "Tez tasarımı" altındaki "Algoritma 1.0" paragrafı ve `algoritma/README.md`.
- **Geliştirme verisi:** `veri/gelistirme/20261125` (deneme) + `20261128` (Moda, 5 sokak × 3 geçiş). Raporlar depoda:
  `veri/gelistirme/ayar_raporu.md`, `karsilastirma_raporu.md`.
- **İlk test gecesi (1-2 Aralık):** `veri/test/20261201` + `20261202` (31 geçiş, 17 kesit K11-K31; K14 ve K28 aynı caddenin iki parçası; `ON_KAYIT.md`'deki "18" yanlış). Ham + Claude dosyaları ve
  `veri/test/ON_KAYIT.md` (önceden bildirilen ek analizler) GitHub'da mühürlü (commit `cceb8e8`, 1 Aralık 21:31 UTC).
  Claude'un analizi `veri/test/claude_analizi_20261201-02.md`; gösterim dosyaları `veri/test/birlesik/` (`_claude_birlesik`:
  yalnız Claude katmanları; `_birlesik`: + güzergâh / GPS). Tam ham birleşik (22 MB) yalnız sohbette verildi
  (`python3 algoritma/birlestir.py <çıktı> <ham1> <ham2> --sensor`).
- **18 Aralık (insan dosyaları ve karşılaştırma):** insan dosyaları geldi (zip: iki `_insan.gpkg` + QGIS projesi + ham / Claude; ham ve birleşik
  Claude depodakiyle bayt bayt aynı). Denetlendi (karşılaştırma yapılmadan): 79 + 19 = 98 işaret, hepsi `kumanda`, konumsuz yok,
  konum kuralına en büyük fark 0,4 mm, 31/31 geçiş puanlı. **Kullanıcı: Gemini işleri yok sayılır; karşılaştırmayı kullanıcı ve
  arkadaşı QGIS'te yapacak, Claude kendi karşılaştırmasını (`karsilastir.py`) EN SON yapar** (o zamana kadar test sonucu
  hesaplanmaz, söylenmez). Rehber: "Kaan Usta – QGIS'te karşılaştırma rehberi" (Claude Docs)
  https://claude.ai/artifact/FWX3wtQYYXqgKbH6dkpXvF: EPSG:5254'e çevir, `isaret_no` / `nokta_no` = `@row_number`,
  Join attributes by nearest (k 20, 15 m, önek `c_`), `"kayit_no" = "c_kayit_no"`, `distance` <= 10, kesin çiftler
  (`count(..., group_by)` = 1), çakışmalar elle (önce en çok çift, sonra en küçük toplam), 5 / 15 m baştan, puan
  Join by field value, ek analizler; önce geliştirme verisinde prova (beklenen 35 / 42 / 42; mantık programla denendi, aynı).
  Ek analiz B'nin tanımı rehberde: geliştirme `kayitlar` çizgileri (25 + 28 Kasım), 15 m tampon, içindeki noktalar çıkarılır,
  etkilenen geçişlerde yeniden eşleştirme; betik yazılınca AYNI tanım kullanılır. **İnsan dosyaları depoda** (kullanıcı
  istedi; yalnız iki dosya, ayrı commit `78ffb61`, 18 Aralık 12:38 UTC; Claude dosyaları `cceb8e8`, esik.json `7e1b32e` önce:
  sıra doğru). EN SON (kullanıcı QGIS'i bitirince): `karsilastir.py veri/test`, iki ek analiz, QGIS sonucuyla karşılaştırma,
  birleşik dosyayı insan + karşılaştırma katmanlarıyla yeniden üret.
  **Hocanın isteği (18 Aralık, kullanıcı iletti):** "doğru eşlenenlerin 10 m buffer içindeki GPS noktalarının grafikteki
  dağılımı ile yanlış eşlenenlerinkini karşılaştır" (önceki görüşmede: her GPS noktasının ivmesi yazılı yakın planlar).
  Rehberde Adım 10 (keşif amaçlı, ön kayıtta yok): merkez doğru / fazladanda Claude noktası, kaçırılanda işaret; yalnız aynı
  geçişin GPS noktaları (Join attributes by location, one-to-many, `"kayit_no" = "o_kayit_no"`); grafiklerde olay başına
  özet (Aggregate), havuzlanmış nokta değil; `zaman_farki` saçılımı; Atlas yakın planları, etiket çakışması "Allow overlaps
  without penalty" (ivmesi yazmayan noktaların nedeni). Üç seçimin hocayla teyidi kullanıcıya bırakıldı.
  **Prova (18 Aralık):** kullanıcı Adım 1'i yaptı (insan_5254 / claude_5254 dosyaları doğru), çakışmada takıldı; rehberde
  çakışma adımı sadeleşti (yalnız `"secildi" = 0`, `yerel_saat`'e göre tek tık sıralama, grup: üstte geçen numara; seçim:
  önce grupta tek satırda geçen numaralı satırların en kısası, yoksa en kısa, kullanılanları düş, tekrarla; bu kural
  geliştirmenin 31 grubunda (3 + 13 + 15) kesin en iyi çözümle aynı). Kullanıcının isteğiyle Claude Adım 2-4'ü QGIS 4.2.3 işleme
  araçlarıyla yaptı (`gelistirme_prova_adim4.zip`; geçici katmanlar aynı adlı gpkg dosyalarıyla değiştirildi, `fid` atıldı,
  ek alan `cakisma_grubu`): 165 aday, 70 aynı geçiş, 60 satır 10 m, 13 grup, D = 42; 42 çiftin hepsi `karsilastir.py`
  geliştirme eşleşmeleriyle aynı. Sonra kullanıcı provanın TAMAMINI istedi: Claude Adım 5-8'i de QGIS 4.2.3'te rehberdeki araç
  ve ifadelerle yaptı (`gelistirme_prova_tam.zip`; betik oturum klasöründeydi: işleme araçları + rehber ifadeleri
  `QgsExpression` ile hesaplatıldı, yani ifadeler 4.2.3'te çalışıyor). Sonuç: 5 m 35 / 16 / 27, 10 m ve 15 m 42 / 9 / 20
  (duyarlılık %82,4, kesinlik %67,7, F1 %74,3), çiftler her eşikte programla birebir; puan 19 geçiş, tam 10, ±1 19, ortalama
  mutlak fark 0,47. Proje düzeni: gruplar Özet tabloları (`ozet.gpkg`: ozet_esik, ozet_puan) / Adım 5-6 sonuç 10 m (açık;
  `sonuc_10m.gpkg`: dogru daire, cizgi, kacirilan üçgen, fazladan yıldız) / Adım 7 sonuç 5 m ve 15 m / Adım 8 puan
  (`puan.gpkg`) / Adım 1-4 (15 m seçim alanları `ayni_gecis_15m`'e eklendi, `aday_5m` yeni) / İNSAN / CLAUDE. Kullanıcı ve
  arkadaşı bunu kontrol edecek; test (1-2 Aralık) karşılaştırmasını kendileri QGIS'te yapacak, Claude'unki en son.
  **Kör denetim (18 Aralık, kullanıcı istedi; ayrı ajan, salt okuma, test eşleştirmesi yasak):** bu oturumun
  26 iddiasından 25'i doğrulandı. Yanlış çıkan: çakışma grup sayısı 32 değil 31. Claude'un grup numaralama kodu, iki önceki
  grubu birbirine bağlayan satırda grupları birleştirmiyordu (birleşim-bul gerekir); bu yüzden 15 m'de `20261125_030223`
  kaydındaki 5 satırlık grup ikiye bölünmüştü. Seçim ve sonuçlar etkilenmedi (42 çift programla aynı). Paketteki
  `ayni_gecis_15m.cakisma_grubu` QGIS ile düzeltildi, zip yeniden gönderildi; rehberde 32 → 31, mesafe farkı 2,4 → 2,5 cm.
  Küçük notlar: Gemini yönteminin şans düzeyinde 15 m kesinliği %67 (duyarlılık %70); TM30 / haversine farkı aynı geçiş
  adaylarında 2,45 cm, bütün adaylarda 3,67 cm.
  QGIS projesi ("1-2 aralık projesi.qgz", göreli yollar; depoya konmaz): KRS 4326, gruplar HAM VERİ (tam ham birleşik) /
  İNSAN / CLAUDE, altlık VersaTiles Graybeard; stiller değişmiş (insan pembe nokta, Claude siyah-kırmızı gölgeli); 2 Aralık
  `insan_puanlar` sınıfları bozuk (1-1, 1-3, 3-3 …: 1 Aralık'la renkler tutmuyor; kullanıcıya söylendi).
- **TEST KARŞILAŞTIRMASI YAPILDI (18 Aralık, kullanıcı istedi: "test verisinin karşılaştırmasını da QGIS'te yapıp gönder,
  provadaki adımlarla"):** QGIS 4.2.3'te rehberin Adım 1-9'u (`test_karsilastirma.zip`; kullanıcının projesi, 2 Aralık puan
  stili düzeltilmiş; proje KRS 5254'e alındı; HAM VERİ / İNSAN / CLAUDE grupları kapalı bırakıldı). İşaret 98, Claude 100;
  aday 158, aynı geçiş 94 (64 başka geçiş / sokak). Sonuç (doğru / kaçırılan / fazladan, duyarlılık, kesinlik):
  **10 m 63 / 35 / 37, %64,3, %63,0** (F1 %63,6); 5 m 58 / 40 / 42 (%59,2 / %58,0); 15 m 66 / 32 / 34 (%67,3 / %66,0).
  Seçilen çiftler üç eşikte de `karsilastir.eslestir` (haversine + Macar) ile birebir aynı (QGIS seçimi grup içinde programın
  `_macar`'ıyla yapıldı). Puan: 31 geçiş, tam uyum 10, ±1 29, ortalama mutlak fark 0,74. Ön kayıt 9A (K11/K16/K17 hariç):
  10 m 53 doğru / 87 işaret / 86 Claude (%60,9 / %61,6); puan 27 geçiş, tam 8, ±1 26, 0,74. 9B: geliştirme izine 15 m içinde
  hiç işaret ya da Claude noktası yok (en yakın 52 m / 22 m; bağımsız hesapla doğrulandı; K11 ve K21 gidişin GPS noktalarının
  ~%20'si bölgede ama o kısımlarda nokta yok) → ana sonuçla aynı. Adım 10 (hocanın isteği) yapılmadı: üç seçim hocayla
  teyit edilmedi. Şans düzeyi henüz hesaplanmadı (yalnız programda; geliştirmede 10 m'de %46). Rehberdeki basit çakışma
  kuralı testte 15 m'de iki grupta çift sayısını doğru ama toplamı büyük buldu (kare grup; tek geçen numarası uzun satırda
  olan grup) → rehbere 4. basamak eklendi (≥ 4 satırlı grupta aynı sayıda çift veren seçenekleri karşılaştır). İşlem aracı
  alan hesaplayıcısında `@row_number` 0'dan başlar (öznitelik tablosundakinde 1) → rehbere not. Gemini'nin hocaya giden
  %82 / %73,5'i yerine kararlaştırılan yöntemle %63 / %64 (kullanıcıya söylendi).
  **Resmî rapor çalıştırıldı (18 Aralık, kullanıcı "Raporu çalıştır" dedi; commit `23f5ef2`):** `karsilastir.py` dondurmadan
  beri değişmedi, donmuş kod farkı boş, 50 sınama + `ayar.py --denetle` geçti, depo `--unshallow` edildi, bekçiler geçti.
  `veri/test/karsilastirma_raporu.md` + gün klasörlerinde `_karsilastirma.gpkg`. Sayılar QGIS ile aynı. **Şans düzeyi:**
  10 m'de beklenen 34,7 (%35), düzeltilmiş duyarlılık %45, p 0,001; 5 m %21 / %48; 15 m %46 / %40. Basış − darbe ortanca
  0,59 sn (%68 ≤ 0,83 sn; uzun kuyruk, %90 4,9 sn). Ek analizler `veri/test/ek_analizler_20261201-02.md` (A programla da
  aynı). `veri/test/birlesik/..._birlesik.gpkg` sürücü + karşılaştırma katmanlarıyla yeniden üretildi (QGIS 4.2.3'te açıldı).
  Geliştirmeyle kıyas (iyimser, ayar verisi): duyarlılık %82 → %64, kesinlik %68 → %63, puan tam uyum %53 → %32.
  Açık kalan: hocaya giden Gemini sayılarının düzeltilmesi.
  **10 m daire grafikleri (18 Aralık; rehberin Adım 10'u yerine, kullanıcıyla netleştirildi; commit `bce90a4`):**
  `analiz/tampon_grafikleri.py` → `veri/test/grafikler/tampon_10m_{1_dogru,2_kacirilan,3_fazladan}.png` + `tampon_10m_veri.csv`.
  Kararlar (kullanıcı): üç grafik (doğru 63 işaret, kaçırılan 35 işaret, fazladan 37 Claude noktası; "yanlış" = kaçırılan);
  daire doğru / kaçırılanda sürücü işaretinin, fazladanda Claude noktasının çevresinde, yalnız aynı geçiş; dikey eksen
  `dikey_tepe`, yatay eksen GPS sırası (0 = olay anından sonraki ilk GPS noktası); ham sinyal YOK; her dairenin noktaları
  ince çizgi + sıra başına kutu grafiği; sürücü işaretleri üst kenarda (yalnız yer), Claude noktaları kendi `tepe_ms2`
  yüksekliğinde yıldız; 30 m/s² kesikli çizgi; üç grafikte ortak eksen (sıra −12..+9, 0-90 m/s²); grafiklerde "olay"
  kelimesi yok (işaret / Claude noktası). QGIS projesine konmadı; harita yakın planları şimdilik istenmiyor.
  Sistem matplotlib'i bu oturumda bozuktu (apt QGIS kurulumundan sonra); oturum klasöründe venv + `pip install matplotlib`.
  **Beş kesit profili (18 Aralık, hocanın ikinci isteği):** `analiz/kesit_profil.py` →
  `veri/test/grafikler/kesit_profil_K17_K21_K24_K28_K29.png`. Kesitler kurala göre (sonuçlara bakmadan; kullanıcı onayladı):
  iki geçişli, sürücünün gidiş puanının her değerinden (1-4) en uzun gidişli kesit + kalanların en uzunu → K29 (1), K24 (2),
  K28 (3), K17 (4; ek analiz A'da dışlanan ama tek puan-4 sokak), K21 (1). Kullanıcı kararları: beş sokak TEK grafikte üst
  üste, yalnız gidiş geçişi, yatay eksen geçişin başından GPS sırası (ilk nokta 1), dikey `dikey_tepe`; sürücü işaretleri
  üst şeritte kesit satırlarında (dolu = doğru, boş = kaçırılan), Claude noktaları tepe ivmesinde (dolu = doğru, boş =
  fazladan), renk = kesit (dataviz başvuru paletinin ilk 5 yuvası), 30 m/s² çizgisi. Önceki üç grafik kalıyor.
  Aynı beş kesitin gidiş geçişleri için ilk üç grafik de yeniden çizildi (`tampon_grafikleri.py --kesit K17 K21 K24 K28 K29
  --yon gidis` → `tampon_10m_K17_K21_K24_K28_K29_gidis_{1_dogru,2_kacirilan,3_fazladan}.png` + `_veri.csv`): doğru 12 işaret,
  kaçırılan 7, fazladan 4 Claude noktası; eksenler bütün test grafikleriyle aynı, renk = kesit (profil grafiğiyle aynı).
  Bütün-veri grafikleri değişmedi (yeniden üretip piksel piksel aynı olduğu denetlendi).
  **Sadeleştirme (18 Aralık, hocanın elle çizimi üzerine):** hoca TP'de tek yerde kümelenen tepe, FP / FN'de yayılmış
  zikzak çizdi (yorum: hata, darbenin zeminden ayırt edilebilirliğiyle açıklanıyor). Kullanıcı kararları: üçgenler,
  kutu / bıyık ve tek tek dairelerin mavi çizgi / noktaları çıktı; her sırada sıfırdan ortancaya saydam yeşil çubuk;
  0'ın üstünde "Sürücü bu saniyede bastı" (fazladanda "Claude noktası bu saniyede"); yıldız yalnız dairenin işaretiyle
  eşleşen Claude noktası (turuncu; doğru 63; fazladanda dairenin merkezi, 37, kullanıcı istedi; kaçırılanda yok; yıldız yüksekliği içinde olduğu
  GPS noktasının değeriyle aynı, en çok 0,4 m/s² fark). `tampon_grafikleri.py --sade` →
  `tampon_10m_{1_dogru,2_kacirilan,3_fazladan}_sade.png`. Eski grafikler bayt bayt aynı. Beş kesit sürümü yok (`--sade`
  `--kesit` ile reddedilir: yeşil çubuk kesit renkleriyle karışır).
  **Karşılaştırma grafiği (18 Aralık, kullanıcı "önerini çiz"):** `tampon_grafikleri.py --karsilastirma` →
  `tampon_10m_karsilastirma.png` + `_ortanca.csv`: üç grubun sıra başına ortancası tek grafikte üç çizgi (doğru mavi
  daire, kaçırılan turuncu üçgen, fazladan yeşil yıldız; y 0-50, x −10..+4; keşif, ön kayıtta yok). Ortanca −2 / −1 / 0 /
  +1: doğru 22,5 / 37,1 / 38,1 / 28,2; kaçırılan 28,1 / 33,3 / 34,1 / 29,3; fazladan 23,1 / 24,0 / 38,2 / 28,0.
  Fazladanın sivriliği kısmen tanımdan (merkez darbe anı, doğru / kaçırılanda basış). Önerilip çizilmeyen: kaçırılanlara
  üçgen (basış saniyesi ile öncekinin büyüğü; 35'in 27'si ≥ 30), "Claude neden kaçırdı" incelemesi, tepe belirginliği.
  Kullanıcı: bu grafikte olay noktaları sıradan GPS noktalarından ayrılmıyor → **hizalı sürüm** (`--karsilastirma
  --hizali` → `tampon_10m_karsilastirma_hizali.png` + `_ortanca.csv`): her daire kendi olay noktasına göre kaydırıldı
  (doğru / fazladanda dairenin Claude noktasının içinde olduğu GPS noktası, kaçırılanda basış saniyesi ile öncekinin
  daha serti; 0'da yalnız olay noktaları; 0 sütunu gri bant). Ortanca −1 / 0 / +1: doğru 29,3 / 46,2 / 29,8; kaçırılan
  30,6 / 38,0 / 30,0; fazladan 24,0 / 38,2 / 28,0; sıradan noktalar 20,5 / 22,8 / 20,5. Doğruda 1 dairede olay noktası
  10 m dışında (0'da 62). İlk karşılaştırma grafiği aynı kaldı.
  **Sürücünün açıklaması (18 Aralık, Paint çizimi):** kaçırılan = geniş, yumuşak çökük (vücut aşağı iner, sürücü basar;
  ani tepe yok, algoritma bulmaz); fazladan = dar, keskin çatlak (ani tepe, algoritma bulur; vücut etkilenmez, sürücü
  basmaz). Şema: `analiz/sema_kacirilan_fazladan.py` → `veri/test/grafikler/sema_kacirilan_fazladan.png` (ölçüm değil).
  Kullanıcının düzeltmesi: kaçırılanda eşik aşılabilir, fark değişimin yavaşlığında (tepe çevresinden belirgin
  ayrılmaz, yani algoritmanın ikinci koşulu); fazladanda değişim dramatik değil (tepe ~35, eşiği az aşar), zemin biraz
  sarsıntılı. Şema buna göre yeniden çizildi. "Claude neden kaçırdı" incelemesi (her kaçırılanda hangi koşulda
  takıldı: tepe < 30, taban oranı < 7,5, 10 m dışı, başka işaretle eşleşme) önerildi; sonra kullanıcı istedi.
  **Neden incelemesi (18 Aralık, keşif):** `analiz/neden_kacirilan_fazladan.py` → `veri/test/neden_kacirilan_fazladan_
  20261201-02.md` + `.csv`. Algoritma ham dosyadan yeniden çalıştırıldı, 100 noktanın hepsi Claude dosyasıyla aynı.
  Pencereler önceden: hissedilen darbe basıştan −2 / +0,5 sn; aynı darbe Claude − basış −5 / +1 sn. Kaçırılan 35: A 3
  (aynı darbe, 11-16 m, sürücü ~4 sn geç bastı), B 5 (yakındaki Claude noktası başka işarete), C1 7 (tepe < 30), **C2 19
  (tepe ≥ 30 ama tepe / zemin < 7,5)**, C3 1 (hız). Fazladan 37: A 3 (aynı üç çift), B 7 (tek basış başka noktaya),
  C2 27 (sürücü basmadı; "uçta 0" YANLIŞ tanımdı, 19 Aralık'ta düzeltildi: C1 uçta 10, C2 ortada 17). Fazladan − doğru (döngüsel değil): tepe −8,1 m/s² (p 0,006), yavaş
  bileşen (0,25 sn ortalama, ±1 sn) −1,0 (p < 0,001), zemin −0,4 (p 0,32), oran, hız farksız. Kaçırılan − doğru: yavaş
  bileşen −0,4 (p 0,09), hız farksız. Yorum: fazladan = daha küçük ve gövdeyi daha az oynatan darbe (açıklamaya uyar),
  "zemin biraz sarsıntılı" desteklenmedi; kaçırılanın çoğu tepe / zemin koşulunda takıldı (zemin 6,2 / 4,6), ama "yavaş
  çökük" yavaş bileşenle gösterilemedi; ~1/4'ü eşleştirme kaynaklı (A + B).
  **DÜZELTME (kullanıcı sordu):** o "yavaş bileşen" (0,25 sn ortalama, ±1 sn) darbenin boyunu izliyordu (tepe ile
  Spearman 0,70) → geri çekildi, rapordan çıkarıldı; "fazladan gövdeyi daha az oynatıyor" geçersiz (yalnız "daha küçük
  darbe" kalır). **Yavaş hareket sınaması** (kullanıcının tanımı: 1-2 sn'de yavaşça inip çıkan çökük / tümsek):
  `analiz/yavas_hareket.py` → `veri/test/yavas_hareket_20261201-02.md` + `.csv` + `grafikler/yavas_hareket_ornekler.png`.
  0,2 sn kayan ortanca + 0,2 sn ortalama (kısa darbeler silinir), pencere başvuru −3 / +1 sn (fazladanda Claude + 0,6 sn),
  yavaş ivme tepe-tepe, aynı geçişin 0,5 sn adımlı pencerelerine göre yüzdelik dilim. İlk tasarım (çift entegrasyonla
  cm) yapay sinyalde gürültüye 6 cm verdiği için veriye bakılmadan bırakıldı. Güç denemesi: gerçek sokak gürültüsüne
  eklenen 5 cm / 1 sn yapay çökük ortanca 53. yüzdelik (sıradan 50) → ölçü bu hareketi ayırt edemiyor; ölçü yine tepe
  ile Spearman 0,61. Sonuç: "yavaş çökük" bu veriyle ne doğrulandı ne çürütüldü (fizik: 5 cm / 1 sn çökük ~1 m/s²,
  telefonun yavaş dalgalanması ~4,5 m/s² tepe-tepe). Şemadaki kaçırılan grafiği fiziksel olarak tam doğru değil (yavaş
  tümsek 30'a çıkamaz); kullanıcıya söylendi, düzeltilmedi.
  **Hocaya sayfa (18 Aralık, kullanıcı "sayfada topla"):** Claude Docs "Kaan Usta – 10 m daire grafikleri ve hata
  nedenleri" https://claude.ai/artifact/SqpxQT2iuSkc5EXj9KBF9R (sonuç tablosu + şans düzeyi + Gemini sayılarının yerine
  geçtiği notu, okunuş, kabul edilen dört grafik, neden incelemesi tabloları, sınırlar, GitHub bağlantıları). Karşılaştırma
  grafikleri sayfada yok (kullanıcı: şimdilik gerek yok; depoda duruyor). Yavaş bileşen düzeltmesinden sonra sayfa
  güncellendi: "gövdeyi daha az oynatan" cümleleri çıktı, "Yavaş inip çıkma" alt bölümü + `yavas_hareket_ornekler.png`.
  **Kabul edilen grafikler (18 Aralık, kullanıcı dördünü geri gönderdi):** `tampon_10m_1_dogru_sade.png`,
  `tampon_10m_2_kacirilan_sade.png`, `tampon_10m_3_fazladan_sade.png`, `sema_kacirilan_fazladan.png`. İki karşılaştırma
  grafiği (`tampon_10m_karsilastirma.png`, `_hizali.png`) bu listede yok; depoda duruyor.
  Veriyle sınanmadı: kaçırılanların yalnız 8 / 35'inde basış saniyesi ve öncesinde ≥ 30 tepe yok (açıklamaya uyan);
  27'sinde ≥ 30 tepe var ama 10 m içinde Claude noktası yok (başka neden: taban oranı, 10 m dışı, başka işaretle eşleşme).
  **İkinci kör denetim (18 Aralık, kullanıcı istedi; ayrı ajan, salt okuma):** test karşılaştırmasının 19 iddiasının 19'u
  doğrulandı. Ajan eşleştirmeyi kendi kesin çözücüsüyle gün dosyalarından yeniden hesapladı (`_macar`'dan bağımsız), sayılar,
  9A / 9B, puan, proje (41 / 41 katman, stiller korunmuş), rehber ve commit tutarlı.
- **19 Aralık:** şema üç satıra ayrıldı (kullanıcı istedi): kaçırılan 1 geniş, yumuşak çökük (sarsıntı yavaş, tepe
  30'un altında), kaçırılan 2 sarsıntılı yolda küçük çukur (taş darbeleri 12-20, çukur ~37: eşiği aşar ama zeminin
  7,5 katına ulaşmaz), fazladan aynı. Dipnot veriyle sınamayı özetler (19 / 35 C2, 7 / 35 tepe < 30, 1. satır
  sınanamadı). Hocaya sayfadaki şema ve "Sürücünün açıklaması" paragrafı bu üç satırlı hâle çevrildi (kullanıcı
  "Sayfayı güncelle"); sınama bölümünde 1. / 2. satıra atıf var. Fazladandaki "zemin biraz sarsıntılı" yazısı veriyle
  desteklenmedi; kaldırılması önerildi, cevap yok.
  **Gemini'nin 9 grafiği yeniden çizildi (19 Aralık; önce plan + kör denetim, sonra kod, aşağıda):** arkadaşın Gemini grafikleri (zip, depoda
  yok) en yakın komşu / geçiş sınırsız / bire bir değil eşleme kullanmış (82 / 18 / 26, eşleşen insan 72; kör denetim
  birebir yeniden üretti). Kullanıcı kararları: güven eşiği yok (güven = tepe / oranın işlevi, ≥ 0,5; Gemini'nin 0,55'i
  doğru eşlemeyle kesinlik %74-78, duyarlılık %50, %90,9 değil); yerine tepe / zemin ve karar alanı (30 / 7,5 donmuş eşik
  diye etiketli). Yakın planlar beş kesitin (K17 K21 K24 K28 K29) gidişinden (doğru 12, kaçırılan 7, fazladan 4) +
  beşinci fazladan bütün veriden. Renkler Gemini'deki gibi (doğru yeşil, fazladan kırmızı, kaçırılan turuncu); haritada
  işaret üçgen, Claude yıldız. Plan dosyası oturum klasöründeydi. kör denetimin düzeltmeleri: 63 çiftte basış − darbe
  ortancası 0,58 sn (0,59 raporun n = 96 tanımı); 6. grafikte merkez mevcut kural (doğru / kaçırılan işaret, fazladan
  Claude); p'ler ortanca farkı permütasyonu (MWU değil, rapordaki test); döngüsel görüntülere (4B, 6B, kaçırılanın
  hissedilen darbesi) dipnot; 5B'de "bire bir değil" uyarısı; başka geçişlerin noktaları haritada yok.
  Sonraki kararlar: kaçırılandan kuralla 5 örnek; beşinci fazladan A sınıfı (K30, `20261202_000350`, 24,5 sn, 11,0 m;
  başlıkta "10 m önceden seçildi, değişmez"); 5B sınıfa göre boyalı bantlar; Gemini'nin 5A'sı 1A ile birleşti (bire bir
  eşlemede aynı 63 mesafe), grafik 5 tek panel; 6A (nokta sayısı = hız) çıkarıldı (kullanıcı itiraz etmedi; grafik 6 iki panel).
  **Çizildi (19 Aralık):** `analiz/hoca_grafikleri.py` → `veri/test/grafikler/hoca_1_konum_sapmasi.png` (A: 63 çift
  2 m bantlar, ilk 4 m'de 53 / %84, ortanca 2,8 m; B: logaritmik eksen, kaçırılan / fazladanda aynı geçişte en yakın
  karşılık ortanca 28,5 / 28,4 m) ve `hoca_2_esik_duyarliligi.png` (duyarlılık + şansla beklenen 3-20 m, altta tablo;
  ön kayıtlı eşikler dolu, keşif boş) + CSV'ler. Renkler Okabe-Ito (doğru #009E73, fazladan #D55E00, kaçırılan #E69F00;
  dataviz doğrulayıcısı geçti). Kullanıcı biçimi onayladı; istek: sınıf adlarında TP / FP / FN de yazsın ("NP" yazdı,
  kaçırılan için FN kullanıldı) → hoca grafiklerine, üç sade 10 m daire grafiğine (`--sade` başlıkları; eski grafikler
  bayt bayt aynı) ve şemaya eklendi (şemanın renkleri eski: fazladan camgöbeği). **Grafik 3-9 çizildi (19 Aralık):**
  3 tepe / tepe-zemin / hız (FP − TP tepe −8,1, p 0,006; oran p 0,82; hız p 0,26; FN hız p 0,73; FN taralı, farklı
  tanım), 4 gecikme (63 çift, ortanca +0,58, çeyrekler 0,28 / 0,80, 8 erken) + karar alanı, 5 en yakın karşılık
  (10 m içinde 71 Claude / 64 işaret, TP 63), 6 daire (en büyük dikey_tepe TP 48,6 / FP 39,6 / FN 39,6, tanım gereği;
  doğruluk 5,12 / 5,00 / 5,25 m, p 0,59 / 0,66; bir TP dairesi 31,5 m, eksen dışı), 7-9 yakın planlar (TP: K24 0,31,
  K21 1,32, K29 3,36, K17 3,62, K28 9,37 m; FP: K21 C2, K17 B, K29 C2 ×2, K30 A (sürücü 3,8 sn geç, 11,0 m); FN: K24 B,
  K24 C1, K28 C2, K24 C2 (oran en küçük), K28 C2 (en büyük); denetçi ajanın hesabıyla aynı). (Sonra hoca sayfasına kondu, aşağıda.)
  **Sonra (19 Aralık, kullanıcı):** renkler uyumlandı: sade daire grafiklerinde çubuk = sınıf rengi (TP yeşil, FN
  turuncu, FP kırmızı), yıldız haritalardaki gibi (TP dolu yeşil, FP içi boş kırmızı); şemada kaçırılan #E69F00,
  fazladan #D55E00 (eski sade olmayan grafikler bayt bayt aynı). **Grafiklerde Gemini'den düzeltilenler yazılmaz**
  ("güven skoru yerine", 82 / 72, başka geçişler, nokta sayısının çıkarılması notları kaldırıldı).
  Kullanıcı: grafikler teze girecek, **grafiklerde hocadan söz edilmez**. Yakın planlar (7-9) büyütüldü: 3 satır × 2
  sütun, eksen adları (doğu / batı, kuzey / güney yönünde uzaklık, m), sarsıntı yazıları "… m/s²" (2,5 m'den sık
  yazılmaz, ≥ 30 hep yazılır), TP işareti koyu yeşil #00603F, TP Claude yıldızı açık yeşil #5FD4A6 (yıldız üstte).
  Kullanıcıya dokuz grafik sade dille anlatıldı.
  Sonra (kullanıcı): sayfalar yine **yatay** (2 × 3, 19 × 13 in) ve haritalar daireye yakınlaştırıldı (±12 m); çerçeve
  dışındaki en yakın karşılık kenarda kısa ok + uzaklığı alt başlıkta; çerçeveden taşacak sarsıntı yazısı izin öbür
  yanına yazılır.
  **Hocaya sayfa güncellendi (19 Aralık, rev 20, kullanıcı "grafikleri hoca sayfasına ekle"):** yeni bölüm "Sınıflara göre
  ayrıntılı grafikler" (dokuz grafik, her biri kısa açıklamayla; "Yavaş inip çıkma"dan sonra, "Sınırlar"dan önce); dört
  eski görüntü yeni renkli / TP-FN-FP'li hâlleriyle değiştirildi; "Grafikler nasıl okunur"da çubuk ve yıldız maddeleri
  yeni renklere göre; Dosyalar'a `hoca_grafikleri.py`. Kullanıcı hocaya önce yalnız kabul edilen 4 grafiği (3 sade + şema)
  onay için gönderecek; sade dille örnek açıklama metinleri verildi; son hâli (giriş mesajında Gemini'nin temel hatası,
  testin kuralları anlatılmadan) `veri/test/hocaya_mesaj_taslagi.md`.
- **18-19 Aralık sonu:** her şey `main`'de. Açık sorular: (1) şemanın kaçırılan grafiği (19 Aralık'ta çözüldü, yukarıda); (2) hocaya sayfa (https://claude.ai/artifact/SqpxQT2iuSkc5EXj9KBF9R) hazır (rev 20), yalnız kullanıcıya
  açık, paylaşımı kullanıcı yapar; (3) yavaş hareketi sınamak için önerilen (sayfada yazıyor): sürücünün üzerinde ikinci
  telefon ya da her işarette hissin türü (ani / yavaş) için ayrı tuş; ikisi de istenmedi.
- **Sürücü körlüğü artık yok:** kullanıcı geliştirme sonuçlarını (gecikme 0,75 sn, şans düzeyi vb.) 1 Aralık'ta gördü. Yeni test
  sürüşü yapılmayacak (19 Aralık); yapılırsa bunu sınır olarak yaz.
- **Hocaya sayfalar** (aşağıda "Kullanıcı ve çalışma tercihleri"): Sistem Özeti, Veri Sözlüğü, Algoritma (7 Aralık; "Basitçe"
  bölümü + "Teknik ayrıntı"). Kaynak HTML'ler oturumun geçici klasöründeydi, kayboldu: güncellemek için `Artifact read` ile oku,
  yeni dosyaya yaz, aynı URL'ye yayımla.
- **GitHub:** GitHub MCP araçları kaldırıldı; `gh api` (REST) çalışır, `gh pr/issue` (GraphQL) çalışmaz. Doğrudan `main`.

## Kullanıcı ve çalışma tercihleri

- Kullanıcıyla **Türkçe** konuşulur, uzun raporlar dahil her mesaj (iki kez unutuldu, kullanıcı uyardı); kod, yorumlar, commit mesajları ve belgeler Türkçedir.
- Kullanıcı hekimdir (yazılımcı değil): açıklamalar sade, teknik ayrıntı gerektiği kadar.
- **"Bir sorun varsa önce sor, sonra yap."** Belirsiz / riskli / kapsam dışı değişikliklerde önce sor; açık istekleri doğrudan yap.
  Büyük işlerde önce plan sunulur, kullanıcı onaylayınca ("başla") uygulanır.
- Sonuçları dürüst raporla: telefonda denenmemiş özellikleri "denenmedi" diye belirt.
- Hocaya gösterilecek açıklamalar istendiğinde Artifact sayfası olarak hazırlandı (uygulama mantığı, oturtma, çıktılar).
  25 Kasım 2026 (2.0 için): "Kaan Usta Sistem Özeti" https://claude.ai/artifact/HR6424k6VUmaTi8ud21ghG ve "Kaan Usta Veri
  Sözlüğü" https://claude.ai/artifact/RCaCWqkL2HCKi2QdT3CK5r (QGIS sütunları, deneme sürüşünden örnekler). Kaynak HTML'ler
  oturumun geçici klasöründeydi; güncellemek için sayfayı `Artifact read` ile okuyup aynı URL'ye yayımla.
  27 Kasım: "Geliştirme Sürüşü Listesi" https://claude.ai/artifact/QXXimPjx9s6vTSDtVfyHhr (telefonda açılan kontrol
  listesi: geçiş adımları, işaret kuralları, 6 sokak × 3 geçiş takibi; işaretler yalnız o telefonda saklanır).
  2 Aralık: Sistem Özeti (sürüm 3) ve Veri Sözlüğü (sürüm 5) algoritma 1.0, kararlar, geliştirme sonuçları ve ilk test gecesiyle güncellendi.
  7 Aralık (hoca algoritmayı sordu): "Kaan Usta Algoritması" https://claude.ai/artifact/DDG3bHYTwkQt2NzuU52DnH (beş adım,
  25 Kasım K01 gidiş sinyali + karar eşiği + yıldız / üçgen, konfor formülü ve saçılım, ayar yöntemi, geliştirme sonuçları,
  sınırlar, körlük sırası). Kaynak oturumun geçici klasöründe; güncellemek için `Artifact read`.
- Örnek dosyaları / biçimleri **kullanıcı ve arkadaşı** onaylar (hoca değil).

## Tez tasarımı (24 Kasım 2026'da değişti)

Arkadaş ve danışman hocası tezi değiştirdi. Yeni düzen:
- **Uygulama ham veri toplayıcıdır.** Sürüş sırasında sürücü çukurları işaretler, her kaydın sonunda kesite 1-5 konfor puanı verir.
- **Claude**, yalnızca ham sensör + GPS verisinden kendi algoritmasıyla çukur noktaları ve kesit puanları üretir.
  **Arkadaş ve kullanıcı** kendi işaret ve puanlarını verir. İkisi **QGIS**'te katman katman (öznitelik tablolarıyla)
  karşılaştırılır (hocanın önerisi). Biçim GeoPackage; ayrıntı aşağıda.
- Amaç: algoritma çukurları ne kadar doğru / duyarlı / özgül buluyor, puanları insan puanına ne kadar yakın.
- **Bağımsızlık kuralı:** Claude bir sürüş gününün insan dosyasını (`*_insan.gpkg`: işaretler, puanlar) o günün Claude
  katmanları (`*_claude.gpkg`) GitHub'a gönderilmeden **açmaz, okumaz, analiz etmez**. Yanlışlıkla gelirse açmadan kenara
  koy ve kullanıcıya söyle. Algoritma bir test gününe bakılarak sonradan değiştirilmez (değişirse yeni sürüm, yeni test verisi).
  İstisna: **geliştirme seti** (kullanıcı izin verdi): ilk sürüşlerde her şey görülür, algoritma ve 1-5 çevirisi bunlarla kurulur.
  **Hocanın kararı (27 Kasım 2026, arkadaş aracılığıyla):** "5-6 farklı sokaktaki sürüşü ve o güzergâhlarda elle belirlenen
  rahatsızlık uyandıran sarsıntı noktalarını Claude'a birlikte ver (geliştirme). Sonra başka yollarda yine noktaları belirle
  ama Claude'a yalnızca sürüş verisini yükle; sorunlu noktaların konumlarını tahmin etsin. Tahmin ile elle belirlenen ne kadar
  yakın, ölç; GPS'in konum hatasından küçükse doğru kabul et." → İnsan işaretleri geliştirme setinde ayar için kullanılabilir;
  test sokakları farklı ve işaretleri tahminler GitHub'a konmadan görülmez. Hoca konfor puanından (1-5) söz etmedi.
  **Kullanıcının cevapları (27 Kasım):** (1) konfor puanı (1-5) tezde **kalıyor**; (2) "doğru" eşiğini kullanıcı ve arkadaş
  geliştirme sürüşlerinden sonra, o sürüşlerin `dogruluk_m` değerlerine bakarak **kendileri belirler** (test öncesi sabitlenir);
  (3) doğru eşleşenin yanında kaçırılan ve fazladan bulunan da sayılır (duyarlılık + kesinlik; ek tablo 5 / 10 / 15 m).
  Not: işaret ve tahmin aynı GPS izinden geldiği için GPS'in mutlak hatası büyük ölçüde sadeleşir; ölçüt pratikte zaman
  uyumunu (basış gecikmesi × hız) sınar (kullanıcıya açıklandı).
  **Haritaya oturtma ÇIKARILDI (27 Kasım, kullanıcı onayladı; Claude ve danışman önerdi):** algoritmada ve
  karşılaştırmada **kullanılmaz**. Ham veri bozulmaz ama yalnızca Claude noktası sokağa çekilirse insan noktasının yan sapması
  (1-6 m) her mesafeye eklenir, eşikle aynı boyda. Kural: iki nokta da aynı ham GPS izine aynı kuralla konur. Oturtma
  hocanın testi için gerekli değil, ikinci bir hata kaynağı (OSM) getirir, canlı Overpass "aynı girdi aynı sonuç"u bozar.
  İstenirse ileride yalnızca ayrı bir gösterim katmanı (arkadaş / hoca karar verir). Aynı kural GPS gecikme düzeltmesi
  için de geçerli: v1'in 1 sn'si 2.0 zaman damgalarında doğrulanmadı; ya iki tarafa da ya hiçbirine, geliştirme
  sürüşlerinden karar verilir. Geçişleri birleştirme (bir sürüşün tahmini başka sürüşlere bağlı olur) ayrı bir karardır.
  **Altyapı kuruldu (27 Kasım, danışmanla planlandı; ayrıntı `algoritma/README.md`):** `algoritma/` (Python, yalnız
  standart kütüphane): `uret.py` (ham → claude), `karsilastir.py` (rapor + `<gün>_karsilastirma.gpkg`), `tespit.py`
  (algoritma; 27 Kasım'da yer tutucu `0-altyapi`, 29 Kasım'dan beri **sürüm 1.0**, aşağıya bkz.),
  `testler/` (sınamalar). Kararlar: konum iki tarafa da aynı kural (`konum_at` = Dart `konumAt`, t_s'ye doğrusal ara
  değer); **GPS gecikmesi hiçbir tarafa uygulanmaz** (aynı izde iki tarafa aynı kaydırma mesafeyi değiştirmez); dosyadaki
  konumlar kurala 1 cm içinde uymazsa karşılaştırma durur; Claude noktası darbe anında (basış gecikmesi payı
  yok, 29 Kasım kararı); eşleştirme aynı kayıt içinde, bire bir, **olabildiğince
  çok çift, eşitlikte toplam mesafe en küçük (Macar yöntemi; 27 Kasım ikinci incelemesinde "en yakın çift önce"nin yerini aldı,
  kaba kuvvetle sınanır)**; ekran / telefon tuşu işaretleri ve onlara 1 sn'den yakın Claude noktaları dışlanır (v1 kuralı, sayı raporlanır);
  ham ve insan kayıtları farklıysa hata; GPS'siz kayıttaki (konumsuz) işaret dışlanır ve sayılır. Test bekçileri (`veri/test/`): Claude dosyası origin/main'dekiyle aynı değilse
  durur; **Claude dosyasının ve esik.json'ın origin/main'deki son hâli o günün insan dosyasının ilk eklenişinden önceki
  bir commit'te olmalı** (aynı commit veya sonrası reddedilir; sığ klonda "git fetch --unshallow" ister); eşik yalnız
  `veri/test/esik.json`'dan (sayı, > 0; NaN / metin reddedilir), "0-" sürüm reddedilir, var olan Claude dosyasının
  üstüne yazılmaz (klasör taramasında mühürlü gün atlanır). Yollar `realpath` + `normcase` ile karşılaştırılır (Windows'ta
  denenmedi); klasör taramasında `test_` (evde prova) dosyaları atlanır; `ortak.ac` yolu URI olarak kodlar ('#', '%').
  **Test günü iş kuralı (Claude için):** insan dosyası Claude dosyasıyla aynı commit'e girerse o gün KALICI olarak
  reddedilir (yalnızca geçmişi yeniden yazmak düzeltir). Test günlerinde `git add -A` KULLANMA: önce yalnızca ham +
  Claude dosyasını yoluyla ekleyip gönder; insan dosyası o gönderim bitene kadar depo klasörüne konmaz (kullanıcı ham ve
  insanı birlikte gönderirse insanı açmadan depo dışında bekletir). Sıra denetimi insan dosyası GitHub'a girince kanıt
  olur; dosya yereldeyken geçer (o zaman kanıt, Claude gönderiminin zamanı ile kullanıcının dosyayı gönderdiği andır). `uret.py` `qgis/` altına yazmaz (bir kez onaylı örneğin üstüne yazılmıştı, `ornek_uret.py` ile geri
  üretildi). Belirlenimcilik içerik özetiyle (`icerik_ozeti`, sıralı satırlar) denetlenir: dosya baytları SQLite
  sürümüne göre değişebilir. Veri: `veri/gelistirme/<gün>/`, `veri/test/<gün>/` (`veri/README.md`).
  Python sınamaları (40, 27 Kasım; 30 Kasım'da 50; mühür ve sıra yolu geçici git deposunda, sığ klon dahil); yeni dosyalar GDAL (pyogrio) ile okundu, boş katmanlar dahil;
  QGIS'te denenmedi; Windows'ta çalıştırılmadı (git yolu `/` ile). Sözlük tek kaynak: `qgis/sozluk.py` (örnek üretici ve `uret.py` ortak); örnek Claude noktaları artık gecikmesiz
  (yeniden üretildi; ham ve insan örneklerinde yalnız açıklama metinleri değişti).
  **27 Kasım, kullanıcı:** `*_karsilastirma.gpkg` biçimi **onaylandı** (örnek `qgis/ornek/ornek_20261120_karsilastirma.gpkg`);
  uygulamadaki eski metinler (`lib/katmanlar.dart` veri sözlüğü, `lib/about_page.dart`) `qgis/sozluk.py` ile aynı yapıldı
  (sınama: `qgis/sozluk.json` köprüsü: `python3 qgis/sozluk.py` üretir, Python testi güncelliğini, `test/sozluk_test.dart`
  uygulamanın aynılığını denetler); Veri Sözlüğü sayfası güncellendi.
  Algoritma 1.0 29-30 Kasım'da geliştirme sürüşleriyle kuruldu ve donduruldu (aşağıda "Algoritma 1.0").
  3 Kasım Kadıköy sürüşü geliştirme verisidir (eşikler onunla ayarlandı). **Test kesitleri geliştirme kesitlerinden ayrı sokaklar.**
- Algoritma sohbette verilen yorum değil, depodaki koddur: aynı girdiden hep aynı sonucu üretir.
- Gerçek sürüş güzergâhları ve verileri depoya konabilir (kullanıcı izni; depo herkese açık).
- Daha önce önerilen resmî "dondur + mühürle" protokolü (git etiketi, tahminler referanstan önce GitHub'da) ve istatistik
  planı şimdilik **park edildi**; resmî karşılaştırmaya geçilirse aşağıdaki "İleriki aşama" notundan yeniden kurulur.

### Sürüş protokolü (karar verildi)

- **Bir kayıt = bir kesit = bir puan.** Kesit boyunca zemin tek tip olmalı; zemin değişirse (asfalt → parke) orada durup yeni kayıt.
- Başta: kesit başında dur, BAŞLAT, ~5 sn bekle, sür. Sonda: kesit sonunda dur, ~5 sn bekle, DURDUR (son çukurun işareti
  ~1,3 sn sonra geldiği için; başlat/durdur dokunuşu duruşa denk gelsin). Her geçiş **aynı noktalarda** başlar ve biter.
- Puan DURDUR'dan hemen sonra verilir (1-5 veya "Hatırlamıyorum"; "Sonra" kalkacak).
- **Aynı gün test sürüşü (27 Kasım, kullanıcı seçti):** uygulama günün bütün kayıtlarını tek dosya çiftine yazar ve her silme /
  DURDUR'da Belgeler'deki aynı adlı kopyanın üstüne yazar (`disaAktar`, ada göre "wt"). Sıra: geliştirme gün sonu → Belgeler'de
  iki dosyanın başına `gelistirme_` → sohbete gönderilir, **Claude açıp "sağlam geldi" der** (kayıt, kesit, işaret sayısı) →
  dosyalar Mikromobilite'den taşınır → Kayıtlar'da o günün bütün kayıtları silinir → test sokakları sürülür (aynı adla yeni
  dosya) → test dosyaları sürücüde kalır. İki çiftin adı aynı olabilir: geliştirme `veri/gelistirme/<gün>/`, test
  `veri/test/<gün>/`. Test dosyasında geliştirme kaydı kalırsa test sonucu şişer: kesitlerine bakıp kullanıcıya sor.
  Adımlar "Geliştirme Sürüşü Listesi" sayfasında.
  **29 Kasım:** 28 Kasım gecesi test sürülmedi; test sokakları **ayrı bir günde** sürülecek → dosyalar kendiliğinden
  ayrı, silme / taşıma gerekmez. O gün yalnız test sokakları sürülür (geliştirme geçişi eklenirse karışma geri gelir).
  **Sürücü referanstır, algoritmanın davranışına kör kalır:** test sürüşleri bitene kadar kullanıcıya işaret başına
  isabet / kaçırma ve basış gecikmesi bulguları gösterilmez (veri kalitesi geri bildirimi serbest); işaretleme 28 Kasım'daki
  gibi sürer. Ayrıntılı geliştirme raporu test sürüşlerinden sonra; eşik ve basış gecikmesi payı kararı ondan sonra,
  dondurma iki karardan sonra (gecikme payı dondurulan sürümün parçası).
  **Kararlar (29 Kasım, kullanıcı onayladı, hiçbir mesafe sonucu görülmeden):** eşik **10 m** (`veri/test/esik.json`;
  gerekçe: Android doğruluğu %68 yarıçapı, geliştirmede %95'i ≤ 6,0 m → %95 güven ≈ 9,7 m); basış gecikmesi payı
  **yok** (Claude noktası darbe anında, çukurun yerinde; tepki süresi raporda bulgu); raporda **şans düzeyi** (aynı
  geçişte rastgele konan noktalarla beklenen eşleşme, kappa benzeri; yalnız analiz). Algoritma test sürüşünden önce
  kurulup dondurulacak (kullanıcı "başla" dedi).
  **Algoritma 1.0 (29-30 Kasım):** `tespit.py` (çukur: |dikey| tepesi ≥ 30 m/s² ve tepe / ±5 sn taban ortancası ≥ 7,5,
  1 sn ayrım, hız ≥ 3 km/h, nokta darbe anında; puan: hareketli 1 sn blok RMS × (15/hız)^1,05 → 9,89 − 3,43·ln, 1-5).
  `ayar.py` değerleri veri/gelistirme'den yeniden seçer (10 m F1, sokak dışarıda bırakma) ve `tespit.PARAMETRELER` ile
  aynılığını denetler (sınaması var). `karsilastir.py` raporuna şans düzeyi eklendi (1000 tekrar, tohum 1; gpkg biçimi
  değişmedi). Sınamalar 50. **Geliştirme sonuçları (sayılar, eşleşmeler) kullanıcıya test sürüşlerinden sonra
  gösterilir; o zamana kadar depoya konmadı** (1 Aralık'tan beri depoda: `veri/gelistirme/ayar_raporu.md`,
  `karsilastirma_raporu.md`, gün klasörlerinde `_claude` ve `_karsilastirma`; yeniden üretmek: `python3 algoritma/ayar.py`; `uret.py` + `karsilastir.py`
  veri/gelistirme'nin bir kopyasında).
  `ayar.py` 1.0'ın günlerine sabit (`AYAR_GUNLERI` = 20261125, 20261128); **yeni geliştirme günü 1.0'ı değiştirmez**, yeni
  değerler yeni sürüm adıyla ve yeni test verisiyle (`--tum`). Denenip bırakılan: hıza göre düzeltilmiş tepe, 0,1 sn RMS,
  üç eksen vektörü, yalnız hareketli taban (danışmanın önerisi: fazladanların yarısı geçiş uçlarının 5 sn'sinde; değişiklik
  uçtakileri azaltmadı, sokak dışarıda bırakmayı kötüleştirdi → geri alındı, bilinen sınır olarak yazıldı).
  "Sokak dışarıda bırakılarak" satırı yalnız ayar değerleri için dürüst (sinyal / pencere / ızgara bütün veriyle seçildi).
  Kullanıcıya ilerleme mesajlarında da geliştirme bulgusu verme (şans oranı, zemin farkı vb.); 10 m eşik yeniden
  açılmaz (5/10/15 m sonuçları görüldü; değişiklik sonradan olur, düzeltilmiş sütun cevaptır).
  **Dondurma commit'i (sürüm 1.0): `a1b3b50b5d0f6d4e48ea420a3b4c0cbc10a0a95f`** (main'e gönderildi 2026-11-30 00:07 UTC; test dosyalarının `baslangic_yerel`'i ile
  karşılaştırılarak sıra görülür).
  **Test günü (Claude için):** test ham dosyasıyla `uret.py` çalıştırmadan önce donmuş kodu kanıtla:
  `git diff a1b3b50b5d0f -- algoritma/tespit.py algoritma/uret.py algoritma/okuma.py algoritma/ortak.py qgis/gpkg.py
  qgis/sozluk.py` boş olmalı; `python3 -m unittest discover -s algoritma/testler` ve `python3 algoritma/ayar.py --denetle`
  geçmeli (bekçiler Claude dosyasını donmuş koda bağlamaz; tek kanıt bu). `karsilastir.py` sonradan değişirse raporda söyle.
- **Çukur tanımı:** ani sarsıntı hissi veren her şey (çukur, kasis, ray, rögar, kot farkı vb.). Arnavut kaldırımı gibi sürekli
  pürüzlü zeminde her taşa değil, yalnızca zeminden belirgin ayrılan sarsıntılara basılır.
- İşaret doğrulama sürüşlerinde **kulaklık / Bluetooth kumanda** ile verilir (ekran ve telefon tuşu telefonu sarsar;
  ekran butonu yedek, kaynağı kaydedilir). Kumandanın "iOS" (ses açma) tuşu kullanılır.
- **Kayıt sırasında ekran açık kalır, kilitlenmez** (karar 25 Kasım 2026): ekran kapalıyken kumanda çalışmıyor; uygulama
  kayıtta ekranı açık tutar. Ekran kapalı yöntemi (ses düzeyini izleme) denenmedi, kullanıcı istemedi.
- Kesitler önceden, **gözle** seçilir (ölçülen sarsıntıya bakmadan) ve tüm zemin türlerini kapsar (çok iyi asfalt … Arnavut
  kaldırımı, ray, kasis); tercihen > 150 m. Her kesit ≥ 3 geçiş (farklı gün / hız / iki yönlüyse iki yön). Hedef 20-25+ kesit.
- **Kesit kimliği otomatik:** başlangıç ve bitiş noktaları ~30 m içinde (ters yön dahil) ve güzergâhı büyük ölçüde (%80+)
  çakışan kayıtlar aynı kesit. Kodu (K01, K02 …) telefon verir (önerilen; örnek dosyada öyle), QGIS'te düzeltilebilir;
  sokak adı OSM'den analizde verilir (telefon çevrimdışı ad alamaz). Eşikler kesinleşmedi.
  **Kesit referansı (25 Kasım, derleme 40):** kesitin uçları, kayıtlarının uçlarının ortancası (`kesitler.json`'da kayıt
  başına `uclar`, kesitin yönüne çevrilmiş; dönüşte baş/bit yer değiştirir). Silinen kayıt referanstan çıkar: yanlış
  noktadan başlayan geçiş silinip yeniden sürülünce kesit kalan geçişlere göre eşleşir; 3+ geçişte tek sapan geçiş
  referansı kaydırmaz. 2.1 öncesi defterde uçlar gün dosyasından (`gps_noktalari`, aynı `uclar` kuralı, salt okunur)
  tamamlanır; dosya yoksa / bozuksa kayıt bilinmeyen kalır (referansa katılmaz, çeviriyi ve silmeyi engellemez).
  **Boşalan kesit saklanır** (kullanıcı onayladı, 25 Kasım): bütün kayıtları silinen kesit (adlı / adsız) defterde son
  referansıyla kalır; aynı yer yeniden sürülünce kodu ve adı geri gelir, başka sokak yeni kod alır (kod hiç yeniden
  verilmez; önceden gönderilmiş dosyalarla karışmasın). **27 Kasım (ikinci inceleme):** eşleştirmede önce etkin (kayıtlı)
  kesitler aranır, boş kesit yalnız hiçbiri uymazsa seçilir (boş kesit, aynı yer için açılmış etkin kesitle geçiş bölüşmesin).
  Sınırlar: (1) bölünmüş kodlar birleştirilmez (ilk geçiş >30 m saptıysa yeni kod açılmış olabilir; QGIS'te düzeltilir);
  (2) boşalan kesitin referansı son silinen kaydınkidir (silme sırasına bağlı; tek kötü geçiş silindiyse onun uçları);
  (3) iki geçişte referans ortadır (her biri ±15 m sapmış olabilir).

### Uygulama 2.0 / 2.1 (yazıldı 25 Kasım 2026; telefonda kullanılıyor, kurulu derleme 43)

- **Ham kayıt:** ivmeölçer 3 eksen ve **jiroskop** (kullanıcı istedi) ~200 Hz, her GPS_PROVIDER konumu (hız, yön, doğruluk,
  yükseklik, uydu sayısı), her basış; hepsi **aynı saatle** (sensör zaman damgası). Telefonda filtre yok (yalnızca nokta
  katmanındaki sarsıntı özeti; kullanıcı onayladı). Kayıt Kotlin `KayitMotoru`'nda (sensör olayının kendi zaman damgası;
  başka saat tabanındaysa 'T' saat eşi kayıtlarından düzeltilir, `HamKayit.sensorSaatDuzeltmesi`).
- **Çıktı:** her sürüş günü için GeoPackage, **yazarına göre ayrı dosyalar**: `*_ham.gpkg` (Claude'a gider) ve `*_insan.gpkg`
  (işaret + puan; sürücüde kalır). Claude `*_claude.gpkg` üretir. Ayrıntı: `qgis/README.md`.
- Kaldırıldı: çukur modları (otomatik uyarı / yalnızca ölçüm) ve `Cukur` sütunu, 0,5 sn özet CSV, her DURDUR'dan sonra açılan paylaşım ekranı,
  dönüşlere göre otomatik parçalama (`Parcalama`), puanlamadaki "Sonra", önizlemedeki sarsıntı renkleri. Yerine: gün sonunda
  Kayıtlar'da gün başına "Ham dosyayı gönder" ve "İşaret/puan dosyası".
- **Kayıt sırasında sarsıntı ve harita görünmeye devam eder** (kullanıcı istedi, 25 Kasım).
- **Kesit adı:** Kayıtlar sayfasında kesite ad verilebilir (`kesit_adi`; aynı kesitin bütün kayıtlarına uygulanır, sonraki
  kayıtlar da alır). Alan `kayitlar`, `insan_puanlar`, `claude_puanlar` katmanlarında (kullanıcı istedi, 25 Kasım).
- **Sürüm 2.1 sadeleştirme (25 Kasım 2026, kullanıcı seçti):** GeoPackage'tan kaldırıldı: UTC saat alanları (`zaman`,
  `kayitlar.baslangic/bitis`; `puanlama_zamani` yerine İstanbul saatiyle metin `puanlama_yerel`), `ruzgar_kmh`,
  `yukseklik_m`, `hiz_dogrulugu_kmh`, `dikey_dogruluk_m`. Saat yalnızca `t_s` + İstanbul saati (`yerel_saat`,
  `baslangic_yerel`). Jiroskop **kalıyor** (dosyanın %47'si; kullanıcı "kalsın"). Ekrandan "Düzeltilmiş GPS" (Fused konum
  servisi) kaldırıldı; TOPLAM ve EĞİM kaldı. `.kuham` ham biçimi değişmedi (Kotlin hâlâ yükseklik vb. yazar, çeviride atılır).
  Kod incelemesi (25 Kasım, /code-review xhigh, 11 bulgu): önemli üçü düzeltildi (derleme 38): (1) DURDUR'da kayıt bilgisi
  üzerine yazılıyor sanılmıştı; 27 Kasım ikinci incelemesi o yazmanın hiç çalışmadığını buldu (`_hamYol` önceden boşaltılıyordu),
  çağrı kaldırıldı; bilgi BAŞLAT'ta ve hava gelince yazılır, `KayitBilgisi.eksikleriDoldur` birleştirmesi güvence olarak kaldı; (2) dosya işlemleri `sirayla` kuyruğunda + `busy_timeout`; (3) `KayitMotoru` ilk yazma hatasından
  sonra hiçbir şey yazmaz, dosyayı `FileOutputStream`'den doğrudan kapatır, hatayı DURDUR'da `hata` olarak döner (Dart
  "hafıza dolmuş olabilir" uyarısı gösterir; hatadan sonra basış sayılmaz, bip gelmez). Kalan 8 bulgu kullanıcıya açıklandı;
  kullanıcının seçtiği dördü düzeltildi (derleme 39-40, telefonda denenmedi): yeniden kurulan ekranda süre ve çukur sayacı
  kayıttan devam eder (`KayitMotoru.durum`: `baslangicMs`, `isaret`; denemesi: Geliştirici seçenekleri → "Etkinlikleri
  tutma"), kesit adı penceresi kendi denetleyicisini kapatır, Kayıtlar işlemlerinde hata mesajı (`_islem`), kesit
  referansı (bkz. Sürüş protokolü). Uygulanmayan dördü: test sürüşü kayıtta değiştirilince eski mod kalması, yeniden
  kurulumdan sonra Belgeler'de "(1)" kopyaları (denetlenecek), bozuk .kuham / sahipsiz .json temizlenmemesi, karışık
  2.0/2.1 dosyada eski veri sözlüğü.
  2.0 ile yazılmış gün dosyasına 2.1 kayıt eklerse `GeoPackage.katman` eksik alanları `ALTER TABLE ADD COLUMN` ile ekler
  (eski alanlar boş kalır); `puanYaz` önce `alanlariTamamla` çağırır (testi var).
- Kaldı: işaret yolları (kulaklık / kumanda / ses tuşu / ekran), test sürüşü (sanal GPS; `test_` dosyalarına), Belgeler/Mikromobilite
  kopyası (DURDUR, puan, ad, silme sonrası), v1 kayıtları ("Eski kayıtlar").
- **Uygulama 2.0 mühendislik kuralları** (kodlamadan önce karar verildi):
  - Test edilebilirlik mimariyi belirler: CI yalnızca Kotlin'in derlendiğini kanıtlar. GeoPackage yazımı, sarsıntı özeti ve kesit
    atama bu bulut oturumunda çalıştırılabilecek yerde (Dart, host'ta `flutter test`) olmalı; Kotlin yalnızca yakalama yapar
    (sensör, GPS, basış; hepsi `elapsedRealtimeNanos` saatiyle).
  - Altın kontrol: uygulamanın ürettiği dosya pyogrio ile okunur; katmanlar, alan adları ve türleri `qgis/ornek/` ile aynı olmalı.
  - Bağımlılıklar (SQLite paketi, `sensors_plus` zaman damgası) ezberden değil, güncel kaynak koduna bakılarak seçilir.
  - Çökme güvenliği: ham veri geldikçe diske yazılır; bir kaydın eklenmesi sırasında çökme, günün önceki kayıtlarını bozmamalı.
  - Test sürüşü yeni yoldan geçer, ayrı `test_` dosyalarına yazılır (kullanıcı evde prova edebilsin).
  - Gönder düğmesi varsayılan olarak yalnızca ham dosyayı paylaşır. v1 kayıtlarına dokunulmaz.
  - `lib/` veya `android/` içeren her `main` gönderimi yüklenebilir APK üretir: yalnızca `flutter analyze` temiz durumlar
    gönderilir, kullanıcıya hangi derleme numarasını kuracağı söylenir.
  - QML stilleri uygulamanın ürettiği dosyalara da gömülür (kullanıcı QGIS 4.2.3'te kendiliğinden uygulandığını doğruladı,
    25 Kasım; altlık ve birleştirme projede kalır, bu normal).
- Sıra: örnek GeoPackage onayı → uygulama 2.0 (`flutter analyze`, telefonda denenmedi) → deneme çıkışı (gerçek örnekleme hızı,
  ekran kapalıyken kulaklık, dosya boyutu, QGIS'te açılış) → geliştirme sürüşleri → algoritma → test sürüşleri.

### İleriki aşama: resmî karşılaştırma planı (park edildi)

- Konfor, birincil kesit düzeyi: insan puan ortalaması ↔ Claude kesit puanı (geçiş puanlarının ortalaması); ICC(A,1)
  (iki yönlü, mutlak uyum), Bland–Altman (kabul: uyum sınırları ±1 puan), Spearman + permütasyon. İkincil geçiş düzeyi:
  kuadratik ağırlıklı kappa, tam / ±1 uyum, 5×5 tablo; güven aralığı kesite göre bootstrap (10000, sabit tohum).
  Tutarlılık: sürücü ve algoritma için tekrarlar arası ICC(1,1); "algoritma–sürücü uyumu, sürücü–sürücü uyumu kadar mı?".
  Dahil etme: kesitte ≥ 2 geçerli insan ve algoritma puanı. 1-5 çevirisi geliştirme setinde kurulur.
- (27 Kasım: çukurda hocanın **mesafe** ölçütü bunun yerini aldı, bkz. `algoritma/README.md`; eski not:) Çukur: geçiş başına zamanla olay eşleştirme (tahmin, basıştan önceki ~5 sn içinde), duyarlılık, PPV, F1, km başına yanlış
  alarm; özgüllük için 20 m hücreler (2×2, NPV, kappa); güven puanıyla ROC/AUC; referans konumu yalnızca basış zamanından.
- Örneklem birimi kesittir (geçişler bağımsız değil). Hız üssü tek kısa geçişten kestirilemez; geliştirme setinde kestirilip dondurulur.

## Bölümler

- `lib/`, `android/`, `assets/`: Flutter Android uygulaması, **sürüm 2.0** (ham veri toplayıcı, GeoPackage çıktısı).
  - `main.dart`: ana ekran (canlı sarsıntı / hız / harita yalnızca gösterim), BAŞLAT / DURDUR (basılı tut), ÇUKUR butonu, test
    sürüşü sanal konumu, açılışta yarım kalan ham dosyaları çevirme (`_yarimKalanlariCevir`).
  - Kayıt hattı (Flutter'sız, host'ta test edilir): `ham_kayit.dart` (.kuham okuyucu, `dikeySarsinti`), `gpkg.dart`
    (GeoPackage yazıcı, `package:sqlite3` 3.9.1 sabit), `katmanlar.dart` (katman şeması + veri sözlüğü; `qgis/ornek` ile aynı
    olmalı), `kesitler.dart` (kesit defteri `kesitler.json`, 30 m kuralı, referans = kayıt uçlarının ortancası), `donusturucu.dart` (`donustur`, `puanYaz`,
    `kesitAdiVer`, `kayitSil`, `kayitlariListele`, `haritaVerisi`), `arka_plan.dart` (isolate sarmalayıcıları: **sayfa içinden
    `Isolate.run` çağırma**, kapanış sayfayı yakalar ve "unsendable" hatası verir; ekran görüntüsü testi bunu yakaladı;
    gün dosyalarına / `kesitler.json`'a dokunan her işlem ve Belgeler kopyası **`sirayla`** ile tek sırada çalışır,
    sıradaki bir işlemin içinden `sirayla` çağrılmaz; `GeoPackage.ac` ayrıca `busy_timeout = 5000`).
  - `puan_sayfasi.dart` (DURDUR sonrası geçilemez puan ekranı), `kayitlar_sayfasi.dart` (günlere göre liste, gönder, kesit adı,
    puan, sil, harita), `ayarlar.dart` (scooter, çukur işareti açıklaması, test sürüşü; çukur modları kaldırıldı).
  - v1 için kalanlar: `recordings_page.dart` ("Eski kayıtlar (v1)" sayfası + `recordingsDirectory`, `telefonaKopyala`,
    `tumKayitlariKopyala` artık .gpkg'leri de kopyalar), `onizleme.dart`, `puanlama.dart` (`sadeAltlik()` 2.0'da da kullanılır).
  - `test_surusu.dart`, `hava_durumu.dart`, `device_info.dart` (jiroskop eklendi), `about_page.dart` (2.0 metinleri).
  - Kotlin: `KayitMotoru.kt` (ham kayıt: ivme + jiroskop 5000 µs, GPS_PROVIDER 500 ms + GnssStatus uydu, basışlar; ikili
    `.kuham`, saniyede bir flush, 'T' saat eşi kayıtları), `MainActivity.kt` (`kaan_usta/kayit_servisi`: baslat {yol, sanal},
    durdur, isaret, sanalKonum, durum; ekran GPS kanalı; tuş yakalama `KayitMotoru.kayitta` iken; `isFinishing` ise kaydı kapatır),
    `KayitServisi.kt` (ön plan hizmeti + MediaSession / VolumeProvider / sessiz AudioTrack; `isaretBildir` önce KayitMotoru'na yazar).
  - Testler: `test/donusturucu_test.dart` (yapay .kuham → gpkg; okuma, saat düzeltmesi, yarım dosya, kesit, puan, ad, silme, test
    dosyaları, 2.0 gün dosyası, eski kesit defteri ve bozuk eski gün dosyası), `test/kesitler_test.dart` (kesit referansı:
    silme, dönüş, sapan geçiş, adlı boş kesit, JSON), `test/arka_plan_test.dart` (`sirayla`, isolate, busy_timeout). `KAAN_TEST_CIKTI=<klasör> flutter test` çıktıları kopyalar; `python3 qgis/sema_karsilastir.py qgis/ornek/..._ham.gpkg
    <çıktı>_ham.gpkg` biçimi denetler (25 Kasım: gerçek ve test, ham ve insan dosyalarının dördü de örnekle aynı; testte gerçek
    `qgis/stiller` kullanılır).
- `algoritma/`: Claude'un algoritması (2.0 ham dosyaları için) ve karşılaştırma; `algoritma/README.md`. `tespit.py`
  (algoritma 1.0), `uret.py` (ham → claude), `karsilastir.py` (rapor + karşılaştırma gpkg + şans düzeyi), `ayar.py`
  (ayarı geliştirme verisinden yeniden üretir, `--denetle`), `birlestir.py` (gösterim için gpkg birleştirme), `okuma.py`,
  `ortak.py`. `python3 -m unittest discover -s algoritma/testler` (50 sınama). `veri/`: gerçek sürüş dosyaları
  (`gelistirme/`, `test/` + `test/esik.json`, `test/ON_KAYIT.md`, `test/birlesik/`; `veri/README.md`).
- `analiz/`: v1 Python analiz betikleri (0,5 sn CSV biçimini okur; yeni ham biçim için karşılaştırma aşamasında yeniden ele alınacak).
  `surus_analizi.py` (tek sürüş), `birlestir.py` (sürüşleri birleştirme), `haritaya_oturtma.py` (OSM yollarına oturtma),
  `simulasyon.py` (gerçeği bilinen yapay sürüşlerle doğrulama). Yalnızca standart kütüphane ve matplotlib.
  Yöntem ve parametreler: `analiz/README.md`.
- `qgis/`: QGIS için GeoPackage biçimi (`README.md`), Python yazıcı (`gpkg.py`), veri sözlüğü (`sozluk.py`), örnek üretici (`ornek_uret.py`), stiller
  (`stiller/*.qml`, `stil_cikar.py`; uygulamaya asset olarak gömülür, CI `qgis/stiller/**` değişince de APK derler), biçim
  karşılaştırıcı (`sema_karsilastir.py`).
- Masaüstü Windows uygulaması (`masaustu/`, `build-windows.yml`) kullanıcı isteğiyle **kaldırıldı** (24 Kasım 2026).
- Belgeler: `README.md` (uygulama), `analiz/README.md` (yöntem, çıktılar, sütunlar).

## v1.4 kayıt CSV biçimi (eski; telefondaki v1 kayıtları bu biçimde kalır)

Türkçe Excel biçimi: sütun ayırıcı `;`, ondalık ayırıcı `,`. Başlık:
`Tarih_Saat;Enlem;Boylam;GPS_Doppler_Hiz_kmh;Duzeltilmis_GPS_Hiz_kmh;Dikey_RMS;Dikey_Min;Dikey_Max;Ivme_Ornek_Sayisi;GPS_Dogruluk_m;Cukur;Isaret;Isaret_Kaynak`
- `Cukur`: uygulamanın anlık uyarısı (|Dikey_Min| veya Dikey_Max ≥ 35 m/s² ve hız ≥ 3 km/h); her modda sessizce yazılır.
- `Isaret` / `Isaret_Kaynak`: sürücünün çukur basışı; kaynak `ekran` / `tus` / `kumanda` / `kulaklik` (1 sn içindeki ikinci basış sayılmaz).
- Her kaydın yanında `_bilgi.txt` (cihaz, sensör, scooter, hava durumu, çukur modu, işaret sayısı) ve puanlandıysa `_puan.csv`
  (`Parca;Baslangic;Bitis;Uzunluk_m;Baslangic_Enlem;Baslangic_Boylam;Bitis_Enlem;Bitis_Boylam;Puan;Durum;Puanlama_Zamani`).
- Ayarlar'daki test sürüşü kayıtları `test_mikromobilite_...` adını alır, `_bilgi.txt`'ye `TEST SÜRÜŞÜ:` satırı yazılır;
  analiz klasör taramasında atlanır (dosya adıyla verilirse analiz eder, özete uyarı yazar).
- Kayıt bitince dosyalar telefonun **Belgeler/Mikromobilite** klasörüne kopyalanır (Android 10+ izin yok; 9 ve öncesi
  WRITE_EXTERNAL_STORAGE). Uygulama açılışında eski kayıtlar da kopyalanır. Kullanıcı bunun çalıştığını doğruladı.

## v1.4 uygulamasının özellikleri (eski; 2.0'da çoğu kaldırıldı, bkz. "Uygulama 2.0")

- **Çukur modu (Ayarlar, 3 seçenek):** "Çukurları ben işaretlerim" (varsayılan; ÇUKUR butonu + ses tuşu + Bluetooth kumanda +
  kulaklık tuşu, çift bip `assets/sesler/isaret.mp3`; otomatik uyarı gösterilmez ki işaretler ölçümden bağımsız olsun),
  "Otomatik çukur uyarısı" (kırmızı ışık + ses, işaret butonu yok), "Yalnızca ölçüm". İşaret modunda DURDUR basılı tutularak çalışır.
- **Konfor puanlaması:** DURDUR'dan sonra açılır ("Sonra" ile geçilir, Kayıtlar'daki yıldızdan sonradan yapılır). Güzergâh
  dönüşlerden (45°) parçalanır; gerçek sürüşte 10 m örnekleme, en kısa 50 m, uzun düzler en fazla ~200 m; test kayıtlarında
  1 m / en kısa 5 m (dosya adı `test_` ile seçilir). 1-5 kör puan (sarsıntı gösterilmez), "Hatırlamıyorum", "Geri".
- **Test sürüşü (Ayarlar, sanal GPS):** arkadaşın test modundan uyarlandı. Konum YTÜ Davutpaşa Yerleşkesi iç yollarında
  (OSM "YTU Davutpasa Yerleşkesi" yolları, orta bloğun çevresi) ~1,85 km kapalı tur; kuzey köşeden başlar, başa dönünce 6 sn
  durup yeni tura başlar; hız 4-20 km/h (dakikalık sinüs). Sarsıntı gerçek ivmeölçerden. Hava durumu alınmaz.
  Arkadaşın koddaki GPS'siz cihazlar için NETWORK_PROVIDER'a düşme değişikliği **alınmadı** (gerçek GPS yolunu etkilediği için);
  kullanıcıya önerildi, istenirse eklenebilir.
- **Kayıt önizlemesi (Kayıtlar'da kayda dokununca; gösterim için, asıl analiz bilgisayarda):** kullanıcı isteğiyle sadeleştirildi.
  Harita: 25 m'lik parçalar, medyan Dikey_RMS'e göre 3 sınıf (yeşil düzgün < 5, turuncu orta 5-8, kırmızı sarsıntılı ≥ 8 m/s²;
  sınırlar Kadıköy sürüşlerindeki 25 m parça dağılımından), çukur işaretleri lacivert kare (basıştan önceki 5 sn'deki en büyük tepe),
  konum 1 sn GPS gecikme düzeltmeli. Uygulamanın anlık uyarıları ve tek tek tepeler **gösterilmez** (elle sallamada ekranı
  dolduruyordu). Grafikler: 5 sn ortalama sarsıntı (sınıf bantlı) ve hız. Puanlar: puan ve ölçülen sınıf yan yana. Özet: yolun
  sınıf payları, süre, yol, hız, sayılar. Grafikler ek paket olmadan CustomPainter ile çizilir.
- **Harita altlıkları:** ana ekran Esri Light Gray Canvas (+ Reference etiketleri). Puanlama ve önizleme `sadeAltlik()`: Esri
  World_Street_Map'in ColorFilter ile griye çevrilmişi (kullanıcı sarı yolların göz yorduğunu söyledi; gri Canvas 16. seviyeden
  sonra bulanık). Analiz HTML haritaları da "sade" (gri filtreli Esri) altlık kullanır; CARTO API anahtarı istediği için bırakıldı.

## v1 analiz yöntemi (özet; ayrıntı `analiz/README.md`)

- GPS gecikme düzeltmesi 1,0 sn; duruş eşiği 3 km/h.
- Haritaya oturtma: HMM/Viterbi (Newson & Krumm). σ = max(doğruluk/1,5; 4 m), yol dışı eşiği max(2,5σ; 25 m), β = 5,
  yol dışı cezası 2,5, tek yön tersine ×2 (`--ters-yon-ceza`), hareket yönü ağırlığı 4 (`--oturtma-yon`).
  Kadıköy'de Mühürdar/Damga'da yanlış şerit ve Rıza Paşa'ya sahte sapma bu iki ayarla düzeltildi.
- Overpass sunucuları: `overpass-api.de`, yedek `maps.mail.ru/osm/tools/overpass`, `overpass.kumi.systems`.
  **Bulut oturumundan overpass-api.de bağlantıyı keser; maps.mail.ru çalışır** (betik sırayla dener).
- Sarsıntı ∝ hız^k (aynı 25 m parçadaki hız farklarından; ~0,6-0,73); sokak indeksi = 15 km/h'te beklenen Dikey_RMS.
- Darbe: tepe ≥ 4 × çevre RMS (iki yan) ve ≥ 10 m/s²; gruplama 10 m.
- Çukur işareti: basıştan önceki 5 sn'de tepe ≥ 3 × çevre RMS; ekran / telefon tuşu basışından sonraki 0,5 sn analiz dışı.
- Konfor puanı doğrulaması: parçaya satır atama `bas ≤ satır zamanı + gecikme ≤ bit`; en az 4 hareket satırı (2 sn);
  Spearman (ortalama sıralar) + iki yönlü permütasyon testi (10000, tohum 1). `birlestir.py` tüm sürüşleri havuzlar ve
  işaret duyarlılığını (işaretli çukurların kaçını otomatik darbe buldu) raporlar.

## v1 doğrulama sonuçları (eski tasarım; geliştirme verisi sayılır)

- Hocanın itirazı: "validasyon yok". O zamanki çözüm: (1) sürücünün çukur işaretleri ↔ otomatik darbe,
  (2) sürüş sonrası kör konfor puanı ↔ hız düzeltmeli sarsıntı indeksi.
- 3 Kasım 2026 Kadıköy sürüşü (`mikromobilite_20261103_155653`, Samsung SM-M215F, kulaklık tuşuyla 11 işaret):
  8 işaret net eşleşti ve 8/8'ini otomatik darbe tespiti de buldu; tepki süresi ~1,3 sn; 3 belirsiz (ikisi bir darbe noktasıyla
  aynı yerde). En sert 10 darbenin 9'u işaretli. Puan: 7 parça, Spearman r = −0,75, p = 0,069 (n küçük).
  Mühürdar Karakolu (parke / Arnavut kaldırımı) puan 1, indeks ~12; diğerleri 3,7-5,3 (insan ince farkı ayırmıyor).
  Sabit 35 m/s² anlık uyarı Arnavut kaldırımında 36 kez tetiklendi → uyarının doğrulama sürüşlerinde kapalı olması gerekçesi.
- Kullanıcının doğruladıkları: kulaklık tuşu **ekran açıkken** çalışıyor; Belgeler klasörü çalışıyor.
- Ekran kapalıyken kumanda 25 Kasım'da 2.0'da denendi, çalışmadı (bkz. Sürüş protokolü). **Henüz telefonda denenmedi:** v1.4.0'daki test sürüşü kampüs turu,
  sade önizleme ve gri altlık (APK derlemesi 32 başarılı).

## Doğrulama komutları

- v1 analiz betiği değişince: `python analiz/simulasyon.py` (10 senaryo, rapor `analiz/ornek/simulasyon_raporu.md`).
  Varsayılan değişirse raporu ve `analiz/ornek*` örnek çıktılarını yeniden üret.
- **QGIS 4.2.3 bulut oturumuna kurulabilir** (18 Aralık; kullanıcının sürümü): conda-forge'dan micromamba ile
  (`api.anaconda.org/package/conda-forge/micromamba` → `bin/micromamba`; `micromamba create -p <oturum>/qgis4 -c conda-forge
  qgis=4.2.3 python`, ~3,3 GB, birkaç dk; 19 Aralık: micromamba 2.10 `conda.anaconda.org/conda-forge/linux-64/
  micromamba-2.10.0-0.tar.bz2`, Python bağları `share/qgis/python` → PYTHONPATH'e eklenir). Paket `libdraco.so.9` istiyor, ortama draco 1.5.9 (`.so.11`) geliyor: `ln -s
  libdraco.so.11 lib/libdraco.so.9` ile açıldı. Başsız: `QT_QPA_PLATFORM=offscreen`, `QgsApplication([], True)`. Kullanıcının
  4.2.3 projesi okundu, katmanı değiştirilip yazıldı, baştan açılıp denetlendi, önizleme çizildi (altlık ağsız çizilmez).
  Bununla üretildi: "gelistirme_prova.zip" (prova projesi: 1-2 Aralık projesinin stilleri, HAM VERİ grubu yok çünkü
  25 ve 28 Kasım ham dosyalarının `kayitlar` alanları farklı (2.0 / 2.1) ve `birlestir.py` birleştirmiyor; Claude iki günü
  `birlestir.py` ile tek dosya). Proje dosyaları kullanıcının adını içerir, depoya konmaz.
- GeoPackage dosyaları ayrıca GDAL ile okunarak denetlenir: oturumun geçici klasöründe
  `python3 -m venv gdalenv && gdalenv/bin/pip install pyogrio numpy` (GDAL gömülü gelir), sonra `pyogrio.list_layers`,
  `read_info` (CRS, alan türleri), `pyogrio.raw.read`. Rapor: "GDAL ile doğrulandı" (QGIS kurulmadıysa "QGIS'te denenmedi").
- Uygulama değişince: `flutter analyze` (info dahil temiz olmalı; CI'da uyarılar hata sayılır).
- `algoritma/` veya `qgis/sozluk.py` değişince: `python3 -m unittest discover -s algoritma/testler` ve `python3 -m pyflakes
  algoritma`; sözlük değişirse `python3 qgis/sozluk.py` (sozluk.json), `python3 qgis/ornek_uret.py` ve
  `python3 algoritma/karsilastir.py qgis/ornek` ile örnekleri yeniden üret; `lib/katmanlar.dart` de aynı yapılır
  (`flutter test test/sozluk_test.dart`).
- Bulut oturumunda Flutter kurulu değildir: CI ile aynı sürümü (stable **3.47.7**) oturumun geçici klasörüne indir,
  `git config --global --add safe.directory '*'` çalıştır, sonra `flutter analyze`. Ekranı görmek için geçici bir widget testi
  (`test/` altında, commit edilmez) `matchesGoldenFile` + `--update-goldens` ile PNG üretir; Roboto ve MaterialIcons yazı tipleri
  SDK'nın `bin/cache/artifacts/material_fonts` klasöründen FontLoader ile yüklenir, `path_provider` kanalı taklit edilir.
  Testte harita karoları yüklenmez (boş gri altlık normaldir).
- Gerçek sürüş verisi `veri/gelistirme/<gün>/` veya `veri/test/<gün>/` klasörüne konur (`veri/README.md`); test günleri
  yalnızca `veri/test/` içinde karşılaştırılır (bekçiler yalnız orada çalışır; başka yerde rapor "bekçiler uygulanmadı"
  der). **Bağımsızlık kuralına uy** (test gününün insan dosyasını Claude dosyası GitHub'a gitmeden açma).

## Derleme (GitHub Actions)

- `build-apk.yml`: yalnızca `lib/`, `android/`, `assets/`, `pubspec.*`, `analysis_options.yaml` değişince APK derler
  (Flutter 3.47.7 stable; önce `flutter analyze`). APK: Actions → "APK Derle" → Artifacts.
- GitHub MCP araçları kaldırıldı (Aralık 2026): `gh api` REST ile (ör. `gh api repos/UirosRios/kaan-usta/actions/runs`).
  Depo herkese açık olduğundan derleme durumu
  `https://api.github.com/repos/UirosRios/kaan-usta/actions/runs` adresinden curl ile de okunabilir.
- Sürüm `pubspec.yaml`'da (`2.1.0+6`); kullanıcıya görünür özellik eklenince küçük sürümü artır. APK'nın yapı numarası CI
  çalıştırma numarasıdır (`--build-number=run_number`).

## Git

- Doğrudan `main` dalında çalış, commit et ve `main`'e gönder; ayrı dal açma (kullanıcının kalıcı isteği ve izni).
  Oturum `claude/...` gibi ayrı bir dalla başladıysa, değişiklik yapmadan önce `main`'e geç
  (`git checkout main && git pull --ff-only`); o dalda iş yapıldıysa önce `main` ile ileri alarak birleştir.

## Açık işler / sıradaki adımlar

- **Örnek GeoPackage biçimi ONAYLANDI** (25 Kasım 2026; `qgis/ornek/`, `qgis/ornek_uret.py`; GDAL ile okundu, kullanıcı
  QGIS'te (Windows, Türkçe arayüz) açtı; resmî `validate_gpkg.py` çalıştırılamadı).
- Veri aktarımı: `_ham.gpkg` (ölçüldü: dakikada ~1 MB, günde ~40 MB) sohbete yüklenir; sığmazsa Google Drive (oturumda Drive
  bağlantısı var).
  Kullanıcının QGIS stil tercihi (katmanlar renkle değil biçimle ayrılsın): `gps_noktalari` Blues
  (ters çevirmeden; koyu = sarsıntılı), `insan_cukurlar` kırmızı üçgen, `claude_cukurlar` gölge efektli (drop shadow) daire.
  QGIS seçim rengi sarı; anlatımda renk yerine "seçili satırlara yakınlaştır" kullan. Kullanıcı QGIS **4.2.3** kullanıyor.
  25 Kasım: kullanıcının `deneme.qgz` projesinden stiller `qgis/stil_cikar.py` ile `qgis/stiller/*.qml`'e çıkarıldı ve
  GeoPackage'ların `layer_styles` tablosuna gömüldü (QGIS katmanı eklerken uygular; GDAL ile okundu, QGIS'te otomatik
  uygulanması denenmedi). Son hâli: Blues (`dikey_rms`, 5 sınıf, alt 0, üst açık), insan = kırmızı üçgen, Claude =
  gölgeli koyu kırmızı yıldız, proje KRS EPSG:5254, altlık Esri Light Gray Base. Proje dosyasında kullanıcının adı ve
  Windows yolu var: .qgz/.qgs **depoya konmaz**, yalnızca görünüm alınır. Uygulama 2.0 da aynı QML'leri gömmeli.
- **Uygulama 2.0 ilk telefon denemeleri (25 Kasım notları; o günden beri geliştirme ve test sürüşlerinde sorunsuz kullanıldı;
  yarım kalan kayıt kurtarma ve ekran kapalıyken kulaklık hâlâ denenmedi):** ilk plan: evde test sürüşü provası (BAŞLAT → işaret → DURDUR → puan →
  Kayıtlar → gönder → QGIS), sonra 2-3 kısa gerçek kesit: ekran kapalıyken kulaklık / kumanda, gerçek örnekleme hızı
  (`kayitlar.ivme_hz`), dosya boyutu, sohbete yükleme, kesit otomatik atama, yarım kalan kayıt kurtarma.
  **Telefonda görüldü (25 Kasım, kullanıcının ekran görüntüsü):** gerçek GPS'le 4 kısa kayıt (22-32 sn, 31-68 m); Kayıtlar
  listesi, puanlar, işaret sayıları, kesit ataması ve gidiş/dönüş (K01 gidiş + K01 dönüş) çalışıyor. Gönder / QGIS henüz görülmedi.
  **İlk gerçek dosyalar incelendi (25 Kasım, Söğütlüçeşme, yapı 34, SM-M215F, 4 kayıt / 108 sn, gece ~03:00):**
  biçim örnekle aynı (`sema_karsilastir.py`, ham + insan), SQLite bütünlük temiz; **QGIS'te gömülü stiller kendiliğinden uygulandı**
  (kullanıcının ekran görüntüsü). İvme ve jiroskop **125,2 Hz** (8,00 ms ± 0,1, boşluk yok, sıra bozulması yok; v1 de bu
  telefonda 125 Hz idi, `analiz/README.md` simülasyonu da 125 Hz; 5000 µs isteğine telefon 125 Hz veriyor, değiştirilmedi).
  GPS saniyede 1 konum (500 ms istendi, yonga 1 Hz veriyor), doğruluk 3,5-7 m, 15-24 uydu. Saat düzeltmesi gerekmedi.
  Boyut ~0,95 MB/dk. 9 işaretin hepsi `kumanda` (Bluetooth kumanda, ekran açık: `dispatchKeyEvent` + harici aygıt);
  her biri net bir darbeden (çevre RMS'in 7-14 katı, 33-65 m/s²) **0,1-0,9 sn** sonra; ikisinde basış darbeyle neredeyse aynı
  anda (sürücü çukuru görüp önceden basıyor) → algoritma eşleştirme penceresi basıştan biraz sonrasını da kapsamalı
  (geliştirme bulgusu). İşaretsiz büyük darbeler de var (ör. 030314'te 9,8 ve 10,7 sn).
  **Ekran kapalıyken kumanda ÇALIŞMADI** (25 Kasım, yapı 36, kullanıcı: çukur sayısı artmadı, başka uygulama açılmadı).
  Kumanda iki tuşlu selfie kumandası: "iOS" tuşu = ses açma (kullanılan, ekran açıkken çalışıyor), "Android" tuşu = Enter.
  Ekran kapalıyken basınca ekran yanmadı, telefonun ses düzeyi de değişmedi. Olası neden (doğrulanmadı): Android 12+'da
  `setPlaybackToRemote` oturumu, MediaRouter2 yönlendirme oturumu yoksa ses tuşlarını alamıyor (`canHandleVolumeKey` false);
  tuş müzik akışına düşüyor, ekran kapalıyken yalnızca müzik çalıyorsa işleniyor. Enter ekran kapalıyken hiçbir uygulamaya
  gitmez. Seçenekler kullanıcıya sunuldu: (1) ekran açık kalsın (önerilen, çalışıyor), (2) yerel oturum + sessiz ses + ses
  düzeyi değişimini izleyip geri alma (emin değil, medya sesini kayıtta ortaya çeker). **Kullanıcı (1)'i seçti.** Çözüm: kayıtta ekranı kilitlememek (uygulama kayıtta ekranı açık tutar,
  `WakelockPlus`; ekran açıkken kumanda 9/9 çalıştı). Olası ek: Ayarlar'da tuş denemesi (tuş kodu ve aygıt adını gösterir).
  Önceki not: ekran **kapalıyken** Bluetooth kumandanın ses tuşu `VolumeProvider`'dan gelir ve `tus` (telefon tuşu) diye
  kaydedilir; kaynağı yanlış olur (analiz `tus` sonrası 0,5 sn'yi dışlar). Ekran kapalı deneme dosyasında bakılacak.
  **İvmeölçer doyması:** ICM42605M ±8 g; değer 78,45 m/s²'de takılıyor (denemede 13 432 örneğin 50'si, çoğu y ekseni,
  sert darbelerde) → darbe görülür ama tepe büyüklüğü kırpılır; algoritma bunu hesaba katmalı. Bu telefonda
  `hiz_dogrulugu_kmh` hep 72 ve `dikey_dogruluk_m` hep 100 (telefon hesaplamıyor; 2.1'de bu alanlar ve yükseklik kaldırıldı);
  `yon_derece` dururken 0 (boş değil).
  **"Kaymış görünüyor" (26 Kasım, arkadaşın QGIS ekranı, aynı deneme dosyası):** ölçüldü, sistematik kayma yok. GPS
  noktalarının OSM sokak orta çizgisine uzaklığı kayıt başına ortanca 1,1 / 1,8 / 2,7 / 5,3 m (en çok 6,3 m); Esri World Street
  Map ve Esri Light Gray'de de sokakların üstünde. Sokaklar tek şeritli (~5-6 m), ekran ~250 m genişliğe yakınlaştırılmış:
  3-7 m GPS hatası (kayıttaki `dogruluk_m` de 3-7) noktaları kaldırıma / bina köşesine düşürüyor; gidiş ve dönüş iki paralel
  çizgi (sağdan sürüş + GPS). Batıdaki sokak yolda, doğudaki 2-4 m doğuda, Mahmut Baba'daki bacak ~5 m kuzeyde: düzensiz,
  yani KRS / projeksiyon sorunu değil (öyle olsa hepsi aynı yöne, çoğunlukla çok daha fazla kayardı). (26 Kasım'da çözüm
  olarak "haritaya oturtma" denmişti; 27 Kasım'da geri alındı, bkz. "Haritaya oturtma" kararı.) Karşılaştırma betiği oturumun
  geçici klasöründeydi.
  Kullanıcının ekranında (Esri Light Gray Base) aynı veri yollara oturmuş görünüyor; arkadaşın altlığı başka bir şirketin
  haritası (yazılar "Mahmutbaba Sokak": OSM'de "Mahmut Baba Sokağı", Esri'de "Mahmut Baba Sokak"). Fark büyük ölçüde altlıkta.
  Öneri: ikisi aynı altlığı kullansın; yakın bakışta OSM (keskin).
  Günler birleştirilmez: her gün ayrı dosya çifti; birleştirme analizde (Claude) veya QGIS'te ("Vektör katmanlarını birleştir").
  Kesit defteri (`kesitler.json`) telefona özeldir: iki telefonla sürülürse kodlar eşleşmez, analizde uç noktalardan yeniden eşlenir. Şimdilik sürüşleri yalnızca kullanıcı
  yapıyor (tek telefon); değişirse haber verecek.
  Bilinen sınırlar: kesit ataması yalnızca uç noktalara bakar (%80 güzergâh çakışması denetimi yok).
  Hiç çalışmamış olanlar: `KayitMotoru.kt` hiçbir yerde çalıştırılmadı (yalnızca CI'da derlenir); Kotlin'in yazdığı .kuham baytları
  ile Dart okuyucusu yalnızca okunarak eşleştirildi (test kendi baytlarını yazar).
- **APK 34** (25 Kasım, 2.0.0+34): derlendi. İçinde `lib/<abi>/libsqlite3.so` (arm64-v8a, armeabi-v7a, x86_64) ve
  `assets/flutter_assets/qgis/stiller/*.qml` var (artifact indirilip bakıldı). Derleme 33, Gradle NDK indirirken bozuk dosya
  aldığı için düştü; iş akışına NDK 28.2.13676358'i önceden, 3 denemeyle kuran adım eklendi (SQLite yerel kitaplığı NDK ister).
  İş akışı dosyası değişince derleme kendiliğinden başlamaz: elle başlatılır (`gh api -X POST repos/UirosRios/kaan-usta/actions/workflows/build-apk.yml/dispatches -f ref=main`;
  denenmedi).
- **25 Kasım, APK 34 ile ilk açılış:** dışarıda ~5 dk GPS konumu gelmedi (2-3 görünen, 0 kullanılan uydu; Google Haritalar
  konum buldu), sonra kendiliğinden düzeldi. Ekran GPS kodu (`kaan_usta/ham_gps`) v1.4 ile aynı; neden bulunamadı (büyük
  olasılıkla yavaş ilk konum). Tekrarlarsa: uygulamayı kapatıp açma, yeniden başlatma, güç tasarrufu, "GPS Test" ile karşılaştırma.
  Aynı sırada bulunan ekran hatası düzeltildi (derleme 35): test sürüşü kapatılınca eski sanal koordinat ve hız ekranda kalıyordu.
- **İmza anahtarı (karar verildi, 25 Kasım 2026):** sabit anahtar `android/app/kaan_usta.jks` (PKCS12, takma ad `kaan_usta`,
  parola `kaanusta-acik`, sertifika SHA-256 `e45f6375…`) **bilerek depoda ve herkese açık** (kullanıcı onayı; uygulama Play'de
  değil). `build.gradle.kts` release imzası bununla; `android/.gitignore`'da istisna. Önceki derlemeler (≤ 35) her seferinde başka
  debug anahtarıyla imzalanıyordu (32 ve 34 ölçüldü, farklı): kullanıcı ilk sabit anahtarlı derlemeye geçerken **son kez**
  kaldırıp kurar (uygulama klasörü, gün dosyaları, `kesitler.json` silinir), sonrakiler üstüne kurulur. Anahtar değiştirilmez.
- **İlk geliştirme günü geldi (28 Kasım 2026, `veri/gelistirme/20261128/`):** Moda, gece; 5 sokak (K01 Hüseyinbey Sk. puan 2,
  K02 Moda Cad. son kısım 4, K05 Moda Bostanı Sk. 1, K07 Ressam Şeref Akdik Sk. 1-2, K10 Mühürdar Cad. Moda tarafı 5) × 3
  geçiş (gidiş, dönüş, yavaş gidiş); zemin: K01 parke, K02 yamalı asfalt, K05 parke, K07 Arnavut, K10 düz asfalt; 42 işaret hepsi kumanda; biçim örnekle aynı, bütünlük temiz, işaret konumları
  `konum_at` kuralına uyuyor; ivme 125 Hz, boşluk yok; `dogruluk_m` ortanca 4,0, %95 6,0, en çok 9,0 m; doyma (78,4)
  sık (geçiş başına 0-95 örnek; en çok K05 parke ve K07 Arnavut, düz asfaltta 0-5). K02 (~85 m) ve K07 (~119 m) 150 m'den kısa. Test
  sokakları ayrı bir günde sürülecek (o gece sürülmedi); bu beşinden ve 3 Kasım güzergâhından (Mühürdar, Damga, Rıza Paşa)
  ayrı olmalı. **Durum (30 Kasım):** algoritma 1.0 donduruldu (bkz. Sürüş protokolü); kullanıcı test sürüşünden sonra
  YALNIZ ham dosyayı gönderecek → donmuş kodu kanıtla, `veri/test/<gün>/`'e koy, `uret.py`, ham + Claude dosyasını yoluyla
  ekleyip gönder, sonra insan dosyasını iste, karşılaştır; geliştirme raporunu ondan sonra paylaş.
  **1 Aralık:** ilk test gecesi geldi (`veri/test/20261201` 25 kayıt + `20261202` 6 kayıt, gece yarısı bölündü; 17 kesit
  K11-K31, K11/K16/K19 tek geçiş). Donmuş kod kanıtlandı, Claude dosyaları üretilip ham + Claude + `ON_KAYIT.md` (ek analiz
  kuralları: K11/K16/K17 hariç; geliştirme izine 15 m yakın noktalar hariç) insan dosyalarından ÖNCE gönderildi. Gösterim
  için birleşik dosya `veri/test/birlesik/` (`algoritma/birlestir.py`, kullanıcı istedi). İnsan dosyaları gelince:
  `veri/test/<gün>/`'e koy, ayrı commit, `karsilastir.py veri/test`, ek analizler, geliştirme raporu, birleşiği insan +
  karşılaştırma katmanlarıyla yeniden üret. İnsan dosyası gelmeden Claude'un puan / nokta sayısı kullanıcıya söylenmez
  (uygulamada puan sonradan değiştirilebilir).
  **Sonra (1 Aralık):** kullanıcı insan dosyasını göndermedi; kendileri QGIS'te üst üste koyacak, puanları değiştirmeyeceklerini
  söyledi. Claude'un analizi gönderildi: `veri/test/claude_analizi_20261201-02.md` (test tahminleri sokak başına + geliştirme
  sonuçları; geliştirme raporları artık depoda: `veri/gelistirme/ayar_raporu.md`, `karsilastirma_raporu.md`). İki günün tam ham
  verisi (ivme + jiroskop dahil, 22 MB) birleştirilip sohbette verildi (depoya konmadı; `birlestir.py --sensor` ile yeniden üretilir).
- Kesit listesi (arkadaş + hoca, gözle, tüm zemin türleri) hazırlanacak; geliştirme ve test kesitleri ayrı sokaklar.
- İstenirse: arkadaşın GPS'siz cihazlarda ağ konumuna düşme değişikliği.
