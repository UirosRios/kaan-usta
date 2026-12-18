# Yavaş inip çıkma sınaması (test gecesi 1-2 Aralık 2026, 10 m)

Keşif amaçlı, ön kayıtta yok. Kullanıcının tanımıyla: kaçırılan işaretlerde "1-2 saniye (belki daha az) içinde yavaşça
alçalıp yükselen" bir çökük ya da tümsek, bütün gövde aşağı iner. Önceki "yavaş bileşen" ölçüsü (0,25 sn ortalama, ±1 sn)
darbenin boyunu izlediği için geri çekildi (tepe ile Spearman 0,70). Betik: `analiz/yavas_hareket.py`; olay başına
değerler: `yavas_hareket_20261201-02.csv`. Algoritma 1.0 değişmedi.

## Yöntem (ayarlar grup sonuçlarına bakmadan sabitlendi)

1. Dikey ivme algoritmanınki (0,4 Hz yüksek geçiren, yerçekimi yönüne izdüşüm).
2. Kısa darbeler silinir: 0,2 sn kayan ortanca (kısa sivrilikleri yok sayar), sonra 0,2 sn kayan ortalama. Geriye 0,3
   sn'den uzun süren hareketler kalır ("yavaş ivme").
3. Pencere: başvuru anından 3 sn önce ile 1 sn sonrası. Başvuru anı doğru ve kaçırılanda sürücünün basışı, fazladanda Claude
   noktası + 0,6 sn (basışın darbeden ortanca gecikmesi).
4. Ölçü: penceredeki yavaş ivmenin tepe-tepe genliği (m/s²).
5. Aynı geçişin olağanı: geçiş boyunca 0,5 sn adımla kaydırılan aynı uzunlukta pencereler (ilk ve son 3 sn hariç, hareket
   halinde). Olayın değerinin bu dağılımdaki yüzdelik dilimi: 50 = o sokağın sıradan bir noktası, 90 = o sokağın en çok
   inip çıkan %10'u.

İlk tasarım aracın inip çıkmasını santimetre olarak (iki kez entegre ederek) ölçüyordu; yapay sinyalde yalnız gürültüye
6 cm, yalnız keskin darbeye 6,4 cm verdi (gürültüyü çöküğün kendisi kadar büyüttü). Bu yüzden gerçek veriye bakılmadan
bırakıldı.

Fizik notu: 5 cm'lik bir çökük 1 sn'de inip çıkarsa en büyük ivme yaklaşık 1 m/s² (0,1 g), 2 sn'de 0,25 m/s², 0,5 sn'de
(3 cm) yaklaşık 2,4 m/s²'dir; keskin bir kenar birkaç milisaniyede 30-80 m/s² üretir. Yavaş hareket bu yüzden küçük bir
ivmedir ve algoritmanın 30 m/s² eşiği onu yapısı gereği görmez.

## Yöntemin denenmesi

**Yapay sinyal** (yavaş ivme tepe-tepe, m/s²; başvuru anı çöküğün ortasından 0,6 sn sonra):

| Yapay sinyal | Gürültü σ 2 m/s² | Gürültü σ 5 m/s² |
|---|---|---|
| yalnız gürültü | 1,74 | 4,36 |
| yalnız 60 m/s² keskin darbe | 1,74 | 4,36 |
| 40 m/s²'lik üç keskin darbe | 1,74 | 4,36 |
| 2 cm, 1 sn çökük | 1,83 | 4,36 |
| 5 cm, 1 sn çökük | 2,15 | 4,57 |
| 5 cm, 1 sn çökük + 60 m/s² darbe | 2,15 | 4,60 |
| 5 cm, 2 sn çökük | 1,80 | 4,36 |
| 3 cm, 0,5 sn çökük | 2,40 | 4,39 |

Keskin darbeler tamamen silinir (gürültüyle aynı değer). Düşük gürültüde 1 sn'lik 5 cm'lik çökük ayırt edilir, 5 m/s²
beyaz gürültüde edilmez.

**Gerçek sokak gürültüsüyle** (her geçişte rastgele 5 sıradan pencereye, tohum 1, yapay çökük eklendi; çöküğün sonu
başvuru anından 0,6 sn önce; ortanca, parantezde çeyrekler):

