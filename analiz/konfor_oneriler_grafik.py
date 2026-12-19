"""Konfor puanı öneri 4-6'nın grafikleri (keşif): Konfor Grafiği 2 ve 3 (çukur grafiklerinden ayrı dizi; Konfor Grafiği 1: konfor_puani_grafik.py).

Girdi: veri/test/konfor_oneriler_20261201-02.csv (analiz/konfor_oneriler.py üretir).
  veri/test/grafikler/konfor_belirleyenler.png: sokak düzeyinde dört ölçü ile sürücünün puanı (öneri 4).
  veri/test/grafikler/konfor_hiz_iso.png: A) çift içi hız üssü (öneri 5), B) ISO 2631-1 ağırlıklı ivme (öneri 6).
Kullanım: grafikenv/bin/python analiz/konfor_oneriler_grafik.py
"""

import csv
import math
import os
import random
import statistics
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

BURASI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BURASI)
from konfor_oneriler import ISO_ARALIK, P, aralik, bootstrap_rho, egim_orijin, holm, iki_yonlu_p, spearman  # noqa: E402
from matplotlib.ticker import FuncFormatter  # noqa: E402

VIRGUL = FuncFormatter(lambda v, _: f"{v:g}".replace(".", ",").replace("-", "−"))  # eksenlerde ondalık virgül
TEKRAR, TOHUM = 10000, 1

KOK = os.path.normpath(os.path.join(BURASI, ".."))
GIRDI = os.path.join(KOK, "veri", "test", "konfor_oneriler_20261201-02.csv")
CIKTI = os.path.join(KOK, "veri", "test", "grafikler")
METIN, IKINCIL, IZGARA = "#191919", "#666666", "#e6e6e6"
MAVI, GRI = "#0072B2", "#8c8c8c"


def sayi(x, b=2):
    return f"{x:.{b}f}".replace(".", ",").replace("-", "−")


def p_yaz(p):
    return "< 0,001" if p < 0.001 else sayi(p, 3)


def sade(ax, izgara="both"):
    for kenar in ("top", "right"):
        ax.spines[kenar].set_visible(False)
    for kenar in ("left", "bottom"):
        ax.spines[kenar].set_color(IKINCIL)
    ax.tick_params(colors=IKINCIL, labelsize=8.5)
    if izgara:
        ax.grid(axis=izgara, color=IZGARA, linewidth=0.6, zorder=0)
    ax.set_axisbelow(True)


def oku():
    satir = list(csv.DictReader(open(GIRDI, encoding="utf-8")))
    for r in satir:
        for k in ("surucu", "isaret", "sert_darbe"):
            r[k] = int(r[k])
        for k in ("claude_ondalik", "uzunluk_m", "isaret_100m", "sert_100m", "hiz", "rms", "indeks", "ln_indeks", "a_w"):
            r[k] = float(r[k])
    return [r for r in satir if r["veri"] == "test"], [r for r in satir if r["veri"] == "gelistirme"]


def sokak_ort(test):
    sok = {}
    for r in test:
        sok.setdefault(r["kesit"], []).append(r)
    return {k: {"n": len(v), **{a: statistics.mean(r[a] for r in v) for a in
                                ("surucu", "ln_indeks", "isaret_100m", "sert_100m", "hiz", "rms", "a_w", "indeks")}}
            for k, v in sok.items()}


