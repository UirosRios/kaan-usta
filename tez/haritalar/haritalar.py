"""Tezin haritaları (QGIS 4.2.3, başsız): Şekil 2.2 çalışma alanı, 2.3 eğitim verisi, 2.4 test verisi; Şekil 3.1 sürücünün
işaretleri ve algoritmanın noktaları, 3.2 doğru / kaçırılan / fazladan noktalar, 3.5 konfor puanları.

Kullanım (QGIS'in Python'uyla): haritalar.py <proje klasörü> [--png tez/sekiller] [--sekil 3_1 3_2]
Proje klasörüne tez_haritalari.gpkg (veri), iller.geojson ve tez_haritalari.qgz yazılır; dosyalar yan yana durursa proje her
bilgisayarda açılır. Sayfa boyu şeklin tezdeki boyudur (genişlik 15 cm), yazılar gerçek punto.

Veri: veri/gelistirme ve veri/test'teki ham dosyalar (geçiş çizgileri, GPS noktaları) ve sürücünün işaret dosyaları.
altlik.qlr.gz: kullanıcının QGIS projesindeki VersaTiles altlığı (OpenStreetMap verisi, dükkân sembolleri çıkarılmış).
iller.geojson: geoBoundaries gbOpen TUR ADM1 (kaynağı OpenStreetMap, CC BY-SA 2.0).
Bölüm 3: algoritmanın noktaları ve puanları *_claude.gpkg, eşleştirme *_karsilastirma.gpkg (10 m) dosyalarından.
Kesit kodları Çizelge 2.1 ve 2.2'dekiyle aynıdır; etiketlerin yeri elle ayarlandı (ETIKET).
"""

import argparse
import gzip
import math
import os
import re
import shutil
import sqlite3
import struct
import subprocess
import sys
import zipfile

from osgeo import ogr, osr
from qgis.core import (Qgis, QgsApplication, QgsCategorizedSymbolRenderer, QgsCoordinateReferenceSystem,
                       QgsCoordinateTransform, QgsFillSymbol, QgsFontUtils, QgsGraduatedSymbolRenderer, QgsLayerDefinition,
                       QgsLayoutExporter, QgsLayoutItemLabel, QgsLayoutItemLegend, QgsLayoutItemMap,
                       QgsLayoutItemMapGrid, QgsLayoutItemPicture, QgsLayoutItemScaleBar, QgsLayoutMeasurement, QgsLayoutPoint, QgsLayoutSize,
                       QgsLegendStyle, QgsLineSymbol, QgsMapLayerLegendUtils, QgsMarkerSymbol, QgsPalLayerSettings,
                       QgsPointXY, QgsPrintLayout, QgsProject, QgsProperty, QgsRectangle, QgsReferencedRectangle, QgsRendererCategory, QgsRendererRange,
                       QgsTextBackgroundSettings, QgsTextBufferSettings, QgsTextFormat, QgsVectorLayer,
                       QgsVectorLayerSimpleLabeling)
from qgis.PyQt.QtCore import QSizeF, Qt
from qgis.PyQt.QtGui import QColor, QFont

BURASI = os.path.dirname(os.path.abspath(__file__))
KOK = os.path.dirname(os.path.dirname(BURASI))
MM, PT = Qgis.LayoutUnit.Millimeters, Qgis.RenderUnit.Points
RMM = Qgis.RenderUnit.Millimeters
TM30, WGS = QgsCoordinateReferenceSystem("EPSG:5254"), QgsCoordinateReferenceSystem("EPSG:4326")
EGITIM, TEST = "#e0530f", "#1b64be"
KODLAR = {("20261125", "K01"): "E1", ("20261125", "K02"): "E2", ("20261125", "K03"): "E3", ("20261128", "K01"): "E4",
          ("20261128", "K02"): "E5", ("20261128", "K05"): "E6", ("20261128", "K07"): "E7", ("20261128", "K10"): "E8"}
SINIFLAR = [(0, 2.25, "#f7fbff", "0-2,3"), (2.25, 4.45, "#c8dcf0", "2,3-4,5"), (4.45, 6.65, "#73b2d8", "4,5-6,6"),
            (6.65, 8.85, "#2979b9", "6,6-8,8"), (8.85, 1e6, "#08306b", "8,8 ve üstü")]
# Kesit etiketleri, sokağa paralel: (kod, yazı, izdeki yer, yan, ize uzaklık m). İzdeki yer izin batı ucundan (kuzey-güney
# uzanan sokaklarda kuzey ucundan) orandır; yan K / G / D / B. Sokak adları tabelalardaki ve Çizelge 2.1-2.2'deki yazımla.
ETIKET = {
    "2.2": [(k, k, 0.5, y, 45) for k, y in (("E1", "D"), ("E2", "G"), ("E3", "B"), ("E4", "B"), ("E5", "B"), ("E6", "D"), ("E7", "K"), ("E8", "B"))],
    "2.3": [("E1", "E1 Derici Zeynel Sk.", 0.5, "B", 9), ("E2", "E2 Mahmutbaba Sk.", 0.5, "G", 7), ("E3", "E3 İrfan Bey Sk.", 0.45, "D", 7),
            ("E4", "E4 Hüseyinbey Sk.", 0.5, "B", 24), ("E5", "E5 Moda Cd.", 0.5, "B", 22), ("E6", "E6 Moda Bostanı Sk.", 0.5, "D", 24),
            ("E7", "E7 Ressam Şeref Akdik Sk.", 0.5, "G", 24), ("E8", "E8 Mühürdar Cd.", 0.5, "B", 22)],
    "2.4": [("K11", "K11 Rızapaşa Sk.", 0.35, "G", 12), ("K12", "K12 Fırıldak Sk.", 0.33, "B", 17), ("K13", "K13 Gürbüztürk Sk.", 0.27, "B", 18),
            ("K14", "K14 Cemal Süreya Sk.", 0.27, "D", 14), ("K15", "K15 Kilaptancı Sk.", 0.55, "B", 21),
            ("K16", "K16 Mühürdar~Karakolu Sk.", 0.34, "K", 15), ("K17", "K17 Moda Cd.", 0.65, "D", 15),
            ("K19", "K19 Tuğlacı Eminbey Sk.", 0.23, "K", 13), ("K19", "K19 Leylek Sk.", 0.8, "K", 11), ("K20", "K20 Ağabey Sk.", 0.6, "K", 20),
            ("K21", "K21 Muratbey Sk.", 0.45, "G", 23), ("K22", "K22 Neşe Sk.", 0.5, "G", 23), ("K24", "K24 Sivastopol Sk.", 0.48, "D", 19),
            ("K25", "K25 Kağnı Sk.", 0.7, "K", 14), ("K28", "K28 Cemal Süreya Sk.", 0.4, "B", 19),
            ("K29", "K29 İlter Ertüzün Sk.", 0.32, "D", 11), ("K29", "K29 Dr. Şakirpaşa Sk.", 0.52, "B", 18),
            ("K30", "K30 Hacı Hüssam Sk.", 0.48, "K", 14), ("K31", "K31 Zuhal Sk.", 0.5, "K", 12)],
    # Şekil 3.1 ve 3.5: küçük ölçek, yalnız kod; yerler hiçbir işareti, noktayı ya da izi örtmeyecek biçimde arandı
    "3.1": [(k, k, o, y, u) for k, o, y, u in (
        ("K11", 0.35, "B", 22), ("K12", 0.25, "D", 24), ("K13", 0.35, "B", 32), ("K14", 0.35, "B", 24), ("K15", 0.25, "B", 32),
        ("K16", 0.05, "B", 18), ("K17", 0.55, "D", 24), ("K19", 0.6, "D", 20), ("K20", 0.5, "B", 22), ("K21", 0.5, "B", 34),
        ("K22", 0.4, "B", 32), ("K24", 0.5, "D", 24), ("K25", 0.5, "B", 16), ("K28", 0.55, "B", 28), ("K29", 0.5, "D", 22),
        ("K30", 0.45, "D", 24), ("K31", 0.5, "D", 18))],
}
# Bölüm 3: sınıf renkleri kullanıcının QGIS projesindeki gibi; puanlarda 1 (en kötü) en koyu, sarsıntı haritalarıyla aynı dil
SONUC = [("dogru", "Doğru", "circle", "#1ec51f", 2.3, 63), ("kacirilan", "Kaçırılan", "triangle", "#ff9100", 2.8, 35),
         ("fazladan", "Fazladan", "star", "#db1e2a", 3.1, 37)]
