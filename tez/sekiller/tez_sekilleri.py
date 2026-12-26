"""Tezin Bölüm 2 için yeni şekilleri (başlıksız; başlık tezde şekil yazısıdır).

Kullanım (oturumdaki grafik ortamıyla): python tez/sekiller/tez_sekilleri.py [--sekil 2.1 2.6]
Çıktı: tez/sekiller/sekil_2_1_akis.png, sekil_2_6_sinyal.png (300 dpi, 16 cm genişlik).

Şekil 2.1: çalışmanın aşamaları. Haritalar (Şekil 2.2-2.4): tez/haritalar/haritalar.py.
Şekil 2.6: bir eğitim geçişinde (28 Kasım, K01 Hüseyinbey Sokak, gidiş,
20261128_004515) dikey sarsıntı, taban × 7,5, 30 m/s² eşiği, algoritmanın noktaları ve sürücünün işaretleri.
Algoritma donmuş koddan (algoritma/tespit.py) yeniden çalıştırılır; noktalar Claude dosyasıyla aynı olmalı.
"""

import argparse
import glob
import os
import sqlite3
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402
from matplotlib.ticker import FuncFormatter  # noqa: E402

KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(KOK, "algoritma"))
import okuma  # noqa: E402
import tespit  # noqa: E402
from ortak import dikey_sarsinti, konum_at  # noqa: E402

CIKTI = os.path.join(KOK, "tez", "sekiller")
CM = 1 / 2.54
MAVI = "#0072B2"
GRI = "#8c8c8c"
KOYU = "#1a1a1a"
VIRGUL = FuncFormatter(lambda x, _: f"{x:g}".replace(".", ","))

plt.rcParams.update({"font.size": 8.5, "axes.titlesize": 9, "axes.labelsize": 8.5, "legend.fontsize": 8,
                     "xtick.labelsize": 8, "ytick.labelsize": 8, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.edgecolor": "#555555", "axes.linewidth": 0.6,
                     "xtick.color": "#333333", "ytick.color": "#333333"})