def belirleyenler(test):
    so = sokak_ort(test)
    sk = sorted(so)
    olcu = [("ln_indeks", "a) Sarsıntı indeksi", "ln indeks (15 km/h'e göre düzeltilmiş RMS)"),
            ("isaret_100m", "b) Sürücünün çukur işareti", "Sürücünün çukur işareti / 100 m"),
            ("sert_100m", "c) Sert darbe", "Sert darbe / 100 m (≥ 30 m/s², 1 sn ayrık)"),
            ("hiz", "d) Hız", "Ortalama hız, km/h")]
    fig, eksen = plt.subplots(1, 4, figsize=(19, 5.6), sharey=True)
    fig.subplots_adjust(left=0.045, right=0.99, top=0.68, bottom=0.12, wspace=0.12)
    y = [so[k]["surucu"] for k in sk]
    sk16 = [k for k in sk if k != "K17"]
    y16 = [so[k]["surucu"] for k in sk16]
    etiket = {"ln_indeks": {"K17": "K17"}, "isaret_100m": {"K17": "K17", "K31": "K31", "K24": "K24", "K16": "K16, K21, K29"},
              "sert_100m": {"K17": "K17"}, "hiz": {"K17": "K17"}}
    pler = []
    for ax, (alan, baslik, xad) in zip(eksen, olcu):
        x = [so[k][alan] for k in sk]
        # aynı puanlı ve yakın noktalar okunsun diye dikeyde hafifçe kaydırılır
        xa = max(x) - min(x)
        yk = {}
        for k in sorted(sk, key=lambda k: so[k][alan]):
            komsu = [j for j in yk if so[j]["surucu"] == so[k]["surucu"] and abs(so[j][alan] - so[k][alan]) < 0.04 * xa]
            kul = {round(yk[j] - so[j]["surucu"], 2) for j in komsu}
            yk[k] = so[k]["surucu"] + next(d for d in (0.0, 0.08, -0.08, 0.16, -0.16, 0.24) if d not in kul)
        r, p, (ci, _) = spearman(y, x), iki_yonlu_p(y, x), bootstrap_rho(y, x)
        r16 = spearman(y16, [so[k][alan] for k in sk16])
        pler.append(p)
        iki = [k for k in sk if so[k]["n"] == 2]
        bir = [k for k in sk if so[k]["n"] == 1]
        ax.scatter([so[k][alan] for k in iki], [yk[k] for k in iki], s=60, color=MAVI, edgecolors="white",
                   linewidths=1.2, zorder=3)
        ax.scatter([so[k][alan] for k in bir], [yk[k] for k in bir], s=60, facecolors="white",
                   edgecolors=MAVI, linewidths=1.6, zorder=3)
        for k, ad in etiket[alan].items():
            ax.annotate(ad, (so[k][alan], yk[k]), xytext=(7, 0), textcoords="offset points", fontsize=8,
                        color=METIN, va="center", zorder=4)
        # Eğilim çizgisi yok (kullanıcı kararı, 19 Aralık; bağımsız denetim önerisi): hiçbir ilişki Holm'dan sonra
        # anlamlı değil; puanlar az değer aldığı için Theil-Sen eğimi hızda tam 0, işarette tek çiftin yarısı çıkıyordu.
        ax.set_xlim(min(x) - 0.06 * xa, max(x) + 0.14 * xa)
        ax.xaxis.set_major_formatter(VIRGUL)
        ax.set_ylim(0.6, 4.4)
        ax.set_yticks([1, 2, 3, 4])
        ax.set_xlabel(xad, fontsize=9, color=METIN)
        ax.set_title(baslik, fontsize=10.5, color=METIN, loc="left", pad=34)
        ax.text(0, 1.02, f"Spearman {sayi(r)} (%95 {sayi(ci[0])} ile {sayi(ci[1])}), p {p_yaz(p)}\nK17 hariç {sayi(r16)}",
                transform=ax.transAxes, fontsize=8.5, color=IKINCIL, va="bottom")
        sade(ax)
    eksen[0].set_ylabel("Sürücünün puanı (sokak ortalaması; 1 en kötü)", fontsize=9, color=METIN)
    eksen[0].legend(handles=[Line2D([], [], marker="o", linestyle="", color=MAVI, markeredgecolor="white", markersize=8,
                                    label="İki geçişli sokak"),
                             Line2D([], [], marker="o", linestyle="", markerfacecolor="white", markeredgecolor=MAVI,
                                    markeredgewidth=1.6, markersize=8, label="Tek geçişli sokak")],
                    loc="lower left", frameon=False, fontsize=8.5)
    fig.suptitle("Konfor Grafiği 2 · Sürücünün konfor puanı neyle ilişkili? (17 sokak)", fontsize=12.5, color=METIN,
                 weight="bold", x=0.045, ha="left", y=0.975)
    ph = holm(pler)
    anlamli = [olcu[i][1][3:] for i, v in enumerate(ph) if v < 0.05]
    holm_metin = ("hiçbiri 0,05'in altında değil" if not anlamli else "0,05'in altında kalan: " + ", ".join(anlamli))
    r_ic = spearman([so[k]["ln_indeks"] for k in sk], [so[k]["sert_100m"] for k in sk])
    fig.text(0.045, 0.905, "Test gecesi 1-2 Aralık 2026; her nokta bir sokak (geçişlerinin ortalaması); aynı puanlı "
             "yakın noktalar dikeyde hafifçe kaydırıldı. Ölçüler önceden seçildi.\np iki yönlü permütasyon; dört ölçüye "
             f"Holm düzeltmesinden sonra {holm_metin}. Sarsıntı indeksi ile sert darbe sayısı birbiriyle "
             f"{sayi(r_ic)} ilişkili (Spearman).", fontsize=9, color=IKINCIL, va="top")
    yol = os.path.join(CIKTI, "konfor_belirleyenler.png")
    fig.savefig(yol, dpi=200)
    print("->", yol)