PUAN_RENK = {1: "#08306b", 2: "#2979b9", 3: "#73b2d8", 4: "#c8dcf0", 5: "#ffffff"}
PUAN_SAYI = {"surucu": [6, 14, 9, 2, 0], "algoritma": [8, 18, 2, 1, 2]}
YALNIZ_KOD = ("2.2", "3.1")
# altlıkta gösterilmeyen adlar: sürülen sokakların adı etikette, tezdeki yazımla
ALTLIKTA_YOK = ("Rıza Paşa|Fırıldak|Gürbüz ?Türk|Cemal Süreya|K[ıi]laptancı|Mühürdar Karakolu|Leylek|Tuğlacı Emin ?bey|Ağabey|Murat ?Bey|"
                "Neşe|Sivastopol|Kağnı|Şakir ?Paşa|İlter Ertüzün|Hacı Hüss?am|Zuhal|Derici Zeynel|Mahmut ?Baba|İrfan Bey|Hüseyin ?Bey|"
                "Moda Bostanı|Şeref Akdik")


# ------------------------------------------------------------------------------------------------ veri
def cizgi_noktalari(blob):
    """GeoPackage çizgi blobundan (boylam, enlem) noktaları."""
    zarf = (blob[3] >> 1) & 7
    i = 8 + {0: 0, 1: 32, 2: 48, 3: 48, 4: 64}[zarf]
    uc = "<" if blob[i] == 1 else ">"
    tur, n = struct.unpack(uc + "II", blob[i + 1:i + 9])
    assert tur == 2, tur
    d = struct.unpack(uc + f"{2 * n}d", blob[i + 9:i + 9 + 16 * n])
    return list(zip(d[::2], d[1::2]))


def veri_oku():
    gecis, gps, isaret = [], [], []
    for kume, ust in (("egitim", "gelistirme"), ("test", "test")):
        for gun in sorted(g for g in os.listdir(os.path.join(KOK, "veri", ust)) if g.startswith("2026")):
            taban = os.path.join(KOK, "veri", ust, gun, f"mikromobilite_{gun}")
            c = sqlite3.connect(f"file:{taban}_ham.gpkg?mode=ro", uri=True)
            kod = {}
            for no, kesit, yon, bas, geom in c.execute(
                    "select kayit_no, kesit, yon, baslangic_yerel, geom from kayitlar order by baslangic_yerel"):
                kod[no] = KODLAR[(gun, kesit)] if kume == "egitim" else kesit
                gecis.append((kume, kod[no], no, yon, bas, cizgi_noktalari(geom)))
            for no, t, rms, geom in c.execute("select kayit_no, t_s, dikey_rms, geom from gps_noktalari order by kayit_no, t_s"):
                gps.append((kume, kod[no], no, t, rms, struct.unpack("<dd", geom[-16:])))
            c = sqlite3.connect(f"file:{taban}_insan.gpkg?mode=ro", uri=True)
            for no, t, geom in c.execute("select kayit_no, t_s, geom from insan_cukurlar order by kayit_no, t_s"):
                isaret.append((kume, kod[no], no, t, None, struct.unpack("<dd", geom[-16:])))
    return gecis, gps, isaret


def bolum3_oku():
    """Algoritmanın noktaları, 10 m'lik eşleştirmenin sonucu ve geçiş başına iki konfor puanı (test gecesi)."""
    nokta, sonuc, puan = [], [], []
    for gun in ("20261201", "20261202"):
        taban = os.path.join(KOK, "veri", "test", gun, f"mikromobilite_{gun}")
        ac = lambda ad: sqlite3.connect(f"file:{taban}_{ad}.gpkg?mode=ro", uri=True)
        for no, kod, t, geom in ac("claude").execute("select kayit_no, kesit, t_s, geom from claude_cukurlar order by kayit_no, t_s"):
            nokta.append((kod, no, t, struct.unpack("<dd", geom[-16:])))
        c = ac("karsilastirma")
        for no, kod, t, geom in c.execute("select kayit_no, kesit, insan_t_s, geom from eslesmeler where esik_m = 10"):
            sonuc.append(("dogru", kod, no, t, cizgi_noktalari(geom)[0]))  # çizginin başı sürücünün işareti
        for s, no, kod, t, geom in c.execute("select sonuc, kayit_no, kesit, t_s, geom from eslesmeyenler where esik_m = 10"):
            sonuc.append((s, kod, no, t, struct.unpack("<dd", geom[-16:])))
        surucu = dict(ac("insan").execute("select kayit_no, puan from insan_puanlar"))
        algoritma = dict(ac("claude").execute("select kayit_no, puan from claude_puanlar"))
        c = ac("ham")
        for no, kod, yon in c.execute("select kayit_no, kesit, yon from kayitlar order by kayit_no").fetchall():
            g = [(h, struct.unpack("<dd", b[-16:])) for h, b in
                 c.execute("select hiz_kmh, geom from gps_noktalari where kayit_no = ? order by t_s", (no,))]
            hareket = [i for i, (h, _) in enumerate(g) if h is not None and h >= 3]  # duruştaki konum titremesi çizilmez
            puan.append((kod, no, yon, surucu[no], algoritma[no], [q for _, q in g[hareket[0]:hareket[-1] + 1]]))
    say = lambda i: [sum(1 for p in puan if p[i] == k) for k in range(1, 6)]
    assert (say(3), say(4)) == (PUAN_SAYI["surucu"], PUAN_SAYI["algoritma"]), (say(3), say(4))
    assert [sum(1 for s in sonuc if s[0] == x[0]) for x in SONUC] == [x[5] for x in SONUC] and len(nokta) == 100
    return nokta, sonuc, puan


