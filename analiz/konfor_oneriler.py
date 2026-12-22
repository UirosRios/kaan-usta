"""Konfor puanı, öneri 4-6 (keşif, ön kayıtta yok): puanı ne belirliyor, hız etkisi, ISO 2631-1.

Kurallar sonuçlardan önce yazıldı ve ayrı commit'le gönderildi: veri/test/konfor_oneriler_kurallar.md (commit 58f0356).
Yeni test sürüşü yapılmayacak: buradaki bulgular yalnız hipotez. Algoritma 1.0 değişmez; hız, RMS ve indeks `tespit.hesapla`
(donmuş kod) ile ham dosyadan hesaplanır ve Claude dosyasındakiyle aynı çıktığı denetlenir.

Kullanım (numpy gerekir: frekans ağırlığı FFT ile):
  grafikenv/bin/python analiz/konfor_oneriler.py  → veri/test/konfor_oneriler_20261201-02.md + .csv
Grafik ayrı: analiz/konfor_oneriler_grafik.py.
"""

import csv
import math
import os
import random
import statistics
import sys

import numpy as np

BURASI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(BURASI, "..", "algoritma"))
sys.path.insert(0, BURASI)

import tespit  # noqa: E402
from konfor_puani import p_yaz, sayi, spearman  # noqa: E402
from okuma import claude_oku, ham_oku, insan_oku  # noqa: E402
from ortak import dikey_sarsinti, konum_at  # noqa: E402

KOK = os.path.normpath(os.path.join(BURASI, ".."))
VERI = {"test": os.path.join(KOK, "veri", "test"), "gelistirme": os.path.join(KOK, "veri", "gelistirme")}
CIKTI = os.path.join(VERI["test"], "konfor_oneriler_20261201-02")
P = tespit.PARAMETRELER
TEKRAR, TOHUM = 10000, 1
SERT_MS2, SERT_AYRIM_S = 30.0, 1.0

# ISO 2631-1:1997 Ek C: yaklaşık konfor tepkileri (m/s², ağırlıklı ivme); aralıklar standartta da üst üste biniyor
ISO_ARALIK = [(0.0, 0.315, "rahatsız edici değil"), (0.315, 0.63, "biraz rahatsız edici"),
              (0.5, 1.0, "oldukça rahatsız edici"), (0.8, 1.6, "rahatsız edici"), (1.25, 2.5, "çok rahatsız edici"),
              (2.0, math.inf, "aşırı rahatsız edici")]
# Standardın Wk çizelgesindeki değerler (denetim için)
WK_CIZELGE = {4: 0.967, 8: 1.036, 16: 0.768, 31.5: 0.405, 63: 0.186}


def wk(f):
    """ISO 2631-1 Wk ağırlığının büyüklüğü (bant sınırlama 0,4-100 Hz dahil)."""
    s = 2j * np.pi * np.asarray(f, float)
    w = lambda fr: 2 * np.pi * fr  # noqa: E731
    w1, w2, w3, w4, w5, w6 = w(0.4), w(100), w(12.5), w(12.5), w(2.37), w(3.35)
    q1 = q2 = 1 / math.sqrt(2)
    q4, q5, q6 = 0.63, 0.91, 0.91
    hh = s ** 2 / (s ** 2 + w1 * s / q1 + w1 ** 2)
    hl = w2 ** 2 / (s ** 2 + w2 * s / q2 + w2 ** 2)
    ht = (1 + s / w3) / (1 + s / (q4 * w4) + s ** 2 / w4 ** 2)
    hs = (1 + s / (q5 * w5) + s ** 2 / w5 ** 2) / (1 + s / (q6 * w6) + s ** 2 / w6 ** 2) * (w5 / w6) ** 2
    return np.abs(hh * hl * ht * hs)


def agirlikli(t, d):
    """Dikey sinyale Wk ağırlığı (frekans alanında, iki kat sıfır dolgulu). Döner: (ağırlıklı sinyal, yalnız 30 Hz ve
    üstü (keskin süzgeç), örnekleme Hz, en uzun aralık sn)."""
    dt = np.diff(np.asarray(t))
    fs = 1 / float(np.median(dt))
    n = len(d)
    n2 = 1 << int(math.ceil(math.log2(2 * n)))
    D = np.fft.rfft(np.asarray(d), n2)
    f = np.fft.rfftfreq(n2, 1 / fs)
    W = wk(f)
    W[0] = 0.0
    return np.fft.irfft(D * W, n2)[:n], np.fft.irfft(D * (f >= 30.0), n2)[:n], fs, float(dt.max())


