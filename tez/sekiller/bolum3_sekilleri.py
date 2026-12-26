"""Tezin Bölüm 3 grafikleri (başlıksız; başlık tezde şekil yazısıdır). Haritalar (Şekil 3.1, 3.2, 3.5): tez/haritalar/.

Kullanım (oturumdaki grafik ortamıyla): python tez/sekiller/bolum3_sekilleri.py [--sekil 3.3 3.4 …] [--cikti <klasör>]
Çıktı: tez/sekiller/sekil_3_<n>_<ad>.png (300 dpi, 16 cm genişlik).

Yeni hesap yapılmaz: veriler analiz/ betiklerinin okuma ve hesap fonksiyonlarından ya da onların CSV'lerinden gelir;
bilinen sonuçlar (63 / 35 / 37 vb.) çizimden önce denetlenir. analiz/'deki grafiklerden farkı yalnız biçim: başlık yok,
"algoritma" ve tezin terimleri, sayfa genişliğine uygun yazı boyutu.

  3.3  eşiğe göre duyarlılık ve şansla beklenen (hoca_2)
  3.4  (a) konum farkı, (b) basış gecikmesi (hoca_1 A, hoca_4 A)
  3.6  10 m içindeki sarsıntı: (a) doğru, (b) kaçırılan, (c) fazladan (tampon_10m_*_sade)
  3.7  birer yakın plan (hoca_7, 8, 9'dan): doğruda uzaklığı ortanca olan örnek; kaçırılan ve fazladanda en sık neden
       grubunun tepe değeri ortanca olan örneği (beş kesitin gidişleri arasından, ornek_sec ile)
  3.8  tepe, tepe / taban ve hız (hoca_3)
  3.9  kaçırılan ve fazladan sarsıntıların şeması (sema_kacirilan_fazladan; ölçüm değil)
  3.10 algoritma, basit eşik ve rastgele noktalar (basit_esik)
  3.11 aynı algoritmanın dört değerlendirmedeki görünen başarısı (basit_esik, 2. bölüm)
  3.12 düzeltilmiş sarsıntı (konfor indeksi) ile puan, puanların dağılımı, gidiş / dönüş (konfor_puani)
  3.13 (a) hız ve sarsıntı, (b) ağırlıklı ivme (konfor_hiz_iso)
"""

import argparse
import csv
import math
import os
import statistics
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import Circle, Ellipse, FancyArrowPatch, Patch, Rectangle  # noqa: E402

KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(KOK, "analiz"))
import hoca_grafikleri as hg  # noqa: E402
import sema_kacirilan_fazladan as sema  # noqa: E402
import tampon_grafikleri as tg  # noqa: E402
from matplotlib.ticker import FuncFormatter, MaxNLocator  # noqa: E402
from ortak import mesafe_m  # noqa: E402

TEST = os.path.join(KOK, "veri", "test")
CIKTI = os.path.join(KOK, "tez", "sekiller")
CM = 1 / 2.54
KOYU, IKINCIL, IZGARA, GRI = "#1a1a1a", "#555555", "#e6e6e6", "#8c8c8c"
MAVI = "#0072B2"
YESIL = "#00785A"  # doğru yeşilinin (#009E73) çizgide okunan koyusu
RENK = {"dogru": "#009E73", "kacirilan": "#E69F00", "fazladan": "#D55E00"}
AD = {"dogru": "Doğru (TP)", "kacirilan": "Kaçırılan (FN)", "fazladan": "Fazladan (FP)"}
SIRA = ["dogru", "kacirilan", "fazladan"]
SAYI = {"dogru": 63, "kacirilan": 35, "fazladan": 37}  # 10 m'deki ana sonuç; her çizimden önce denetlenir
VIRGUL = FuncFormatter(lambda v, _: f"{v:g}".replace(".", ",").replace("-", "−"))

STIL = {"font.family": "DejaVu Sans", "font.size": 8, "axes.titlesize": 8.8, "axes.labelsize": 8, "legend.fontsize": 7.8,
        "xtick.labelsize": 7.8, "ytick.labelsize": 7.8, "axes.spines.top": False, "axes.spines.right": False,
        "axes.edgecolor": "#555555", "axes.linewidth": 0.6, "xtick.color": "#333333", "ytick.color": "#333333",
        "axes.labelcolor": KOYU, "text.color": KOYU, "hatch.linewidth": 0.5}


def sayi(x, b=1):
    return f"{x:.{b}f}".replace(".", ",").replace("-", "−")


def izgara(ax, eksen="y"):
    ax.grid(axis=eksen, color=IZGARA, linewidth=0.6, zorder=0)
    ax.set_axisbelow(True)


def panel(ax, harf, yazi, pad=6):
    ax.set_title(f"({harf}) {yazi}", loc="left", fontweight="bold", color=KOYU, pad=pad)


def kaydet(fig, cikti, ad):
    yol = os.path.join(cikti, ad)
    fig.savefig(yol, dpi=300, facecolor="white")
    plt.close(fig)
    print("->", yol)


class Veri:
    """Test verisi bir kez okunur, ana sonuç denetlenir."""

    def __init__(self):
        self.gunler, self.I, self.C = hg.veri_oku(TEST)
        self.olay, self.s = hg.olaylar(self.I, self.C)
        n = {k: sum(o["sinif"] == k for o in self.olay) for k in SIRA}
        assert n == SAYI and len(self.I) == 98 and len(self.C) == 100, n