| Eklenen yapay çökük | Pencere sayısı | Geçişteki yüzdelik dilim |
|---|---|---|
| 2 cm, 1 sn | 155 | 51 (25–73) |
| 5 cm, 1 sn | 155 | 53 (31–76) |
| 5 cm, 2 sn | 155 | 50 (25–72) |
| 3 cm, 0,5 sn | 155 | 58 (34–79) |

Bu tablo ölçünün gücünü gösterir: eklenen çöküğün yüzdelik dilimi 50'den ne kadar yüksekse, o büyüklükteki bir yavaş
hareket o kadar iyi ayırt edilir.

## Sonuç

| Grup | n | Geçişteki yüzdelik dilim | Yavaş ivme tepe-tepe (m/s²) | Aynı geçişin sıradan penceresi (m/s²) |
|---|---|---|---|---|
| Doğru | 63 | 78 (54–96) | 5,4 (4,0–7,1) | 4,4 (2,9–5,1) |
| Kaçırılan, hepsi | 35 | 61 (27–82) | 5,0 (3,9–7,4) | 4,7 (4,4–6,2) |
| Kaçırılan, tepe 30'u aşıyor ama çevresinden ayrılmıyor (C2) | 19 | 67 (48–82) | 5,7 (4,8–7,7) | 4,8 (4,4–6,2) |
| Fazladan, hepsi | 37 | 65 (30–78) | 4,7 (3,3–5,4) | 4,5 (2,4–4,8) |
| Fazladan, sürücü basmadı (C) | 27 | 64 (33–78) | 4,7 (3,2–5,8) | 4,5 (2,4–4,8) |

Ortanca, parantezde çeyrekler. Permütasyon testi (ortanca farkı, iki yönlü, 10 000 tekrar, tohum 1; keşif, çoklu
karşılaştırma düzeltmesi yok, aynı sokaktaki olaylar bağımsız değil):

| Karşılaştırma | Ölçü | Ortanca farkı | p |
|---|---|---|---|
| Kaçırılan − doğru | yüzdelik dilim | −17,5 | 0,016 |
| Kaçırılan − doğru | tepe-tepe (m/s²) | −0,3 | 0,449 |
| Kaçırılan C2 − doğru | yüzdelik dilim | −11,7 | 0,141 |
| Kaçırılan C2 − doğru | tepe-tepe (m/s²) | +0,4 | 0,527 |
| Fazladan − doğru | yüzdelik dilim | −13,7 | 0,020 |
| Fazladan − doğru | tepe-tepe (m/s²) | −0,7 | 0,081 |

## Yorum

Ölçü bu veride sürücünün tarif ettiği hareketi ayırt edemiyor: gerçek sokak gürültüsüne eklenen 5 cm, 1 sn'lik yapay çökükler ortanca 53. yüzdelik dilimde kaldı (sıradan nokta = 50). Telefonun yavaş ivmesindeki olağan dalgalanma (sıradan pencerede ortanca yaklaşık 4,5 m/s² tepe-tepe), böyle bir çöküğün ürettiği ivmeden (yaklaşık 2 m/s²) büyük. Üstelik ölçü gerçek veride hâlâ darbenin boyuyla ilişkili (önceki incelemedeki tepe ile Spearman 0,61): büyük darbelerin ardından gelen salınım (süspansiyon, sürücünün tepkisi) 0,2 sn'lik ortancadan geçiyor. Bu yüzden gruplar arasındaki farklar (doğruda en yüksek) yavaş çöküğün varlığı ya da yokluğu için kanıt sayılmaz. Sonuç: sürücünün "yavaş, gövdeyi indiren çökük" açıklaması bu veriyle ne doğrulanabildi ne çürütülebildi.

## Sınırlar

Telefon aracın hareketini ölçer, sürücünün gövdesini değil. 0,4 Hz süzgeç 2 sn'lik harekette genliğin yaklaşık beşte
birini siler. Pencere sabit 4 sn: sürücü çok geç bastıysa hareket pencerenin dışında kalabilir. Doğru eşleşenlerde de
sürücü bastığı için onların penceresinde de yavaş hareket olabilir; karşılaştırma "kaçırılanda daha çok mu" sorusunu sınar.