def etiket_noktasi(noktalar, oran, yan, uzaklik):
    """İzdeki yerin yanında uzaklik metre ötedeki nokta ve yazının saat yönünde dönüşü (derece)."""
    k = math.cos(math.radians(noktalar[0][1])) * 111195
    x0, y0 = noktalar[0]
    xy = [((x - x0) * k, (y - y0) * 111195) for x, y in noktalar]
    dx, dy = xy[-1][0] - xy[0][0], xy[-1][1] - xy[0][1]
    if (dx < 0) if abs(dx) > abs(dy) else (dy > 0):  # batıdan doğuya ya da kuzeyden güneye
        xy.reverse()
    boy = [0]
    for a, b in zip(xy, xy[1:]):
        boy.append(boy[-1] + math.dist(a, b))

    def yer(h):
        h = min(max(h, 0), boy[-1])
        i = max(j for j in range(len(boy) - 1) if boy[j] <= h)
        u = (h - boy[i]) / ((boy[i + 1] - boy[i]) or 1)
        return [xy[i][j] + u * (xy[i + 1][j] - xy[i][j]) for j in (0, 1)]

    h = oran * boy[-1]
    a, b, m = yer(h - 18), yer(h + 18), yer(h)
    ux, uy = (b[0] - a[0]) / math.dist(a, b), (b[1] - a[1]) / math.dist(a, b)
    nx, ny = -uy, ux
    hx, hy = {"K": (0, 1), "G": (0, -1), "D": (1, 0), "B": (-1, 0)}[yan]
    if nx * hx + ny * hy < 0:
        nx, ny = -nx, -ny
    aci = math.degrees(math.atan2(uy, ux))
    while aci > 105:
        aci -= 180
    while aci <= -75:
        aci += 180
    x, y = m[0] + uzaklik * nx, m[1] + uzaklik * ny
    return (x0 + x / k, y0 + y / 111195), -aci


def gpkg_yaz(yol):
    gecis, gps, isaret = veri_oku()
    if os.path.exists(yol):
        os.remove(yol)
    ds = ogr.GetDriverByName("GPKG").CreateDataSource(yol)
    srs = osr.SpatialReference()
    srs.ImportFromEPSG(4326)
    srs.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)

    def katman(ad, tur, alanlar, satirlar):
        k = ds.CreateLayer(ad, srs, tur)
        for a, t in alanlar:
            k.CreateField(ogr.FieldDefn(a, t))
        ds.StartTransaction()
        for degerler, noktalar in satirlar:
            f = ogr.Feature(k.GetLayerDefn())
            for (a, _), v in zip(alanlar, degerler):
                if v is not None:
                    f.SetField(a, v)
            g = ogr.Geometry(tur)
            for x, y in noktalar:
                g.AddPoint_2D(x, y)
            f.SetGeometry(g)
            k.CreateFeature(f)
        ds.CommitTransaction()

    M, S = ogr.OFTString, ogr.OFTReal
    # eğitim ve test ayrı katmanlarda: aynı katman iki süzgeçle açılınca QGIS'in dosya bağlantıları birbirini bozuyor
    for kume in ("egitim", "test"):
        katman(kume + "_gecis", ogr.wkbLineString, [("kod", M), ("kayit_no", M), ("yon", M), ("baslangic", M)],
               [(g[1:5], g[5]) for g in gecis if g[0] == kume])
        katman(kume + "_gps", ogr.wkbPoint, [("kod", M), ("kayit_no", M), ("t_s", S), ("dikey_rms", S)],
               [(n[1:5], [n[5]]) for n in gps if n[0] == kume])
        katman(kume + "_isaret", ogr.wkbPoint, [("kod", M), ("kayit_no", M), ("t_s", S)],
               [(n[1:4], [n[5]]) for n in isaret if n[0] == kume])
    nokta, sonuc, puan = bolum3_oku()
    katman("test_nokta", ogr.wkbPoint, [("kod", M), ("kayit_no", M), ("t_s", S)], [(n[:3], [n[3]]) for n in nokta])
    for ad in [x[0] for x in SONUC]:
        katman("test_" + ad, ogr.wkbPoint, [("kod", M), ("kayit_no", M), ("t_s", S)], [(s[1:4], [s[4]]) for s in sonuc if s[0] == ad])
    for ad, i in (("surucu", 3), ("algoritma", 4)):
        # kötü puanlı geçiş üstte çizilsin diye iyi puandan kötüye sıralı
        katman("test_puan_" + ad, ogr.wkbLineString, [("kod", M), ("kayit_no", M), ("yon", M), ("puan", ogr.OFTInteger)],
               [((*q[:3], q[i]), q[5]) for q in sorted(puan, key=lambda q: -q[i])])
    ilk = {}
    for kume, kod, _, yon, _, nokta in gecis:
        if kod not in ilk or (yon == "gidis" and ilk[kod][1] != "gidis"):
            ilk[kod] = (kume, yon, nokta)
    for harita, yerler in ETIKET.items():
        satir = []
        for kod, metin, *yer in yerler:
            nokta, donus = etiket_noktasi(ilk[kod][2], *yer)
            satir.append(((kod, metin.replace("~", "\n"), 0.0 if harita in YALNIZ_KOD else donus), [nokta]))
        assert {s[0][0] for s in satir} == {k for k in ilk if (ilk[k][0] == "test") == (harita in ("2.4", "3.1"))}
        katman("etiket_" + harita.replace(".", "_"), ogr.wkbPoint, [("kod", M), ("yazi", M), ("donus", S)], satir)
    katman("calisma_yeri", ogr.wkbPoint, [("ad", M)], [(("Çalışma alanı",), [(29.026, 40.9857)])])
    ds.Close()