# ---------------------------------------------------------------------------------------------------- Şekil 3.3
def sekil_3_3(v, cikti):
    with open(os.path.join(TEST, "grafikler", "hoca_2_esik_duyarliligi.csv"), encoding="utf-8") as f:
        satir = [dict(r, **{k: float(r[k]) for k in ("esik", "duyarlilik", "sans_duyarlilik", "beklenen")})
                 for r in csv.DictReader(f)]
    for r in satir:  # CSV eskimiş olmasın: eşleşme sayısı veriden yeniden
        assert hg.ks.sayilar(v.I, v.C, r["esik"])["dogru"] == int(r["dogru"])
    fig, ax = plt.subplots(figsize=(16 * CM, 9 * CM))
    fig.subplots_adjust(left=0.085, right=0.985, top=0.97, bottom=0.27)
    e = [r["esik"] for r in satir]
    d = [100 * r["duyarlilik"] for r in satir]
    b = [100 * r["sans_duyarlilik"] for r in satir]
    ax.axvline(10, color=GRI, linewidth=0.8, linestyle=(0, (1, 2)), zorder=1)
    ax.text(10.2, 3, "ana analizin eşiği", fontsize=7.5, color=IKINCIL, va="bottom")
    ax.plot(e, d, color=MAVI, linewidth=1.8, zorder=3)
    ax.plot(e, b, color=IKINCIL, linewidth=1.4, linestyle=(0, (4, 3)), zorder=3)
    beyaz = dict(facecolor="white", edgecolor="none", pad=0.6)
    for r, y, z in zip(satir, d, b):
        dolu = r["on_kayitli"] == "True"
        ax.scatter(r["esik"], y, s=34, zorder=4, color=MAVI if dolu else "white", edgecolor=MAVI, linewidth=1.3)
        ax.scatter(r["esik"], z, s=22, zorder=4, color=IKINCIL if dolu else "white", edgecolor=IKINCIL, linewidth=1.1)
        alt = r["esik"] == 3  # çizginin dik yerinde yazı alta
        ax.text(r["esik"], y + (-3.6 if alt else 3.6), f"%{sayi(y)}", ha="center", va="top" if alt else "bottom",
                fontsize=7.5, bbox=beyaz, zorder=5)
        ax.text(r["esik"], z - 3.6, f"%{sayi(z)}", ha="center", va="top", fontsize=7.5, color=IKINCIL, bbox=beyaz,
                zorder=5)
    ax.set_xticks(e, [sayi(x).replace(",0", "") for x in e])
    ax.set_xlim(2, 21)
    ax.set_ylim(0, 90)
    ax.set_yticks(range(0, 81, 20), [f"%{y}" for y in range(0, 81, 20)])
    ax.set_xlabel("Eşleştirme eşiği (m)")
    ax.set_ylabel("Eşleşen sürücü işaretlerinin payı")
    izgara(ax)
    ogeler = [Line2D([], [], color=MAVI, linewidth=1.8, marker="o", markersize=5.5, label="Duyarlılık"),
              Line2D([], [], color=IKINCIL, linewidth=1.4, linestyle=(0, (4, 3)), marker="o", markersize=4.5,
                     label="Şansla beklenen (noktalar rastgele konulsaydı)"),
              Line2D([], [], color=KOYU, linestyle="none", marker="o", markersize=5.5,
                     label="Önceden belirlenen eşikler (5, 10, 15 m)"),
              Line2D([], [], color=KOYU, linestyle="none", marker="o", markersize=5.5, markerfacecolor="white",
                     label="Test sonrası eklenen eşikler")]
    fig.legend(handles=ogeler, loc="lower center", ncol=2, frameon=False, columnspacing=2.5, bbox_to_anchor=(0.53, 0.0))
    kaydet(fig, cikti, "sekil_3_3_esik_sans.png")


# ---------------------------------------------------------------------------------------------------- Şekil 3.4
def sekil_3_4(v, cikti):
    uzak = [o["mesafe"] for o in v.olay if o["sinif"] == "dogru"]
    gec = sorted(o["isaret"]["t_s"] - o["claude"]["t_s"] for o in v.olay if o["sinif"] == "dogru")
    n = len(uzak)
    fig, (a, b) = plt.subplots(1, 2, figsize=(16 * CM, 8.0 * CM), gridspec_kw=dict(width_ratios=[1, 1.25], wspace=0.24))
    fig.subplots_adjust(left=0.07, right=0.99, top=0.915, bottom=0.19)
    bant = [(x, x + 2) for x in range(0, 10, 2)]
    say = [sum(lo <= d < hi or (hi == 10 and d == 10) for d in uzak) for lo, hi in bant]
    assert sum(say) == n
    a.bar([lo + 1 for lo, _ in bant], say, width=1.82, color=RENK["dogru"], zorder=2)
    for (lo, _), s in zip(bant, say):
        a.text(lo + 1, s + 0.6, f"{s}\n(%{sayi(100 * s / n, 0)})", ha="center", va="bottom", fontsize=7.5, linespacing=1.1)
    ort = statistics.median(uzak)
    a.set_xticks(range(0, 11, 2))
    a.set_xlim(-0.2, 10.2)
    a.set_ylim(0, max(say) * 1.22)
    a.set_xlabel("Sürücü işareti ile algoritma\nnoktası arasındaki uzaklık (m)")
    a.set_ylabel("Doğru çift sayısı")
    izgara(a)
    panel(a, "a", "Konum farkı")
    kutular = [x / 4 for x in range(-14, 9)]
    b.hist(gec, bins=kutular, color=RENK["dogru"], edgecolor="white", linewidth=0.7, zorder=2)
    assert kutular[0] <= gec[0] and gec[-1] <= kutular[-1]
    og = statistics.median(gec)
    ust = b.get_ylim()[1]
    b.set_ylim(0, ust * 1.05)
    b.axvline(0, color=KOYU, linewidth=0.9, zorder=3)
    b.axvline(og, color=KOYU, linewidth=1.1, linestyle=(0, (4, 3)), zorder=3)
    b.text(-0.1, ust * 1.0, "darbe anı", ha="right", va="top", fontsize=7.5)
    b.annotate(f"ortanca\n{sayi(og, 2)} s", xy=(og, ust * 0.93), xytext=(1.15, ust * 0.93), fontsize=7.5, va="center",
               arrowprops=dict(arrowstyle="-|>", color=KOYU, linewidth=0.7, mutation_scale=7))
    b.text(-1.9, ust * 0.3, "darbeden\nönce basılan", ha="center", fontsize=7.5, color=IKINCIL)
    b.text(1.95, ust * 0.3, "darbeden\nsonra basılan", ha="center", fontsize=7.5, color=IKINCIL)
    b.set_xlim(-3.8, 2.8)
    b.xaxis.set_major_formatter(VIRGUL)
    b.set_xlabel("Basış ile darbe arasındaki süre (s)")
    b.set_ylabel("Doğru çift sayısı")
    izgara(b)
    panel(b, "b", "Basış gecikmesi")
    q = statistics.quantiles(gec, n=4)
    print(f"3.4: ortanca {ort:.2f} m, ilk 4 m {say[0] + say[1]}; gecikme {og:.3f} ({q[0]:.2f} / {q[2]:.2f}), önce "
          f"{sum(g < 0 for g in gec)}")
    kaydet(fig, cikti, "sekil_3_4_uzaklik_gecikme.png")


