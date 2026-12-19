"""Şematik çizim: neden kaçırılan, neden fazladan (sürücünün açıklaması, 18 Aralık 2026).

Kullanıcının elle (Paint) çizdiği yol kesitlerinin temiz hâli. Ölçüm değil, şema. 19 Aralık'tan beri üç satır
(kullanıcı kaçırılanı ikiye ayırdı):
  - kaçırılan 1, geniş, yumuşak çökük: sürücünün bütün vücudu aşağı iner, sürücü hisseder ve basar; yavaş değişim küçük
    ivme üretir, tepe 30 m/s²'nin altında kalır, algoritma bulmaz,
  - kaçırılan 2, sarsıntılı yolda küçük çukur: tepe 30'u aşar ama zemin de sarsıntılı olduğu için çevresinin 7,5 katına
    ulaşmaz (algoritmanın ikinci koşulu), algoritma bulmaz; sürücü hisseder ve basar,
  - fazladan, dar, keskin çatlak / ek yeri: biraz sarsıntılı zeminde ani ama küçük tepe eşiği az aşar, algoritma nokta
    koyar; vücut etkilenmediği için sürücü fark etmez, basmaz.
Renkler hoca grafikleriyle aynı (kaçırılan turuncu, fazladan kırmızı; 19 Aralık). Veriyle sınama dipnotta (keşif):
veri/test/neden_kacirilan_fazladan_20261201-02.md ve yavas_hareket_20261201-02.md.

Kullanım: python3 analiz/sema_kacirilan_fazladan.py [çıktı.png]  (varsayılan veri/test/grafikler/sema_kacirilan_fazladan.png)
Gerekir: matplotlib.
"""

import math
import os
import sys

# Sınıf renkleri hoca grafikleriyle aynı (19 Aralık): kaçırılan (FN) turuncu, fazladan (FP) kırmızı
TURUNCU, KIRMIZI, MAVI = "#E69F00", "#D55E00", "#257de0"
METIN, IKINCIL, IZGARA, ZEMIN = "#191919", "#666666", "#e6e6e6", "#d9d9d9"
ESIK = 30.0


def genis_cukur(x, merkez=5.0, yari=1.3, derin=0.32):
    """Geniş, yumuşak çökük (kosinüs penceresi)."""
    u = abs(x - merkez)
    return -derin * 0.5 * (1 + math.cos(math.pi * u / yari)) if u < yari else 0.0


def dar_cukur(x, merkez=5.0, yari=0.07, derin=0.32, kenar=0.02):
    """Dar, keskin çatlak: dik kenarlı yamuk."""
    u = abs(x - merkez)
    if u <= yari:
        return -derin
    if u <= yari + kenar:
        return -derin * (1 - (u - yari) / kenar)
    return 0.0


def tasli_yol(x, aralik=0.35, derin=0.035):
    """Sarsıntılı (taşlı) yol: taşların arasında küçük çukurlar."""
    return -derin * (1 - abs(math.sin(math.pi * x / aralik)))


def kucuk_cukur(x):
    """Taşlı yolda küçük çukur: dar, dik kenarlı, sığ."""
    return tasli_yol(x) + dar_cukur(x, yari=0.18, derin=0.15, kenar=0.06)


def tasli_ivme(x):
    """Taşlı yolun sarsıntısı (şema): yüksek taban titreşimi ve her taşta 12-20 m/s²'lik darbe (hepsi eşiğin
    altında); çukurun tepesi eşiği aşar ama çevresinden fazla ayrılmaz."""
    v = 6.0 + 1.5 * math.sin(7.3 * x) + 1.0 * math.sin(17.1 * x + 1.0) + 0.8 * math.sin(31.0 * x)
    for k in range(29):
        xk = 0.175 + 0.35 * k
        if abs(xk - 5.0) > 0.2:
            v += (16.0 + 4.0 * math.sin(2.3 * k)) * math.exp(-((x - xk) / 0.03) ** 2)
    return v + 34.0 * math.exp(-((x - 5.0) / 0.04) ** 2)


def taban(x):
    """Sabit, küçük taban titreşimi (şema; rastgele değil)."""
    return 2.2 + 0.9 * math.sin(7.3 * x) + 0.6 * math.sin(17.1 * x + 1.0)