# ---------------------------------------------------------------------------------------------------- Şekil 2.1
def sekil_akis():
    """Çalışmanın aşamaları: solda uygulamanın geliştirilmesi (iki sürüşün verisini de o kaydeder), üst sıra eğitim, alt sıra test ve karşılaştırma
    (danışmanın 23 Aralık isteğiyle sade; uygulama kutusu 26 Aralık'ta kullanıcının isteğiyle eklendi). En-boy oranı öncekiyle aynı."""
    fig, ax = plt.subplots(figsize=(16 * CM, 10 * CM))
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 10)
    ax.axis("off")
    gen, yuk = 3.55, 2.6
    x0, x1, x2, x3 = 1.8, 5.93, 10.07, 14.2
    y_egitim, y_ust, y_alt = 7.8, 4.25, 1.33
    y_orta = (y_ust + y_alt) / 2
    cizgi = dict(color="#444444", linewidth=1.0)
    ok = dict(arrowstyle="-|>", mutation_scale=10, shrinkA=0, shrinkB=0, **cizgi)

    def kutu(x, y, baslik, alt, mavi=False):
        ax.add_patch(FancyBboxPatch((x - gen / 2, y - yuk / 2), gen, yuk,
                                    boxstyle="round,pad=0,rounding_size=0.16",
                                    facecolor="#e4eff8" if mavi else "#f4f4f4",
                                    edgecolor=MAVI if mavi else "#777777", linewidth=1.2 if mavi else 0.8))
        # başlık ve açıklama tek blok olarak ortalanır (satır yükseklikleri cm)
        nb, na = baslik.count("\n") + 1, alt.count("\n") + 1
        hb, ha_, ara = 0.45, 0.43, 0.12
        ust = y + (nb * hb + ara + na * ha_) / 2
        ax.text(x, ust - nb * hb / 2, baslik, ha="center", va="center", fontsize=8.5, fontweight="bold", color=KOYU,
                linespacing=1.0)
        ax.text(x, ust - nb * hb - ara - na * ha_ / 2, alt, ha="center", va="center", fontsize=7.8, color="#333333",
                linespacing=1.05)

    def ok_ciz(*noktalar):
        xs, ys = zip(*noktalar)
        if len(noktalar) > 2:
            ax.plot(xs[:-1], ys[:-1], solid_joinstyle="miter", solid_capstyle="butt", **cizgi)
        ax.add_patch(FancyArrowPatch(noktalar[-2], noktalar[-1], **ok))

    for x, y, va, ad in ((x0, 9.38, "baseline", "Hazırlık"), (x1, 9.38, "baseline", "Eğitim"),
                         (x1, y_orta + yuk / 2 + 0.15, "bottom", "Test ve\nkarşılaştırma")):
        ax.text(x - gen / 2, y, ad, ha="left", va=va, fontsize=10, fontweight="bold", color=KOYU, linespacing=1.0)

    kutu(x0, y_egitim, "Uygulamanın\ngeliştirilmesi", "sürüş verisini,\nişaretleri ve puanları\nkaydeder")
    kutu(x1, y_egitim, "Eğitim sürüşleri", "sürüş verisi,\nsürücünün işaretleri\nve puanları")
    kutu(x2, y_egitim, "Büyük dil modeli", "algoritmayı eğitim\nverisiyle geliştirir", mavi=True)
    kutu(x3, y_egitim, "Algoritma", "son hâli verilir,\nbundan sonra\ndeğiştirilmez", mavi=True)
    kutu(x1, y_orta, "Test sürüşü", "başka sokaklarda,\naynı sürücüyle")
    kutu(x2, y_ust, "Algoritmanın\ntahminleri", "yalnız sürüş\nverisinden çukurlar,\nkonfor puanları", mavi=True)
    kutu(x2, y_alt, "Sürücünün\nişaretleri", "hissettiği çukurlar\nve konfor puanları")
    kutu(x3, y_orta, "Karşılaştırma", "ikisi birbirine\nne kadar yakın?")

    g = gen / 2
    ok_ciz((x0 + g, y_egitim), (x1 - g, y_egitim))
    ok_ciz((x0, y_egitim - yuk / 2), (x0, y_orta), (x1 - g, y_orta))
    ok_ciz((x1 + g, y_egitim), (x2 - g, y_egitim))
    ok_ciz((x2 + g, y_egitim), (x3 - g, y_egitim))
    # son hâli verilen algoritma test verisine uygulanır
    y_ara = (y_egitim - yuk / 2 + y_ust + yuk / 2) / 2
    ok_ciz((x3, y_egitim - yuk / 2), (x3, y_ara), (x2, y_ara), (x2, y_ust + yuk / 2))
    # test sürüşünden iki kol, ikisi karşılaştırmada birleşir
    xa, xb = (x1 + x2) / 2, (x2 + x3) / 2
    for y in (y_ust, y_alt):
        ok_ciz((x1 + g, y_orta), (xa, y_orta), (xa, y), (x2 - g, y))
        ax.plot([x2 + g, xb, xb], [y, y, y_orta], solid_joinstyle="miter", solid_capstyle="butt", **cizgi)
    ok_ciz((xb, y_orta), (x3 - g, y_orta))

    yol = os.path.join(CIKTI, "sekil_2_1_akis.png")
    fig.savefig(yol, dpi=300, bbox_inches="tight", pad_inches=0.04)
    plt.close(fig)
    return yol


# ---------------------------------------------------------------------------------------------------- Şekil 2.6
GUN = "veri/gelistirme/20261128"
KAYIT = "20261128_004515"


def gecis_oku():
    ham = glob.glob(os.path.join(KOK, GUN, "*_ham.gpkg"))[0]
    gun = okuma.ham_oku(ham)
    kayit = gun.kayitlar[KAYIT]
    t, x, y, z = gun.ivme_yukle(kayit)
    d = dikey_sarsinti(t, x, y, z)
    a = [abs(v) for v in d]
    p = tespit.PARAMETRELER
    adaylar = tespit.adaylar(kayit, t, a, p, 10.0)
    secilen = [c for c in adaylar if tespit.cukur_mu(c, p)]
    # Claude dosyasıyla aynılık
    cl = glob.glob(os.path.join(KOK, GUN, "*_claude.gpkg"))[0]
    db = sqlite3.connect(f"file:{cl}?mode=ro", uri=True)
    dosya = [r[0] for r in db.execute("SELECT t_s FROM claude_cukurlar WHERE kayit_no = ? ORDER BY t_s", (KAYIT,))]
    db.close()
    hesap = [c["t_s"] for c in secilen]
    if len(dosya) != len(hesap) or any(abs(u - v) > 1e-6 for u, v in zip(dosya, hesap)):
        raise SystemExit(f"algoritma noktaları dosyayla aynı değil: {hesap} / {dosya}")
    insan = glob.glob(os.path.join(KOK, GUN, "*_insan.gpkg"))[0]
    db = sqlite3.connect(f"file:{insan}?mode=ro", uri=True)
    isaret = [r[0] for r in db.execute("SELECT t_s FROM insan_cukurlar WHERE kayit_no = ? ORDER BY t_s", (KAYIT,))]
    db.close()
    return kayit, t, a, adaylar, secilen, isaret, p


