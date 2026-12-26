"""Hız arttıkça darbe sertleşiyor mu? Tepe koşuluna takılan 7 işarette hız olası neden mi? (test sonrası, 26 Aralık 2026)

Kullanıcı sordu; önceden yazılmış kuralı yok, betimleme. Her sürücü işaretinde aynı kural: basıştan önceki 2 sn ile sonraki 0,5 sn arasındaki
en sert dikey sarsıntı (`neden_kacirilan_fazladan.py`'nin "hissedilen darbe" penceresi) ve o andaki GPS hızı.

Kullanım: python3 analiz/hiz_darbe.py → veri/test/hiz_darbe_20261201-02.md + .csv
Yalnız standart kütüphane.
"""

import csv
import math
import os
import random
import statistics as st
import sys

KOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import neden_kacirilan_fazladan as nk  # noqa: E402
import uc_nedeni as un  # noqa: E402
from ortak import konum_at  # noqa: E402

CIKTI = os.path.join(KOK, "veri", "test", "hiz_darbe_20261201-02")
ESIK, UC_S, HAREKET = 30.0, 5.0, 3.0
TEKRAR, TOHUM = 10000, 1


def sayi(x, b=1):
    return f"{x:.{b}f}".replace(".", ",").replace("-", "−")


def siralar(x):
    s = sorted(range(len(x)), key=lambda j: x[j])
    r, j = [0.0] * len(x), 0
    while j < len(s):
        k = j
        while k + 1 < len(s) and x[s[k + 1]] == x[s[j]]:
            k += 1
        for m in range(j, k + 1):
            r[s[m]] = (j + k) / 2
        j = k + 1
    return r


def spearman(a, b):
    a, b = siralar(a), siralar(b)
    ma, mb = st.mean(a), st.mean(b)
    return sum((x - ma) * (y - mb) for x, y in zip(a, b)) / math.sqrt(sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b))


def permutasyon(a, b):
    g, rng, b, k = abs(spearman(a, b)), random.Random(TOHUM), list(b), 0
    for _ in range(TEKRAR):
        rng.shuffle(b)
        k += abs(spearman(a, b)) >= g
    return (k + 1) / (TEKRAR + 1)


def egim(ciftler):
    x, y = [c[0] for c in ciftler], [c[1] for c in ciftler]
    mx, my = st.mean(x), st.mean(y)
    return sum((a - mx) * (b - my) for a, b in zip(x, y)) / sum((a - mx) ** 2 for a in x)


