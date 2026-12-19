"""Konfor puanı incelemesi (keşif, ön kayıtta yok): kıyas tabanı, sıralama mı ölçek mi, tutarlılık.

Kurallar sonuçlardan önce yazıldı ve ayrı commit'le gönderildi: veri/test/konfor_puani_kurallar.md (commit 3ec780b).
19 Aralık'ta bağımsız denetimden (Fable) sonra eklenenler (kurallarda yoktu, sonradan bakılan): K17'siz ve 9A değerleri,
sokakları blok olarak karıştıran ve iki yönlü p'ler, sokak bootstrap aralıkları, ln(indeks) tekrarlanabilirliği (ICC),
K17'siz eğim, ham RMS farkı ile hız farkının ilişkisi.
Algoritma 1.0 değişmez; hız ve RMS `tespit.hesapla` (donmuş kod) ile ham dosyadan yeniden hesaplanır ve indeksin Claude
dosyasındakiyle aynı çıktığı denetlenir.

Kullanım: python3 analiz/konfor_puani.py  → veri/test/konfor_puani_20261201-02.md + .csv
Yalnız standart kütüphane (grafik ayrı: analiz/konfor_puani_grafik.py).
"""

import csv
import math
import os
import random
import statistics
import sys

BURASI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(BURASI, "..", "algoritma"))

import tespit  # noqa: E402
from okuma import claude_oku, ham_oku, insan_oku  # noqa: E402

KOK = os.path.normpath(os.path.join(BURASI, ".."))
VERI = {"test": os.path.join(KOK, "veri", "test"), "gelistirme": os.path.join(KOK, "veri", "gelistirme")}
CIKTI = os.path.join(VERI["test"], "konfor_puani_20261201-02")
P = tespit.PARAMETRELER
TEKRAR, TOHUM = 10000, 1


def sayi(x, b=2):
    if x is None:
        return "–"
    return f"{x:.{b}f}".replace(".", ",").replace("-", "−")


def p_yaz(p):
    return "< 0,001" if p < 0.001 else sayi(p, 3)


def oku(veri):
    gecis = []
    klasor = VERI[veri]
    for g in sorted(os.listdir(klasor)):
        yol = lambda tur: os.path.join(klasor, g, f"mikromobilite_{g}_{tur}.gpkg")  # noqa: E731
        if not (g.startswith("2") and all(os.path.exists(yol(t)) for t in ("ham", "insan", "claude"))):
            continue
        h = ham_oku(yol("ham"))
        _, ip = insan_oku(yol("insan"))
        _, cp = claude_oku(yol("claude"))
        for no, k in h.kayitlar.items():
            ins = ip.get(no)
            if not ins or ins.get("durum") != "puanlandi" or no not in cp:
                continue
            iv = h.ivme_yukle(k)
            _, konf = tespit.hesapla(k, iv)
            t0 = iv[0][0] if iv[0] else 0.0
            k.ivme = None
            c = cp[no]
            if abs(konf["indeks_ms2"] - c["indeks_ms2"]) > 0.006 or abs(konf["puan_ondalik"] - c["puan_ondalik"]) > 0.006:
                sys.exit(f"HATA: {no} yeniden hesaplanan indeks / puan Claude dosyasıyla aynı değil")
            gecis.append({"veri": veri, "gun": g, "kayit_no": no, "kesit": k.oz["kesit"], "ad": ins.get("kesit_adi") or "",
                          "yon": k.oz["yon"], "surucu": int(ins["puan"]), "claude": int(c["puan"]),
                          "ondalik": konf["puan_ondalik"], "indeks": konf["indeks_ms2"], "rms": konf["rms_ms2"],
                          "hiz": konf["hiz_kmh"], "gps_gecikme_s": k.gps[0]["t"] - t0,
                          "ilk_dogruluk_m": k.gps[0]["dogruluk_m"]})
    return gecis


def siralar(x):
    s = sorted(range(len(x)), key=lambda i: x[i])
    r = [0.0] * len(x)
    i = 0
    while i < len(s):
        j = i
        while j + 1 < len(s) and x[s[j + 1]] == x[s[i]]:
            j += 1
        for k in range(i, j + 1):
            r[s[k]] = (i + j) / 2 + 1
        i = j + 1
    return r


def spearman(a, b):
    ra, rb = siralar(a), siralar(b)
    ma, mb = statistics.mean(ra), statistics.mean(rb)
    n = sum((x - ma) * (y - mb) for x, y in zip(ra, rb))
    d = math.sqrt(sum((x - ma) ** 2 for x in ra) * sum((y - mb) ** 2 for y in rb))
    return n / d if d else None