# ---------------------------------------------------------------------------------------------------- Şekil 3.6
def sekil_3_6(v, cikti):
    gps, isaretler, noktalar, olaylar, _ = tg.oku(TEST)
    XA, XU = -5, 3  # daha uzaktaki sıralarda az sayıda nokta var (çoğu geçişin başındaki bekleme): çizilmez
    fig, eks = plt.subplots(3, 1, figsize=(16 * CM, 20 * CM))
    fig.subplots_adjust(left=0.085, right=0.99, top=0.945, bottom=0.12, hspace=0.52)
    yazi = {"dogru": ("63 sürücü işareti", "sürücü bu saniyede bastı"),
            "kacirilan": ("35 sürücü işareti", "sürücü bu saniyede bastı"),
            "fazladan": ("37 algoritma noktası", "algoritma noktası bu saniyede")}
    for ax, k, harf in zip(eks, SIRA, "abc"):
        dizi, yildiz, disarida, n = {}, [], 0, 0
        for o in (o for o in olaylar if o["sinif"] == k):
            n += 1
            nk, _, cl = tg.daire(o, gps, isaretler, noktalar)
            for sira, tepe, *_ in nk:
                dizi.setdefault(sira, []).append(tepe)
                disarida += not XA <= sira <= XU
            # her çubuk bir önceki konum noktasından o noktaya kadarki süreyi özetler (s − 1 … s, s'de ortalanmış):
            # yıldız da kendi süresinin çubuğuna gelsin diye yarım birim sağa çizilir
            yildiz += [(x + 0.5, y) for x, y, kendi in cl if kendi]
        assert n == SAYI[k]
        for s in range(XA, XU + 1):
            med = statistics.median(dizi[s])
            ax.bar(s, med, width=0.9, color=RENK[k], alpha=0.33, linewidth=0, zorder=2)
            ax.plot([s - 0.45, s + 0.45], [med, med], color=RENK[k], linewidth=1.8, zorder=3, solid_capstyle="butt")
            ax.text(s, 2 if med > 10 else med + 1.8, sayi(med, 0), ha="center", va="bottom", fontsize=7.5, zorder=7)
        if yildiz:
            assert all(XA - 0.5 <= x <= XU + 0.5 for x, _ in yildiz)
            st = dict(color=RENK[k], edgecolor="white", linewidth=0.5) if k == "dogru" else \
                dict(color="white", edgecolor=RENK[k], linewidth=1.0)
            ax.scatter([x for x, _ in yildiz], [y for _, y in yildiz], marker="*", s=62, zorder=5, **st)
        ax.axhline(30, color=IKINCIL, linestyle=(0, (4, 3)), linewidth=0.9, zorder=1)
        ax.set_xlim(XA - 0.55, XU + 0.55)
        ax.set_ylim(0, 90)
        ax.set_yticks(range(0, 91, 30))
        ax.set_xticks(range(XA, XU + 1),
                      [f"{s:+d}".replace("+0", "0").replace("-", "−") + f"\nn = {len(dizi[s])}" for s in range(XA, XU + 1)])
        izgara(ax)
        panel(ax, harf, f"{AD[k]}: {yazi[k][0]}", pad=9)
        ax.annotate("", xy=(0, 89), xytext=(0, 104), annotation_clip=False,
                    arrowprops=dict(arrowstyle="-|>", color=KOYU, linewidth=0.9, mutation_scale=9, shrinkA=0, shrinkB=0))
        ax.text(0.13, 99, yazi[k][1], fontsize=7.8, va="center", ha="left")
        print(f"3.6 {k}: {n} daire, {sum(len(x) for x in dizi.values())} nokta, aralık dışında {disarida}")
    eks[2].set_xlabel("GPS noktasının sırası (noktalar arasında yaklaşık 1 s var; n: o sıradaki GPS noktası sayısı)")
    fig.text(0.013, 0.53, "Bir önceki GPS noktasından beri en büyük dikey sarsıntı (m/s²)", rotation=90, va="center",
             ha="center", fontsize=8)
    ogeler = [Patch(facecolor="#9a9a9a", alpha=0.5, label="O sıradaki GPS noktalarının ortancası"),
              Line2D([], [], color=IKINCIL, linestyle=(0, (4, 3)), linewidth=0.9, label="Tepe eşiği (30 m/s²)"),
              Line2D([], [], marker="*", linestyle="none", markersize=9, color=RENK["dogru"], markeredgecolor="white",
                     markeredgewidth=0.5, label="Eşleşen algoritma noktası (kendi tepe değeri)"),
              Line2D([], [], marker="*", linestyle="none", markersize=8.5, color="white",
                     markeredgecolor=RENK["fazladan"], label="Fazladan algoritma noktası (kendi tepe değeri)")]
    fig.legend(handles=ogeler, loc="lower center", ncol=2, frameon=False, bbox_to_anchor=(0.53, 0.003), columnspacing=2)
    kaydet(fig, cikti, "sekil_3_6_on_metre.png")


# ---------------------------------------------------------------------------------------------------- Şekil 3.7
def yakin_plan(ax, o, gps, v, L=12.0):
    m = hg.merkez(o)
    kno, sinif = m["kayit_no"], o["sinif"]
    I, C, s = v.I, v.C, v.s
    es_i, es_c = {id(I[i]) for i, _, _ in s["ciftler"]}, {id(C[c]) for _, c, _ in s["ciftler"]}
    ax.add_patch(Circle((0, 0), 10, facecolor=RENK[sinif], alpha=0.07, edgecolor="none", zorder=0))
    ax.add_patch(Circle((0, 0), 10, facecolor="none", edgecolor=RENK[sinif], linestyle=(0, (4, 3)), linewidth=1, zorder=1))
    iz = [(hg.yerel(m, p), p) for p in gps[kno]]
    ax.plot([q[0][0] for q in iz], [q[0][1] for q in iz], color="#8a96a3", linewidth=1.2, zorder=2)
    ic = lambda x, y: max(abs(x), abs(y)) <= L  # noqa: E731
    for (p1, _), (p2, _) in zip(iz, iz[1:]):
        u = math.dist(p1, p2)
        mx, my = (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2
        if ic(mx, my) and u > 1.5:
            dx, dy = (p2[0] - p1[0]) / u, (p2[1] - p1[1]) / u
            ax.annotate("", xy=(mx + 0.7 * dx, my + 0.7 * dy), xytext=(mx - 0.7 * dx, my - 0.7 * dy), zorder=2,
                        arrowprops=dict(arrowstyle="-|>", color="#5b6773", linewidth=0.8, mutation_scale=7))
    for j, ((x, y), p) in enumerate(iz):
        if not ic(x, y) or p["dikey_tepe"] is None:
            continue
        ax.scatter(x, y, s=9, color="#3d4752", zorder=3)
        a_, b_ = iz[max(j - 1, 0)][0], iz[min(j + 1, len(iz) - 1)][0]
        u = math.dist(a_, b_) or 1.0
        nx, ny = (b_[1] - a_[1]) / u, -(b_[0] - a_[0]) / u  # izin sağı
        for yan in (1, -1):
            lx, ly = x + yan * 2.6 * nx, y + yan * 2.6 * ny
            if abs(lx) <= L - 2 and abs(ly) <= L - 0.7:
                t = p["dikey_tepe"]
                ax.text(lx, ly, f"{t:.0f} m/s²", fontsize=7, ha="center", va="center", zorder=4,
                        color=KOYU if t >= 30 else IKINCIL, weight="bold" if t >= 30 else "normal",
                        bbox=dict(facecolor="white", edgecolor="none", alpha=0.75, pad=0.3))
                break
    for liste, eslesen, isaret, dolu, bos, boy in ((C, es_c, "*", hg.YESIL_YILDIZ, RENK["fazladan"], 150),
                                                  (I, es_i, "^", hg.YESIL_ISARET, RENK["kacirilan"], 80)):
        for q in liste:
            if q["kayit_no"] != kno:
                continue
            x, y = hg.yerel(m, q)
            if ic(x, y):
                var = id(q) in eslesen
                ax.scatter(x, y, marker=isaret, s=boy, zorder=7 if isaret == "*" else 6, color=dolu if var else "white",
                           edgecolor=KOYU if var else bos, linewidth=0.5 if var else 1.4)
    for i, c, _ in s["ciftler"]:
        if I[i]["kayit_no"] == kno:
            p1, p2 = hg.yerel(m, I[i]), hg.yerel(m, C[c])
            if ic(*p1) and ic(*p2):
                ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color=RENK["dogru"], linewidth=1.6, zorder=5)
    # en yakın karşılık çerçeve dışında: uzaklığı alt başlığa yazılır
    disari = None
    if sinif != "dogru":
        diger = [q for q in (C if sinif == "kacirilan" else I) if q["kayit_no"] == kno]
        d, q = min(((mesafe_m(m["enlem"], m["boylam"], q["enlem"], q["boylam"]), q) for q in diger), key=lambda t: t[0])
        assert not ic(*hg.yerel(m, q))
        disari = d
    ax.set_xlim(-L, L)
    ax.set_ylim(-L, L)
    ax.set_aspect("equal")
    ax.set_xticks(range(-10, 11, 5))
    ax.set_yticks(range(-10, 11, 5))
    ax.xaxis.set_major_formatter(VIRGUL)
    ax.yaxis.set_major_formatter(VIRGUL)
    ax.set_xlabel("Doğu yönünde uzaklık (m)", labelpad=2)
    ax.set_ylabel("Kuzey yönünde uzaklık (m)", labelpad=0)
    izgara(ax, "both")
    return disari


