"""Algoritmanın ayar değerlerini geliştirme verisinden seçer ve geliştirme raporunu yazar.

Kullanım:
    python3 algoritma/ayar.py                      # veri/gelistirme; rapor ekrana
    python3 algoritma/ayar.py --rapor rapor.md     # raporu dosyaya da yaz
    python3 algoritma/ayar.py --denetle            # seçilen değerler tespit.PARAMETRELER ile aynı mı (değilse çıkış 1)
    python3 algoritma/ayar.py --tum                # sürüm 1.0'ın günleri yerine veri/gelistirme'deki bütün günler

Sürüm 1.0 yalnız AYAR_GUNLERI ile ayarlandı (25 ve 28 Kasım). Yeni geliştirme günü gelirse 1.0 değişmez: yeni değerler
yeni sürüm adıyla (ve yeni test verisiyle) kullanılır.

YALNIZCA veri/gelistirme okunur: test verisi (veri/test) ve başka klasörler reddedilir. Geliştirme günlerinde sürücünün
işaret ve puanlarını görmek serbesttir (kullanıcı izni); test günlerinde değildir.

Yöntem (29 Kasım 2026; kullanıcı onayladı: eşik 10 m, basış gecikmesi payı yok):
  - Çukur: iki değer (`tepe_ms2`, `oran`) ızgarada aranır; ölçüt, karşılaştırmanın kendi bire bir eşleştiricisiyle
    (karsilastir.eslestir) 10 m eşikte F1 = 2·doğru / (2·doğru + kaçırılan + fazladan). Eşitlikte daha çok doğru, sonra
    daha küçük değerler. Öteki değerler sabittir (tespit.py).
  - Bir sokağı dışarıda bırak: her sokak (gün + kesit), öteki sokaklarla seçilmiş değerlerle sınanır; iki değer her
    katmanda yeniden seçilir. Sinyal türü, pencereler ve ızgara bütün veriye bakılarak seçildiği için bu da tam dürüst
    değildir (yine iyimser); yalnız iki ayar değeri için dürüsttür.
  - Konfor: hız üssü aynı sokağın farklı hızdaki geçişlerinden (sokak içi regresyon, log RMS ~ log hız); sonra
    puan = a + b·ln(indeks) en küçük kareler; ikisi de iki ondalığa yuvarlanır. Aynı biçimde sokak dışarıda bırakılarak sınanır.
  - Referansın kendi tutarlılığı (yalnız analiz): aynı sokağın geçiş çiftlerinde işaretlerin 10 m içinde bire bir eşleşme
    oranı (2·eşleşen / iki geçişin işaret toplamı). Geçişler ayrı GPS izleridir (GPS'in kendi hatası sadeleşmez) ve
    dönüşte basış gecikmesi ters yöne düşer; bu yüzden tavanın kabaca bir göstergesidir.
"""

import argparse
import collections
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import tespit  # noqa: E402
from karsilastir import dislama, eslestir  # noqa: E402
from okuma import ham_oku, insan_oku  # noqa: E402
from ortak import KOK, VeriHatasi, altinda, dikey_sarsinti, gercek_yol, konum_at, yuzdelik  # noqa: E402

GELISTIRME_KLASORU = os.path.join(KOK, "veri", "gelistirme")
AYAR_ESIK = 10.0  # veri/test/esik.json ile aynı (29 Kasım kararı)
AYAR_GUNLERI = ("20261125", "20261128")  # sürüm 1.0'ın ayarlandığı geliştirme günleri
IZGARA_TEPE = [float(v) for v in range(10, 62, 2)]
IZGARA_ORAN = [v / 2 for v in range(6, 41)]
ADAY_EN_AZ = min(IZGARA_TEPE)


# ------------------------------------------------------------------------------------------------ veri