def main():
    gecisler, _, sinyal, bilgi, _ = un.yukle("test")

    def ters(no):
        a = bilgi[no]
        return [n for n, b in bilgi.items() if b["gun"] == a["gun"] and b["kesit"] == a["kesit"] and b["yon"] != a["yon"]]

    def yerde(no, enlem, boylam):
        """no geçişinde konuma 10 m'den yakın hareketli örneklerin en sert darbesi ve hızı."""
        s = sinyal[no]
        en = None
        for i in range(len(s.t)):
            if (s.hiz[i] or 0) >= HAREKET and un.mesafe_yakin(enlem, boylam, s.enlem[i], s.boylam[i]) <= un.YARICAP_M and (
                    en is None or s.a[i] > en[0]):
                en = (s.a[i], s.hiz[i])
        return en

    satir = []
    for no, b in bilgi.items():
        s, g = sinyal[no], gecisler[no]
        for t in b.get("isaret", []):
            pencere = [i for i in range(len(s.t)) if t + nk.HISSEDILEN[0] <= s.t[i] <= t + nk.HISSEDILEN[1]]
            i = max(pencere, key=lambda i: s.a[i])
            enlem, boylam, _ = konum_at(g.gps, s.t[i])
            o = [y for y in (yerde(n, enlem, boylam) for n in ters(no)) if y]
            satir.append({"kayit_no": no, "kesit": b["kesit"], "t_s": t, "tepe": s.a[i], "hiz": s.hiz[i] or 0.0,
                          "kalkistan": t - g.h0, "durusa": g.h1 - t, "ters_tepe": o[0][0] if o else None, "ters_hiz": o[0][1] if o else None})
    assert len(satir) == 98
    with open(CIKTI + ".csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(satir[0]))
        w.writeheader()
        for r in satir:
            w.writerow({k: round(v, 3) if isinstance(v, float) else ("" if v is None else v) for k, v in r.items()})

    h, p = [r["hiz"] for r in satir], [r["tepe"] for r in satir]
    kesitler = sorted({r["kesit"] for r in satir})
    oh = {k: st.median(r["hiz"] for r in satir if r["kesit"] == k) for k in kesitler}
    op = {k: st.median(r["tepe"] for r in satir if r["kesit"] == k) for k in kesitler}
    ici = spearman([r["hiz"] - oh[r["kesit"]] for r in satir], [r["tepe"] - op[r["kesit"]] for r in satir])
    orta = [r for r in satir if r["kalkistan"] >= UC_S and r["durusa"] >= UC_S]
    s = sorted(satir, key=lambda r: r["hiz"])
    ucte = [s[:33], s[33:65], s[65:]]

    # aynı yer, iki yön: log(darbe oranı) ~ log(hız oranı); kesitler yeniden örneklenerek aralık
    cift = [(math.log(r["hiz"] / r["ters_hiz"]), math.log(r["tepe"] / r["ters_tepe"]), r["kesit"]) for r in satir
            if r["ters_tepe"] and r["hiz"] >= HAREKET]
    ck = sorted({c[2] for c in cift})
    rng, e = random.Random(TOHUM), []
    for _ in range(TEKRAR):
        e.append(egim([c for k in (rng.choice(ck) for _ in ck) for c in cift if c[2] == k]))
    e.sort()
    eg, alt, ust = egim(cift), e[int(0.025 * TEKRAR)], e[int(0.975 * TEKRAR) - 1]

    with open(os.path.join(KOK, "veri", "test", "neden_kacirilan_fazladan_20261201-02.csv"), encoding="utf-8") as f:
        yedi = [(r["kayit_no"], float(r["t_olay"])) for r in csv.DictReader(f) if (r["grup"], r["sinif"]) == ("kacirilan", "C1")]
    c1 = sorted((r for r in satir if any(r["kayit_no"] == n and abs(r["t_s"] - t) < 0.05 for n, t in yedi)), key=lambda r: r["hiz"])
    assert len(c1) == 7 and all(r["tepe"] < ESIK for r in c1)
    yakin = sum(ESIK - r["tepe"] < 3 for r in c1)
    ucta = sum(r["kalkistan"] < UC_S or r["durusa"] < UC_S for r in c1)
    iki = [r for r in c1 if r["ters_tepe"]]
    zayif = sum(r["ters_tepe"] < ESIK for r in iki)
    m = [f"""# Hız arttıkça darbe sertleşiyor mu? (test gecesi 1-2 Aralık 2026)

Test sonrası, betimleme; önceden yazılmış kuralı yok (kullanıcının sorusu, 26 Aralık). Betik: `analiz/hiz_darbe.py`; işaret başına değerler
`{os.path.basename(CIKTI)}.csv`. Darbe: basıştan önceki 2 sn ile sonraki 0,5 sn arasındaki en sert dikey sarsıntı; hız: o andaki GPS hızı.

## Bütün sürücü işaretleri

- 98 işarette hız ile darbe arasındaki Spearman korelasyonu **{sayi(spearman(h, p), 2)}** (permütasyon, p {"< 0,001" if permutasyon(h, p) < 0.001 else "≥ 0,001"}).
- Kesitlerin kendi farkı çıkarılınca (hız ve darbe kesit ortancasına göre) {sayi(ici, 2)}; geçişin ilk ve son 5 saniyesi dışındaki {len(orta)} işarette {sayi(spearman([r["hiz"] for r in orta], [r["tepe"] for r in orta]), 2)}.

| Hıza göre üçte birler | İşaret | Hız (km/h) | Darbe ortancası (m/s²) |
|---|---|---|---|"""]
    for ad, q in zip(("En yavaş", "Orta", "En hızlı"), ucte):
        m.append(f"| {ad} | {len(q)} | {sayi(q[0]['hiz'])}-{sayi(q[-1]['hiz'])} | {sayi(st.median(r['tepe'] for r in q))} |")
    m.append(f"""
## Aynı yer, iki yön

İki yönde sürülen {len(ck)} kesitteki {len(cift)} işarette, işaretin yeri (10 m) ters yöndeki geçişte de okundu. Darbe, hızın {sayi(eg, 2)}. kuvvetiyle artıyor
(%95 {sayi(alt, 2)} ile {sayi(ust, 2)}, kesitler yeniden örneklenerek): iki kat hızlı geçişte darbe yaklaşık %{100 * (2 ** eg - 1):.0f} sertleşiyor (%{100 * (2 ** alt - 1):.0f}-{100 * (2 ** ust - 1):.0f}).
GPS aynı noktayı tam tutturamadığı ve tekerlek ters yönde aynı çizgiden geçmeyebileceği için gerçek ilişki daha güçlü olabilir.

## Tepe koşuluna takılan 7 işaret

| Kesit | Hız (km/h) | Darbe (m/s²) | Kalkıştan sonra (sn) | Duruşa (sn) | Ters yönde aynı yerde: darbe | hız |
|---|---|---|---|---|---|---|""")
    for r in c1:
        t_ = (sayi(r["ters_tepe"]), sayi(r["ters_hiz"])) if r["ters_tepe"] else ("ters geçiş yok", "–")
        m.append(f"| {r['kesit']} | {sayi(r['hiz'])} | {sayi(r['tepe'])} | {sayi(r['kalkistan'])} | {sayi(r['durusa'])} | {t_[0]} | {t_[1]} |")
    m.append(f"""
- {yakin}'inde eşikle (30 m/s²) fark 3 m/s²'den az; {ucta}'sı geçişin ilk ya da son 5 saniyesinde.
- Ters yönde de geçilen {len(iki)} yerin {zayif}'ünde darbe yine 30 m/s²'nin altında. Hız bu 7 işarette olası nedenlerden biri, tek açıklama değil.
""")
    metin = "\n".join(m)
    with open(CIKTI + ".md", "w", encoding="utf-8") as f:
        f.write(metin)
    print(metin)


if __name__ == "__main__":
    main()