# ------------------------------------------------------------------------------------------------ katmanlar
def yazi(punto, kalin=False, renk="#191919", hale=0.0, egik=False):
    f = QFont("Arial")
    f.setBold(kalin)
    f.setItalic(egik)
    t = QgsTextFormat()
    t.setFont(f)
    t.setSize(punto)
    t.setSizeUnit(PT)
    t.setColor(QColor(renk))
    if hale:
        b = QgsTextBufferSettings()
        b.setEnabled(True)
        b.setSize(hale)
        b.setSizeUnit(RMM)
        b.setColor(QColor("white"))
        t.setBuffer(b)
    return t


def cizgi(renk, kalinlik):
    return QgsLineSymbol.createSimple({"color": renk, "width": str(kalinlik), "capstyle": "round", "joinstyle": "round"})


def katman_ekle(p, kaynak, ad):
    l = QgsVectorLayer(kaynak, ad, "ogr")
    assert l.isValid(), kaynak
    p.addMapLayer(l, False)
    return l


def etiketle(l, alan, bicim, zeminli=False):
    s = QgsPalLayerSettings()
    s.fieldName, s.placement = alan, Qgis.LabelPlacement.OverPoint
    s.quadOffset = Qgis.LabelQuadrantPosition.Over
    s.multilineAlign = Qgis.LabelMultiLineAlignment.Center
    if not zeminli:
        dd = s.dataDefinedProperties()
        dd.setProperty(QgsPalLayerSettings.Property.LabelRotation, QgsProperty.fromField("donus"))
        s.setDataDefinedProperties(dd)
    if zeminli:
        z = QgsTextBackgroundSettings()
        z.setEnabled(True)
        z.setType(QgsTextBackgroundSettings.ShapeType.ShapeRectangle)
        z.setSizeType(QgsTextBackgroundSettings.SizeType.SizeBuffer)
        z.setSize(QSizeF(0.55, 0.25))
        z.setSizeUnit(RMM)
        z.setRadii(QSizeF(0.6, 0.6))
        z.setRadiiUnit(RMM)
        z.setFillColor(QColor("white"))
        z.setStrokeColor(QColor("#555555"))
        z.setStrokeWidth(0.12)
        z.setStrokeWidthUnit(RMM)
        bicim.setBackground(z)
    s.setFormat(bicim)
    y = s.placementSettings()
    y.setOverlapHandling(Qgis.LabelOverlapHandling.AllowOverlapIfRequired)
    s.setPlacementSettings(y)
    s.priority = 10
    o = s.obstacleSettings()
    o.setIsObstacle(True)
    o.setFactor(2)
    s.setObstacleSettings(o)
    l.setLabeling(QgsVectorLayerSimpleLabeling(s))
    l.setLabelsEnabled(True)


def engel(l, agirlik):
    """Sokak adları bu işaretlerden kaçmaya çalışır."""
    s = QgsPalLayerSettings()
    s.drawLabels = False
    o = s.obstacleSettings()
    o.setIsObstacle(True)
    o.setFactor(agirlik)
    s.setObstacleSettings(o)
    l.setLabeling(QgsVectorLayerSimpleLabeling(s))
    l.setLabelsEnabled(True)


def altlik_yazilari(l, oran):
    """Altlığın yazıları ekran için; 15 cm'lik şekilde büyük kalıyor. Küçültülür, durak adları kapatılır."""
    P = QgsPalLayerSettings.Property.Size
    e = l.labeling().clone()
    yeni = []
    for s in e.styles():
        if s.layerName() == "public_transport":
            s.setEnabled(False)
        if s.layerName() == "street_labels":
            s.setFilterExpression(f"({s.filterExpression() or 'true'}) AND NOT regexp_match(coalesce(\"name\", ''), '{ALTLIKTA_YOK}')")
        a = s.labelSettings()
        dd = a.dataDefinedProperties()
        if dd.isActive(P):
            dd.setProperty(P, QgsProperty.fromExpression(f"({dd.property(P).asExpression()}) * {oran}"))
            a.setDataDefinedProperties(dd)
        a.fieldName = a.fieldName.replace('upper("name")', "upper(replace(\"name\", 'i', 'İ'))")
        b = a.format()
        b.setSize(b.size() * oran)
        h = b.buffer()
        h.setSize(h.size() * oran)
        b.setBuffer(h)
        a.setFormat(b)
        s.setLabelSettings(a)
        yeni.append(s)
    e.setStyles(yeni)
    l.setLabeling(e)