def gun_dosyalari(kok, gunler=AYAR_GUNLERI):
    """(gün, ham, insan) üçlüleri. gunler=None: klasördeki bütün günler; verilirse yalnız onlar (hepsi bulunmalı)."""
    if gercek_yol(kok) != gercek_yol(GELISTIRME_KLASORU) and not altinda(kok, GELISTIRME_KLASORU):
        raise VeriHatasi(f"ayar yalnız geliştirme verisiyle yapılır (veri/gelistirme): {kok}")
    ciftler = []
    for yer, _, dosyalar in sorted(os.walk(kok)):
        for d in sorted(dosyalar):
            if d.endswith("_ham.gpkg") and not d.startswith("test_"):
                ham = os.path.join(yer, d)
                insan = ham[: -len("_ham.gpkg")] + "_insan.gpkg"
                if not os.path.exists(insan):
                    raise VeriHatasi(f"insan dosyası yok: {insan}")
                ciftler.append((os.path.basename(yer), ham, insan))
    if gunler is not None:
        eksik = sorted(set(gunler) - {g for g, _, _ in ciftler})
        if eksik:
            raise VeriHatasi(f"ayar günü bulunamadı: {', '.join(eksik)}")
        ciftler = [c for c in ciftler if c[0] in gunler]
    if not ciftler:
        raise VeriHatasi(f"geliştirme günü bulunamadı: {kok}")
    return ciftler


def yukle(kok, p=tespit.PARAMETRELER, gunler=AYAR_GUNLERI):
    """Geçişler: [{'grup', 'kayit_no', 'adaylar', 'isaretler', 'puan', 'rms', 'hiz'}]."""
    gecisler = []
    for gun, ham, insan in gun_dosyalari(kok, gunler):
        hg = ham_oku(ham)
        isaretler, puanlar = insan_oku(insan)
        dahil_i = dislama(isaretler, [])[0]
        for n, k in hg.kayitlar.items():
            t, x, y, z = hg.ivme_yukle(k)
            d = dikey_sarsinti(t, x, y, z)
            a = [abs(v) for v in d]
            ad = tespit.adaylar(k, t, a, p, ADAY_EN_AZ) if t and k.gps else []
            for c in ad:
                c["enlem"], c["boylam"], _ = konum_at(k.gps, c["t_s"])
                c["kayit_no"] = n
            kf = tespit.konfor(k, t, d, p) if t and k.gps else None
            ip = puanlar.get(n, {})
            gecisler.append({
                "grup": (gun, k.oz["kesit"] or n), "kayit_no": n, "kesit_adi": k.oz["kesit_adi"], "adaylar": ad,
                "isaretler": [i for i in dahil_i if i["kayit_no"] == n],
                "puan": ip.get("puan") if ip.get("durum") == "puanlandi" else None,
                "rms": kf["rms_ms2"] if kf else None, "hiz": kf["hiz_kmh"] if kf else None,
            })
            k.ivme = None
    return gecisler


# ------------------------------------------------------------------------------------------------ çukur

def sayim(gecisler, tepe, oran, esik=AYAR_ESIK):
    dog = kac = faz = 0
    for g in gecisler:
        c = [a for a in g["adaylar"] if a["tepe"] >= tepe and a["oran"] >= oran]
        cf, ki, fa = eslestir(g["isaretler"], c, esik)
        dog += len(cf)
        kac += len(ki)
        faz += len(fa)
    return dog, kac, faz


def f1(dog, kac, faz):
    return 2 * dog / (2 * dog + kac + faz) if dog else 0.0


def cukur_sec(gecisler):
    """Döner: ((tepe, oran), (doğru, kaçırılan, fazladan, F1))."""
    en = None
    for tepe in IZGARA_TEPE:
        for oran in IZGARA_ORAN:
            dog, kac, faz = sayim(gecisler, tepe, oran)
            anahtar = (-f1(dog, kac, faz), -dog, tepe, oran)
            if en is None or anahtar < en[0]:
                en = (anahtar, (tepe, oran), (dog, kac, faz, f1(dog, kac, faz)))
    return en[1], en[2]


def birini_disarida_birak(gecisler, sec, sina):
    sonuc = []
    for gr in sorted({g["grup"] for g in gecisler}):
        egitim = [g for g in gecisler if g["grup"] != gr]
        sinav = [g for g in gecisler if g["grup"] == gr]
        secim = sec(egitim)
        sonuc.append((gr, secim, sina(sinav, secim)))
    return sonuc


# ------------------------------------------------------------------------------------------------ konfor

def puan_sec(gecisler):
    """Döner: (hiz_ussu, a, b), iki ondalığa yuvarlanmış."""
    s = [g for g in gecisler if g["puan"] is not None and g["rms"]]
    gr = collections.defaultdict(list)
    for g in s:
        gr[g["grup"]].append((math.log(g["rms"]), math.log(g["hiz"])))
    sxy = sxx = 0.0
    for liste in gr.values():
        if len(liste) < 2:
            continue
        mr = sum(r for r, _ in liste) / len(liste)
        mv = sum(v for _, v in liste) / len(liste)
        for r, v in liste:
            sxy += (r - mr) * (v - mv)
            sxx += (v - mv) ** 2
    k = round(sxy / sxx, 2) if sxx > 0 else 0.0
    xs = [math.log(g["rms"] * (tespit.PARAMETRELER["ref_hiz_kmh"] / g["hiz"]) ** k) for g in s]
    ys = [g["puan"] for g in s]
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    return k, round(my - b * mx, 2), round(b, 2)


