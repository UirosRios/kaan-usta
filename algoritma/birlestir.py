"""Birden çok GeoPackage'ı QGIS'te bakmak için tek dosyada birleştirir (aynı adlı katmanlar alt alta eklenir).

Kullanım:
    python3 algoritma/birlestir.py <çıktı.gpkg> <girdi1.gpkg> <girdi2.gpkg> ... [--sensor]

- Yalnızca GÖSTERİM içindir: algoritma (`uret.py`) ve karşılaştırma (`karsilastir.py`) gün dosyalarıyla çalışır; test
  bekçileri (mühür, sıra) gün dosyalarına bakar. Çıktı adı `_ham/_insan/_claude.gpkg` ile bitmemeli ki taramalara girmesin.
- Ham sensör tabloları (ivme, jiroskop) çok büyük olduğu için varsayılan olarak alınmaz (`--sensor` ile alınır).
- `aciklamalar` satırları tekrarsız, `layer_styles` her katman için ilk dosyadan alınır.
- Girdilerin bayt olarak değişmediği, satırların aynen kopyalandığı varsayılır; `fid` yeniden verilir.
"""

import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ortak import VeriHatasi, ac  # noqa: E402

from gpkg import GeoPackage, Geometri  # noqa: E402  (qgis/gpkg.py)

SENSOR = ("ivme", "jiroskop")
YASAK_SONLAR = ("_ham.gpkg", "_insan.gpkg", "_claude.gpkg", "_karsilastirma.gpkg")


def birlestir(cikti, girdiler, sensor=False):
    if cikti.endswith(YASAK_SONLAR):
        raise VeriHatasi(f"çıktı adı {', '.join(YASAK_SONLAR)} ile bitmemeli (taramalara karışır): {cikti}")
    if os.path.abspath(cikti) in {os.path.abspath(g) for g in girdiler}:
        raise VeriHatasi("çıktı girdilerden biri olamaz")
    katmanlar = {}  # ad -> {'tur', 'alanlar', 'aciklama', 'satirlar', 'kapsam'}
    sira = []
    aciklama_satirlari, stiller, son = [], {}, []
    for yol in girdiler:
        db = ac(yol)
        icerik = {r[0]: r[1:] for r in db.execute(
            "SELECT table_name, data_type, description, last_change, min_x, min_y, max_x, max_y FROM gpkg_contents")}
        geo = {r[0]: r[1] for r in db.execute("SELECT table_name, geometry_type_name FROM gpkg_geometry_columns")}
        for ad, (veri_turu, aciklama, degisiklik, *kapsam) in icerik.items():
            son.append(degisiklik or "")
            if ad in SENSOR and not sensor:
                continue
            if ad == "aciklamalar":
                for r in db.execute('SELECT katman, alan, tur, birim, aciklama FROM "aciklamalar" ORDER BY fid'):
                    if r not in aciklama_satirlari:
                        aciklama_satirlari.append(r)
                continue
            if ad == "layer_styles":
                sut = [r[1] for r in db.execute('PRAGMA table_info("layer_styles")')]
                for r in db.execute('SELECT * FROM "layer_styles" ORDER BY fid'):
                    d = dict(zip(sut, r))
                    stiller.setdefault(d["f_table_name"], d["styleQML"])
                continue
            alanlar = [(r[1], r[2]) for r in db.execute(f'PRAGMA table_info("{ad}")') if r[1] not in ("fid", "geom")]
            k = katmanlar.get(ad)
            if k is None:
                k = katmanlar[ad] = {"tur": geo.get(ad), "alanlar": alanlar, "aciklama": aciklama, "satirlar": [],
                                     "kapsam": None}
                sira.append(ad)
            elif [a for a, _ in k["alanlar"]] != [a for a, _ in alanlar]:
                raise VeriHatasi(f"{ad}: {os.path.basename(yol)} dosyasında alanlar farklı")
            adlar = (["geom"] if k["tur"] else []) + [a for a, _ in alanlar]
            sutunlar = ", ".join(f'"{a}"' for a in adlar)
            for r in db.execute(f'SELECT {sutunlar} FROM "{ad}" ORDER BY fid'):
                if k["tur"]:
                    g = Geometri(r[0], tuple(kapsam)) if r[0] is not None else None
                    k["satirlar"].append((g,) + tuple(r[1:]))
                else:
                    k["satirlar"].append(tuple(r))
        db.close()
    gp = GeoPackage(cikti, max(son) if son else "1970-01-01T00:00:00.000Z")
    for ad in sira:
        k = katmanlar[ad]
        gp.katman(ad, k["tur"], k["alanlar"], k["aciklama"])
        bos = [s for s in k["satirlar"] if k["tur"] and s[0] is None]
        dolu = [s for s in k["satirlar"] if not (k["tur"] and s[0] is None)]
        if dolu:
            gp.ekle(ad, dolu)
        if bos:  # boş geometrili satırlar (ör. GPS'siz işaret)
            alan_adlari = ", ".join(f'"{a}"' for a, _ in k["alanlar"])
            gp.db.executemany(f'INSERT INTO "{ad}" ({alan_adlari}) VALUES ({", ".join("?" * len(k["alanlar"]))})',
                              [s[1:] for s in bos])
    gp.katman("aciklamalar", None, [("katman", "TEXT"), ("alan", "TEXT"), ("tur", "TEXT"), ("birim", "TEXT"),
                                    ("aciklama", "TEXT")], "Bu dosyadaki katman ve alanların açıklaması (veri sözlüğü).")
    gp.ekle("aciklamalar", aciklama_satirlari + [
        ("(dosya)", "birlestirme", "", "", "Gösterim için birleştirildi (algoritma/birlestir.py): "
         + ", ".join(os.path.basename(g) for g in girdiler)
         + ("" if sensor else ". Ham ivme ve jiroskop alınmadı; onlar gün dosyalarında.")),
    ])
    gp.stiller({a: q for a, q in stiller.items() if a in katmanlar}, "Gün dosyalarındaki stiller.")
    gp.kapat()
    return {ad: len(katmanlar[ad]["satirlar"]) for ad in sira}


def main():
    ap = argparse.ArgumentParser(description="GeoPackage'ları gösterim için tek dosyada birleştirir.")
    ap.add_argument("cikti")
    ap.add_argument("girdiler", nargs="+")
    ap.add_argument("--sensor", action="store_true", help="ham ivme ve jiroskop tablolarını da al")
    a = ap.parse_args()
    try:
        sayi = birlestir(a.cikti, a.girdiler, a.sensor)
    except VeriHatasi as e:
        print(f"HATA: {e}")
        sys.exit(1)
    print(a.cikti)
    for ad, n in sayi.items():
        print(f"  {ad}: {n} satır")


if __name__ == "__main__":
    main()