def kappa_kare(a, b, k=5):
    """Karesel ağırlıklı Cohen kappa, sınıflar 1..k."""
    n = len(a)
    w = lambda i, j: 1 - (i - j) ** 2 / (k - 1) ** 2  # noqa: E731
    po = sum(w(x, y) for x, y in zip(a, b)) / n
    pa = [sum(x == i for x in a) / n for i in range(1, k + 1)]
    pb = [sum(y == j for y in b) / n for j in range(1, k + 1)]
    pe = sum(w(i, j) * pa[i - 1] * pb[j - 1] for i in range(1, k + 1) for j in range(1, k + 1))
    return (po - pe) / (1 - pe) if pe < 1 else None


def olculer(s, c):
    n = len(s)
    return {"tam": sum(x == y for x, y in zip(s, c)), "pm1": sum(abs(x - y) <= 1 for x, y in zip(s, c)),
            "mae": sum(abs(x - y) for x, y in zip(s, c)) / n, "bias": sum(y - x for x, y in zip(s, c)) / n,
            "kappa": kappa_kare(s, c), "rho": spearman(s, c) if len(set(c)) > 1 else None, "n": n}


def permutasyon(s, c, olcu_fn, iyi="buyuk", tekrar=TEKRAR, tohum=TOHUM):
    """c'yi karıştırarak olcu_fn(s, c') dağılımı: (beklenen, p tek yönlü: en az gözlenen kadar iyi)."""
    gozlenen = olcu_fn(s, c)
    rng = random.Random(tohum)
    cc = list(c)
    toplam, uc = 0.0, 0
    for _ in range(tekrar):
        rng.shuffle(cc)
        v = olcu_fn(s, cc)
        toplam += v
        if (v >= gozlenen - 1e-12) if iyi == "buyuk" else (v <= gozlenen + 1e-12):
            uc += 1
    return toplam / tekrar, (uc + 1) / (tekrar + 1)


def en_sik(x):
    sayim = {v: x.count(v) for v in set(x)}
    m = max(sayim.values())
    return min(v for v, n in sayim.items() if n == m)


