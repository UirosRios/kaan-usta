# Neden kaçırıldı, neden fazladan bulundu? (test gecesi 1-2 Aralık 2026, 10 m)

Keşif amaçlı, ön kayıtta yok. Kullanıcının isteği (18 Aralık 2026): sürücünün açıklamasını
(`veri/test/grafikler/sema_kacirilan_fazladan.png`) ham ivme sinyaliyle sınamak. Algoritma 1.0 değişmedi; yalnız kendi
iç ölçüleri (tepe, zemin, tepe / zemin, hız) okundu. Algoritma ham dosyalardan yeniden çalıştırıldı ve 100
Claude noktasının hepsi Claude dosyalarıyla aynı çıktı. Betik: `analiz/neden_kacirilan_fazladan.py`; olay başına
değerler: `neden_kacirilan_fazladan_20261201-02.csv`.

**Pencereler** (sonuçlara bakmadan seçildi; basış − darbe ortanca 0,59 sn, %90'ı 4,9 sn içinde): kaçırılanda hissedilen
darbe = basıştan 2 sn önce ile 0,5 sn sonra arasındaki en büyük dikey sarsıntı; aynı darbe sayılabilecek Claude noktası
ile işaret = Claude noktası basıştan en çok 5 sn önce, en çok 1 sn sonra.

**Algoritmanın iki koşulu:** tepe ≥ 30 m/s² ve tepe / zemin ≥ 7,5 (zemin: tepenin ±5 sn çevresindeki sarsıntının
ortancası, kendi ±0,5 sn'si hariç). "Ani değişim" ikinci koşuldur. Hız ≥ 3 km/h.

## Kaçırılan işaretler (35)

| Sınıf | Açıklama | Sayı | Pay |
|---|---|---|---|
| A | Claude darbeyi buldu ama nokta işaretten 10 m'den uzak | 3 | %9 |
| B | yakındaki Claude noktası başka bir işaretle eşleşti | 5 | %14 |
| C1 | hissedilen darbe zayıf: tepe 30'un altında | 7 | %20 |
| C2 | tepe 30'u aşıyor ama çevresinden belirgin ayrılmıyor (tepe / zemin < 7,5) | 19 | %54 |
| C3 | iki koşul tamam ama hız 3 km/h'in altında | 1 | %3 |
| C4 | diğer | 0 | %0 |
| | **Toplam** | **35** | |

A sınıfında işaret ile Claude noktası arası (en yakın): 14,7 m (ortanca, çeyrekler).

## Fazladan Claude noktaları (37)

| Sınıf | Açıklama | Sayı | Pay |
|---|---|---|---|
| A | sürücü bastı ama işaret 10 m'den uzak (kaçırılan olarak sayıldı) | 3 | %8 |
| B | sürücünün yakındaki basışı başka bir Claude noktasıyla eşleşti | 7 | %19 |
| C1 | sürücü basmadı; nokta sokak girişinde ya da çıkışında (hareketin ilk ya da son 5 sn'si) | 10 | %27 |
| C2 | sürücü basmadı; nokta geçişin ortasında | 17 | %46 |
| | **Toplam** | **37** | |

A sınıfında Claude noktası ile işaret arası (en yakın): 14,7 m.

C1 / C2 ayrımı: hareketli kısım GPS hızının 3 km/h'i aştığı ilk ve son GPS noktası arasıdır; C1 bunun ilk ya da son
5 sn'si. **Düzeltme (19 Aralık 2026):** ilk sürüm 5 sn'yi ivme kaydının başından ve sonundan sayıyordu ve C1'i 0 buldu.
Sürücü başta ve sonda durarak beklediği, algoritma da 3 km/h'in altında nokta koymadığı için o tanım hiçbir noktayı
yakalayamazdı. Sokak girişi ve çıkışının ayrıntılı analizi: `uc_fazladan_20261201-02.md`.

## Darbe ölçüleri (ortanca, parantezde çeyrekler)

Doğruda eşleşen Claude noktası, fazladanda Claude noktası, kaçırılanda hissedilen darbe. İlk sürümdeki "yavaş bileşen"
ölçüsü geri çekildi: darbenin boyunu izliyordu (tepe ile Spearman 0,70), yavaş hareketi değil. Sürücünün "yavaş, gövdeyi
indiren çökük" açıklaması ayrı bir yöntemle sınandı: `yavas_hareket_20261201-02.md` (sonuç: bu veriyle ayırt edilemiyor).

| Grup | n | Tepe (m/s²) | Zemin (m/s²) | Tepe / zemin | Hız (km/h) |
|---|---|---|---|---|---|
| Doğru | 63 | 46,2 (37,8–56,3) | 4,6 (2,9–6,1) | 9,5 (8,4–13,2) | 15,6 (12,2–17,2) |
| Kaçırılan, hepsi | 35 | 38,2 (30,4–45,8) | 6,2 (4,7–7,8) | 6,8 (5,6–7,3) | 15,3 (10,0–17,9) |
| Kaçırılan, Claude yakında değil (C) | 27 | 37,9 (29,0–45,5) | 6,1 (4,6–7,8) | 6,8 (5,4–7,4) | 15,3 (9,9–17,9) |
| Kaçırılan, tepe / zemin koşuluna takıldı (C2) | 19 | 43,8 (37,9–46,5) | 6,8 (5,5–8,5) | 6,4 (5,3–7,0) | 16,6 (13,1–18,2) |
| Kaçırılan, tepe koşuluna takıldı (C1) | 7 | 27,8 (20,4–28,8) | 1,9 (1,5–4,6) | 10,5 (6,3–18,3) | 6,5 (4,2–11,0) |
| Fazladan, hepsi | 37 | 38,2 (34,6–42,7) | 4,2 (2,7–5,1) | 9,2 (8,0–13,4) | 14,9 (12,6–16,4) |
| Fazladan, sürücü basmadı (C) | 27 | 38,4 (34,6–43,1) | 4,3 (2,7–5,2) | 9,0 (7,9–13,1) | 14,9 (12,8–16,8) |

**Kaçırılanların iki türü (25 Aralık'ta eklendi, betimleme):** C2'de darbe doğru bulunanlara yakın sertlikte ama zemin
daha sarsıntılı; C1'de araç yavaş ve darbe zayıf (zeminin düşük çıkması, ±5 sn'lik pencereye duruş anının da girmesinden
olabilir, yolun düzgün olduğunu göstermez). Geçişin hareketli kısmının ilk ya da son 5 sn'sine düşen: C2'nin
1 / 19'u, C1'in 6 / 7'si. Tepe ve oran koşulları sınıfı tanımladığı için bu iki ölçüdeki farklar
sınanmadı (aşağıdaki döngüsellik notu). C1'de hız 2,7-12,4 km/h; 7 işaretin 6'sında zemin penceresinin
%22-54'ünde araç duruyordu. B sınıfındaki 5 işarette de basıştan önceki darbe oran koşulunun altında (5,6-6,9).

**"Araç yavaş" açıklaması ne kadar geçerli? (26 Aralık'ta eklendi, betimleme; 7 km/h sınırı veriye bakılarak seçildi)** C1'deki 7 işaretin
4'ünde araç çok yavaş (2,7-6,5 km/h), öteki 3'ünde hız 10-12 km/h. Bütün işaretlerde 7 km/h'in altında 10 işaretin 3'ü,
üstünde 88 işaretin 60'ı bulunmuş; 7 km/h'in üstünde bulunma payı hızla düzenli değişmiyor. C1'deki basışların 5'i araç
hareket ettikten sonraki 1,1-2,5 sn'de, 1'i durmadan 0,9 sn önce. Kesin olan, bu darbelerin 30 m/s²'nin altında ölçülmüş
olması; hız yalnız bir kısmını açıklar.

## Hangi farklar anlamlı?

Döngüsellik: doğru, kaçırılan ve fazladan algoritmanın kararıyla ayrıldığı için algoritmanın kullandığı ölçüler (tepe,
zemin, oran) **kaçırılan ile doğru** arasında karşılaştırılamaz: fark zaten tanımdan gelir (ör. kaçırılanın oranı
düşüktür çünkü algoritma oranı düşük olanı saymaz). Karşılaştırılabilir olanlar:
- **Fazladan ile doğru**: ikisini de algoritma buldu; tek fark sürücünün basıp basmaması. Bütün ölçüler karşılaştırılabilir
  ("sürücüye neyin bastırdığı").
- **Kaçırılan ile doğru**: ikisine de sürücü bastı; algoritmanın kullanmadığı ölçüler (hız) karşılaştırılabilir.

Permütasyon testi (ortanca farkı, iki yönlü, 10 000 tekrar, tohum 1). Keşif amaçlı; çoklu karşılaştırma düzeltmesi yok,
olaylar bağımsız değil (aynı sokakta birden çok olay).

| Karşılaştırma | Ölçü | Ortanca farkı | p |
|---|---|---|---|
| Fazladan − doğru | tepe (m/s²) | −8,1 | 0,006 |
| Fazladan − doğru | zemin (m/s²) | −0,4 | 0,321 |
| Fazladan − doğru | tepe / zemin | −0,3 | 0,824 |
| Fazladan − doğru | hız (km/h) | −0,7 | 0,259 |
| Kaçırılan − doğru | hız (km/h) | −0,3 | 0,726 |