def sekil_3_7(v, cikti):
    gps, yon = hg.gps_oku(v.gunler)
    tp, fn, fp = hg.ornek_sec(v.olay, yon)
    def en_sik(liste, sinif):
        """Seçilen örneklerden, bütün testte en sık neden grubunda olanların tepe değeri (alt) ortanca olanı."""
        say = {}
        for o in v.olay:
            if o["sinif"] == sinif:
                say[o["neden"]["sinif"]] = say.get(o["neden"]["sinif"], 0) + 1
        g = max(say, key=say.get)
        return hg.ortanca_alt([o for o in liste if o["neden"]["sinif"] == g], lambda o: o["neden"]["tepe"]), g
    # kaçırılan ve fazladanda ortanca, beş kesitin gidişlerindeki bütün örneklerden alınır (ornek_sec'teki kural)
    gidis = [o for o in v.olay if o["neden"]["kesit"] in hg.BES_KESIT and yon[o["neden"]["kayit_no"]] == "gidis"]
    ofn, gfn = en_sik([o for o in gidis if o["sinif"] == "kacirilan"], "kacirilan")
    ofp, gfp = en_sik([o for o in gidis if o["sinif"] == "fazladan"], "fazladan")
    assert ofn in fn and ofp in fp, (gfn, gfp)
    fig, eks = plt.subplots(2, 2, figsize=(16 * CM, 17.6 * CM))
    fig.subplots_adjust(left=0.085, right=0.985, top=0.905, bottom=0.065, wspace=0.26, hspace=0.42)
    for ax, o, harf in zip(eks.flat, (tp[2], ofn, ofp), "abc"):
        disari = yakin_plan(ax, o, gps, v)
        n = o["neden"]
        ad = f"{AD[o['sinif']]}, {n['kesit']} gidiş"
        if o["sinif"] == "dogru":
            alt = f"aralarındaki uzaklık {sayi(o['mesafe'])} m"
        elif o["sinif"] == "kacirilan":
            alt = f"en yakın algoritma noktası {sayi(disari, 0)} m ötede"
        else:
            alt = f"en yakın sürücü işareti {sayi(disari, 0)} m ötede"
        ax.text(0, 1.02, f"tepe {sayi(n['tepe'], 0)} m/s², tepe / taban {sayi(n['oran'])}, hız {sayi(n['hiz'], 0)} km/sa\n"
                + alt, transform=ax.transAxes, fontsize=7.3, color=IKINCIL, va="bottom", linespacing=1.3)
        panel(ax, harf, ad, pad=26)
        print("3.7", harf, n["sinif"], n["kesit"], n["kayit_no"], hg.merkez(o)["t_s"], n["tepe"], n["oran"], disari)
    lej = eks[1, 1]
    lej.axis("off")
    ogeler = [Line2D([], [], marker="^", linestyle="none", markersize=8, color=hg.YESIL_ISARET, markeredgecolor=KOYU,
                     markeredgewidth=0.5, label="Sürücü işareti, eşleşen"),
              Line2D([], [], marker="*", linestyle="none", markersize=11.5, color=hg.YESIL_YILDIZ, markeredgecolor=KOYU,
                     markeredgewidth=0.5, label="Algoritma noktası, eşleşen"),
              Line2D([], [], color=RENK["dogru"], linewidth=1.6, label="Eşleşen çift"),
              Line2D([], [], marker="^", linestyle="none", markersize=7.5, color="white", markeredgecolor=RENK["kacirilan"],
                     markeredgewidth=1.4, label="Sürücü işareti, kaçırılan"),
              Line2D([], [], marker="*", linestyle="none", markersize=11, color="white", markeredgecolor=RENK["fazladan"],
                     markeredgewidth=1.4, label="Algoritma noktası, fazladan"),
              Line2D([], [], color="#8a96a3", linewidth=1.2, marker="o", markersize=3, markerfacecolor="#3d4752",
                     markeredgecolor="#3d4752", label="Geçişin GPS noktaları; yanındaki\nsayı bir önceki noktadan beri "
                     "en\nbüyük dikey sarsıntı (30 m/s² ve\nüstü koyu)"),
              Line2D([], [], color=IKINCIL, linestyle=(0, (4, 3)), linewidth=1, label="10 m'lik eşleştirme sınırı")]
    lej.legend(handles=ogeler, loc="upper left", bbox_to_anchor=(-0.06, 1.04), frameon=False, labelspacing=1.15)
    kaydet(fig, cikti, "sekil_3_7_yakin_plan.png")