def puan_tahmin(g, secim):
    k, a, b = secim
    indeks = g["rms"] * (tespit.PARAMETRELER["ref_hiz_kmh"] / g["hiz"]) ** k
    pd = min(5.0, max(1.0, a + b * math.log(indeks)))
    return int(pd + 0.5)


def puan_sina(gecisler, secim):
    return [(g["kayit_no"], g["puan"], puan_tahmin(g, secim)) for g in gecisler if g["puan"] is not None and g["rms"]]


# ------------------------------------------------------------------------------------------------ referans

def isaret_tutarliligi(gecisler, esik=AYAR_ESIK):
    """Aynı sokağın geçiş çiftleri: [(grup, kayıt1, kayıt2, n1, n2, eşleşen)]."""
    sonuc = []
    gr = collections.defaultdict(list)
    for g in gecisler:
        gr[g["grup"]].append(g)
    for grup in sorted(gr):
        liste = gr[grup]
        for i in range(len(liste)):
            for j in range(i + 1, len(liste)):
                a = [dict(x, kayit_no="ortak") for x in liste[i]["isaretler"]]
                b = [dict(x, kayit_no="ortak") for x in liste[j]["isaretler"]]
                es = len(eslestir(a, b, esik)[0]) if a and b else 0
                sonuc.append((grup, liste[i]["kayit_no"], liste[j]["kayit_no"], len(a), len(b), es))
    return sonuc


# ------------------------------------------------------------------------------------------------ rapor

def yuzde(v):
    return "tanımsız" if v is None else f"%{100 * v:.0f}"


def sayi(v, b=2):
    return f"{v:.{b}f}".replace(".", ",")