def katmanlari_kur(p, klasor):
    g = os.path.join(klasor, "tez_haritalari.gpkg") + "|layername="
    K = {}
    ok, hata = QgsLayerDefinition.loadLayerDefinition(os.path.join(klasor, "altlik.qlr"), p, p.layerTreeRoot())
    assert ok, hata
    K["altlik"] = [l for l in p.mapLayers().values() if l.name().startswith("VersaTiles")][0]
    altlik_yazilari(K["altlik"], 0.62)
    kok = p.layerTreeRoot()
    kok.removeAllChildren()
    p.addMapLayer(K["altlik"], False)
    for kume, ad, renk in (("egitim", "Eğitim", EGITIM), ("test", "Test", TEST)):
        l = K["iz_" + kume] = katman_ekle(p, g + kume + "_gecis", f"{ad} geçişleri")
        l.renderer().setSymbol(cizgi(renk, 0.9))
        engel(l, 2)
        l = K["yol_" + kume] = katman_ekle(p, g + kume + "_gecis", f"{ad} güzergâhı (ince)")
        l.renderer().setSymbol(cizgi("#a47158", 0.2))
        engel(l, 2)
        l = K["gps_" + kume] = katman_ekle(p, g + kume + "_gps", f"{ad}: konum noktaları")
        ar = []
        for a, b, r, e in SINIFLAR:
            s = QgsMarkerSymbol.createSimple({"name": "circle", "color": r, "size": "1.25", "outline_color": "#35506b",
                                              "outline_width": "0.08"})
            ar.append(QgsRendererRange(a, b, s, e))
        l.setRenderer(QgsGraduatedSymbolRenderer("dikey_rms", ar))
        l = K["isaret_" + kume] = katman_ekle(p, g + kume + "_isaret", f"{ad}: sürücünün çukur işaretleri")
        l.renderer().setSymbol(QgsMarkerSymbol.createSimple(
            {"name": "triangle", "color": "#ff8ee2", "size": "2.5", "outline_color": "#801119", "outline_width": "0.28"}))
        engel(l, 0.6)
    for no in ETIKET:
        l = K["etiket_" + no] = katman_ekle(p, g + "etiket_" + no.replace(".", "_"), f"Kesit kodları (Şekil {no})")
        l.renderer().setSymbol(QgsMarkerSymbol.createSimple({"name": "circle", "size": "0", "color": "0,0,0,0", "outline_style": "no"}))
        if no in YALNIZ_KOD:
            etiketle(l, "kod", yazi(7.5, True), True)
        else:
            etiketle(l, "yazi", yazi(6.8, True, hale=0.6))
    l = K["nokta_test"] = katman_ekle(p, g + "test_nokta", "Test: algoritmanın noktaları")
    l.renderer().setSymbol(QgsMarkerSymbol.createSimple(
        {"name": "star", "color": "#db1e2a", "size": "2.7", "outline_color": "#4d0a0f", "outline_width": "0.12"}))
    engel(l, 0.6)
    for ad, isim, sekil, renk, boy, _ in SONUC:
        l = K[ad] = katman_ekle(p, g + "test_" + ad, f"Test: {isim.lower()} noktalar (10 m)")
        l.renderer().setSymbol(QgsMarkerSymbol.createSimple({"name": sekil, "color": renk, "size": str(boy), "outline_color": "#232323",
                                                            "outline_width": "0.12"}))
        engel(l, 0.6)
    for ad, isim in (("surucu", "Sürücünün"), ("algoritma", "Algoritmanın")):
        l = K["puan_" + ad] = katman_ekle(p, g + "test_puan_" + ad, f"{isim} konfor puanı")
        kat = []
        for k, r in PUAN_RENK.items():
            s, ic = cizgi("#26384a", 1.35), cizgi(r, 0.95)
            s.appendSymbolLayer(ic.symbolLayer(0).clone())  # ic değişkende dursun: geçici nesne erken silinince QGIS çöküyor
            for i in range(2):  # gidiş ve dönüş yan yana: yolculuk yönüne göre sağa
                s.symbolLayer(i).setOffset(0.72)
                s.symbolLayer(i).setOffsetUnit(RMM)
            kat.append(QgsRendererCategory(k, s, str(k)))
        l.setRenderer(QgsCategorizedSymbolRenderer("puan", kat))
        engel(l, 2)
    l = K["iller"] = katman_ekle(p, os.path.join(klasor, "iller.geojson"), "İl sınırları")
    kat = [QgsRendererCategory("İstanbul", QgsFillSymbol.createSimple({"color": "#a9a9a4", "outline_color": "#6b6b66", "outline_width": "0.12"}), "İstanbul"),
           QgsRendererCategory(None, QgsFillSymbol.createSimple({"color": "#e9e8e4", "outline_color": "#b9b8b2", "outline_width": "0.12"}), "Komşu iller")]
    l.setRenderer(QgsCategorizedSymbolRenderer("ad", kat))
    l = K["yer"] = katman_ekle(p, g + "calisma_yeri", "Çalışma alanının yeri")
    l.renderer().setSymbol(QgsMarkerSymbol.createSimple({"name": "circle", "color": "#d0021b", "size": "1.9", "outline_color": "#ffffff", "outline_width": "0.25"}))
    for baslik, uyeler in (("Şekil 2.2 Çalışma alanı", ["etiket_2.2", "iz_egitim", "iz_test"]),
                           ("Şekil 2.3 Eğitim verisi", ["etiket_2.3", "isaret_egitim", "gps_egitim", "yol_egitim"]),
                           ("Şekil 2.4 Test verisi", ["etiket_2.4", "isaret_test", "gps_test", "yol_test"]),
                           ("Şekil 3.1 İşaretler ve noktalar", ["etiket_3.1", "nokta_test"]),
                           ("Şekil 3.2 Doğru, kaçırılan, fazladan", ["fazladan", "kacirilan", "dogru"]),
                           ("Şekil 3.5 Konfor puanları", ["puan_surucu", "puan_algoritma"]),
                           ("İstanbul", ["yer", "iller"])):
        gr = kok.addGroup(baslik)
        for u in uyeler:
            gr.addLayer(K[u])
        gr.setItemVisibilityChecked(baslik.startswith("Şekil 2.2"))
        gr.setExpanded(False)
    kok.addLayer(K["altlik"])
    return K


