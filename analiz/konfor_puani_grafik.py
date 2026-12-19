"""Konfor puanı incelemesinin grafiği (keşif), Konfor Grafiği 1 (çukur grafiklerinden ayrı dizi): veri/test/grafikler/konfor_puani.png.

Girdi: veri/test/konfor_puani_20261201-02.csv (analiz/konfor_puani.py üretir).
A) sarsıntı indeksi ile sürücü puanı (test ve geliştirme, geliştirmedeki çeviri doğrusu),
B) sürücü ve Claude puanı çapraz çizelgesi (kabarcık), C) iki geçişli sokaklarda gidiş ve dönüş (iki tarafın da yuvarlanmış puanı).
Kullanım: grafikenv/bin/python analiz/konfor_puani_grafik.py
"""

import csv
import math
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

BURASI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(BURASI, "..", "algoritma"))
import tespit  # noqa: E402

KOK = os.path.normpath(os.path.join(BURASI, ".."))
GIRDI = os.path.join(KOK, "veri", "test", "konfor_puani_20261201-02.csv")
CIKTI = os.path.join(KOK, "veri", "test", "grafikler", "konfor_puani.png")
P = tespit.PARAMETRELER
METIN, IKINCIL, IZGARA = "#191919", "#666666", "#e6e6e6"
MAVI, GRI = "#0072B2", "#8c8c8c"


def sayi(x, b=1):
    return f"{x:.{b}f}".replace(".", ",").replace("-", "−")