def rapor(gecisler):
    s = ["# Geliştirme raporu: algoritmanın ayarı\n"]
    gunler = sorted({g["grup"][0] for g in gecisler})
    isaret = sum(len(g["isaretler"]) for g in gecisler)
    s.append(f"- Veri: veri/gelistirme, günler {', '.join(gunler)}; {len(gecisler)} geçiş, "
             f"{len({g['grup'] for g in gecisler})} sokak, {isaret} işaret (ekran / tuş işaretleri hariç).")
    s.append(f"- Ayar eşiği: {sayi(AYAR_ESIK, 0)} m (veri/test/esik.json ile aynı). Algoritma sürümü: {tespit.SURUM}.\n")

    (tepe, oran), (dog, kac, faz, f) = cukur_sec(gecisler)
    s.append("## Çukur\n")
    s.append(f"Seçilen: tepe >= {sayi(tepe, 1)} m/s², tepe / taban >= {sayi(oran, 1)}.\n")
    s.append("| Kestirim | Doğru | Kaçırılan | Fazladan | Duyarlılık | Kesinlik | F1 |")
    s.append("|---|---|---|---|---|---|---|")
    s.append(f"| Bütün veriyle ayarlanmış (iyimser) | {dog} | {kac} | {faz} | {yuzde(dog / (dog + kac))} | "
             f"{yuzde(dog / (dog + faz) if dog + faz else None)} | {sayi(f)} |")
    cv = birini_disarida_birak(gecisler, lambda e: cukur_sec(e)[0], lambda sv, sc: sayim(sv, *sc))
    D = sum(r[2][0] for r in cv)
    Kc = sum(r[2][1] for r in cv)
    F = sum(r[2][2] for r in cv)
    s.append(f"| Sokak dışarıda bırakılarak (iki değer için dürüst; yine iyimser) | {D} | {Kc} | {F} | {yuzde(D / (D + Kc))} | "
             f"{yuzde(D / (D + F) if D + F else None)} | {sayi(f1(D, Kc, F))} |\n")
    s.append("| Dışarıda bırakılan sokak | Seçilen (tepe, oran) | Doğru | Kaçırılan | Fazladan |")
    s.append("|---|---|---|---|---|")
    for gr, sc, (d1, k1, f1_) in cv:
        s.append(f"| {gr[0]} {gr[1]} | {sayi(sc[0], 1)}, {sayi(sc[1], 1)} | {d1} | {k1} | {f1_} |")
    s.append("")
    for e in (5.0, 15.0):
        d2, k2, f2 = sayim(gecisler, tepe, oran, e)
        s.append(f"- {sayi(e, 0)} m eşikte (aynı değerlerle): doğru {d2}, kaçırılan {k2}, fazladan {f2}.")
    s.append("")

    s.append("## Konfor puanı\n")
    k, a, b = puan_sec(gecisler)
    s.append(f"Seçilen: hız üssü {sayi(k)}, puan = {sayi(a)} {'+' if b >= 0 else '−'} {sayi(abs(b))} × ln(indeks).\n")
    ic = puan_sina(gecisler, (k, a, b))
    dis = [x for _, _, ys in birini_disarida_birak(gecisler, puan_sec, puan_sina) for x in ys]
    for ad, liste in (("Bütün veriyle ayarlanmış (iyimser)", ic),
                      ("Sokak dışarıda bırakılarak (üç değer için dürüst; yine iyimser)", dis)):
        n = len(liste)
        tam = sum(1 for _, i, c in liste if i == c)
        bir = sum(1 for _, i, c in liste if abs(i - c) <= 1)
        omf = sum(abs(i - c) for _, i, c in liste) / n if n else 0
        s.append(f"- {ad}: {n} geçiş; tam uyum {tam}, ±1 içinde {bir}, ortalama mutlak fark {sayi(omf)} puan.")
    s.append("")

    s.append("## Referansın kendi tutarlılığı (sürücünün geçişleri arası)\n")
    tt = isaret_tutarliligi(gecisler)
    top = sum(n1 + n2 for *_, n1, n2, _ in tt)
    es = sum(e for *_, e in tt)
    s.append(f"Aynı sokağın geçiş çiftlerinde işaretlerin 10 m içinde bire bir eşleşme oranı: "
             f"{yuzde(2 * es / top) if top else 'tanımsız'} ({len(tt)} çift). Geçişler ayrı GPS izleri olduğu için kabaca bir "
             "göstergedir.\n")
    s.append("| Sokak | Geçiş 1 | Geçiş 2 | İşaret 1 | İşaret 2 | Eşleşen |")
    s.append("|---|---|---|---|---|---|")
    for gr, k1, k2, n1, n2, e in tt:
        s.append(f"| {gr[0]} {gr[1]} | {k1} | {k2} | {n1} | {n2} | {e} |")
    s.append("")
    hizlar = [c["hiz"] for g in gecisler for c in g["adaylar"]]
    if hizlar:
        s.append(f"Not: darbe adaylarının hızı ortanca {sayi(yuzdelik(hizlar, 50), 1)} km/h.")
    return "\n".join(s) + "\n", {"tepe_ms2": tepe, "oran": oran, "hiz_ussu": k, "puan_a": a, "puan_b": b}


def main():
    ap = argparse.ArgumentParser(description="Ayar değerlerini geliştirme verisinden seçer.")
    ap.add_argument("klasor", nargs="?", default=GELISTIRME_KLASORU)
    ap.add_argument("--rapor", help="raporu bu dosyaya da yaz")
    ap.add_argument("--denetle", action="store_true", help="seçilen değerler tespit.PARAMETRELER ile aynı mı")
    ap.add_argument("--tum", action="store_true", help="sürüm 1.0'ın günleri yerine klasördeki bütün günler (yeni sürüm için)")
    a = ap.parse_args()
    try:
        gecisler = yukle(gercek_yol(a.klasor), gunler=None if a.tum else AYAR_GUNLERI)
    except VeriHatasi as e:
        print(f"HATA: {e}")
        sys.exit(1)
    metin, secilen = rapor(gecisler)
    print(metin)
    if a.rapor:
        with open(a.rapor, "w", encoding="utf-8") as f:
            f.write(metin)
    farkli = {k: (v, tespit.PARAMETRELER[k]) for k, v in secilen.items() if tespit.PARAMETRELER[k] != v}
    if farkli:
        print(f"UYARI: seçilen değerler tespit.PARAMETRELER'den farklı: {farkli}")
    else:
        print("Seçilen değerler tespit.PARAMETRELER ile aynı.")
    if a.denetle and farkli:
        sys.exit(1)


if __name__ == "__main__":
    main()