# ------------------------------------------------------------------------------------------------ düzen
class Duzen:
    """Ölçüleri mm olan bir sayfa: harita, koordinat kenarı, lejant, ölçek, kuzey oku, yazı."""

    def __init__(self, p, ad, en, boy):
        self.L = QgsPrintLayout(p)
        self.L.initializeDefaults()
        self.L.setName(ad)
        self.L.pageCollection().page(0).setPageSize(QgsLayoutSize(en, boy, MM))
        self.L.renderContext().setDpi(300)
        p.layoutManager().addLayout(self.L)

    def yerlestir(self, it, x, y, en=None, boy=None):
        self.L.addLayoutItem(it)
        it.attemptMove(QgsLayoutPoint(x, y, MM))
        if en is not None:
            it.attemptResize(QgsLayoutSize(en, boy, MM))
        return it

    def harita(self, ad, kutu, merkez, olcek, katmanlar, crs=TM30, zemin="#ffffff"):
        x, y, en, boy = kutu
        h = QgsLayoutItemMap(self.L)
        h.setId(ad)
        self.yerlestir(h, x, y, en, boy)
        h.setCrs(crs)
        w, v = en * olcek / 2000, boy * olcek / 2000
        h.setExtent(QgsRectangle(merkez.x() - w, merkez.y() - v, merkez.x() + w, merkez.y() + v))
        h.setLayers(katmanlar)
        h.setKeepLayerSet(True)
        h.setFrameEnabled(True)
        h.setFrameStrokeWidth(QgsLayoutMeasurement(0.18, MM))
        h.setBackgroundColor(QColor(zemin))
        assert abs(h.scale() / olcek - 1) < 0.01, (h.scale(), olcek)
        return h

    def koordinat(self, h, aralik, basamak, kenarlar=("sol", "alt")):
        g = QgsLayoutItemMapGrid("Koordinat (EPSG:4326)", h)
        G = QgsLayoutItemMapGrid
        g.setCrs(WGS)
        g.setIntervalX(aralik)
        g.setIntervalY(aralik)
        g.setStyle(G.GridStyle.FrameAnnotationsOnly)
        g.setFrameStyle(G.FrameStyle.ExteriorTicks)
        g.setFrameWidth(0.9)
        g.setFramePenSize(0.15)
        g.setAnnotationEnabled(True)
        g.setAnnotationFormat(G.AnnotationFormat.CustomFormat)
        g.setAnnotationExpression(f"format_number(@grid_number, {basamak}, 'tr') || '° ' || "
                                  "if(@grid_axis = 'x', 'D', 'K')")
        g.setAnnotationTextFormat(yazi(6.5))
        g.setAnnotationFrameDistance(0.5)
        for ad, k in (("sol", G.BorderSide.Left), ("sag", G.BorderSide.Right), ("ust", G.BorderSide.Top), ("alt", G.BorderSide.Bottom)):
            tur = G.DisplayMode.LatitudeOnly if ad in ("sol", "sag") else G.DisplayMode.LongitudeOnly
            g.setAnnotationDisplay(tur if ad in kenarlar else G.DisplayMode.HideAll, k)
            g.setFrameDivisions(tur, k)
            g.setAnnotationPosition(G.AnnotationPosition.OutsideMapFrame, k)
        g.setAnnotationDirection(G.AnnotationDirection.Vertical, G.BorderSide.Left)
        g.setAnnotationDirection(G.AnnotationDirection.VerticalDescending, G.BorderSide.Right)
        h.grids().addGrid(g)

    def yazi(self, metin, x, y, en, boy, bicim, yatay=Qt.AlignmentFlag.AlignLeft, zemin=None):
        t = QgsLayoutItemLabel(self.L)
        t.setText(metin)
        t.setTextFormat(bicim)
        t.setMarginX(0.4)
        t.setMarginY(0)
        t.setHAlign(yatay)
        t.setVAlign(Qt.AlignmentFlag.AlignVCenter)
        if zemin:
            t.setBackgroundEnabled(True)
            t.setBackgroundColor(QColor(*zemin))
        return self.yerlestir(t, x, y, en, boy)

    def olcek(self, h, birim, alt, sag=None, sol=None):
        s = QgsLayoutItemScaleBar(self.L)
        self.L.addLayoutItem(s)
        s.setLinkedMap(h)
        s.setStyle("Single Box")
        s.setUnits(Qgis.DistanceUnit.Meters)
        s.setUnitLabel("m")
        s.setUnitsPerSegment(birim)
        s.setNumberOfSegments(2)
        s.setNumberOfSegmentsLeft(0)
        s.setHeight(1.1)
        s.setLabelBarSpace(0.7)
        s.setBoxContentSpace(0.9)
        s.setTextFormat(yazi(6.5))
        s.setBackgroundEnabled(True)
        s.setBackgroundColor(QColor(255, 255, 255, 235))
        s.update()
        s.attemptResize(QgsLayoutSize(1, 1, MM))  # en küçük boyuna oturur
        s.attemptMove(QgsLayoutPoint(sol if sag is None else sag - s.rect().width(), alt - s.rect().height(), MM))
        return s

    def kuzey(self, h, x, y, boy=11):
        r = QgsLayoutItemPicture(self.L)
        r.setPicturePath(":/images/north_arrows/layout_default_north_arrow.svg")
        r.setLinkedMap(h)
        r.setNorthMode(QgsLayoutItemPicture.NorthMode.TrueNorth)
        r.setBackgroundEnabled(False)
        return self.yerlestir(r, x, y, boy, boy)

    def lejant(self, h, girdiler, x, y, sag=False, alt=False, ust_baslik=None):
        l = QgsLayoutItemLegend(self.L)
        self.L.addLayoutItem(l)
        l.setSyncMode(Qgis.LegendSyncMode.Manual)
        l.setLinkedMap(h)
        kok = l.model().rootGroup()
        kok.removeAllChildren()
        l.setWrapString("~")
        for katman, baslik, siniflar in girdiler:
            d = kok.addLayer(katman)
            d.setCustomProperty("legend/title-label", baslik)
            if siniflar:
                for i, s in enumerate(siniflar):
                    QgsMapLayerLegendUtils.setLegendNodeUserLabel(d, i, s)
            l.model().refreshLayerLegend(d)
        S = Qgis.LegendComponent
        for bilesen in (S.Title, S.Group, S.Subgroup, S.SymbolLabel):
            st = l.style(bilesen)
            st.setTextFormat(yazi(8.5, True) if bilesen == S.Title else yazi(7))
            l.setStyle(bilesen, st)
        ust = QgsLegendStyle.Side.Top
        l.rstyle(S.Title).setMargin(QgsLegendStyle.Side.Bottom, 0.8 if ust_baslik else 0)
        if ust_baslik:
            l.setTitle(ust_baslik)
        l.rstyle(S.Subgroup).setMargin(ust, 1.2)
        l.rstyle(S.Symbol).setMargin(ust, 0.5)
        l.setSymbolWidth(4.5)
        l.setSymbolHeight(2.4)
        l.setBoxSpace(1.3)
        l.setBackgroundEnabled(True)
        l.setBackgroundColor(QColor(255, 255, 255))
        l.setFrameEnabled(True)
        l.setFrameStrokeWidth(h.frameStrokeWidth())
        l.adjustBoxSize()
        w, b = l.rect().width(), l.rect().height()
        l.attemptMove(QgsLayoutPoint(x - w if sag else x, y - b if alt else y, MM))
        return l


ATIF = "Altlık: © OpenStreetMap katkıcıları"


def merkez(p, noktalar, dx=0, dy=0):
    t = QgsCoordinateTransform(WGS, TM30, p)
    q = [t.transform(QgsPointXY(*n)) for n in noktalar]
    x, y = [a.x() for a in q], [a.y() for a in q]
    print("   kapsam %.0f x %.0f m" % (max(x) - min(x), max(y) - min(y)))
    return QgsPointXY((min(x) + max(x)) / 2 + dx, (min(y) + max(y)) / 2 + dy)