def hareketli_maske(kayit, t):
    """tespit.konfor ile aynı kural: saniye ortasında GPS hızı >= 3 km/h olan 1 sn'lik blokların örnekleri."""
    bloklar = sorted({math.floor(ti) for ti in t})
    hareketli = set()
    for b in bloklar:
        hiz = konum_at(kayit.gps, b + 0.5)[2]
        if hiz is not None and hiz >= P["hareket_kmh"]:
            hareketli.add(b)
    return np.array([math.floor(ti) in hareketli for ti in t])


def oku(veri):
    gecis = []
    klasor = VERI[veri]
    for g in sorted(os.listdir(klasor)):
        yol = lambda tur: os.path.join(klasor, g, f"mikromobilite_{g}_{tur}.gpkg")  # noqa: E731
        if not (g.startswith("2") and all(os.path.exists(yol(t)) for t in ("ham", "insan", "claude"))):
            continue
        h = ham_oku(yol("ham"))
        isaretler, ip = insan_oku(yol("insan"))
        _, cp = claude_oku(yol("claude"))
        for no, k in h.kayitlar.items():
            ins = ip.get(no)
            if not ins or ins.get("durum") != "puanlandi" or no not in cp:
                continue
            t, x, y, z = h.ivme_yukle(k)
            _, konf = tespit.hesapla(k, (t, x, y, z))
            c = cp[no]
            if abs(konf["indeks_ms2"] - c["indeks_ms2"]) > 0.006 or abs(konf["puan_ondalik"] - c["puan_ondalik"]) > 0.006:
                sys.exit(f"HATA: {no} yeniden hesaplanan indeks / puan Claude dosyasıyla aynı değil")
            d = dikey_sarsinti(t, x, y, z)
            a = [abs(v) for v in d]
            sert = tespit.adaylar(k, t, a, P, SERT_MS2)  # hareketli, >= 30 m/s², 1 sn ayrık; tepe / zemin koşulu yok
            dw, d30, fs, en_uzun = agirlikli(t, d)
            m = hareketli_maske(k, t)
            rms_kontrol = float(np.sqrt(np.mean(np.asarray(d)[m] ** 2)))
            pay30 = float(np.mean(d30[m] ** 2)) / rms_kontrol ** 2
            if abs(rms_kontrol - konf["rms_ms2"]) > 1e-6:
                sys.exit(f"HATA: {no} hareketli örnek seçimi tespit.konfor ile aynı değil")
            k.ivme = None
            uz = k.oz["uzunluk_m"]
            n_is = sum(1 for i in isaretler if i["kayit_no"] == no)
            gecis.append({"veri": veri, "gun": g, "kayit_no": no, "kesit": k.oz["kesit"], "ad": ins.get("kesit_adi") or "",
                          "yon": k.oz["yon"], "surucu": int(ins["puan"]), "claude_ondalik": konf["puan_ondalik"],
                          "uzunluk_m": uz, "isaret": n_is, "sert_darbe": len(sert),
                          "isaret_100m": 100 * n_is / uz, "sert_100m": 100 * len(sert) / uz,
                          "hiz": konf["hiz_kmh"], "rms": konf["rms_ms2"], "indeks": konf["indeks_ms2"],
                          "ln_indeks": math.log(konf["indeks_ms2"]), "a_w": float(np.sqrt(np.mean(dw[m] ** 2))),
                          "pay_30hz": pay30, "fs_hz": fs, "en_uzun_aralik_s": en_uzun})
    return gecis


def iki_yonlu_p(a, b, tekrar=TEKRAR, tohum=TOHUM):
    g0 = spearman(a, b)
    rng = random.Random(tohum)
    bb = list(b)
    uc = 0
    for _ in range(tekrar):
        rng.shuffle(bb)
        v = spearman(a, bb)
        uc += v is not None and abs(v) >= abs(g0) - 1e-12
    return (uc + 1) / (tekrar + 1)