# ---------------------------------------------------------------------------------------------------- Şekil 3.8
def sekil_3_8(v, cikti):
    fig, eks = plt.subplots(1, 3, figsize=(16 * CM, 9.4 * CM))
    fig.subplots_adjust(left=0.065, right=0.995, top=0.93, bottom=0.235, wspace=0.27)
    kisa = {"dogru": "Doğru", "kacirilan": "Kaçırılan", "fazladan": "Fazladan"}
    for ax, harf, alan, baslik, ylab, esik in ((eks[0], "a", "tepe", "Tepe değeri", "Tepe değeri (m/s²)", 30),
                                             (eks[1], "b", "oran", "Tepe / taban", "Tepe / taban oranı", 7.5),
                                             (eks[2], "c", "hiz", "Hız", "Hız (km/sa)", None)):
        etiket = []
        for x, k in enumerate(SIRA):
            d = [o["neden"][alan] for o in v.olay if o["sinif"] == k]
            assert len(d) == SAYI[k]
            bos = k == "kacirilan" and alan != "hiz"  # kaçırılanda algoritmanın noktası yok: ölçüm farklı tanımlı
            ax.boxplot([d], positions=[x], widths=0.62, showfliers=False, patch_artist=True, zorder=2,
                       boxprops=dict(facecolor=RENK[k], alpha=0.22, edgecolor=RENK[k], linewidth=1),
                       medianprops=dict(color=KOYU, linewidth=1.6), whiskerprops=dict(color=RENK[k], linewidth=0.9),
                       capprops=dict(color=RENK[k], linewidth=0.9))
            ax.scatter([x + ((j * 0.618034) % 1 - 0.5) * 0.44 for j in range(len(d))], d, s=8, zorder=3,
                       color="white" if bos else RENK[k], edgecolor=RENK[k], linewidth=0.7 if bos else 0.3)
            etiket.append(f"{kisa[k]}\n{sayi(statistics.median(d))}")
        ax.set_xticks(range(3), etiket, fontsize=7.5)
        ax.set_xlim(-0.5, 2.5)
        if esik:
            ax.axhline(esik, color=IKINCIL, linestyle=(0, (4, 3)), linewidth=0.9, zorder=1)
        ax.set_ylabel(ylab, labelpad=2)
        ax.set_ylim(bottom=0)
        ax.yaxis.set_major_locator(MaxNLocator(integer=True, steps=[1, 2, 5, 10]))
        izgara(ax)
        panel(ax, harf, baslik)
    fig.text(0.53, 0.092, "Grup adının altındaki sayı, grubun ortancasıdır.", fontsize=7.5, color=IKINCIL, ha="center")
    fig.legend(handles=[Line2D([], [], color=IKINCIL, linestyle=(0, (4, 3)), linewidth=0.9, label="Algoritmanın eşiği"),
                        Line2D([], [], marker="o", linestyle="none", markersize=4, color="white",
                               markeredgecolor=RENK["kacirilan"], label="Basışın çevresindeki (−2 / +0,5 s) en büyük sarsıntı")],
               loc="lower center", bbox_to_anchor=(0.53, 0.0), ncol=2, frameon=False, columnspacing=2.5)
    kaydet(fig, cikti, "sekil_3_8_tepe_taban_hiz.png")


# ---------------------------------------------------------------------------------------------------- Şekil 3.9
def sekil_3_9(v, cikti):
    TUR, KIR, ZEMIN = RENK["kacirilan"], RENK["fazladan"], "#d9d9d9"
    fig = plt.figure(figsize=(16 * CM, 17.4 * CM))
    gs = fig.add_gridspec(3, 2, width_ratios=[1.2, 1], left=0.02, right=0.99, top=0.945, bottom=0.055, hspace=0.62,
                          wspace=0.1)
    xs = [i / 200 for i in range(2001)]
    e = math.exp
    satirlar = [
        ("a", "Kaçırılan: geniş, yumuşak çökük", TUR, sema.genis_cukur, lambda x: 0.85 * sema.genis_cukur(x),
         lambda x: sema.taban(x) + 9.0 * e(-((x - 5.0) / 1.0) ** 2) * (1 + 0.06 * math.sin(23.0 * x)),
         "vücut da aşağı iner", "sarsıntı yavaş değişir,\ntepe eşiğin altında kalır", None,
         ("hisseder, basar", True), ("tepe eşiğin altında, nokta koymaz", False)),
        ("b", "Kaçırılan: sarsıntılı yolda küçük çukur", TUR, sema.kucuk_cukur,
         lambda x: 0.022 * math.sin(2 * math.pi * x / 0.35) + 0.5 * sema.dar_cukur(x, yari=0.18, derin=0.15, kenar=0.06),
         sema.tasli_ivme, "vücut sürekli sarsılır,\nçukurda biraz daha",
         "tepe eşiği aşar ama\nçevresinden az ayrılır", None,
         ("hisseder, basar", True), ("tepe / taban düşük, nokta koymaz", False)),
        ("c", "Fazladan: dar, keskin çatlak ya da ek yeri", KIR, sema.dar_cukur, lambda x: 0.0,
         lambda x: 2.2 * sema.taban(x) + 1.2 * math.sin(31.0 * x + 0.4) + 35.0 * e(-((x - 5.0) / 0.07) ** 2),
         "vücut etkilenmez", "ani ama küçük tepe,\neşiği az aşar", "zemin biraz sarsıntılı",
         ("fark etmez, basmaz", False), ("ani tepeyi bulur, nokta koyar", True))]
    for r, (harf, ad, renk, cukur, govde, ivme, govde_yazi, ivme_yazi, zemin_yazi, surucu, algoritma) in enumerate(satirlar):
        ax = fig.add_subplot(gs[r, 0])
        ys = [cukur(x) for x in xs]
        ax.fill_between(xs, ys, -0.75, color=ZEMIN, linewidth=0, zorder=1)
        ax.plot(xs, ys, color=KOYU, linewidth=2, solid_capstyle="round", zorder=3)
        ax.set_xlim(0, 10)
        ax.set_ylim(-0.75, 1.45)
        ax.axis("off")
        kutu = ax.get_position()  # tekerin yuvarlak görünmesi için
        gen, yuk = kutu.width * fig.get_figwidth(), kutu.height * fig.get_figheight()
        ax.add_patch(Ellipse((1.6, 0.12 * 2.2 / yuk), 0.24 * 10 / gen, 0.24 * 2.2 / yuk, facecolor="white",
                             edgecolor=KOYU, linewidth=1.2, zorder=4))
        ax.add_patch(FancyArrowPatch((2.15, 0.2), (3.1, 0.2), arrowstyle="-|>", mutation_scale=8, color=IKINCIL,
                                     linewidth=0.9, zorder=4))
        ax.text(2.6, 0.29, "gidiş", ha="center", va="bottom", fontsize=7.3, color=IKINCIL)
        gy = [1.05 + govde(x) for x in xs]
        ax.plot(xs, gy, color=MAVI, linewidth=1.4, linestyle=(0, (4, 2.5)), zorder=3)
        ax.text(9.95, 1.14, "sürücünün vücudu", ha="right", va="bottom", fontsize=7.3, color=KOYU)
        ax.annotate(govde_yazi, xy=(5.0, gy[1000]), xytext=(6.5, 0.6), fontsize=7.5, ha="left", va="center",
                    arrowprops=dict(arrowstyle="-", color=IKINCIL, linewidth=0.7, shrinkA=2, shrinkB=2))
        ax.text(0.12, -0.68, "yol, yandan görünüş", fontsize=7.3, color=IKINCIL, ha="left", va="bottom", zorder=2)
        panel(ax, harf, ad, pad=10)
        bx = fig.add_subplot(gs[r, 1])
        iv = [max(0.0, ivme(x)) for x in xs]
        bx.fill_between(xs, iv, 0, color=renk, alpha=0.25, linewidth=0, zorder=2)
        bx.plot(xs, iv, color=renk, linewidth=1.3, zorder=3)
        bx.axhline(30, color=IKINCIL, linestyle=(0, (4, 3)), linewidth=0.9, zorder=1)
        bx.text(9.95, 31.2, "tepe eşiği", fontsize=7.3, color=IKINCIL, ha="right", va="bottom")
        bx.text(0.2, 47, ivme_yazi, fontsize=7.5, ha="left", va="center", linespacing=1.25)
        if zemin_yazi:
            bx.text(9.9, 15.5, zemin_yazi, fontsize=7.3, color=IKINCIL, ha="right", va="bottom")
        bx.set_xlim(0, 10)
        bx.set_ylim(0, 55)
        bx.set_xticks([])
        bx.set_yticks([])
        bx.set_xlabel("zaman", fontsize=7.5, color=IKINCIL, labelpad=2)
        bx.set_ylabel("dikey sarsıntı", fontsize=7.5, color=IKINCIL, labelpad=2)
        y = ax.get_position().y0 - 0.03
        for x0, kim, bosluk, (ne, var) in ((0.02, "Sürücü:", 0.084, surucu), (0.46, "Algoritma:", 0.113, algoritma)):
            fig.text(x0, y, "✓" if var else "✗", fontsize=10, weight="bold", color="#1a7f37" if var else "#b42318",
                     ha="left", va="center")
            fig.text(x0 + 0.03, y, kim, fontsize=7.8, weight="bold", ha="left", va="center")
            fig.text(x0 + 0.03 + bosluk, y, ne, fontsize=7.8, ha="left", va="center")
    kaydet(fig, cikti, "sekil_3_9_sema.png")