def ciz(yol):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Ellipse, FancyArrowPatch

    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9})
    fig = plt.figure(figsize=(8.0, 9.4), dpi=300)
    gs = fig.add_gridspec(3, 2, width_ratios=[1.25, 1], left=0.05, right=0.97, top=0.865, bottom=0.135,
                          hspace=0.78, wspace=0.12)
    cizer = fig.canvas.get_renderer()
    xs = [i / 2000 * 10 for i in range(2001)]
    # (ad, tür, renk, yol, gövdenin yolu izlemesi, sarsıntı, gövde yazısı, sarsıntı yazısı, zemin yazısı, sürücü,
    #  algoritma)
    satirlar = [
        ("Kaçırılan (FN)", "Geniş, yumuşak çökük", TURUNCU, genis_cukur, lambda x: 0.85 * genis_cukur(x),
         lambda x: taban(x) + 9.0 * math.exp(-((x - 5.0) / 1.0) ** 2) * (1 + 0.06 * math.sin(23.0 * x)),
         "Vücut da aşağı iner", "Yavaş değişim küçük ivme üretir:\ntepe eşiğin altında kalır", None,
         ("Sürücü", "hisseder, basar", True), ("Algoritma", "tepe 30'un altında, bulmaz", False)),
        ("Kaçırılan (FN)", "Sarsıntılı yolda küçük çukur", TURUNCU, kucuk_cukur,
         lambda x: 0.022 * math.sin(2 * math.pi * x / 0.35) + 0.5 * dar_cukur(x, yari=0.18, derin=0.15, kenar=0.06),
         tasli_ivme, "Vücut sürekli sarsılır,\nçukurda biraz daha",
         "Tepe eşiği aşar ama zemin de sarsıntılı:\nçevresinden belirgin ayrılmaz", None,
         ("Sürücü", "hisseder, basar", True), ("Algoritma", "tepe çevresinden ayrılmıyor, bulmaz", False)),
        ("Fazladan (FP)", "Dar, keskin çatlak / ek yeri", KIRMIZI, dar_cukur, lambda x: 0.0,
         lambda x: 2.2 * taban(x) + 1.2 * math.sin(31.0 * x + 0.4) + 35.0 * math.exp(-((x - 5.0) / 0.07) ** 2),
         "Vücut etkilenmez", "Ani ama küçük tepe:\neşiği az aşar", "zemin biraz sarsıntılı",
         ("Sürücü", "fark etmez, basmaz", False), ("Algoritma", "ani tepeyi görür, nokta koyar", True)),
    ]
    for r, (ad, tur, renk, cukur, govde, ivme, govde_yazi, ivme_yazi, zemin_yazi, surucu,
            algoritma) in enumerate(satirlar):
        # Sol: yol, yandan görünüş (dikey ölçek abartılı)
        ax = fig.add_subplot(gs[r, 0])
        ys = [cukur(x) for x in xs]
        ax.fill_between(xs, ys, -0.75, color=ZEMIN, linewidth=0, zorder=1)
        ax.plot(xs, ys, color=METIN, linewidth=2.6, solid_capstyle="round", zorder=3)
        # Teker ve gidiş yönü
        kutu = ax.get_position()  # tekerin yuvarlak görünmesi için eksenlerin en / boy oranı
        r_in = 0.13
        ax.add_patch(Ellipse((1.6, r_in * 2.2 / (kutu.height * fig.get_figheight())), 2 * r_in * 10 / (kutu.width * fig.get_figwidth()),
                             2 * r_in * 2.2 / (kutu.height * fig.get_figheight()), facecolor="white", edgecolor=METIN,
                             linewidth=1.4, zorder=4))
        ax.add_patch(FancyArrowPatch((2.05, 0.2), (2.95, 0.2), arrowstyle="-|>", mutation_scale=10, color=IKINCIL,
                                     linewidth=1.0, zorder=4))
        ax.text(2.5, 0.3, "gidiş", ha="center", va="bottom", fontsize=7, color=IKINCIL)
        # Sürücünün vücudu (kesikli): geniş çöküğü izler, taşlı yolda sarsılır, dar çatlakta düz kalır
        gy = [1.05 + govde(x) for x in xs]
        ax.plot(xs, gy, color=MAVI, linewidth=1.6, linestyle=(0, (4, 2.5)), zorder=3)
        ax.text(9.95, 1.12, "Sürücünün vücudu", ha="right", va="bottom", fontsize=7, color=MAVI)
        ax.annotate(govde_yazi, xy=(5.0, gy[len(xs) // 2]), xytext=(6.9, 0.6), fontsize=7.5,
                    color=METIN, ha="left", va="center",
                    arrowprops=dict(arrowstyle="-", color=IKINCIL, linewidth=0.7, shrinkA=2, shrinkB=2))
        ax.set_xlim(0, 10)
        ax.set_ylim(-0.75, 1.45)
        ax.axis("off")
        ust = ax.get_position().y1 + 0.022
        baslik = fig.text(0.05, ust, ad, fontsize=12, weight="bold", color=renk, ha="left", va="baseline")
        sag = fig.transFigure.inverted().transform(baslik.get_window_extent(cizer))[1][0]
        fig.text(sag + 0.012, ust, tur, fontsize=9, color=METIN, ha="left", va="baseline")
        ax.text(0.1, -0.68, "yol, yandan görünüş (dikey ölçek abartılı)", fontsize=6.5, color=IKINCIL, ha="left",
                va="bottom", zorder=2)
        # Sağ: telefonun ölçtüğü sarsıntı (şema)
        bx = fig.add_subplot(gs[r, 1])
        iv = [max(0.0, ivme(x)) for x in xs]
        bx.fill_between(xs, iv, 0, color=renk, alpha=0.25, linewidth=0, zorder=2)
        bx.plot(xs, iv, color=renk, linewidth=1.6, zorder=3)
        bx.axhline(ESIK, color=IKINCIL, linestyle=(0, (4, 3)), linewidth=1.0, zorder=1)
        bx.text(0.15, ESIK + 1.5, "darbe eşiği (30 m/s²)", fontsize=6.8, color=IKINCIL, ha="left", va="bottom")
        bx.set_title("Telefonun ölçtüğü dikey sarsıntı", fontsize=7.5, color=IKINCIL, loc="left", pad=4)
        bx.text(0.15, 47, ivme_yazi, fontsize=7.5, color=METIN, ha="left", va="center")
        if zemin_yazi:
            bx.text(9.9, 16.5, zemin_yazi, fontsize=7, color=IKINCIL, ha="right", va="bottom")
        bx.set_xlim(0, 10)
        bx.set_ylim(0, 55)
        bx.set_xticks([])
        bx.set_yticks([])
        for k in ("top", "right"):
            bx.spines[k].set_visible(False)
        for k in ("left", "bottom"):
            bx.spines[k].set_color(IKINCIL)
        bx.set_xlabel("zaman", fontsize=7.5, color=IKINCIL, labelpad=2)
        bx.set_ylabel("sarsıntı", fontsize=7.5, color=IKINCIL, labelpad=2)
        # Alt satır: kim ne yapar
        y = ax.get_position().y0 - 0.034
        x0 = 0.07
        for kim, ne, var in (surucu, algoritma):
            isaret, irenk = ("✓", "#1a7f37") if var else ("✗", "#b42318")
            fig.text(x0, y, isaret, fontsize=12, weight="bold", color=irenk, ha="left", va="center")
            fig.text(x0 + 0.028, y, f"{kim}: ", fontsize=8.5, weight="bold", color=METIN, ha="left", va="center")
            fig.text(x0 + 0.028 + (0.072 if kim == "Sürücü" else 0.098), y, ne, fontsize=8.5, color=METIN, ha="left",
                     va="center")
            x0 += 0.44
    fig.text(0.05, 0.968, "Neden kaçırılan, neden fazladan? Sürücünün açıklaması", fontsize=12.5, weight="bold",
             color=METIN, ha="left")
    fig.text(0.05, 0.945, "Şematik çizim, ölçüm değil · test gecesi 1-2 Aralık 2026", fontsize=8, color=IKINCIL,
             ha="left")
    fig.text(0.05, 0.012, "Algoritma bir darbeyi ancak tepe 30 m/s²'yi aşarsa ve çevresindeki ±5 sn'lik sarsıntının 7,5 "
             "katı olursa (ani değişim) sayar. Veriyle sınama (keşif): kaçırılan\n35 işaretin 19'unda tepe 30'u aştı ama "
             "çevresinden yeterince ayrılmadı (2. satır), 7'sinde 30'un altında kaldı. Geniş, yumuşak çöküğün yavaş "
             "hareketi\nbu telefon verisiyle sıradan sarsıntıdan ayırt edilemedi (1. satır sınanamadı). Fazladanlar, doğru "
             "eşleşenlerden daha küçük darbeler.", fontsize=6.8, color=IKINCIL, ha="left", linespacing=1.35)
    fig.savefig(yol, dpi=300, facecolor="white")
    plt.close(fig)


def main():
    yol = sys.argv[1] if len(sys.argv) > 1 else os.path.join("veri", "test", "grafikler", "sema_kacirilan_fazladan.png")
    os.makedirs(os.path.dirname(yol) or ".", exist_ok=True)
    ciz(yol)
    print(f"-> {yol}")


if __name__ == "__main__":
    main()