def aralik(x):
    x = sorted(x)
    return x[int(0.025 * len(x))], x[int(0.975 * len(x)) - 1]


def bootstrap_rho(ys, xs, tekrar=TEKRAR, tohum=TOHUM):
    rng = random.Random(tohum)
    n = len(ys)
    out, atlanan = [], 0
    for _ in range(tekrar):
        s = [rng.randrange(n) for _ in range(n)]
        a, b = [ys[i] for i in s], [xs[i] for i in s]
        r = spearman(a, b) if len(set(a)) > 1 and len(set(b)) > 1 else None
        if r is None:
            atlanan += 1
        else:
            out.append(r)
    return aralik(out), atlanan


def holm(pler):
    sira = sorted(range(len(pler)), key=lambda i: pler[i])
    m = len(pler)
    duz, onceki = [0.0] * m, 0.0
    for j, i in enumerate(sira):
        onceki = max(onceki, min(1.0, (m - j) * pler[i]))
        duz[i] = onceki
    return duz


def kismi(ryx, ryz, rxz):
    d = math.sqrt((1 - ryz ** 2) * (1 - rxz ** 2))
    return (ryx - ryz * rxz) / d if d else None


def egim_orijin(xs, ys):
    sxx = sum(x * x for x in xs)
    return sum(x * y for x, y in zip(xs, ys)) / sxx if sxx else None


def iso_etiket(v):
    return " / ".join(ad for alt, ust, ad in ISO_ARALIK if alt <= v < ust) if v >= 0 else "tanımsız"