def hiz_iso(test, gel):
    fig = plt.figure(figsize=(17, 7.2))
    gs = fig.add_gridspec(1, 2, width_ratios=[1, 1.25], wspace=0.22, left=0.05, right=0.985, top=0.765, bottom=0.11)

    # --- A) çift içi hız üssü
    a = fig.add_subplot(gs[0])
    sok = {}
    for r in test:
        sok.setdefault(r["kesit"], []).append(r)
    cift = []
    for k, v in sorted(sok.items()):
        if len(v) == 2:
            g, d = sorted(v, key=lambda r: (r["yon"] != "gidis", r["kayit_no"]))
            cift.append((k, math.log(d["hiz"] / g["hiz"]), math.log(d["rms"] / g["rms"])))
    gg = {}
    for r in gel:
        gg.setdefault((r["gun"], r["kesit"]), []).append(r)
    gcift = []
    for v in gg.values():
        v = sorted(v, key=lambda r: r["kayit_no"])
        gcift += [(math.log(v[j]["hiz"] / v[i]["hiz"]), math.log(v[j]["rms"] / v[i]["rms"]))
                  for i in range(len(v)) for j in range(i + 1, len(v))]
    us = egim_orijin([c[1] for c in cift], [c[2] for c in cift])
    # aralıklar raporla aynı yöntem ve tohumla: testte çiftler, geliştirmede sokaklar yeniden örneklenerek
    rng = random.Random(TOHUM)
    bs = []
    for _ in range(TEKRAR):
        s_ = [cift[rng.randrange(len(cift))] for _ in cift]
        v = egim_orijin([c[1] for c in s_], [c[2] for c in s_])
        if v is not None:
            bs.append(v)
    ci = aralik(bs)
    gruplar = []
    for key in sorted(gg):
        v = sorted(gg[key], key=lambda r: r["kayit_no"])
        cc = [(math.log(v[j]["hiz"] / v[i]["hiz"]), math.log(v[j]["rms"] / v[i]["rms"]))
              for i in range(len(v)) for j in range(i + 1, len(v))]
        if cc:
            gruplar.append(cc)
    us_gel = egim_orijin([c[0] for c in gcift], [c[1] for c in gcift])
    rng = random.Random(TOHUM)
    bs = []
    for _ in range(TEKRAR):
        s_ = [c for _ in gruplar for c in gruplar[rng.randrange(len(gruplar))]]
        v = egim_orijin([c[0] for c in s_], [c[1] for c in s_])
        if v is not None:
            bs.append(v)
    ci_gel = aralik(bs)
    print("hız üssü test", round(us, 3), [round(c, 3) for c in ci], "geliştirme", round(us_gel, 3), [round(c, 3) for c in ci_gel])
    xmax = 0.6  # verinin en büyük |ln hız oranı| 0,51 (geliştirme); çizgiler veri bölgesinde kalsın
    xs = [-xmax, xmax]
    a.plot(xs, [P["hiz_ussu"] * x for x in xs], color=METIN, linewidth=2, zorder=2)
    a.plot(xs, [us * x for x in xs], color=MAVI, linewidth=2, linestyle=(0, (5, 3)), zorder=2)
    a.axhline(0, color=IKINCIL, linewidth=0.6, zorder=1)
    a.axvline(0, color=IKINCIL, linewidth=0.6, zorder=1)
    a.scatter([c[0] for c in gcift], [c[1] for c in gcift], s=50, facecolors="white", edgecolors=GRI, linewidths=1.5,
              zorder=3)
    a.scatter([c[1] for c in cift], [c[2] for c in cift], s=55, color=MAVI, edgecolors="white", linewidths=1.2, zorder=4)
    for k, x, y in cift:
        if k in ("K17", "K12", "K13", "K31"):
            a.annotate(k, (x, y), xytext=(7, 0), textcoords="offset points", fontsize=8, color=METIN, va="center")
    a.set_xlim(-xmax, xmax)
    a.set_ylim(-0.8, 0.8)
    a.xaxis.set_major_formatter(VIRGUL)
    a.yaxis.set_major_formatter(VIRGUL)
    a.set_xlabel("ln(hız oranı): ikinci geçiş / birinci geçiş", fontsize=9, color=METIN)
    a.set_ylabel("ln(sarsıntı RMS oranı)", fontsize=9, color=METIN)
    a.set_title("A) Hız artınca sarsıntı ne kadar artıyor?", fontsize=10.5, color=METIN, loc="left", pad=50)
    a.text(0, 1.02, "Aynı sokağın iki geçişi. Eğim = hız üssü; 1 ise sarsıntı hızla aynı oranda artar.\n"
           f"Test {len(cift)} çift: {sayi(us)} (%95 {sayi(ci[0])} ile {sayi(ci[1])}). Geliştirme {len(gcift)} çift: "
           f"{sayi(us_gel)} ({sayi(ci_gel[0])} ile {sayi(ci_gel[1])}).",
           transform=a.transAxes, fontsize=8.5, color=IKINCIL, va="bottom")
    a.legend(handles=[Line2D([], [], color=METIN, linewidth=2, label=f"Algoritma 1.0'ın üssü ({sayi(P['hiz_ussu'])})"),
                      Line2D([], [], color=MAVI, linewidth=2, linestyle=(0, (5, 3)), label=f"Testten kestirilen ({sayi(us)})"),
                      Line2D([], [], marker="o", linestyle="", color=MAVI, markeredgecolor="white", markersize=8,
                             label="Test: gidiş ile dönüş"),
                      Line2D([], [], marker="o", linestyle="", markerfacecolor="white", markeredgecolor=GRI,
                             markeredgewidth=1.5, markersize=8, label="Geliştirme: aynı gün aynı sokak")],
             loc="upper left", frameon=False, fontsize=8.5)
    sade(a)

    # --- B) ISO 2631-1
    b = fig.add_subplot(gs[1])
    so = sokak_ort(test)
    sk = sorted(so, key=lambda k: so[k]["a_w"])
    n = len(sk)
    for i, k in enumerate(sk):
        b.plot([so[k]["a_w"], so[k]["rms"]], [i, i], color=IZGARA, linewidth=1.2, zorder=2)
        b.scatter([so[k]["rms"]], [i], s=46, facecolors="white", edgecolors=GRI, linewidths=1.4, zorder=3)
        b.scatter([so[k]["a_w"]], [i], s=55, color=MAVI, edgecolors="white", linewidths=1.2, zorder=4)
        b.text(0.105, i, f"{k}", fontsize=7.5, color=METIN, va="center")
        b.text(0.16, i, f"puan {sayi(so[k]['surucu'], 1)}", fontsize=7.5, color=IKINCIL, va="center")
    # Ek C aralıkları: üst üste binen çubuklar
    for j, (alt, ust, ad) in enumerate(ISO_ARALIK):
        yj = n + 0.6 + j * 0.62
        sol, sag = max(alt, 0.1), min(ust, 20)
        b.plot([sol, sag], [yj, yj], color="#bdbdbd" if j % 2 else "#9e9e9e", linewidth=5, solid_capstyle="butt",
               zorder=2)
        if alt == 0:
            ad = f"{ad} (< {sayi(ust, 3).rstrip('0')})"
        elif ust == math.inf:
            ad = f"{ad} (> {sayi(alt, 0)})"
        else:
            ad = f"{ad} ({sayi(alt, 3).rstrip('0').rstrip(',')}-{sayi(ust, 3).rstrip('0').rstrip(',')})"
        if ust < 20:
            b.text(sag * 1.05, yj, ad, fontsize=7.5, color=IKINCIL, va="center", ha="left")
        else:
            b.text(sol / 1.05, yj, ad, fontsize=7.5, color=IKINCIL, va="center", ha="right")
    b.plot([2.0, 2.0], [-0.8, n - 0.4], color=IKINCIL, linewidth=0.8, linestyle=(0, (4, 3)), zorder=1)
    b.set_xscale("log")
    b.set_xticks([0.1, 0.315, 0.63, 1, 2, 5, 10, 20])
    b.set_xticklabels(["0,1", "0,315", "0,63", "1", "2", "5", "10", "20"])
    b.minorticks_off()
    b.set_xlim(0.1, 20)
    b.set_ylim(-0.8, n + 0.6 + len(ISO_ARALIK) * 0.62)
    b.set_yticks([])
    b.set_xlabel("m/s² (logaritmik eksen)", fontsize=9, color=METIN)
    b.set_title("B) ISO 2631-1 ağırlıklı ivme (a_w) ve standardın konfor aralıkları", fontsize=10.5, color=METIN,
                loc="left", pad=50)
    ustte = sum(so[k]["a_w"] > 2 for k in sk)
    b.text(0, 1.02, "Üstte standardın Ek C'sindeki yaklaşık tepkiler, m/s² (aralıklar standartta da üst üste biniyor). "
           f"{ustte} / {n} sokak\n2 m/s²'nin üstünde, sürücünün en iyi puan verdiği sokak (K17) dahil. Telefon gidonda: "
           "gövdeye ulaşan titreşim değil.\nSatırlardaki puan: sürücünün sokak ortalaması.", transform=b.transAxes,
           fontsize=8.5, color=IKINCIL, va="bottom")
    b.legend(handles=[Line2D([], [], marker="o", linestyle="", color=MAVI, markeredgecolor="white", markersize=8,
                             label="a_w (Wk ağırlıklı)"),
                      Line2D([], [], marker="o", linestyle="", markerfacecolor="white", markeredgecolor=GRI,
                             markeredgewidth=1.4, markersize=8, label="Ham RMS (ağırlıksız)")],
             loc="lower left", bbox_to_anchor=(0.3, 0.0), frameon=False, fontsize=8.5)
    sade(b, izgara="x")
    b.spines["left"].set_visible(False)

    fig.suptitle("Konfor Grafiği 3 · Hız etkisi ve ISO 2631-1", fontsize=12.5, color=METIN, weight="bold",
                 x=0.05, ha="left", y=0.975)
    fig.text(0.05, 0.905, "Test gecesi 1-2 Aralık 2026. Algoritma 1.0'ın sinyali (donmuş kod); hiçbir sonuca göre "
             "değiştirilmedi.", fontsize=9, color=IKINCIL)
    yol = os.path.join(CIKTI, "konfor_hiz_iso.png")
    fig.savefig(yol, dpi=200)
    print("->", yol)


def main():
    test, gel = oku()
    os.makedirs(CIKTI, exist_ok=True)
    belirleyenler(test)
    hiz_iso(test, gel)


if __name__ == "__main__":
    main()