def duzenleri_kur(p, K, gecis, gps, isaret):
    n = {(k, ad): sum(1 for s in liste if s[0] == k) for k in ("egitim", "test") for ad, liste in (("gecis", gecis), ("gps", gps), ("isaret", isaret))}
    print("sayılar", n)
    assert [n[k, a] for k in ("egitim", "test") for a in ("gecis", "gps", "isaret")] == [19, 820, 51, 31, 1481, 98]
    yer = lambda secim: [s[5] for s in gps if secim(s)]
    sinif = [s[3] for s in SINIFLAR]
    SOL, SAG = 5, 149.6

    # Şekil 2.2
    boy = 160
    D = Duzen(p, "sekil_2_2_calisma_alani", 150, boy + 5.2)
    h = D.harita("Çalışma alanı", (SOL, 0.4, SAG - SOL, boy), merkez(p, yer(lambda s: True)), 10000,
                 [K["etiket_2.2"], K["iz_egitim"], K["iz_test"], K["altlik"]])
    D.koordinat(h, 0.005, 3)
    ie, ib = 52, 33
    ix, iy = SAG - ie, 0.4 + boy - ib
    D.harita("İstanbul", (ix, iy, ie, ib), QgsCoordinateTransform(WGS, TM30, p).transform(QgsPointXY(28.98, 41.18)), 3700000,
                 [K["yer"], K["iller"]], zemin="#dce8f1")
    D.yazi("İstanbul", ix + 9, iy + 11.5, 16, 3.5, yazi(7, True))
    D.yazi("Karadeniz", ix + 31, iy + 4.5, 17, 3.2, yazi(6.5, egik=True, renk="#44617c"))
    D.yazi("Marmara Denizi", ix + 6, iy + 27.5, 20, 3.2, yazi(6.5, egik=True, renk="#44617c"))
    D.lejant(h, [(K["iz_egitim"], "Eğitim sokakları (E1-E8)", None), (K["iz_test"], "Test sokakları (K11-K31)", None),
                 (K["yer"], "Çalışma alanının İstanbul'daki yeri", None)], SOL, 0.4)
    D.kuzey(h, SOL + 2, 17)
    D.olcek(h, 100, 0.4 + boy - 4.2, sag=ix - 0.6)
    D.yazi(ATIF, ix - 40.6, 0.4 + boy - 3.8, 40, 3.2, yazi(6), Qt.AlignmentFlag.AlignRight, (255, 255, 255, 235))

    # Şekil 2.3
    boy = 134
    D = Duzen(p, "sekil_2_3_egitim", 150, boy + 5.2)
    a_en = 96
    moda = lambda s: s[0] == "egitim" and s[1] not in ("E1", "E2", "E3")
    sogut = lambda s: s[1] in ("E1", "E2", "E3")
    kat = [K["etiket_2.3"], K["isaret_egitim"], K["gps_egitim"], K["yol_egitim"], K["altlik"]]
    h = D.harita("Moda", (SOL, 0.4, a_en, boy), merkez(p, yer(moda), dy=-9), 6000, kat)
    D.koordinat(h, 0.002, 3)
    bx = SOL + a_en + 3
    b_en, b_boy = SAG - 5 - bx, 74
    b = D.harita("Söğütlüçeşme", (bx, 0.4, b_en, b_boy), merkez(p, yer(sogut), dx=2, dy=-6), 2000, kat)
    D.koordinat(b, 0.0005, 4, ("sag", "alt"))
    D.yazi("A: Moda", SOL + 0.3, 0.7, 14, 4, yazi(8, True), zemin=(255, 255, 255, 235))
    D.yazi("B: Söğütlüçeşme", bx + 0.3, 0.7, 25, 4, yazi(8, True), zemin=(255, 255, 255, 235))
    D.lejant(h, [(K["isaret_egitim"], f"Sürücünün çukur işareti~({n['egitim', 'isaret']} işaret)", None),
                 (K["gps_egitim"], f"Konum noktası: dikey sarsıntı (m/s²)~(saniyede bir, {n['egitim', 'gps']} nokta)", sinif),
                 (K["yol_egitim"], f"Sürülen güzergâh ({n['egitim', 'gecis']} geçiş)", None)], bx, b_boy + 9)
    D.kuzey(h, SOL + a_en - 11.5, 1.5)
    D.olcek(h, 50, 0.4 + boy - 4.2, sag=SOL + a_en - 0.6)
    D.olcek(b, 10, 0.4 + b_boy - 0.6, sag=bx + b_en - 0.6)
    D.yazi(ATIF, SOL + a_en - 40.6, 0.4 + boy - 3.8, 40, 3.2, yazi(6), Qt.AlignmentFlag.AlignRight, (255, 255, 255, 235))

    # Şekil 2.4
    boy = 150
    D = Duzen(p, "sekil_2_4_test", 150, boy + 5.2)
    h = D.harita("Test alanı", (SOL, 0.4, SAG - SOL, boy), merkez(p, yer(lambda s: s[0] == "test"), dy=7), 3300,
                 [K["etiket_2.4"], K["isaret_test"], K["gps_test"], K["yol_test"], K["altlik"]])
    D.koordinat(h, 0.001, 3)
    D.lejant(h, [(K["isaret_test"], f"Sürücünün çukur işareti ({n['test', 'isaret']} işaret)", None),
                 (K["gps_test"], f"Konum noktası: dikey sarsıntı (m/s²)~(saniyede bir, {n['test', 'gps']} nokta)", sinif),
                 (K["yol_test"], f"Sürülen güzergâh ({n['test', 'gecis']} geçiş)", None)], SOL, 0.4)
    D.kuzey(h, SAG - 12, 1.5)
    D.olcek(h, 50, 0.4 + boy - 4.2, sol=SOL + 0.6)
    D.yazi(ATIF, SOL + 0.6, 0.4 + boy - 3.8, 38, 3.2, yazi(6), zemin=(255, 255, 255, 235))


def bolum3_duzenleri(p, K, gps):
    test = [s[5] for s in gps if s[0] == "test"]
    SOL, SAG = 5, 149.6
    beyaz = (255, 255, 255, 235)

    def ikili(ad, ust, alt):
        """İki harita alt alta, aynı ölçekte ve aynı yerde: (başlık, katmanlar, lejant)."""
        boy, bosluk = 101, 6.2
        D = Duzen(p, ad, 150, 2 * boy + 2 * bosluk)
        for i, (baslik, katmanlar, lejant) in enumerate((ust, alt)):
            y = 0.4 + i * (boy + bosluk)
            h = D.harita(baslik, (SOL, y, SAG - SOL, boy), merkez(p, test, dx=-88, dy=3), 4650,
                         [K["etiket_3.1"], *(K[k] for k in katmanlar), K["altlik"]])
            D.koordinat(h, 0.001, 3)
            D.lejant(h, lejant, SOL, y, ust_baslik=baslik)
            D.kuzey(h, SAG - 10.5, y + 1.2, 9.5)
            D.olcek(h, 50, y + boy - 4.2, sol=SOL + 0.6)
            D.yazi(ATIF, SOL + 0.6, y + boy - 3.8, 38, 3.2, yazi(6), zemin=beyaz)

    yol = (K["yol_test"], "Sürülen güzergâh (31 geçiş)", None)
    ikili("sekil_3_1_isaret_nokta",
          ("(a) Sürücünün işaretleri", ["isaret_test", "yol_test"], [(K["isaret_test"], "Sürücü işareti (98 işaret)", None), yol]),
          ("(b) Algoritmanın noktaları", ["nokta_test", "yol_test"], [(K["nokta_test"], "Algoritmanın noktası (100 nokta)", None), yol]))

    def puan(ad):
        uc = {0: " (en kötü)", 4: " (en iyi)"}
        return (K["puan_" + ad], "Konfor puanı~(her çizgi bir geçiş)", [f"{i + 1}{uc.get(i, '')}: {n} geçiş" for i, n in enumerate(PUAN_SAYI[ad])])

    ikili("sekil_3_5_konfor_haritasi", ("(a) Sürücünün puanı", ["puan_surucu"], [puan("surucu")]),
          ("(b) Algoritmanın puanı", ["puan_algoritma"], [puan("algoritma")]))

    # Şekil 3.2: Şekil 2.4 ile aynı yer ve ölçek
    boy = 150
    D = Duzen(p, "sekil_3_2_karsilastirma", 150, boy + 5.2)
    h = D.harita("Test alanı", (SOL, 0.4, SAG - SOL, boy), merkez(p, test, dy=7), 3300,
                 [K["etiket_2.4"], K["fazladan"], K["kacirilan"], K["dogru"], K["yol_test"], K["altlik"]])
    D.koordinat(h, 0.001, 3)
    D.lejant(h, [(K[x[0]], f"{x[1]}: " + (f"algoritmanın {x[5]} noktası" if x[0] == "fazladan" else f"{x[5]} sürücü işareti"), None) for x in SONUC] + [yol], SOL, 0.4)
    D.kuzey(h, SAG - 12, 1.5)
    D.olcek(h, 50, 0.4 + boy - 4.2, sol=SOL + 0.6)
    D.yazi(ATIF, SOL + 0.6, 0.4 + boy - 3.8, 38, 3.2, yazi(6), zemin=beyaz)


