# Test günleri 1-2 Aralık 2026: ön kayıt

Bu not, sürücünün işaret / puan dosyaları (`*_insan.gpkg`) gelmeden ve açılmadan, Claude dosyalarıyla AYNI gönderimde
yazıldı. Analiz kuralları sonuç görülmeden buraya sabitlendi.

## Girdiler

- Algoritma: sürüm 1.0, dondurma commit'i `a1b3b50b5d0f6d4e48ea420a3b4c0cbc10a0a95f` (30 Kasım 00:07 UTC). Tahminden önce
  denetlendi: tahmin yolundaki dosyalar (`tespit.py`, `uret.py`, `okuma.py`, `ortak.py`, `qgis/gpkg.py`, `qgis/sozluk.py`)
  dondurmadan beri değişmedi; 50 sınama geçti; `ayar.py --denetle` aynı değerleri verdi.
- Eşik: `veri/test/esik.json` = 10 m (29 Kasım). Basış gecikmesi payı yok.
- Ham dosyalar (sürücü 1-2 Aralık gecesi sürdü; gece yarısını geçince yeni gün dosyası açıldı):
  - `20261201`: 25 kayıt (22:41-23:58), `20261202`: 6 kayıt (00:00-00:07). 18 kesit (K11-K31; eksik kodlar silinen
    geçişler). Tek geçişli: K11, K16, K19 (trafik). Hepsi kumandalı sürüş protokolüyle, yalnız test sokakları (kullanıcı).
- Claude dosyaları içerik özetleri: 20261201 `900ba0e3…e16d`, 20261202 `5461338…6b23` (uret.py çıktısı).

## Birincil analiz

`python3 algoritma/karsilastir.py veri/test`: iki gün birlikte, bütün kayıtlar, 10 m (5 ve 15 m yan tabloda), şans düzeyi.
Konfor puanı: geçiş düzeyinde tam uyum, ±1 uyum, ortalama mutlak fark.

## Önceden bildirilen ek analizler (duyarlılık)

1. **Geliştirmeyle ilişkili sokaklar hariç:** K11 (Rızapaşa) ve K16 (Mühürdar Karakolu) 3 Kasım v1 sürüşünün güzergâhında
   (v1 eşikleri o sürüşle ayarlanmıştı; 1.0 o veriyi kullanmadı ama Claude o veriyi daha önce görmüştü). K16 ve K17
   (Moda Cd.) geliştirme sokaklarıyla (K10 Mühürdar Cad., K02 Moda Cad.) aynı caddenin başka kısımları (izlere en yakın
   57 m ve 75 m). Bu analizde K11, K16, K17'nin bütün geçişleri çıkarılır.
2. **Geliştirme izine yakın noktalar hariç:** herhangi bir geliştirme GPS izine (25 ve 28 Kasım) 15 m'den yakın işaretler ve
   Claude noktaları çıkarılır. Ölçüldü: yalnız K11 (Mühürdar Cad. ile kavşak) ve K21 gidiş (Ressam Şeref Akdik ile kavşak)
   geçişlerinin GPS noktalarının %19'u bu bölgede; öteki geçişler geliştirme izlerinden 30-234 m uzakta.

Ek analizler birincil sonucun yerini almaz; yalnız raporda yan yana verilir.

## Gösterim dosyası

`birlesik/mikromobilite_20261201-02_birlesik.gpkg`: iki günün ham özet katmanları (kayitlar, gps_noktalari) ve Claude
katmanları tek dosyada (`algoritma/birlestir.py`; ivme ve jiroskop gün dosyalarında). Yalnız QGIS'te bakmak için;
algoritma ve karşılaştırma gün dosyalarıyla çalışır.

Ek (1 Aralık, kullanıcı isteği): `birlesik/mikromobilite_20261201-02_claude_birlesik.gpkg` yalnız Claude katmanlarını içerir
(tam ham birleşikle birlikte açılınca güzergâh ve GPS noktaları iki kez görünmesin).