# ---------------------------------------------------------------------------------------------------- Şekil 3.10
def test_csv(ad):
    with open(os.path.join(TEST, ad), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def sekil_3_10(v, cikti):
    r = [x for x in test_csv("basit_esik_20261201-02.csv") if x["veri"] == "test"]
    alg = next(x for x in r if x["kural"] == "algoritma")
    ras = next(x for x in r if x["kural"] == "rastgele")
    egri = [x for x in r if x["kural"] == "basit"]
    eg = [x for x in test_csv("basit_esik_20261201-02.csv") if x["veri"] == "egitim" and x["kural"] == "basit"]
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
    # algoritmayla aynı F1 puanını veren noktalar: kesinlik = F·duyarlılık / (2·duyarlılık − F)
    F = float(alg["f1"])
    assert all(float(x["f1"]) < F for x in egri), "algoritmaya yetişen basit eşik var: şekil yazısı geçersiz"
    d = [F / (2 - F) + (1 - F / (2 - F)) * k / 200 for k in range(201)]
    ex, ey = [100 * v for v in d], [100 * F * v / (2 * v - F) for v in d]
    bx.fill_between(ex, ey, 100, color=RENK["dogru"], alpha=0.14, linewidth=0, zorder=1)  # F1 puanı algoritmanınkinden yüksek bölge
    bx.plot(ex, ey, color=YESIL, linewidth=1.2, linestyle=(0, (4, 3)), zorder=2)
    xs, ys = 100 * float(bas["duyarlilik"]), 100 * float(bas["kesinlik"])
    bx.scatter(xs, ys, s=52, color="white", edgecolor=KOYU, linewidth=1.5, zorder=5)
    bx.annotate(f"basit eşik\n({float(secilen):.0f} m/s²)", (xs, ys), xytext=(49, 27), fontsize=7.6, color=KOYU, ha="left",
                va="center", linespacing=1.15, arrowprops=dict(arrowstyle="-", color=KOYU, linewidth=0.6, shrinkB=4, relpos=(1, 0.6)))
    xa, ya = 100 * float(alg["duyarlilik"]), 100 * float(alg["kesinlik"])
    bx.scatter(xa, ya, s=135, marker="*", color=MAVI, edgecolor="white", linewidth=0.6, zorder=6)
    bx.text(xa + 2.5, ya + 2.6, "algoritma", fontsize=8.4, color=MAVI, fontweight="bold", ha="left", va="bottom")
    xr, yr = 100 * float(ras["duyarlilik"]), 100 * float(ras["kesinlik"])
    bx.scatter(xr, yr, s=38, marker="X", color=IKINCIL, zorder=5, linewidth=0)
    bx.text(xr - 2.5, yr, "rastgele\nnoktalar", fontsize=7.6, color=IKINCIL, ha="right", va="center", linespacing=1.15)
    bx.set_xlim(0, 104)
    bx.set_ylim(0, 104)
    bx.set_xticks(range(0, 101, 20), [f"%{v}" for v in range(0, 101, 20)])
    bx.set_yticks(range(0, 101, 20), [f"%{v}" for v in range(0, 101, 20)])
    bx.set_xlabel("Duyarlılık (bulunan işaretlerin payı)")
    bx.set_ylabel("Kesinlik (doğru çıkan noktaların payı)", labelpad=2)
    izgara(bx, "both")
    panel(bx, "b", "Bütün basit eşiklerle kıyas")
    bx.legend(handles=[Line2D([], [], color=GRI, linewidth=1.5, marker="o", markersize=3.5, label="Basit eşik, 10-60 m/s² (sayılar eşik)"),
                       Line2D([], [], color=YESIL, linewidth=1.2, linestyle=(0, (4, 3)), label=f"F1 puanı %{sayi(100 * F, 0)} (yeşil alanda daha yüksek)")],
              loc="upper center", bbox_to_anchor=(0.46, -0.165), frameon=False, labelspacing=0.35)
    kaydet(fig, cikti, "sekil_3_10_basit_esik.png")


# ---------------------------------------------------------------------------------------------------- Şekil 3.11
def sekil_3_11(v, cikti):
    r = {(x["veri"], x["eslestirme"]): x for x in test_csv("degerlendirme_kurali_20261201-02.csv") if x["esik_m"] == "10.0"}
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
        for deger, sag in ((ke, ke > du), (du, du >= ke)):
            ax.text(deger + (1.5 if sag else -1.5), y, f"%{sayi(deger)}", ha="left" if sag else "right", va="center", fontsize=8.2, zorder=5)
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
    kaydet(fig, cikti, "sekil_3_11_degerlendirme.png")


# ---------------------------------------------------------------------------------------------------- Şekil 3.12
def sekil_3_12(v, cikti):
    from konfor_puani_grafik import GIRDI, P
    with open(GIRDI, encoding="utf-8") as f:
        satir = [dict(r, surucu=int(r["surucu"]), claude=int(r["claude"]), ondalik=float(r["ondalik"]),
                      indeks=float(r["indeks"])) for r in csv.DictReader(f)]
    test, gel = [r for r in satir if r["veri"] == "test"], [r for r in satir if r["veri"] == "gelistirme"]
    assert (len(test), len(gel)) == (31, 19)
    fig = plt.figure(figsize=(16 * CM, 15.2 * CM))
    a = fig.add_axes([0.065, 0.515, 0.5, 0.445])
    b = fig.add_axes([0.655, 0.515, 0.34, 0.445])
    c = fig.add_axes([0.065, 0.105, 0.93, 0.285])

    def kaydir(rs):
        """Aynı puanlı ve yakın indeksli noktalar üst üste binmesin (konfor_puani_grafik.py ile aynı kural)."""
        esik, yer, kayit = 0.04 * (math.log(16) - math.log(3.6)), {}, []
        for r in sorted(rs, key=lambda r: r["indeks"]):
            kul = {round(yer[q["kayit_no"]] - q["surucu"], 2) for q in kayit
                   if q["surucu"] == r["surucu"] and abs(math.log(q["indeks"]) - math.log(r["indeks"])) < esik}
            yer[r["kayit_no"]] = r["surucu"] + next(d for d in (0.0, 0.1, -0.1, 0.2, -0.2, 0.3, -0.3) if d not in kul)
            kayit.append(r)
        return yer
    gy, ty = kaydir(gel), kaydir(test)
    a.scatter([r["indeks"] for r in gel], [gy[r["kayit_no"]] for r in gel], s=24, facecolors="white", edgecolors=GRI,
              linewidths=1.1, zorder=3)
    a.scatter([r["indeks"] for r in test], [ty[r["kayit_no"]] for r in test], s=26, color=MAVI, edgecolors="white",
              linewidths=0.6, zorder=4)
    xs = [3.6 + 0.05 * i for i in range(249)]
    a.plot(xs, [min(5, max(1, P["puan_a"] + P["puan_b"] * math.log(x))) for x in xs], color=KOYU, linewidth=1.5, zorder=2)
    k17 = [r for r in test if r["kesit"] == "K17"]
    for r in k17:
        a.annotate("", xy=(r["indeks"], ty[r["kayit_no"]]), xytext=(7.0, 4.42), zorder=2,
                   arrowprops=dict(arrowstyle="-", color=IKINCIL, linewidth=0.6, shrinkA=0, shrinkB=3))
    a.text(7.1, 4.42, "K17", fontsize=7.5, va="center")
    k11 = next(r for r in test if r["kesit"] == "K11")
    a.text(k11["indeks"] * 1.05, ty[k11["kayit_no"]], "K11", fontsize=7.5, va="center")
    a.set_xscale("log")
    a.set_xticks([4, 5, 6, 8, 10, 12, 15], ["4", "5", "6", "8", "10", "12", "15"])
    a.minorticks_off()
    a.set_xlim(3.6, 16)
    a.set_ylim(0.5, 5.5)
    a.set_yticks(range(1, 6))
    a.set_xlabel("Düzeltilmiş sarsıntı (m/s², logaritmik eksen)")
    a.set_ylabel("Sürücünün puanı")
    izgara(a, "both")
    a.legend(handles=[Line2D([], [], marker="o", linestyle="", color=MAVI, markeredgecolor="white", markersize=5.5,
                             label="Test (31 geçiş)"),
                      Line2D([], [], marker="o", linestyle="", markerfacecolor="white", markeredgecolor=GRI,
                             markersize=5, label="Eğitim (19 geçiş)"),
                      Line2D([], [], color=KOYU, linewidth=1.5, label="Algoritmanın\npuan doğrusu")],
             loc="upper right", bbox_to_anchor=(1.02, 1.02), frameon=True, facecolor="white", edgecolor="none",
             framealpha=1, handlelength=1.4, borderpad=0.3)
    panel(a, "a", "Düzeltilmiş sarsıntı ve sürücünün puanı")

    for i in range(1, 6):
        for j in range(1, 6):
            if abs(i - j) <= 1:
                b.add_patch(Rectangle((j - 0.5, i - 0.5), 1, 1, color="#cfe1ef" if i == j else "#eef4f9", zorder=0,
                                      linewidth=0))
            n = sum(r["surucu"] == i and r["claude"] == j for r in test)
            if n:
                b.scatter([j], [i], s=46 * n, color=MAVI, alpha=0.4, edgecolors=MAVI, linewidths=0.8, zorder=2)
                b.text(j, i, str(n), ha="center", va="center", fontsize=8, zorder=3)
    b.set_xlim(0.5, 5.5)
    b.set_ylim(0.5, 5.5)
    b.set_xticks(range(1, 6))
    b.set_yticks(range(1, 6))
    b.set_xlabel("Algoritmanın puanı")
    b.set_ylabel("Sürücünün puanı")
    panel(b, "b", "Puanların dağılımı")

    sok = {}
    for r in test:
        sok.setdefault(r["kesit"], []).append(r)
    iki = sorted((k for k, q in sok.items() if len(q) == 2),
                 key=lambda k: (sum(r["surucu"] for r in sok[k]), sum(r["ondalik"] for r in sok[k])))
    assert len(iki) == 14
    ayni = {"claude": 0, "surucu": 0}
    for x, k in enumerate(iki):
        g, d = sorted(sok[k], key=lambda r: r["yon"] != "gidis")
        if x % 2 == 0:
            c.axvspan(x - 0.5, x + 0.5, color="#f5f5f5", zorder=0, linewidth=0)
        for alan, x0, isaret, renk, boy in (("surucu", x - 0.19, "D", KOYU, 5), ("claude", x + 0.19, "o", MAVI, 6)):
            pg, pd = g[alan], d[alan]
            if pg == pd:
                ayni[alan] += 1
                c.plot([x0], [pg], marker=isaret, markersize=boy, fillstyle="left", markerfacecolor=renk,
                       markerfacecoloralt="white", markeredgecolor=renk, linestyle="", zorder=3)
            else:
                c.plot([x0, x0], [pg, pd], color=renk, linewidth=1.1, zorder=2)
                c.plot([x0], [pg], marker=isaret, markersize=boy, color=renk, linestyle="", zorder=3)
                c.plot([x0], [pd], marker=isaret, markersize=boy, markerfacecolor="white", markeredgecolor=renk,
                       linestyle="", zorder=3)
    assert ayni == {"claude": 9, "surucu": 12}, ayni
    c.set_xticks(range(14), iki)
    c.set_xlim(-0.5, 13.5)
    c.set_ylim(0.5, 5.5)
    c.set_yticks(range(1, 6))
    c.set_ylabel("Puan")
    izgara(c)
    panel(c, "c", "İki yönde de sürülen 14 kesitte gidiş ve dönüş puanı")
    def yari(isaret, stil, renk, boy, ad):
        return Line2D([], [], marker=isaret, linestyle="", markersize=boy, fillstyle=stil, markerfacecolor=renk,
                      markerfacecoloralt="white", markeredgecolor=renk, label=ad)
    c.legend(handles=[yari("D", "full", KOYU, 5, "Sürücü"), yari("o", "full", MAVI, 6, "Algoritma"),
                      yari("o", "full", GRI, 6, "Gidiş"), yari("o", "none", GRI, 6, "Dönüş"),
                      yari("o", "left", GRI, 6, "İki yönde aynı puan")],
             loc="upper center", bbox_to_anchor=(0.5, -0.17), ncol=5, frameon=False, columnspacing=1.8, handletextpad=0.3)
    kaydet(fig, cikti, "sekil_3_12_konfor.png")


# ---------------------------------------------------------------------------------------------------- Şekil 3.13
def sekil_3_13(v, cikti):
    import konfor_oneriler_grafik as kg
    test, gel = kg.oku()
    sok, gg = {}, {}
    for r in test:
        sok.setdefault(r["kesit"], []).append(r)
    for r in gel:
        gg.setdefault((r["gun"], r["kesit"]), []).append(r)
    cift = []
    for k, q in sorted(sok.items()):
        if len(q) == 2:
            g, d = sorted(q, key=lambda r: r["yon"] != "gidis")
            cift.append((k, math.log(d["hiz"] / g["hiz"]), math.log(d["rms"] / g["rms"])))
    gcift = []
    for q in gg.values():
        q = sorted(q, key=lambda r: r["kayit_no"])
        gcift += [(math.log(q[j]["hiz"] / q[i]["hiz"]), math.log(q[j]["rms"] / q[i]["rms"]))
                  for i in range(len(q)) for j in range(i + 1, len(q))]
    us = kg.egim_orijin([t[1] for t in cift], [t[2] for t in cift])
    ug = kg.egim_orijin([t[0] for t in gcift], [t[1] for t in gcift])
    assert len(cift) == 14 and len(gcift) == 16 and round(us, 2) == 1.02 and round(ug, 2) == 1.05, (len(gcift), us, ug)
    fig = plt.figure(figsize=(16 * CM, 18.4 * CM))
    a = fig.add_axes([0.085, 0.635, 0.52, 0.335])
    b = fig.add_axes([0.085, 0.055, 0.83, 0.475])
    m = 0.6
    a.plot([-m, m], [-kg.P["hiz_ussu"] * m, kg.P["hiz_ussu"] * m], color=KOYU, linewidth=1.5, zorder=2)
    a.plot([-m, m], [-us * m, us * m], color=MAVI, linewidth=1.5, linestyle=(0, (5, 3)), zorder=2)
    a.axhline(0, color=GRI, linewidth=0.6, zorder=1)
    a.axvline(0, color=GRI, linewidth=0.6, zorder=1)
    a.scatter([t[0] for t in gcift], [t[1] for t in gcift], s=24, facecolors="white", edgecolors=GRI, linewidths=1.1, zorder=3)
    a.scatter([t[1] for t in cift], [t[2] for t in cift], s=28, color=MAVI, edgecolors="white", linewidths=0.6, zorder=4)
    # eksenler oran olarak okunur: logaritmik aralık, yazılar katsayı
    for eks, oranlar, sinir in ((a.xaxis, (0.6, 0.8, 1, 1.25, 1.6), m), (a.yaxis, (0.5, 0.65, 0.8, 1, 1.25, 1.6, 2), 0.75)):
        eks.set_ticks([math.log(o) for o in oranlar], [f"{o:g}".replace(".", ",") for o in oranlar])
    a.set_xlim(-m, m)
    a.set_ylim(-0.75, 0.75)
    a.set_xlabel("Hız oranı (ikinci geçiş / birinci geçiş, logaritmik eksen)")
    a.set_ylabel("Etkin sarsıntı oranı")
    izgara(a, "both")
    panel(a, "a", "Aynı kesitin iki geçişinde hız ve sarsıntı")
    a.legend(handles=[Line2D([], [], marker="o", linestyle="", color=MAVI, markeredgecolor="white", markersize=6,
                             label="Test: gidiş ve dönüş (14 çift)"),
                      Line2D([], [], marker="o", linestyle="", markerfacecolor="white", markeredgecolor=GRI, markersize=5.5,
                             label="Eğitim: aynı gece,\naynı kesit (16 çift)"),
                      Line2D([], [], color=KOYU, linewidth=1.5, label="Algoritmanın hız üssü (1,05)"),
                      Line2D([], [], color=MAVI, linewidth=1.5, linestyle=(0, (5, 3)),
                             label=f"Test verisinden\nkestirilen üs ({sayi(us, 2)})")],
             loc="center left", bbox_to_anchor=(1.03, 0.5), frameon=False, labelspacing=1.0, handlelength=2.2)

    so = kg.sokak_ort(test)
    sk = sorted(so, key=lambda k: so[k]["a_w"])
    n = len(sk)
    assert n == 17 and all(so[k]["a_w"] > 2 for k in sk)
    for i, k in enumerate(sk):
        b.plot([so[k]["a_w"], so[k]["rms"]], [i, i], color="#cfcfcf", linewidth=1, zorder=2)
        b.scatter(so[k]["rms"], i, s=22, facecolors="white", edgecolors=GRI, linewidths=1.1, zorder=3)
        b.scatter(so[k]["a_w"], i, s=28, color=MAVI, edgecolors="white", linewidths=0.6, zorder=4)
        b.text(1.015, i, sayi(so[k]["surucu"]), transform=b.get_yaxis_transform(), fontsize=7.8, va="center")
    b.text(1.015, n - 0.05, "Sürücü\npuanı", transform=b.get_yaxis_transform(), fontsize=7.5, va="bottom", linespacing=1.1)
    for j, (alt, ust, ad) in enumerate(kg.ISO_ARALIK):
        y = n + 0.7 + j * 0.85
        sol, sag = max(alt, 0.1), min(ust, 20)
        b.plot([sol, sag], [y, y], color="#9e9e9e", linewidth=4.5, solid_capstyle="butt", zorder=2)
        if ust < 20:
            b.text(sag * 1.05, y, ad, fontsize=7.3, color=KOYU, va="center", ha="left")
        else:
            b.text(sol / 1.05, y, ad, fontsize=7.3, color=KOYU, va="center", ha="right")
    b.plot([2, 2], [-0.7, n - 0.2], color=IKINCIL, linewidth=0.8, linestyle=(0, (4, 3)), zorder=1)
    b.set_xscale("log")
    b.set_xticks([0.1, 0.315, 0.5, 1, 2, 5, 10, 20], ["0,1", "0,315", "0,5", "1", "2", "5", "10", "20"])
    b.minorticks_off()
    b.set_xlim(0.1, 20)
    b.set_ylim(-0.7, n + 0.7 + len(kg.ISO_ARALIK) * 0.85 - 0.3)
    b.set_yticks(range(n), sk)
    b.tick_params(axis="y", length=0)
    b.set_xlabel("İvme (m/s², logaritmik eksen)")
    izgara(b, "x")
    panel(b, "b", "Kesitlerin ağırlıklı ivmesi ve ISO 2631-1 Ek C'deki yaklaşık tepkiler")
    b.legend(handles=[Line2D([], [], marker="o", linestyle="", color=MAVI, markeredgecolor="white", markersize=6,
                             label=r"Ağırlıklı ivme ($a_w$)"),
                      Line2D([], [], marker="o", linestyle="", markerfacecolor="white", markeredgecolor=GRI, markersize=5.5,
                             label=r"Etkin sarsıntı ($R$, ağırlıksız)")],
             loc="lower left", bbox_to_anchor=(0.06, 0.03), frameon=True, facecolor="white", edgecolor="none")
    kaydet(fig, cikti, "sekil_3_13_hiz_iso.png")


SEKILLER = {"3.3": sekil_3_3, "3.4": sekil_3_4, "3.6": sekil_3_6, "3.7": sekil_3_7, "3.8": sekil_3_8, "3.9": sekil_3_9,
            "3.10": sekil_3_10, "3.11": sekil_3_11, "3.12": sekil_3_12, "3.13": sekil_3_13}


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--sekil", nargs="+", choices=list(SEKILLER), default=list(SEKILLER))
    ap.add_argument("--cikti", default=CIKTI)
    a = ap.parse_args()
    plt.rcParams.update(plt.rcParamsDefault)  # analiz/ betikleri kendi ayarlarını yapıyor
    matplotlib.use("Agg")
    plt.rcParams.update(STIL)
    v = Veri()
    for s in a.sekil:
        SEKILLER[s](v, a.cikti)
        plt.rcParams.update(STIL)


if __name__ == "__main__":
    main()
