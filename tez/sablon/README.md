# Tez şablonu (Word)

YTÜ İnşaat Fakültesi "Bitirme Çalışması Yazım Kılavuzu"na göre boş tez şablonu üretir. Kılavuz, resmî kapaklar ve
üretilen Word dosyası depoda değil (kapakta öğrenci numarası var; depo herkese açık).

- `sablon.js`: ön sayfalar (önsöz, içindekiler, simge / kısaltma / şekil / çizelge listeleri, özet, abstract) ve
  Bölüm 1-4 + Kaynaklar; biçimler, bölüm geçişleri, sayfa numaraları (kapak numarasız, ön sayfalar i, ii…, metin 1, 2…,
  arka kapak numarasız). Kapak ve arka kapak yer tutucu paragraftır.
- `kapak_ekle.py`: Harita Mühendisliği Bölümü'nün resmî ön / arka kapak docx'lerini yer tutucuların yerine koyar, kapak
  bilgilerini metin kutularına yazar, kutulardaki eski şablondan kalan görünmeyen satırları atar, başlık kutusunu
  büyütür (`baslik_kutu_pt`, uzun başlık 4 satır).

Kullanım (oturum klasöründe; `docx` npm paketi küreselde kurulu):

```bash
NODE_PATH=$(npm root -g) node tez/sablon/sablon.js govde.docx
python3 -c "import sys,zipfile; zipfile.ZipFile(sys.argv[1]).extractall(sys.argv[2])" govde.docx govde
# onkapak/ ve arkakapak/: resmî kapak docx'lerinin açılmış hâlleri; bilgiler.json: bilgiler_ornek.json gibi
python3 -I tez/sablon/kapak_ekle.py govde onkapak arkakapak bilgiler.json
(cd govde && zip -qXrD ../tez_sablonu.docx '[Content_Types].xml' _rels docProps word)
```

Kararlar: Times New Roman 12 nk, 1,5 satır, iki yana yaslı, girintisiz, paragraflar arası bir boş satır (18 nk);
bölüm başlıkları 13 nk, alt başlıklar 12 nk, kalın; kenar boşlukları üst / alt / sağ 2,5 cm, sol 3,5 cm (kapaklarda
resmî kapağın 2,5 cm'si). İçindekiler, şekil ve çizelge listeleri Word alanıdır: Word açılışta güncellemeyi sorar.
Şekil ve Çizelge Listesi "Şekil Yazısı" ve "Çizelge Yazısı" biçimlerinden oluşur.