def main():
    satir = list(csv.DictReader(open(GIRDI, encoding="utf-8")))
    for r in satir:
        for k in ("surucu", "claude"):
            r[k] = int(r[k])
        for k in ("ondalik", "indeks", "rms", "hiz"):
            r[k] = float(r[k])
    test = [r for r in satir if r["veri"] == "test"]
    gel = [r for r in satir if r["veri"] == "gelistirme"]

    fig = plt.figure(figsize=(18, 6.6))
    gs = fig.add_gridspec(1, 3, width_ratios=[1.25, 1, 1.15], wspace=0.28, left=0.045, right=0.985, top=0.80,
                          bottom=0.13)

    # --- A) indeks ve sürücü puanı
    a = fig.add_subplot(gs[0])
    def sars(rs):
        """Aynı puanlı ve (logaritmik eksende) yakın noktalar okunsun diye yalnız onlar dikeyde kaydırılır
        (Konfor Grafiği 2'deki kural). Eski kural her noktayı sırayla kaydırıp sahte bir eğim görüntüsü veriyordu."""
        esik = 0.04 * (math.log(16) - math.log(3.6))
        yer, kayit = {}, {}  # kayıt numarası -> kaydırılmış y
        for r in sorted(rs, key=lambda r: r["indeks"]):
            kul = {round(yer[q["kayit_no"]] - q["surucu"], 2) for q in kayit.values()
                   if q["surucu"] == r["surucu"] and abs(math.log(q["indeks"]) - math.log(r["indeks"])) < esik}
            yer[r["kayit_no"]] = r["surucu"] + next(d for d in (0.0, 0.08, -0.08, 0.16, -0.16, 0.24, -0.24) if d not in kul)
            kayit[r["kayit_no"]] = r
        return yer
    gyer, tyer = sars(gel), sars(test)
    gx, gy = [r["indeks"] for r in gel], [gyer[r["kayit_no"]] for r in gel]
    tx, ty = [r["indeks"] for r in test], [tyer[r["kayit_no"]] for r in test]
    a.scatter(gx, gy, s=46, facecolors="none", edgecolors=GRI, linewidths=1.4, zorder=3)
    a.scatter(tx, ty, s=46, color=MAVI, edgecolors="white", linewidths=0.8, zorder=4)
    xs = [3.5 + 0.05 * i for i in range(260)]
    a.plot(xs, [min(5, max(1, P["puan_a"] + P["puan_b"] * math.log(x))) for x in xs], color=METIN, linewidth=2,
           zorder=2)
    x_ok = 7.2
    a.annotate(f"Geliştirmedeki çeviri doğrusu\npuan = {sayi(P['puan_a'], 2)} − {sayi(-P['puan_b'], 2)} × ln(indeks)",
               xy=(x_ok, P["puan_a"] + P["puan_b"] * math.log(x_ok)),
               xytext=(8.6, 4.75), fontsize=8.5, color=METIN, va="top",
               arrowprops=dict(arrowstyle="-", color=IKINCIL, linewidth=0.8))
    for r in (r for r in test if r["kesit"] == "K17"):
        a.annotate("", xy=(r["indeks"], tyer[r["kayit_no"]]), xytext=(6.6, 4.5),
                   arrowprops=dict(arrowstyle="-", color=IKINCIL, linewidth=0.7, shrinkA=0, shrinkB=4))
    a.text(6.6, 4.53, "K17 Moda Cad.", fontsize=8.5, color=METIN, va="bottom", ha="center")
    k11 = [r for r in test if r["kesit"] == "K11"][0]
    a.text(k11["indeks"] * 1.05, tyer[k11["kayit_no"]] - 0.14, "K11 Rızapaşa", fontsize=8.5, color=METIN, va="center")
    a.set_xscale("log")
    a.set_xticks([4, 5, 6, 8, 10, 12, 14])
    a.set_xticklabels(["4", "5", "6", "8", "10", "12", "14"])
    a.minorticks_off()
    a.set_xlim(3.6, 16)
    a.set_ylim(0.5, 5.5)
    a.set_yticks([1, 2, 3, 4, 5])
    a.set_xlabel("Sarsıntı indeksi (15 km/h'e göre düzeltilmiş RMS, m/s², logaritmik eksen)", fontsize=9, color=METIN)
    a.set_ylabel("Sürücünün konfor puanı (1 en kötü)", fontsize=9, color=METIN)
    a.set_title("A) Sarsıntı indeksi ve sürücünün puanı", fontsize=10.5, color=METIN, loc="left", pad=30)
    a.text(0, 1.02, f"Dolu: test gecesi ({len(test)} geçiş) · boş: geliştirme ({len(gel)} geçiş). Aynı puanlı yakın noktalar\n"
           "dikeyde hafifçe kaydırıldı. Testte 1, 2 ve 3 alan sokakların indeksi üst üste biniyor.", transform=a.transAxes, fontsize=8,
           color=IKINCIL, va="bottom")
    a.legend(handles=[Line2D([], [], marker="o", linestyle="", color=MAVI, markersize=7, label="Test gecesi"),
                      Line2D([], [], marker="o", linestyle="", markerfacecolor="none", markeredgecolor=GRI,
                             markersize=7, label="Geliştirme")], loc="lower left", frameon=False, fontsize=8.5)

    # --- B) çapraz çizelge
    b = fig.add_subplot(gs[1])
    for i in range(1, 6):
        for j in range(1, 6):
            if i == j:
                b.add_patch(plt.Rectangle((j - 0.5, i - 0.5), 1, 1, color="#d9e8f3", zorder=0, linewidth=0))
            elif abs(i - j) == 1:
                b.add_patch(plt.Rectangle((j - 0.5, i - 0.5), 1, 1, color="#f0f5f9", zorder=0, linewidth=0))
            n = sum(1 for r in test if r["surucu"] == i and r["claude"] == j)
            if n:
                b.scatter([j], [i], s=170 * n, color=MAVI, alpha=0.35, edgecolors=MAVI, linewidths=1.2, zorder=2)
                b.text(j, i, str(n), ha="center", va="center", fontsize=10, color=METIN, zorder=3)
    b.set_xlim(0.5, 5.5)
    b.set_ylim(0.5, 5.5)
    b.set_xticks(range(1, 6))
    b.set_yticks(range(1, 6))
    b.set_aspect("equal")
    b.set_anchor("N")
    b.set_xlabel("Claude'un puanı", fontsize=9, color=METIN)
    b.set_ylabel("Sürücünün puanı", fontsize=9, color=METIN)
    tam = sum(r["surucu"] == r["claude"] for r in test)
    bir = sum(abs(r["surucu"] - r["claude"]) <= 1 for r in test)
    sp = [r["surucu"] for r in test]
    mod = min(set(sp), key=lambda v: (-sp.count(v), v))  # testte sürücünün en sık puanı
    tam_m = sum(v == mod for v in sp)
    bir_m = sum(abs(v - mod) <= 1 for v in sp)
    dort = sorted({r["kesit"] for r in test if r["surucu"] == 4})
    b.set_title(f"B) Aynı geçişte iki puan ({len(test)} geçiş)", fontsize=10.5, color=METIN, loc="left", pad=30)
    b.text(0, 1.02, f"Koyu köşegen: tam uyum ({tam}); açık bantla birlikte ±1 içinde ({bir}).\nHer geçişe {mod} demek: "
           f"tam {tam_m}, ±1 {bir_m}. Sürücünün 4 verdiği {sum(v == 4 for v in sp)} geçiş: {', '.join(dort)}.",
           transform=b.transAxes, fontsize=8, color=IKINCIL, va="bottom")

    # --- C) gidiş ve dönüş
    c = fig.add_subplot(gs[2])
    sok = {}
    for r in test:
        sok.setdefault(r["kesit"], []).append(r)
    iki = sorted((k for k, v in sok.items() if len(v) == 2),
                 key=lambda k: (sum(r["surucu"] for r in sok[k]), sum(r["ondalik"] for r in sok[k])))
    for y, k in enumerate(iki):
        gd = sorted(sok[k], key=lambda r: (r["yon"] != "gidis", r["kayit_no"]))
        for (alan, y0, isaret, renk, boy) in (("claude", y - 0.2, "o", MAVI, 8), ("surucu", y + 0.2, "D", METIN, 6.5)):
            gx, dx = gd[0][alan], gd[1][alan]
            if gx == dx:  # iki yön aynı puan: yarı dolu tek işaret
                c.plot([gx], [y0], marker=isaret, markersize=boy, fillstyle="left", markerfacecolor=renk,
                       markerfacecoloralt="white", markeredgecolor=renk, linestyle="", zorder=3)
            else:
                c.plot([gx, dx], [y0, y0], color=renk, linewidth=1.3, alpha=0.6, zorder=2)
                c.plot([gx], [y0], marker=isaret, markersize=boy, color=renk, markeredgecolor="white", linestyle="",
                       zorder=3)
                c.plot([dx], [y0], marker=isaret, markersize=boy, markerfacecolor="white", markeredgecolor=renk,
                       markeredgewidth=1.4, linestyle="", zorder=3)
        c.text(0.6, y, f"{k}", fontsize=8, color=METIN, va="center", ha="left")
    c.set_yticks([])
    c.set_xlim(0.5, 5.2)
    c.set_ylim(-0.8, len(iki) - 0.2)
    c.set_xticks([1, 2, 3, 4, 5])
    c.set_xlabel("Puan", fontsize=9, color=METIN)
    c.set_title(f"C) Aynı sokağın gidişi ve dönüşü ({len(iki)} sokak)", fontsize=10.5, color=METIN, loc="left", pad=30)
    ayni_s = sum(len({r["surucu"] for r in sok[k]}) == 1 for k in iki)
    ayni_c = sum(len({r["claude"] for r in sok[k]}) == 1 for k in iki)
    c.text(0, 1.02, f"Sürücü {len(iki)} sokağın {ayni_s}'sinde, Claude {ayni_c}'unda iki yöne aynı puanı verdi. Sürücü\n"
           "dönüşü, gidişe verdiği puanı bilerek puanladı. Dolu: gidiş, boş: dönüş, yarım: iki yön aynı.", transform=c.transAxes, fontsize=8,
           color=IKINCIL, va="bottom")
    c.legend(handles=[Line2D([], [], marker="D", linestyle="", color=METIN, markersize=6, fillstyle="left",
                             markerfacecoloralt="white", label="Sürücü"),
                      Line2D([], [], marker="o", linestyle="", color=MAVI, markersize=7, fillstyle="left",
                             markerfacecoloralt="white", label="Claude (yuvarlanmış puan)")],
             loc="lower right", frameon=False, fontsize=8.5)

    for ax in (a, b, c):
        for kenar in ("top", "right"):
            ax.spines[kenar].set_visible(False)
        for kenar in ("left", "bottom"):
            ax.spines[kenar].set_color(IKINCIL)
        ax.tick_params(colors=IKINCIL, labelsize=8.5)
    a.grid(color=IZGARA, linewidth=0.6, zorder=0)
    c.grid(axis="x", color=IZGARA, linewidth=0.6, zorder=0)
    c.spines["left"].set_visible(False)

    fig.suptitle("Konfor Grafiği 1 · Claude'un puanı sürücünün puanını ne kadar izliyor?", fontsize=12.5,
                 color=METIN, weight="bold", x=0.045, ha="left", y=0.975)
    fig.text(0.045, 0.905, "Test gecesi 1-2 Aralık 2026. Algoritma 1.0'ın puanı (donmuş) ile sürücünün sürüşten hemen "
             "sonra verdiği 1-5 puanı.", fontsize=9, color=IKINCIL)
    os.makedirs(os.path.dirname(CIKTI), exist_ok=True)
    fig.savefig(CIKTI, dpi=200)
    print("->", CIKTI)


if __name__ == "__main__":
    main()