def png_temizle(yol):
    """QGIS'in PNG'ye yazdığı üst veriyi (yazar, proje bilgisi) siler."""
    b = open(yol, "rb").read()
    o, i = b[:8], 8
    while i < len(b):
        n = struct.unpack(">I", b[i:i + 4])[0]
        if b[i + 4:i + 8] in (b"IHDR", b"pHYs", b"PLTE", b"tRNS", b"IDAT", b"IEND"):
            o += b[i:i + 12 + n]
        i += 12 + n
    open(yol, "wb").write(o)


def proje_temizle(yol):
    """Düzenlerdeki tam yolları göreli yapar, oturum kullanıcısının adını siler (proje başka bilgisayarda açılacak)."""
    with zipfile.ZipFile(yol) as z:
        icerik = {a: z.read(a) for a in z.namelist()}
    ad = next(a for a in icerik if a.endswith(".qgs"))
    x = icerik[ad].decode("utf-8").replace(os.path.dirname(yol) + "/", "./")
    x = re.sub(r'saveUser(Full)?="[^"]*"', r'saveUser\1=""', x)
    x = re.sub(r"<author>[^<]*</author>", "<author></author>", x)
    assert os.path.dirname(yol) not in x
    icerik[ad] = x.encode("utf-8")
    with zipfile.ZipFile(yol, "w", zipfile.ZIP_DEFLATED) as z:
        for a, b in icerik.items():
            z.writestr(a, b)


def ciz(proje, duzen, hedef, dpi):
    a = QgsApplication([], True)
    a.initQgis()
    if not QgsFontUtils.fontFamilyMatchOnSystem("Arial")[0]:
        QgsApplication.fontManager().addFontFamilyReplacement("Arial", "Liberation Sans")  # Arial ile aynı ölçüde
    p = QgsProject.instance()
    assert p.read(proje)
    bozuk = [l.name() for l in p.mapLayers().values() if not l.isValid()]
    assert not bozuk, bozuk
    ayar = QgsLayoutExporter.ImageExportSettings()
    ayar.dpi = dpi
    ayar.generateWorldFile = False
    ayar.exportMetadata = False
    assert QgsLayoutExporter(p.layoutManager().layoutByName(duzen)).exportToImage(hedef, ayar) == QgsLayoutExporter.ExportResult.Success
    png_temizle(hedef)
    print(hedef, flush=True)
    os._exit(0)


def main():
    ap = argparse.ArgumentParser(description="Tezin haritaları")
    ap.add_argument("klasor")
    ap.add_argument("--png", help="PNG çıktı klasörü")
    ap.add_argument("--sekil", nargs="*", help="yalnız bu şekiller, ör. 3_1 3_2")
    ap.add_argument("--dpi", type=int, default=300)
    ap.add_argument("--yalniz-veri", action="store_true", help=argparse.SUPPRESS)
    ap.add_argument("--ciz", help=argparse.SUPPRESS)
    s = ap.parse_args()
    klasor = os.path.abspath(s.klasor)
    os.makedirs(klasor, exist_ok=True)
    veri = os.path.join(klasor, "tez_haritalari.gpkg")
    if s.yalniz_veri:
        gpkg_yaz(veri)
        return
    if s.ciz:
        ciz(os.path.join(klasor, "tez_haritalari.qgz"), s.ciz, os.path.join(s.png, s.ciz + ".png"), s.dpi)
    # ayrı işlemde: aynı işlemde yazılıp QGIS'le açılan GeoPackage okunamıyor ("unable to open database file")
    subprocess.run([sys.executable, os.path.abspath(__file__), klasor, "--yalniz-veri"], check=True)
    gecis, gps, isaret = veri_oku()
    a = QgsApplication([], True)
    a.initQgis()
    shutil.copy(os.path.join(BURASI, "iller.geojson"), klasor)
    with gzip.open(os.path.join(BURASI, "altlik.qlr.gz")) as f, open(os.path.join(klasor, "altlik.qlr"), "wb") as o:
        o.write(f.read())
    p = QgsProject.instance()
    p.setCrs(TM30)
    p.setTitle("Tez haritaları")
    yol = os.path.join(klasor, "tez_haritalari.qgz")
    p.setFileName(yol)
    K = katmanlari_kur(p, klasor)
    os.remove(os.path.join(klasor, "altlik.qlr"))
    duzenleri_kur(p, K, gecis, gps, isaret)
    bolum3_duzenleri(p, K, gps)
    t = QgsCoordinateTransform(WGS, TM30, p)  # proje açılınca çalışma alanı görünsün
    p.viewSettings().setDefaultViewExtent(QgsReferencedRectangle(
        t.transformBoundingBox(QgsRectangle(29.019, 40.978, 29.037, 40.993)), TM30))
    assert p.write(yol)
    proje_temizle(yol)
    if s.png:
        # her harita, kaydedilen projeyi baştan açan ayrı işlemde: aynı işlemde art arda aktarınca altlık boş kalıyor
        for L in p.layoutManager().layouts():
            if s.sekil and not any(L.name().startswith("sekil_" + x) for x in s.sekil):
                continue
            subprocess.run([sys.executable, os.path.abspath(__file__), klasor, "--png", os.path.abspath(s.png),
                            "--dpi", str(s.dpi), "--ciz", L.name()], check=True)
    sys.stdout.flush()
    os._exit(0)  # başsız QGIS kapanırken bazen çöküyor; dosyalar yazıldı


if __name__ == "__main__":
    main()
