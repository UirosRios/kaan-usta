"""Taslak şekiller: basit eşik kıyası ve değerlendirme kuralının etkisi (26 Aralık 2026; teze girip girmeyeceği kararlaştırılmadı).

Kullanım (oturumdaki grafik ortamıyla): python tez/sekiller/taslak_kiyas.py [--cikti <klasör>]
Çıktı: taslak_basit_esik.png, taslak_degerlendirme_kurali.png. Hesap yok: analiz/basit_esik.py'nin CSV'leri okunur.
"""

import argparse
import csv
import os

import bolum3_sekilleri as b3
import matplotlib.pyplot as plt
from bolum3_sekilleri import CIKTI, CM, GRI, IKINCIL, KOYU, MAVI, RENK, STIL, TEST, izgara, kaydet, panel, sayi
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

BEYAZ = dict(facecolor="white", edgecolor="none", pad=0.8)


def oku(ad):
    with open(os.path.join(TEST, ad), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def basit_esik(cikti):
    r = [x for x in oku("basit_esik_20261201-02.csv") if x["veri"] == "test"]
    alg = next(x for x in r if x["kural"] == "algoritma")
    ras = next(x for x in r if x["kural"] == "rastgele")
    egri = [x for x in r if x["kural"] == "basit"]
    eg = [x for x in oku("basit_esik_20261201-02.csv") if x["veri"] == "egitim" and x["kural"] == "basit"]
    secilen = max(eg, key=lambda x: (float(x["f1"]), int(x["dogru"]), -float(x["tepe_esigi"])))["tepe_esigi"]
    bas = next(x for x in egri if x["tepe_esigi"] == secilen)
    assert (alg["dogru"], alg["kacirilan"], alg["fazladan"]) == ("63", "35", "37")
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(16 * CM, 9.6 * CM), gridspec_kw={"width_ratios": [1, 1.12]})
    fig.subplots_adjust(left=0.115, right=0.985, top=0.935, bottom=0.235, wspace=0.27)

    # (a) sayılar
    satirlar = [("Rastgele\nnoktalar", ras), (f"Basit eşik\n({float(secilen):.0f} m/s²)", bas), ("Algoritma", alg)]
    for y, (ad, x) in enumerate(satirlar):
        sol = 0
        for k in ("dogru", "kacirilan", "fazladan"):
            n = float(x[k])
            ax.barh(y, n - 1.2, left=sol, height=0.56, color=RENK[k], zorder=3)
            ax.text(sol + (n - 1.2) / 2, y, f"{n:.0f}", ha="center", va="center", fontsize=8, color="white" if k != "kacirilan" else KOYU,
                    fontweight="bold", zorder=4)
            sol += n
        ax.text(2, y + 0.42, f"F1 puanı %{sayi(100 * float(x['f1']), 0)}", ha="left", va="center", fontsize=7.6, color=IKINCIL)
    ax.set_yticks(range(3), [ad for ad, _ in satirlar])
    ax.set_ylim(-0.45, 2.62)
    ax.set_xlim(0, 215)
    ax.set_xlabel("İşaret ve nokta sayısı")
    ax.tick_params(axis="y", length=0)
    izgara(ax, "x")
    panel(ax, "a", "Üç kuralın sonucu")
    ax.legend(handles=[Patch(color=RENK["dogru"], label="Doğru"), Patch(color=RENK["kacirilan"], label="Kaçırılan"),
                       Patch(color=RENK["fazladan"], label="Fazladan")], loc="upper center", bbox_to_anchor=(0.42, -0.165), ncol=3,
              frameon=False, handlelength=1.1, columnspacing=1.1, handletextpad=0.5)

    # (b) duyarlılık - kesinlik düzlemi
    X, Y = [100 * float(x["duyarlilik"]) for x in egri], [100 * float(x["kesinlik"]) for x in egri]
    bx.plot(X, Y, color=GRI, linewidth=1.5, zorder=2)
    bx.scatter(X, Y, s=13, color=GRI, zorder=3)
    for e, dx, dy, ha in ((20, -1.5, -5.2, "right"), (30, -3, -3.2, "right"), (40, -2.5, -4.4, "right"), (44, -3, -2.5, "right"),
                          (50, 3, 1.5, "left"), (56, 3, 0.5, "left")):
        i = [float(x["tepe_esigi"]) for x in egri].index(e)
        bx.text(X[i] + dx, Y[i] + dy, f"{e}", fontsize=7.4, color=IKINCIL, ha=ha, va="center")
    def f1y(x):
        return f"F1 %{sayi(100 * float(x['f1']), 0)}"
    # algoritmayla aynı F1 puanını veren noktalar: kesinlik = F·duyarlılık / (2·duyarlılık − F)
    F = float(alg["f1"])
    assert all(float(x["f1"]) < F for x in egri), "algoritmaya yetişen basit eşik var: şekil yazısı geçersiz"
    d = [F / (2 - F) + (1 - F / (2 - F)) * k / 200 for k in range(201)]
    bx.plot([100 * v for v in d], [100 * F * v / (2 * v - F) for v in d], color=MAVI, linewidth=1.1, linestyle=(0, (4, 3)), zorder=2)
    xs, ys = 100 * float(bas["duyarlilik"]), 100 * float(bas["kesinlik"])
    bx.scatter(xs, ys, s=52, color="white", edgecolor=KOYU, linewidth=1.5, zorder=5)
    bx.annotate(f"basit eşik\n({float(secilen):.0f} m/s²)\n{f1y(bas)}", (xs, ys), xytext=(47, 27), fontsize=7.6, color=KOYU, ha="left",
                va="center", linespacing=1.15, arrowprops=dict(arrowstyle="-", color=KOYU, linewidth=0.6, shrinkB=4, relpos=(1, 0.62)))
    xa, ya = 100 * float(alg["duyarlilik"]), 100 * float(alg["kesinlik"])
    ayni = next(x for x in egri if x["dogru"] == alg["dogru"])  # aynı sayıda işareti bulan basit eşik
    yb = 100 * float(ayni["kesinlik"])
    bx.annotate("", (xa, ya - 1.6), xytext=(xa, yb + 1), arrowprops=dict(arrowstyle="-|>", color=MAVI, linewidth=1.1, mutation_scale=8))
    bx.scatter(xa, ya, s=135, marker="*", color=MAVI, edgecolor="white", linewidth=0.6, zorder=6)
    bx.text(xa + 2.5, ya + 2.6, f"algoritma\n{f1y(alg)}", fontsize=8.2, color=MAVI, fontweight="bold", ha="left", va="bottom", linespacing=1.15)
    bx.text(55.5, 86.5, f"aynı {alg['dogru']} işaret için\n{ayni['fazladan']} yerine {alg['fazladan']} fazladan", fontsize=7.4,
            color=MAVI, ha="left", va="bottom", linespacing=1.25)
    xr, yr = 100 * float(ras["duyarlilik"]), 100 * float(ras["kesinlik"])
    bx.scatter(xr, yr, s=38, marker="X", color=IKINCIL, zorder=5, linewidth=0)
    bx.text(xr - 2.5, yr, f"rastgele\nnoktalar\n{f1y(ras)}", fontsize=7.6, color=IKINCIL, ha="right", va="center", linespacing=1.15)
    bx.set_xlim(0, 104)
    bx.set_ylim(0, 104)
    bx.set_xticks(range(0, 101, 20), [f"%{v}" for v in range(0, 101, 20)])
    bx.set_yticks(range(0, 101, 20), [f"%{v}" for v in range(0, 101, 20)])
    bx.set_xlabel("Duyarlılık (bulunan işaretlerin payı)")
    bx.set_ylabel("Kesinlik (doğru çıkan noktaların payı)", labelpad=2)
    izgara(bx, "both")
    panel(bx, "b", "Bütün basit eşiklerle kıyas")
    bx.legend(handles=[Line2D([], [], color=GRI, linewidth=1.5, marker="o", markersize=3.5, label="Basit eşik, 10-60 m/s² (sayılar eşik)"),
                       Line2D([], [], color=MAVI, linewidth=1.1, linestyle=(0, (4, 3)), label=f"F1 puanı %{sayi(100 * F, 0)} (üstü daha iyi)")],
              loc="upper center", bbox_to_anchor=(0.46, -0.165), frameon=False, labelspacing=0.35)
    kaydet(fig, cikti, "taslak_basit_esik.png")