def main():
    test, gel = oku("test"), oku("gelistirme")
    s, c = [g["surucu"] for g in test], [g["claude"] for g in test]
    n = len(test)
    mod_test, mod_gel = en_sik(s), en_sik([g["surucu"] for g in gel])

    # --- 1. kıyas tabanı
    o_cl = olculer(s, c)
    o_a = olculer(s, [mod_test] * n)
    o_b = olculer(s, [mod_gel] * n)
    perm = {
        "tam": permutasyon(s, c, lambda a, b: sum(x == y for x, y in zip(a, b))),
        "pm1": permutasyon(s, c, lambda a, b: sum(abs(x - y) <= 1 for x, y in zip(a, b))),
        "mae": permutasyon(s, c, lambda a, b: sum(abs(x - y) for x, y in zip(a, b)) / len(a), iyi="kucuk"),
        "kappa": permutasyon(s, c, kappa_kare),
        "rho": permutasyon(s, c, spearman),
    }

    def satir(ad, o, beklenen=None):
        def h(anahtar, f):
            return f(o[anahtar]) if o[anahtar] is not None else "tanımsız"
        return (f"| {ad} | {h('tam', lambda v: f'{v} / {n} (%{100 * v / n:.0f})')} | {h('pm1', lambda v: f'{v} / {n} (%{100 * v / n:.0f})')} | "
                f"{h('mae', sayi)} | {h('bias', sayi)} | {h('kappa', sayi)} | {h('rho', sayi)} |")

    tab1 = ["| Tahmin | Tam uyum | ±1 içinde | Ortalama mutlak fark | Ortalama fark (tahmin − sürücü) | Karesel ağırlıklı kappa | Spearman |",
            "|---|---|---|---|---|---|---|",
            satir("**Claude (Algoritma 1.0)**", o_cl),
            satir(f"Her geçişe {mod_test} (testte sürücünün en sık puanı; cevabı bilen taban)", o_a),
            satir(f"Her geçişe {mod_gel} (geliştirmede sürücünün en sık puanı)", o_b)]
    tab1.append(f"| Claude puanları rastgele karıştırılınca (beklenen) | {sayi(perm['tam'][0], 1)} | {sayi(perm['pm1'][0], 1)} | "
                f"{sayi(perm['mae'][0])} | {sayi(o_cl['bias'])} | {sayi(perm['kappa'][0])} | {sayi(perm['rho'][0])} |")
    tab1.append(f"| p (rastgele karıştırma en az Claude kadar iyi) | {p_yaz(perm['tam'][1])} | {p_yaz(perm['pm1'][1])} | "
                f"{p_yaz(perm['mae'][1])} | | {p_yaz(perm['kappa'][1])} | {p_yaz(perm['rho'][1])} |")

    capraz = ["| Sürücü ↓ / Claude → | 1 | 2 | 3 | 4 | 5 | Toplam |", "|---|---|---|---|---|---|---|"]
    for i in range(1, 6):
        r = [sum(1 for x, y in zip(s, c) if x == i and y == j) for j in range(1, 6)]
        capraz.append(f"| {i} | " + " | ".join(str(v) if v else "·" for v in r) + f" | {sum(r)} |")
    capraz.append("| Toplam | " + " | ".join(str(sum(1 for y in c if y == j)) for j in range(1, 6)) + f" | {n} |")

    # sokak düzeyi
    sokaklar = {}
    for g in test:
        sokaklar.setdefault(g["kesit"], []).append(g)
    sk = sorted(sokaklar)
    s_ort = [statistics.mean(g["surucu"] for g in sokaklar[k]) for k in sk]
    c_ort = [statistics.mean(g["ondalik"] for g in sokaklar[k]) for k in sk]
    li_ort = [statistics.mean(-math.log(g["indeks"]) for g in sokaklar[k]) for k in sk]
    rho_sk = spearman(s_ort, c_ort)
    mae_sk = statistics.mean(abs(a - b) for a, b in zip(s_ort, c_ort))
    mae_sk_a = statistics.mean(abs(a - mod_test) for a in s_ort)

    # --- 2. sıralama mı ölçek mi
    li = [-math.log(g["indeks"]) for g in test]
    rho_li = spearman(s, li)
    rho_li_sk = spearman(s_ort, li_ort)
    duzey = ["| Sürücünün puanı | Geçiş | Claude ondalık puanı: ortanca (en az-en çok) | İndeks, m/s²: ortanca (en az-en çok) |",
             "|---|---|---|---|"]
    for i in range(1, 6):
        gg = [g for g in test if g["surucu"] == i]
        if gg:
            od, ix = [g["ondalik"] for g in gg], [g["indeks"] for g in gg]
            duzey.append(f"| {i} | {len(gg)} | {sayi(statistics.median(od))} ({sayi(min(od))}-{sayi(max(od))}) | "
                         f"{sayi(statistics.median(ix), 1)} ({sayi(min(ix), 1)}-{sayi(max(ix), 1)}) |")

    def egim(xs, ys):
        mx, my = statistics.mean(xs), statistics.mean(ys)
        b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
        return my - b * mx, b
    a_t, b_t = egim([math.log(g["indeks"]) for g in test], s)
    a_g, b_g = egim([math.log(g["indeks"]) for g in gel], [g["surucu"] for g in gel])
    sd_s, sd_c = statistics.pstdev(s), statistics.pstdev([g["ondalik"] for g in test])
    sd_gs = statistics.pstdev([g["surucu"] for g in gel])
    ix_t = [g["indeks"] for g in test]
    ix_g = [g["indeks"] for g in gel]

    # --- 3. tutarlılık
    iki = {k: v for k, v in sokaklar.items() if len(v) == 2}
    tut = ["| Kesit | Ad | Sürücü (gidiş / dönüş) | Claude (gidiş / dönüş) | Claude ondalık | Hız, km/h | RMS, m/s² |",
           "|---|---|---|---|---|---|---|"]
    d_on, d_hiz, d_rms = [], [], []
    ayni_s = ayni_c = pm1_s = pm1_c = 0
    for k in sorted(iki):
        gd = sorted(iki[k], key=lambda g: (g["yon"] != "gidis", g["kayit_no"]))
        a, b = gd
        ayni_s += a["surucu"] == b["surucu"]
        ayni_c += a["claude"] == b["claude"]
        pm1_s += abs(a["surucu"] - b["surucu"]) <= 1
        pm1_c += abs(a["claude"] - b["claude"]) <= 1
        d_on.append(b["ondalik"] - a["ondalik"])
        d_hiz.append(b["hiz"] - a["hiz"])
        d_rms.append(b["rms"] - a["rms"])
        tut.append(f"| {k} | {a['ad']} | {a['surucu']} / {b['surucu']} | {a['claude']} / {b['claude']} | "
                   f"{sayi(a['ondalik'])} / {sayi(b['ondalik'])} | {sayi(a['hiz'], 1)} / {sayi(b['hiz'], 1)} | "
                   f"{sayi(a['rms'], 1)} / {sayi(b['rms'], 1)} |")
    rho_hiz = spearman(d_on, d_hiz)
    ort_abs_on = statistics.mean(abs(x) for x in d_on)
    # geliştirme: aynı gün aynı sokaktaki geçişler
    gsok = {}
    for g in gel:
        gsok.setdefault((g["gun"], g["kesit"]), []).append(g)
    gel_tut = ["| Gün | Kesit | Geçiş | Sürücü puanları | Claude puanları | Claude ondalık |", "|---|---|---|---|---|---|"]
    for (gun, k), v in sorted(gsok.items()):
        if len(v) < 2:
            continue
        v = sorted(v, key=lambda g: g["kayit_no"])
        gel_tut.append(f"| {gun} | {k} | {len(v)} | {', '.join(str(g['surucu']) for g in v)} | "
                       f"{', '.join(str(g['claude']) for g in v)} | {', '.join(sayi(g['ondalik']) for g in v)} |")

    # --- denetimden sonra eklenenler (sonradan bakılan)
    gruplar_blok = {}
    for k in sk:
        gruplar_blok.setdefault(len(sokaklar[k]), []).append(k)

    def blok_p(fn, iyi, tekrar=TEKRAR, tohum=TOHUM):
        """Sokakları blok olarak karıştırır (aynı geçiş sayılı sokaklar arasında, geçişler birlikte)."""
        sira = [(k, i) for k in sk for i in range(len(sokaklar[k]))]
        s_b = [sokaklar[k][i]["surucu"] for k, i in sira]
        c_b = [sokaklar[k][i]["claude"] for k, i in sira]
        g0 = fn(s_b, c_b)
        rng = random.Random(tohum)
        uc = 0
        for _ in range(tekrar):
            esle = {}
            for grup in gruplar_blok.values():
                karisik = grup[:]
                rng.shuffle(karisik)
                esle.update(zip(grup, karisik))
            c_p = [sokaklar[esle[k]][i]["claude"] for k, i in sira]
            v = fn(s_b, c_p)
            if iyi == "buyuk":
                uc += v >= g0 - 1e-12
            elif iyi == "kucuk":
                uc += v <= g0 + 1e-12
            else:
                uc += abs(v) >= abs(g0) - 1e-12
        return (uc + 1) / (tekrar + 1)

    def iki_yonlu(a_, b_, fn, tekrar=TEKRAR, tohum=TOHUM):
        g0 = fn(a_, b_)
        rng = random.Random(tohum)
        bb = list(b_)
        uc = 0
        for _ in range(tekrar):
            rng.shuffle(bb)
            v = fn(a_, bb)
            uc += v is not None and abs(v) >= abs(g0) - 1e-12
        return (uc + 1) / (tekrar + 1)

    tam_fn = lambda a_, b_: sum(x == y for x, y in zip(a_, b_))  # noqa: E731
    pm1_fn = lambda a_, b_: sum(abs(x - y) <= 1 for x, y in zip(a_, b_))  # noqa: E731
    mae_fn = lambda a_, b_: sum(abs(x - y) for x, y in zip(a_, b_)) / len(a_)  # noqa: E731
    p_gecis = {"tam": perm["tam"][1], "pm1": perm["pm1"][1], "mae": perm["mae"][1],
               "kappa": iki_yonlu(s, c, kappa_kare), "rho": iki_yonlu(s, c, spearman)}
    p_blok = {"tam": blok_p(tam_fn, "buyuk"), "pm1": blok_p(pm1_fn, "buyuk"), "mae": blok_p(mae_fn, "kucuk"),
              "kappa": blok_p(kappa_kare, "iki"), "rho": blok_p(spearman, "iki")}
    p_sk2 = iki_yonlu(s_ort, c_ort, spearman)

    # sokak bootstrap: sokak düzeyi Spearman ve (Claude − hep en sık) ortalama mutlak fark farkı
    rng = random.Random(TOHUM)
    bs_rho, bs_fark = [], []
    for _ in range(TEKRAR):
        secim = [sk[rng.randrange(len(sk))] for _ in sk]
        so = [statistics.mean(g["surucu"] for g in sokaklar[k]) for k in secim]
        co = [statistics.mean(g["ondalik"] for g in sokaklar[k]) for k in secim]
        r_ = spearman(so, co) if len(set(so)) > 1 and len(set(co)) > 1 else None
        if r_ is not None:
            bs_rho.append(r_)
        gg = [g for k in secim for g in sokaklar[k]]
        bs_fark.append(statistics.mean(abs(g["claude"] - g["surucu"]) for g in gg)
                       - statistics.mean(abs(mod_test - g["surucu"]) for g in gg))

    def aralik(x):
        x = sorted(x)
        return x[int(0.025 * len(x))], x[int(0.975 * len(x)) - 1]
    ci_rho, ci_fark = aralik(bs_rho), aralik(bs_fark)
    fark_mae = o_cl["mae"] - o_a["mae"]

    # duyarlılık: K17'siz ve 9A
    def alt(haric):
        rs = [g for g in test if g["kesit"] not in haric]
        ss, cc = [g["surucu"] for g in rs], [g["claude"] for g in rs]
        sok = {}
        for g in rs:
            sok.setdefault(g["kesit"], []).append(g)
        so = [statistics.mean(g["surucu"] for g in v) for v in sok.values()]
        co = [statistics.mean(g["ondalik"] for g in v) for v in sok.values()]
        o = olculer(ss, cc)
        o2 = olculer(ss, [mod_test] * len(ss))
        return {"n": len(rs), "sok": len(sok), "tam": o["tam"], "tam2": o2["tam"], "mae": o["mae"], "mae2": o2["mae"],
                "kappa": o["kappa"], "rho": o["rho"], "rho_sk": spearman(so, co)}
    duyar = [("Bütün geçişler", alt(())), ("K17 hariç", alt(("K17",))),
             ("9A (K11, K16, K17 hariç; ön kayıttaki dışlama)", alt(("K11", "K16", "K17")))]
    tab_d = ["| Veri | Geçiş | Sokak | Tam uyum: Claude / hep 2 | Ortalama mutlak fark: Claude / hep 2 | Kappa | Spearman (geçiş) | Spearman (sokak) |",
             "|---|---|---|---|---|---|---|---|"]
    for ad, d in duyar:
        tab_d.append(f"| {ad} | {d['n']} | {d['sok']} | {d['tam']} / {d['tam2']} | {sayi(d['mae'])} / {sayi(d['mae2'])} | "
                     f"{sayi(d['kappa'])} | {sayi(d['rho'])} | {sayi(d['rho_sk'])} |")

    # ln(indeks) tekrarlanabilirliği: ICC(1,1), iki geçişli sokaklar
    def icc(ciftler):
        n_ = len(ciftler)
        gm = statistics.mean(v for p_ in ciftler for v in p_)
        msb = 2 * sum((statistics.mean(p_) - gm) ** 2 for p_ in ciftler) / (n_ - 1)
        msw = sum((v - statistics.mean(p_)) ** 2 for p_ in ciftler for v in p_) / n_
        return (msb - msw) / (msb + msw)
    icc_hepsi = icc([[math.log(g["indeks"]) for g in iki[k]] for k in iki])
    icc_k17siz = icc([[math.log(g["indeks"]) for g in iki[k]] for k in iki if k != "K17"])
    r_hiz_rms = statistics.correlation(d_hiz, d_rms)
    a_t2, b_t2 = egim([math.log(g["indeks"]) for g in test if g["kesit"] != "K17"],
                      [g["surucu"] for g in test if g["kesit"] != "K17"])
    kirpik = [g for g in test if g["ondalik"] <= 1.0 + 1e-9 or g["ondalik"] >= 5.0 - 1e-9]
    dar = sum(1 for x in s if x in (2, 3))
    gec_gps = [g for g in test if g["gps_gecikme_s"] > 10]

    # CSV
    with open(CIKTI + ".csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        alan = ["veri", "gun", "kayit_no", "kesit", "ad", "yon", "surucu", "claude", "ondalik", "indeks", "rms", "hiz",
                "gps_gecikme_s", "ilk_dogruluk_m"]
        w.writerow(alan)
        for g in test + gel:
            w.writerow([round(g[a], 3) if isinstance(g[a], float) else g[a] for a in alan])

    tab1[-1:] = []  # eski tek p satırı yerine iki satır
    tab1.append(f"| p, geçişler karıştırılarak | {p_yaz(p_gecis['tam'])} | {p_yaz(p_gecis['pm1'])} | {p_yaz(p_gecis['mae'])} | | "
                f"{p_yaz(p_gecis['kappa'])} | {p_yaz(p_gecis['rho'])} |")
    tab1.append(f"| p, sokaklar blok olarak karıştırılarak | {p_yaz(p_blok['tam'])} | {p_yaz(p_blok['pm1'])} | {p_yaz(p_blok['mae'])} | | "
                f"{p_yaz(p_blok['kappa'])} | {p_yaz(p_blok['rho'])} |")
    gec_not = "; ".join(f"{g['kesit']} ({g['kayit_no']}): ilk GPS konumu {sayi(g['gps_gecikme_s'], 0)}. saniyede, doğruluğu "
                        f"{sayi(g['ilk_dogruluk_m'], 1)} m" for g in gec_gps) or "yok"

    metin = f"""# Konfor puanı incelemesi (test gecesi 1-2 Aralık 2026)

Keşif amaçlı, ön kayıtta yok. Kurallar sonuçlardan önce yazılıp ayrı commit'le gönderildi: `konfor_puani_kurallar.md`
(commit `3ec780b`; kurallardan önce görülen birkaç sayı orada yazılı). Betik: `analiz/konfor_puani.py`; geçiş başına
değerler: `{os.path.basename(CIKTI)}.csv`. Algoritma 1.0 değişmedi; ortalama hız ve RMS donmuş kodla ham dosyadan yeniden
hesaplandı, indeks ve ondalık puan {n} geçişin hepsinde Claude dosyasıyla aynı çıktı.

**Bağımsız denetim (19 Aralık, Fable modelinde ayrı ajan, salt okuma):** ajan bütün sayıları kendi koduyla ham veriden
yeniden buldu, puan formülünü algoritmanın koduna bakmadan yazdı ve 50 geçişte aynı sonucu aldı. Yorumların bir kısmını
abartılı ya da yanlış kurulmuş buldu; bu sürüm onun bulgularıyla düzeltildi. **Denetimden sonra eklenenler kurallarda
yoktu (sonradan bakılan):** K17'siz ve 9A değerleri, sokakları blok olarak karıştıran ve iki yönlü p'ler, sokak bootstrap
aralıkları, indeksin tekrarlanabilirliği (ICC), K17'siz eğim, ham RMS farkı ile hız farkının ilişkisi. Kurallar
dosyasındaki "önceden görülen" Spearman p'si (0,033) iki yönlüydü; ilk rapordaki 0,019 tek yönlüydü. Bu sürümde ilişki
ölçülerinin (kappa, Spearman) p'leri iki yönlü.

**Konfor puanı nasıl hesaplanıyor:** hareket hâlindeki 1 sn'lik blokların dikey sarsıntı RMS'i, 15 km/h'e göre düzeltilir
(indeks = RMS × (15 / ortalama hız)^{sayi(P['hiz_ussu'])}); puan = {sayi(P['puan_a'])} − {sayi(-P['puan_b'])} × ln(indeks),
1-5 arasına sıkıştırılıp yuvarlanır. Hız üssü ve çeviri doğrusu geliştirme verisinden (19 geçiş) seçildi.

Test gecesinde {n} geçiş, {len(sokaklar)} sokak. Sürücü puanları: {', '.join(f'{i}: {s.count(i)}' for i in range(1, 6))};
Claude puanları: {', '.join(f'{i}: {c.count(i)}' for i in range(1, 6))}.

## 1. Kıyas tabanı

{chr(10).join(tab1)}

Rastgele karıştırma {TEKRAR} tekrar, tohum {TOHUM}. Tam uyum, ±1 ve ortalama fark için p tek yönlüdür (karıştırılmış
puanların en az Claude kadar iyi çıkma payı); kappa ve Spearman için iki yönlüdür. Aynı sokağın iki geçişi bağımsız
olmadığı için "sokaklar blok olarak karıştırılarak" satırı daha dürüsttür: bir sokağın geçişleri birlikte taşınır, iki
geçişli sokaklar kendi aralarında, tek geçişliler kendi aralarında.

Claude'un ortalama mutlak farkı her geçişe {mod_test} demekten {sayi(fark_mae)} puan büyük; sokakları yeniden örnekleyen
bootstrap'te bu farkın %95 aralığı {sayi(ci_fark[0])} ile {sayi(ci_fark[1])}. Yani Claude "hep {mod_test}"den daha
isabetli değil, ama "hep {mod_test}"nin daha iyi olduğu da kesin değil.

**Çapraz çizelge (geçiş sayısı):**

{chr(10).join(capraz)}

**Sokak düzeyi ({len(sk)} sokak, geçişlerin ortalaması):** Spearman {sayi(rho_sk)} (iki yönlü permütasyon p {p_yaz(p_sk2)};
sokak bootstrap %95 aralığı {sayi(ci_rho[0])} ile {sayi(ci_rho[1])}); sürücü ortalaması ile Claude ondalık ortalaması
arasındaki ortalama mutlak fark {sayi(mae_sk)} puan (her sokağa {mod_test} demek: {sayi(mae_sk_a)}).

**Duyarlılık: sıralamanın tek bir sokağa bağımlılığı.** K17 (Moda Cad.) sürücünün 4 verdiği tek sokak ve indeksi en düşük
olanlardan. 9A, ön kayıtta önceden bildirilen dışlamadır.

{chr(10).join(tab_d)}

## 2. Sıralama mı, ölçek mi?

- **Sıralama:** sürücü puanı ile sarsıntı indeksi (yuvarlanmamış; büyük indeks = sarsıntılı) arasında Spearman, geçiş
  düzeyinde {sayi(rho_li)}, sokak düzeyinde {sayi(rho_li_sk)}. Yuvarlanmış Claude puanıyla geçiş düzeyinde
  {sayi(o_cl['rho'])}. Sokak düzeyindeki değer 1. bölümdekiyle aynı ölçüdür (ondalık puan indeksin tekdüze bir işlevi),
  ayrı bir kanıt değildir.
- **Tekrarlanabilirlik:** iki geçişli sokaklarda ln(indeks)'in gidiş-dönüş uyumu (ICC(1,1)) {len(iki)} sokakta
  {sayi(icc_hepsi)}, K17 hariç {len(iki) - 1} sokakta {sayi(icc_k17siz)}. Sarsıntılı sokaklar arasındaki indeks farkı,
  aynı sokağın iki geçişi arasındaki fark kadar.
- **Ölçek:** sürücü puanlarının yayılımı (standart sapma) {sayi(sd_s)}, Claude ondalık puanlarınınki {sayi(sd_c)};
  geliştirmede sürücü puanlarının yayılımı {sayi(sd_gs)}. Test geçişlerinin {dar}'i 2 ya da 3 puan aldı, sürücü 4'ü tek
  sokağa verdi, 5'i hiç vermedi.
- **Doğrular (yalnız betimleme):** geliştirmedeki çeviri puan = {sayi(P['puan_a'])} − {sayi(-P['puan_b'])} × ln I
  (geliştirme verisine en küçük kareler bu betikte de {sayi(a_g)} − {sayi(-b_g)} × ln I veriyor); test verisinde
  {sayi(a_t)} − {sayi(-b_t)} × ln I, K17 hariç eğim {sayi(b_t2)}. Puanlar dar bir aralıkta toplanınca eğim kendiliğinden
  küçülür; bu, çevirinin yanlış olduğunu göstermez.
- **İndeks aralığı:** testte {sayi(min(ix_t), 1)}-{sayi(max(ix_t), 1)} m/s² (ortanca {sayi(statistics.median(ix_t), 1)}),
  geliştirmede {sayi(min(ix_g), 1)}-{sayi(max(ix_g), 1)} m/s² (ortanca {sayi(statistics.median(ix_g), 1)}).

{chr(10).join(duzey)}

## 3. Tutarlılık

İki geçişli {len(iki)} sokakta gidiş ve dönüş: sürücü {ayni_s} sokakta aynı puanı verdi (±1 içinde {pm1_s}); Claude
{ayni_c} sokakta (±1 içinde {pm1_c}). Claude ondalık puanının gidiş ile dönüş arasındaki ortalama mutlak farkı
{sayi(ort_abs_on)} puan.

- Ham sarsıntının (RMS) iki yön arasındaki farkı büyük ölçüde hızdan geliyor: hız farkıyla Pearson {sayi(r_hiz_rms)}.
- Hız düzeltmesinden sonra kalan farkın (ondalık puan, dönüş − gidiş) hız farkıyla Spearman'ı {sayi(rho_hiz)}: kalan fark
  hızla ilişkisiz. Bu, düzeltmenin doğru olduğunu kanıtlamaz; çiftlerdeki hız farkları küçük ({sayi(min(d_hiz), 1)} ile
  {sayi(max(d_hiz), 1)} km/h).
- Kalan farkın yönden mi (iki yön yolun farklı yanlarından geçer) yoksa geçişten geçişe oynaklıktan mı geldiği bu veriyle
  ayrılamaz: testte aynı yönde tekrar yok.

{chr(10).join(tut)}

**Sürücünün tutarlılığı:** sürücünün iki yöne {len(iki)} sokağın {ayni_s}'sinde aynı puanı vermesi bağımsız bir tekrar
ölçümü sayılmaz: dönüşü birkaç dakika sonra, gidişe verdiği puanı hatırlayarak puanladı. Algoritma için doğru kıyas kendi
tutarlılığıdır: Claude iki yöne {ayni_c} / {len(iki)} sokakta aynı puanı verdi. Algoritma kendi kendisiyle bu kadar
uyumluyken sürücüyle çok daha yüksek tam uyum beklenemez.

**Geliştirme (aynı gün aynı sokak):**

{chr(10).join(gel_tut)}

## Sınırlar

- Tek gece, tek sürücü, {len(sk)} sokak; aynı sokağın geçişleri bağımsız değil.
- Sürücü puanları dar aralıkta ({dar} / {n} geçiş 2 ya da 3; 4 tek sokak, 5 yok): bu test gecesi 1-5 çevirisini sınamaya
  elverişli değildi.
- Geliştirmedeki uyum iyimserdir (çeviri o veriye uyduruldu).
- {len(kirpik)} test geçişinde ondalık puan sınıra kırpıldı ({', '.join(f"{g['kesit']} {'gidiş' if g['yon'] == 'gidis' else 'dönüş'}" for g in kirpik)});
  sokak ortalamalarını biraz etkiler.
- Geç gelen GPS: {gec_not}. Donmuş kod ilk konumdan önceki saniyeleri (başlangıçtaki duruş dahil) ilk konumun hızıyla
  "hareketli" sayıyor; bu geçişte indeks etkisi önemsiz (denetimde 4,17 / 4,18).

## Okuma

- **Kıyas:** algoritma tek düzgün sokağı (K17) ayırıyor; sarsıntılı sokaklar arasında sürücünün sıralamasını izlediği
  gösterilemedi. K17 çıkınca kappa {sayi(duyar[0][1]['kappa'])} → {sayi(duyar[1][1]['kappa'])}, Spearman
  {sayi(duyar[0][1]['rho'])} → {sayi(duyar[1][1]['rho'])}; 9A'da {sayi(duyar[2][1]['kappa'])} ve {sayi(duyar[2][1]['rho'])}.
  Claude her geçişe {mod_test} demekten daha isabetli değil (ortalama fark {sayi(o_cl['mae'])} / {sayi(o_a['mae'])}); bunun
  tersi de kesin değil. Tezde "±1 içinde %{100 * o_cl['pm1'] / n:.0f}" tek başına yazılmamalı: her geçişe {mod_test} demek
  de aynı oranı veriyor.
- **Sıralama mı, ölçek mi:** asıl sorun indeksin tekrarlanabilirliğinde: K17 dışında aynı sokağın iki geçişi arasındaki
  indeks farkı, sokaklar arasındaki fark kadar (ICC {sayi(icc_k17siz)}). 1-5 çevirisi bu veriyle sınanamadı: sürücü 4 tek
  sokak, 5 yok; testteki eğimin küçük çıkması K17'ye ve dar puan aralığına bağlı.
- **Tutarlılık:** Claude iki yöne {ayni_c} / {len(iki)} sokakta aynı puanı verdi. Ham sarsıntı farkı büyük ölçüde hızdan;
  hız düzeltmesinden sonra kalan fark hızla ilişkisiz, ama yön etkisi mi oynaklık mı ayrılamıyor.
- **Hipotez ve sonrası:** sürücü sarsıntılı sokakları genel sarsıntı düzeyinden başka bir şeyle, örneğin tek tek sert
  darbelerle ayırıyor olabilir. Bu, konfor puanının 4. önerisinde sınandı ve desteklenmedi: sert darbe sayısı indeksle aynı
  bilgiyi taşıyor (`konfor_oneriler_20261201-02.md`). Yeni test sürüşü yapılmayacak; tekrarlanabilirliği ve yön etkisini
  ayırmak için gereken (daha çok düzgün sokak, her sokakta aynı yönde en az iki geçiş) tezde öneri olarak yazılır.
  Algoritma 1.0 değişmez.

Grafik: `grafikler/konfor_puani.png` (`analiz/konfor_puani_grafik.py`).
"""
    with open(CIKTI + ".md", "w", encoding="utf-8") as f:
        f.write(metin)
    print(metin)


if __name__ == "__main__":
    main()