def durma_araliklari(kayit, t0, t1, p):
    """GPS hızı < 3 km/sa olan zaman aralıkları (0,1 sn adımla)."""
    aralik, bas, adim = [], None, 0.1
    n = int((t1 - t0) / adim) + 1
    for i in range(n):
        ti = t0 + i * adim
        hiz = konum_at(kayit.gps, ti)[2]
        durgun = hiz is None or hiz < p["hareket_kmh"]
        if durgun and bas is None:
            bas = ti
        if not durgun and bas is not None:
            aralik.append((bas, ti))
            bas = None
    if bas is not None:
        aralik.append((bas, t1))
    return aralik


def sekil_sinyal():
    kayit, t, a, adaylar, secilen, isaret, p = gecis_oku()
    t0, t1 = t[0], t[-1]
    izgara = [t0 + i * 0.05 for i in range(int((t1 - t0) / 0.05) + 1)]
    sinir = [p["oran"] * tespit.taban(t, a, ti, p["taban_yari_s"], p["taban_haric_s"]) for ti in izgara]
    durma = durma_araliklari(kayit, t0, t1, p)

    fig, (ax, bx) = plt.subplots(2, 1, figsize=(16 * CM, 13.5 * CM), gridspec_kw={"height_ratios": [1, 1],
                                                                                  "hspace": 0.38})
    ust = 84
    # A: bütün geçiş
    for i, (u, v) in enumerate(durma):
        ax.axvspan(u, v, color="#ededed", zorder=0, label="Durma (hız < 3 km/sa)" if i == 0 else None)
    ax.plot(t, a, color=GRI, linewidth=0.45, zorder=1, label="Dikey sarsıntının mutlak değeri |d|")
    ax.plot(izgara, sinir, color=MAVI, linewidth=1.2, zorder=2, label="Taban × 7,5")
    ax.axhline(p["tepe_ms2"], color="#333333", linewidth=0.9, linestyle=(0, (5, 3)), zorder=2,
               label="Tepe eşiği (30 m/s²)")
    ax.scatter([c["t_s"] for c in secilen], [c["tepe"] for c in secilen], marker="*", s=120, color=KOYU,
               edgecolor="white", linewidth=0.8, zorder=4, label="Algoritma noktası")
    ax.scatter(isaret, [ust - 4] * len(isaret), marker="v", s=46, facecolor="white", edgecolor=KOYU,
               linewidth=1.0, zorder=4, label="Sürücü işareti")
    ax.set_xlim(t0, t1)
    ax.set_ylim(0, ust)
    ax.set_xlabel("Kayıt başından geçen süre (s)")
    ax.set_ylabel("m/s²")
    ax.xaxis.set_major_formatter(VIRGUL)
    ax.yaxis.set_major_formatter(VIRGUL)
    ax.text(-0.075, 1.03, "A", transform=ax.transAxes, fontsize=11, fontweight="bold", va="bottom")
    tutamak, etiket = ax.get_legend_handles_labels()
    tutamak.append(plt.Line2D([], [], marker="o", linestyle="none", markersize=4.5, markerfacecolor="white",
                              markeredgecolor="#555555", markeredgewidth=0.8))
    etiket.append("Koşulları sağlamayan tepe (B)")
    fig.legend(tutamak, etiket, loc="upper center", bbox_to_anchor=(0.5, 0.035), ncol=3, frameon=False,
               handlelength=2.2, columnspacing=1.2)

    # B: tek bir tepeye yakın bakış
    hedef = max(secilen, key=lambda c: c["tepe"] if 15 < c["t_s"] < 30 else -1)
    tt = hedef["t_s"]
    b0, b1 = tt - 6.5, tt + 6.5
    ax.axvspan(b0, b1, fill=False, edgecolor="#555555", linewidth=0.7, linestyle=(0, (2, 2)), zorder=3)
    ax.text(b0 + 0.2, ust - 2, "B", ha="left", va="top", fontsize=8, color="#333333")
    bx.axvspan(tt - p["taban_yari_s"], tt + p["taban_yari_s"], color="#e8f1f8", zorder=0)
    bx.axvspan(tt - p["taban_haric_s"], tt + p["taban_haric_s"], color="white", zorder=0)
    sec = [i for i, ti in enumerate(t) if b0 <= ti <= b1]
    bx.plot([t[i] for i in sec], [a[i] for i in sec], color=GRI, linewidth=0.6, zorder=1)
    taban = hedef["taban"]
    bx.hlines(taban, tt - p["taban_yari_s"], tt + p["taban_yari_s"], color=MAVI, linewidth=1.0,
              linestyle=(0, (2, 2)), zorder=2)
    bx.hlines(taban * p["oran"], tt - p["taban_yari_s"], tt + p["taban_yari_s"], color=MAVI, linewidth=1.2,
              zorder=2)
    bx.axhline(p["tepe_ms2"], color="#333333", linewidth=0.9, linestyle=(0, (5, 3)), zorder=2)
    for c in adaylar:
        if b0 <= c["t_s"] <= b1 and c is not hedef and c["tepe"] >= 15:
            bx.scatter([c["t_s"]], [c["tepe"]], marker="o", s=16, facecolor="white", edgecolor="#555555",
                       linewidth=0.8, zorder=3)
    for c in secilen:
        if b0 <= c["t_s"] <= b1:
            bx.scatter([c["t_s"]], [c["tepe"]], marker="*", s=150, color=KOYU, edgecolor="white", linewidth=0.8,
                       zorder=4)
    yakin = [m for m in isaret if b0 <= m <= b1]
    bx.scatter(yakin, [ust - 4] * len(yakin), marker="v", s=46, facecolor="white", edgecolor=KOYU, linewidth=1.0,
               zorder=4)
    sayi = lambda v, k=1: f"{v:.{k}f}".replace(".", ",")  # noqa: E731
    kutu = dict(facecolor="white", edgecolor="none", alpha=0.85, pad=1.2)
    bx.annotate(f"Tepe T = {sayi(hedef['tepe'])} m/s²\nT / B = {sayi(hedef['oran'])}", xy=(tt, hedef["tepe"]),
                xytext=(tt + 1.3, 61), fontsize=7.8, color=KOYU, va="center", bbox=kutu,
                arrowprops=dict(arrowstyle="-", color="#555555", linewidth=0.6))
    bx.text(tt + p["taban_yari_s"] - 0.1, taban + 1.0, f"Taban B = {sayi(taban)} m/s²", ha="right", va="bottom",
            fontsize=7.5, color=MAVI, bbox=kutu)
    bx.text(tt + p["taban_yari_s"] - 0.1, taban * p["oran"] + 1.0, f"B × 7,5 = {sayi(taban * p['oran'])} m/s²",
            ha="right", va="bottom", fontsize=7.5, color=MAVI, bbox=kutu)
    bx.text(tt - p["taban_yari_s"] + 0.1, 56, "Taban penceresi ±5 s\n(tepenin ±0,5 s'si hariç)",
            ha="left", va="center", fontsize=7.5, color="#333333")
    bx.set_xlim(b0, b1)
    bx.set_ylim(0, ust)
    bx.set_xlabel("Kayıt başından geçen süre (s)")
    bx.set_ylabel("m/s²")
    bx.xaxis.set_major_formatter(VIRGUL)
    bx.yaxis.set_major_formatter(VIRGUL)
    bx.text(-0.075, 1.03, "B", transform=bx.transAxes, fontsize=11, fontweight="bold", va="bottom")
    yol = os.path.join(CIKTI, "sekil_2_6_sinyal.png")
    fig.savefig(yol, dpi=300, bbox_inches="tight", pad_inches=0.04)
    plt.close(fig)
    print(f"Şekil 2.6: {KAYIT}; noktalar {[round(c['t_s'], 2) for c in secilen]}; işaretler {isaret}; "
          f"yakın bakış {round(tt, 2)} s, T {hedef['tepe']:.1f}, B {taban:.2f}, T/B {hedef['oran']:.1f}")
    return yol


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sekil", nargs="*", default=["2.1", "2.6"])
    s = ap.parse_args().sekil
    os.makedirs(CIKTI, exist_ok=True)
    if "2.1" in s:
        print(sekil_akis())
    if "2.6" in s:
        print(sekil_sinyal())


if __name__ == "__main__":
    main()