def degerlendirme(cikti):
    r = {(x["veri"], x["eslestirme"]): x for x in oku("degerlendirme_kurali_20261201-02.csv") if x["esik_m"] == "10.0"}
    satirlar = [(("eğitim", "gevşek"), "Kurulduğu sokaklarda,\ngevşek eşleştirme"), (("test", "gevşek"), "Yeni sokaklarda,\ngevşek eşleştirme"),
                (("eğitim", "bire bir"), "Kurulduğu sokaklarda,\nbire bir eşleştirme"), (("test", "bire bir"), "Yeni sokaklarda,\nbire bir eşleştirme")]
    fig, ax = plt.subplots(figsize=(16 * CM, 6.8 * CM))
    fig.subplots_adjust(left=0.235, right=0.975, top=0.9, bottom=0.17)
    for y, (k, ad) in enumerate(reversed(satirlar)):
        x = r[k]
        ke, du = 100 * float(x["kesinlik"]), 100 * float(x["duyarlilik"])
        ax.plot([ke, du], [y, y], color="#c9c9c9", linewidth=2.2, zorder=2, solid_capstyle="round")
        ax.scatter(ke, y, s=58, color=MAVI, zorder=4)
        ax.scatter(du, y, s=58, color="white", edgecolor=MAVI, linewidth=1.7, zorder=4)
        yakin = abs(ke - du) < 5
        for v, sag in ((ke, ke > du), (du, du >= ke)):
            ax.text(v + (1.5 if sag else -1.5), y, f"%{sayi(v)}", ha="left" if sag else "right", va="center", fontsize=8.2, zorder=5)
        assert not yakin or k == ("test", "bire bir")
    ax.axhspan(-0.45, 0.45, color="#eaf3f9", zorder=0)
    ax.text(99.5, 0, "bu çalışmanın sonucu", ha="right", va="center", fontsize=8, color=MAVI, fontweight="bold")
    ax.set_yticks(range(4), [ad for _, ad in reversed(satirlar)])
    ax.tick_params(axis="y", length=0)
    ax.set_ylim(-0.5, 3.5)
    ax.set_xlim(50, 104)
    ax.set_xticks(range(50, 101, 10), [f"%{v}" for v in range(50, 101, 10)])
    izgara(ax, "x")
    ax.legend(handles=[Line2D([], [], color=MAVI, marker="o", linestyle="none", markersize=7, label="Kesinlik"),
                       Line2D([], [], color=MAVI, marker="o", linestyle="none", markersize=7, markerfacecolor="white", markeredgewidth=1.6,
                              label="Duyarlılık")], loc="lower left", bbox_to_anchor=(-0.01, 0.985), ncol=2, frameon=False)
    ax.set_xlabel("Aynı algoritmanın görünen başarısı")
    kaydet(fig, cikti, "taslak_degerlendirme_kurali.png")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--cikti", default=CIKTI)
    a = ap.parse_args()
    plt.rcParams.update(plt.rcParamsDefault)
    b3.matplotlib.use("Agg")
    plt.rcParams.update(STIL)
    basit_esik(a.cikti)
    degerlendirme(a.cikti)


if __name__ == "__main__":
    main()