def main():
    test, gel = oku("test"), oku("gelistirme")
    n = len(test)
    sokaklar = {}
    for g in test:
        sokaklar.setdefault(g["kesit"], []).append(g)
    sk = sorted(sokaklar)

    def ort(k, alan):
        return statistics.mean(g[alan] for g in sokaklar[k])

    # ---------------------------------------------------------------- öneri 4
    OLCU = [("ln_indeks", "(a) ln indeks (hıza göre düzeltilmiş sarsıntı)"),
            ("isaret_100m", "(b) Sürücü işareti / 100 m"),
            ("sert_100m", "(c) Sert darbe / 100 m (≥ 30 m/s², 1 sn ayrık)"),
            ("hiz", "(d) Ortalama hız, km/h")]

    def oneri4(haric):
        kk = [k for k in sk if k not in haric]
        y = [ort(k, "surucu") for k in kk]
        sonuc = {}
        for alan, _ in OLCU:
            x = [ort(k, alan) for k in kk]
            r = spearman(y, x)
            ci, atl = bootstrap_rho(y, x)
            sonuc[alan] = {"rho": r, "p": iki_yonlu_p(y, x), "ci": ci, "atlanan": atl}
        pd = holm([sonuc[a]["p"] for a, _ in OLCU])
        for (a, _), v in zip(OLCU, pd):
            sonuc[a]["p_holm"] = v
        li = [ort(k, "ln_indeks") for k in kk]
        for alan in ("isaret_100m", "sert_100m"):
            x = [ort(k, alan) for k in kk]
            sonuc[alan]["kismi"] = kismi(spearman(y, x), spearman(y, li), spearman(x, li))
        sonuc["_ic"] = {(a, b): spearman([ort(k, a) for k in kk], [ort(k, b) for k in kk])
                        for a, _ in OLCU for b, _ in OLCU if a < b}
        return len(kk), sonuc
    n4, o4 = oneri4(())
    n4b, o4b = oneri4(("K17",))

    tab4 = ["| Ölçü | Spearman (17 sokak) | %95 aralık | p (iki yönlü) | p (Holm) | Spearman, K17 hariç (16) | %95 aralık | p (iki yönlü) | p (Holm) |",
            "|---|---|---|---|---|---|---|---|---|"]
    for alan, ad in OLCU:
        a, b = o4[alan], o4b[alan]
        tab4.append(f"| {ad} | {sayi(a['rho'])} | {sayi(a['ci'][0])} ile {sayi(a['ci'][1])} | {p_yaz(a['p'])} | {p_yaz(a['p_holm'])} | "
                    f"{sayi(b['rho'])} | {sayi(b['ci'][0])} ile {sayi(b['ci'][1])} | {p_yaz(b['p'])} | {p_yaz(b['p_holm'])} |")
    kismi_satir = "; ".join(f"{ad.split(' ', 1)[1]} {sayi(o4[a]['kismi'])} (K17 hariç {sayi(o4b[a]['kismi'])})"
                            for a, ad in OLCU if a in ("isaret_100m", "sert_100m"))
    ad_kisa = {"ln_indeks": "ln indeks", "isaret_100m": "işaret / 100 m", "sert_100m": "sert darbe / 100 m", "hiz": "hız"}
    ic = "; ".join(f"{ad_kisa[a]} ile {ad_kisa[b]} {sayi(r)}" for (a, b), r in sorted(o4["_ic"].items()))

    sok_tab = ["| Kesit | Ad | Geçiş | Sürücü puanı | ln indeks | İşaret / 100 m | Sert darbe / 100 m | Hız, km/h | Ham RMS, m/s² | a_w, m/s² |",
               "|---|---|---|---|---|---|---|---|---|---|"]
    for k in sorted(sk, key=lambda k: (-ort(k, "surucu"), ort(k, "ln_indeks"))):
        sok_tab.append(f"| {k} | {sokaklar[k][0]['ad']} | {len(sokaklar[k])} | {sayi(ort(k, 'surucu'), 1)} | {sayi(ort(k, 'ln_indeks'))} | "
                       f"{sayi(ort(k, 'isaret_100m'), 1)} | {sayi(ort(k, 'sert_100m'), 1)} | {sayi(ort(k, 'hiz'), 1)} | "
                       f"{sayi(ort(k, 'rms'), 1)} | {sayi(ort(k, 'a_w'), 1)} |")

    # ---------------------------------------------------------------- öneri 5
    iki = sorted(k for k in sk if len(sokaklar[k]) == 2)
    ciftler = []
    for k in iki:
        gd = sorted(sokaklar[k], key=lambda g: (g["yon"] != "gidis", g["kayit_no"]))
        a, b = gd
        ciftler.append({"kesit": k, "ad": a["ad"], "x": math.log(b["hiz"] / a["hiz"]), "y": math.log(b["rms"] / a["rms"]),
                        "hiz": (a["hiz"], b["hiz"]), "rms": (a["rms"], b["rms"])})

    def us(cc, tekrar=TEKRAR, tohum=TOHUM):
        e = egim_orijin([c["x"] for c in cc], [c["y"] for c in cc])
        rng = random.Random(tohum)
        bs = []
        for _ in range(tekrar):
            s = [cc[rng.randrange(len(cc))] for _ in cc]
            v = egim_orijin([c["x"] for c in s], [c["y"] for c in s])
            if v is not None:
                bs.append(v)
        return e, aralik(bs)
    us14, ci14 = us(ciftler)
    us13, ci13 = us([c for c in ciftler if c["kesit"] != "K17"])
    # geliştirme: aynı gün aynı sokağın bütün geçiş çiftleri; bootstrap sokaklar üstünden
    gsok = {}
    for g in gel:
        gsok.setdefault((g["gun"], g["kesit"]), []).append(g)
    gruplar = []
    for key, v in sorted(gsok.items()):
        v = sorted(v, key=lambda g: g["kayit_no"])
        cc = [{"kesit": f"{key[0]} {key[1]}", "x": math.log(v[j]["hiz"] / v[i]["hiz"]), "y": math.log(v[j]["rms"] / v[i]["rms"])}
              for i in range(len(v)) for j in range(i + 1, len(v))]
        if cc:
            gruplar.append(cc)
    gel_cift = [c for gg in gruplar for c in gg]
    us_gel = egim_orijin([c["x"] for c in gel_cift], [c["y"] for c in gel_cift])
    rng = random.Random(TOHUM)
    bs = []
    for _ in range(TEKRAR):
        s = [c for _ in gruplar for c in gruplar[rng.randrange(len(gruplar))]]
        v = egim_orijin([c["x"] for c in s], [c["y"] for c in s])
        if v is not None:
            bs.append(v)
    ci_gel = aralik(bs)
    hiz_farki = [abs(c["hiz"][1] - c["hiz"][0]) for c in ciftler]
    oran_hiz = [math.exp(abs(c["x"])) for c in ciftler]
    tab5 = ["| Kesit | Ad | Hız gidiş / dönüş, km/h | RMS gidiş / dönüş, m/s² | ln hız oranı | ln RMS oranı |", "|---|---|---|---|---|---|"]
    for c in ciftler:
        tab5.append(f"| {c['kesit']} | {c['ad']} | {sayi(c['hiz'][0], 1)} / {sayi(c['hiz'][1], 1)} | {sayi(c['rms'][0], 1)} / "
                    f"{sayi(c['rms'][1], 1)} | {sayi(c['x'], 3)} | {sayi(c['y'], 3)} |")

    # ---------------------------------------------------------------- öneri 6
    wk_tab = ["| Frekans, Hz | Bu betik | Standardın çizelgesi | Fark |", "|---|---|---|---|"]
    wk_fark = 0.0
    for f, v in WK_CIZELGE.items():
        h = float(wk(f))
        wk_fark = max(wk_fark, abs(h - v))
        wk_tab.append(f"| {sayi(f, 1) if f != int(f) else f} | {sayi(h, 3)} | {sayi(v, 3)} | {sayi(round(h - v, 3) + 0.0, 3)} |")
    aw_s = [ort(k, "a_w") for k in sk]
    y_s = [ort(k, "surucu") for k in sk]
    rho6 = {alan: spearman(y_s, [ort(k, alan) for k in sk]) for alan in ("a_w", "rms", "indeks")}
    sk16 = [k for k in sk if k != "K17"]
    rho6b = {alan: spearman([ort(k, "surucu") for k in sk16], [ort(k, alan) for k in sk16]) for alan in ("a_w", "rms", "indeks")}
    rho_aw_rms = spearman([g["a_w"] for g in test], [g["rms"] for g in test])
    oran_aw = [g["a_w"] / g["rms"] for g in test]
    bantlar = {}
    for k in sk:
        bantlar.setdefault(iso_etiket(ort(k, "a_w")), []).append(k)
    fs_hepsi = [g["fs_hz"] for g in test]
    uzun = max(g["en_uzun_aralik_s"] for g in test)
    fs_metin = (sayi(min(fs_hepsi), 1) if round(min(fs_hepsi), 1) == round(max(fs_hepsi), 1)
                else f"{sayi(min(fs_hepsi), 1)}-{sayi(max(fs_hepsi), 1)}")
    pay30 = [g["pay_30hz"] for g in test]

    # ---------------------------------------------------------------- CSV
    alan = ["veri", "gun", "kayit_no", "kesit", "ad", "yon", "surucu", "claude_ondalik", "uzunluk_m", "isaret", "sert_darbe",
            "isaret_100m", "sert_100m", "hiz", "rms", "indeks", "ln_indeks", "a_w", "pay_30hz"]
    with open(CIKTI + ".csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(alan)
        for g in test + gel:
            w.writerow([round(g[a], 4) if isinstance(g[a], float) else g[a] for a in alan])

    en_dusuk = min(ort(k, "surucu") for k in sk)
    kotu_k = [k for k in sk if ort(k, "surucu") == en_dusuk]
    en_kotu = ", ".join(f"{k} {sokaklar[k][0]['ad']}" for k in kotu_k) + f"; puan {sayi(en_dusuk, 0)}"
    cok = sorted(sk, key=lambda k: -ort(k, "isaret_100m"))[:2]
    en_cok = " ve ".join(f"{k} ({sayi(ort(k, 'isaret_100m'), 1)}; puan {sayi(ort(k, 'surucu'), 0)})" for k in cok)
    metin = f"""# Konfor puanı: puanı ne belirliyor, hız etkisi, ISO 2631-1 (test gecesi 1-2 Aralık 2026)

Keşif amaçlı, ön kayıtta yok; konfor puanı incelemesinin (`konfor_puani_20261201-02.md`) 4, 5 ve 6. önerileri. Kurallar
sonuçlardan önce yazılıp ayrı commit'le gönderildi: `konfor_oneriler_kurallar.md` (commit `58f0356`; kurallardan önce
görülen sayılar orada yazılı). Betik: `analiz/konfor_oneriler.py`; geçiş başına değerler: `{os.path.basename(CIKTI)}.csv`.
Algoritma 1.0 değişmedi; hız, RMS ve indeks donmuş kodla ham dosyadan yeniden hesaplandı, {n} test geçişinin hepsinde
Claude dosyasıyla aynı çıktı.

**Yeni test sürüşü yapılmayacak.** Bu yüzden buradaki hiçbir bulgu bağımsız veriyle doğrulanamaz: hepsi tezde hipotez ve
tartışma olarak yazılır. Hiçbir sonuca göre üs, eşik ya da formül değiştirilmedi.

Test gecesi: {n} geçiş, {len(sk)} sokak. Bir sokağın değeri geçişlerinin ortalaması. Permütasyon ve bootstrap {TEKRAR}
tekrar, tohum {TOHUM}.

## Öneri 4: sürücünün puanını ne belirliyor?

Dört ölçü önceden sabitlendi. Sürücü puanı büyüdükçe sokak rahat; ln indeks, işaret ve sert darbe büyüdükçe sarsıntılı.
Bu yüzden beklenen ilişki eksi işaretlidir.

{chr(10).join(tab4)}

- **Kısmi Spearman (ln indeks sabit tutularak, betimleme):** {kismi_satir}.
- **Ölçüler arası ilişki (17 sokak, Spearman):** {ic}.
- Bootstrap'te sürücü puanları ya da ölçü tek değere düşen örnekler atlandı (en çok {max(o4[a]['atlanan'] for a, _ in OLCU)} / {TEKRAR}).

**Sokaklar (sürücü puanına göre):**

{chr(10).join(sok_tab)}

**Okuma:**

- **İndeks ve sert darbe aynı bilgiyi taşıyor.** İkisi sürücü puanıyla aynı güçte ilişkili ({sayi(o4['ln_indeks']['rho'])} ve
  {sayi(o4['sert_100m']['rho'])}; düzeltmesiz p {p_yaz(o4['ln_indeks']['p'])} ve {p_yaz(o4['sert_100m']['p'])}), ama Holm
  düzeltmesinden sonra hiçbiri anlamlı değil ({p_yaz(o4['ln_indeks']['p_holm'])}) ve K17 çıkınca ikisi de zayıflıyor
  ({sayi(o4b['ln_indeks']['rho'])} ve {sayi(o4b['sert_100m']['rho'])}; p {p_yaz(o4b['ln_indeks']['p'])} ve
  {p_yaz(o4b['sert_100m']['p'])}). İkisi birbiriyle {sayi(o4['_ic'][('ln_indeks', 'sert_100m')])} ilişkili; indeks sabit
  tutulunca sert darbenin sürücü puanıyla ilişkisi {sayi(o4['sert_100m']['kismi'])}'e iniyor. Konfor puanı raporunda
  hipotez olarak yazılan "sürücü sarsıntılı sokakları tek tek sert darbelerle ayırıyor olabilir" bu ölçüyle desteklenmedi.
  ln indeksin {sayi(o4['ln_indeks']['rho'])}'u, konfor puanı raporundaki sokak düzeyi ilişkiyle (0,49) aynı ölçüdür
  (ondalık puan indeksin tekdüze bir işlevi; işaret ters).
- **Sürücü işareti beklenenin tersi yönde.** Çok işaret alan sokaklara daha iyi puan verilmiş ({sayi(o4['isaret_100m']['rho'])};
  indeks sabit tutulunca {sayi(o4['isaret_100m']['kismi'])}), anlamlı değil. Sürüş kuralına uyuyor olabilir: sürekli pürüzlü
  zeminde (Arnavut kaldırımı gibi) her taşa değil, yalnız zeminden belirgin ayrılan sarsıntıya basılıyor. En düşük puanlı
  sokaklarda ({en_kotu}) 100 m'de {sayi(min(ort(k, 'isaret_100m') for k in kotu_k), 1)}-{sayi(max(ort(k, 'isaret_100m') for k in kotu_k), 1)}
  işaret var; en çok işaret alan {en_cok}. Yani işaret sayısı sokağın genel sarsıntısını değil, zeminden ayrılan darbeleri
  gösteriyor gibi; algoritmanın tepe / zemin koşulu da aynı mantıkta. Bu da yalnız hipotez: işaret ve puan aynı kişiden.
- **Hız ilişkisiz** ({sayi(o4['hiz']['rho'])}). Sürücü sarsıntılı sokakta biraz yavaş gitmiş (hız ile ln indeks
  {sayi(o4['_ic'][('hiz', 'ln_indeks')])}), ama hız puanı ayrıca açıklamıyor.
- **Sonuç:** dört ölçüden hiçbiri sürücünün puanını indeksin açıkladığından fazla açıklamıyor. Sürücünün sarsıntılı
  sokakları neye göre ayırdığı bu veriyle bulunamadı; 17 sokakla yalnız büyük etkiler görülebilirdi.

## Öneri 5: hız etkisi (çift içi hız üssü)

İki geçişli {len(ciftler)} sokakta, aynı sokağın gidişi ile dönüşü arasında: y = ln(RMS dönüş / RMS gidiş),
x = ln(hız dönüş / hız gidiş); orijinden geçen eğim Σxy / Σx². Bu, `ayar.py`'nin geliştirmede 1,05'i seçtiği yöntemle aynı
hesaptır (sokak içi ortalamadan sapmalar; iki geçişte ikisi birebir aynı).

| Veri | Çift | Hız üssü | %95 aralık |
|---|---|---|---|
| Test, iki geçişli bütün sokaklar | {len(ciftler)} | {sayi(us14)} | {sayi(ci14[0])} ile {sayi(ci14[1])} |
| Test, K17 hariç | {len(ciftler) - 1} | {sayi(us13)} | {sayi(ci13[0])} ile {sayi(ci13[1])} |
| Geliştirme, aynı gün aynı sokağın bütün çiftleri | {len(gel_cift)} ({len(gruplar)} sokak) | {sayi(us_gel)} | {sayi(ci_gel[0])} ile {sayi(ci_gel[1])} |
| Algoritma 1.0 (geliştirmeden seçildi, donmuş) | | {sayi(P['hiz_ussu'])} | |

Testte aralık çiftler, geliştirmede sokaklar yeniden örneklenerek (bir sokağın çiftleri aynı geçişleri paylaşır).
Geliştirmede bütün çiftlerin eğimi üç geçişli sokaklara biraz daha çok ağırlık verir (`ayar.py` sokak içi sapmaları alıyor);
sonuç yine {sayi(us_gel)}: aynı veri, aynı sonuç.

{chr(10).join(tab5)}

**Okuma:** testteki aralık algoritmanın üssünü ({sayi(P['hiz_ussu'])}) {'içeriyor: üs bu veriyle reddedilmiyor' if ci14[0] <= P['hiz_ussu'] <= ci14[1] else 'İÇERMİYOR'}.
Aralık geniş, çünkü gidiş ile dönüş arasındaki hız farkı küçük (çiftlerde hız oranı en çok {sayi(max(oran_hiz))}, hız farkı
ortanca {sayi(statistics.median(hiz_farki), 1)} km/h): hız etkisini ayırmak için aynı sokakta bilerek farklı hızda geçiş
gerekirdi (geliştirmedeki "yavaş gidiş" bunun içindi). Ayrıca gidiş ile dönüş yolun farklı yanlarından geçer: y'nin
içinde hızdan başka fark da var. Üs değiştirilmedi.

## Öneri 6: ISO 2631-1 ağırlıklı ivme

Algoritmanın dikey sinyaline (yerçekimi yönüne izdüşüm, 0,4 Hz yüksek geçiren) ISO 2631-1'in Wk ağırlığı frekans
alanında uygulandı (bant sınırlama 0,4-100 Hz), hareketli örneklerin (algoritmanın konfor puanındakiyle aynı 1 sn'lik
bloklar) RMS'i alındı: a_w. Hıza göre düzeltilmedi: sürücünün o hızda yaşadığı titreşim. Örnekleme
{fs_metin} Hz, örnekler arası en uzun aralık {sayi(uzun, 3)} sn.

**Ağırlığın denetimi:** en büyük fark {sayi(wk_fark, 3)}.

{chr(10).join(wk_tab)}

**Sonuç:** sokak başına a_w {sayi(min(aw_s), 1)}-{sayi(max(aw_s), 1)} m/s² (ortanca {sayi(statistics.median(aw_s), 1)}).
Standardın Ek C'sindeki yaklaşık konfor tepkilerine göre: {'; '.join(f"{ad}: {len(v)} sokak" for ad, v in bantlar.items())}.
Ek C aralıkları: < 0,315 rahatsız edici değil; 0,315-0,63 biraz rahatsız edici; 0,5-1 oldukça rahatsız edici;
0,8-1,6 rahatsız edici; 1,25-2,5 çok rahatsız edici; > 2 aşırı rahatsız edici (m/s²; standartta da üst üste biniyor).

- a_w ile ham RMS (geçiş düzeyinde, Spearman) {sayi(rho_aw_rms)}; a_w / ham RMS oranı {sayi(min(oran_aw))}-{sayi(max(oran_aw))}.
  a_w ham RMS'e yeni bir sıralama bilgisi eklemiyor, yalnız ölçeği küçültüyor (yüksek frekansları kısıyor).
- Sürücünün sokak puanıyla Spearman (betimleme): a_w {sayi(rho6['a_w'])}, ham RMS {sayi(rho6['rms'])}, indeks (hıza göre
  düzeltilmiş) {sayi(rho6['indeks'])}. K17 hariç: {sayi(rho6b['a_w'])}, {sayi(rho6b['rms'])}, {sayi(rho6b['indeks'])}.
- Hıza göre düzeltilmiş indeks sürücü puanını a_w'den ve ham RMS'ten biraz daha iyi izliyor; farklar küçük ve
  betimleme.

**Sonradan eklenen not (22 Aralık, standardın metni okununca):** Ek C bilgilendiricidir, sınır değer koymaz; toplu taşımada
beklenen yaklaşık tepkileri üç eksenin toplam değeri için verir. Buradaki a_w yalnız dikey eksendir. Üç eksenin toplamı ve
standardın ani tepeli titreşimde istediği ek ölçüler `iso_ek_olculer_20261201-02.md`'de; sonuç değişmiyor.

**Okuma:** bütün sokaklar Ek C'nin en üst aralığında; sürücünün en iyi puan verdiği sokak (K17) ve ölçüme göre en
düzgün sokak (K11) dahil: Ek C aralıkları bu veride
sokakları ayırmıyor. Sayılar gövdenin yaşadığı titreşim olarak okunmamalı:

- Telefon gidonda; standart ise koltuktan ya da ayaktan gövdeye iletilen titreşim için. Titreşim gidondan kollara,
  ayaklıktan bacaklara geçerken sönümlenir; gövdeye ulaşan daha küçüktür (bu veride ölçülmedi).
- 125 Hz örnekleme 62,5 Hz'in üstünü göremez; Wk 80 Hz'e kadar tanımlı.
- Dikey sinyalin gücünün ortanca %{100 * statistics.median(pay30):.0f}'i 30 Hz'in üstünde (geçişlerde
  %{100 * min(pay30):.0f}-%{100 * max(pay30):.0f}; denetim ajanı önceden %65 bulmuştu). Wk bu bölgede 0,43'ten küçük; büyük
  bölümü telefonun ve gidonun kendi titreşimi olabilir. a_w'nin ham RMS'in yarısı kadar çıkması bundan.
- El-kol titreşimi (ISO 5349, 8-1000 Hz) bu örneklemeyle hesaplanamaz.
- Tezde bir paragraf yeter: "ISO 2631-1 ağırlıklı ivme hesaplandı; sokakların hepsi en üst aralıkta, ham RMS ile sıralama
  aynı; telefon gidonda olduğu için standardın yaklaşık tepki aralıklarıyla doğrudan karşılaştırılamaz."

## Sınırlar

- Tek gece, tek sürücü, {len(sk)} sokak; aynı sokağın geçişleri bağımsız değil, bu yüzden bütün sınamalar sokak düzeyinde.
- Sürücü puanları dar aralıkta (23 / 31 geçiş 2 ya da 3; 4 tek sokak, 5 yok).
- Kurallardan önce bazı ölçüler arası ilişkiler ve öneri 5-6'nın sonuçları bağımsız denetim ajanınca görülmüştü (kurallar
  dosyasında yazılı); sürücü puanıyla ilişkiler görülmemişti.
- Yeni test sürüşü yapılmayacağı için bu bulgular doğrulanamaz; algoritma 1.0 değişmez.
"""
    with open(CIKTI + ".md", "w", encoding="utf-8") as f:
        f.write(metin)
    print(metin)


if __name__ == "__main__":
    main()
