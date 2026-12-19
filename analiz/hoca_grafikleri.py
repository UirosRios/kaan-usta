"""Gemini'nin hocaya giden 9 grafiğinin konuları, kararlaştırılmış yöntemle ve doğru veriyle (19 Aralık 2026).

Kullanıcının isteği: arkadaşın Gemini ile çizdiği 9 grafiğin konuları hocanın hoşuna gitti, ama veriler yanlış (Gemini en
yakın komşuyu geçiş sınırı ve bire bir kuralı olmadan almış: 82 / 18 / 26, "eşleşen insan" 72). Burada eşleştirme
`karsilastir.eslestir` (aynı geçiş = aynı `kayit_no`, bire bir, Macar, 10 m): 63 doğru / 35 kaçırılan / 37 fazladan.
Algoritma 1.0 değişmez; hiçbir grafik eşik önermez. Ön kayıtta yalnız 5 / 10 / 15 m sonucu ve şans düzeyi var; gerisi keşif.

Kullanıcı kararları (19 Aralık): güven eşiği yok; renkler Gemini'deki gibi (doğru yeşil, fazladan kırmızı, kaçırılan
turuncu; renk körlüğüne dayanıklı Okabe-Ito tonları); 1A ile Gemini'nin 5A'sı birleşti (bire bir eşlemede aynı 63
mesafe); haritalarda işaret üçgen, Claude yıldız.

Grafikler:
  1  Konum sapması: A) 63 doğru çiftin mesafesi, 2 m bantlar; B) sınıflara göre: doğru = çift mesafesi, kaçırılan /
     fazladan = aynı geçişteki en yakın karşılığa uzaklık.
  2  Eşik duyarlılığı: 3-20 m'de duyarlılık ve şansla beklenen duyarlılık (`karsilastir.sans_duzeyi`, 1000 tekrar,
     tohum 1), altta sayı tablosu.

Kullanım: grafikenv/bin/python analiz/hoca_grafikleri.py [veri/test] [--grafik 1 2] [--cikti veri/test/grafikler]
  → hoca_<n>_<ad>.png + hoca_<n>_<ad>.csv
Gerekir: matplotlib (yalnız çizim için).
"""

import argparse
import csv
import os
import statistics
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "algoritma"))
import karsilastir as ks  # noqa: E402
from ortak import mesafe_m  # noqa: E402

import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

ESIK_M = 10.0
ESIKLER = [3.0, 5.0, 7.5, 10.0, 12.5, 15.0, 20.0]
ON_KAYITLI = {5.0, 10.0, 15.0}

# Sınıf renkleri (Gemini'deki anlamlar, Okabe-Ito tonları; dataviz doğrulayıcısı: CVD ayrımı ΔE ≥ 11)
YESIL, KIRMIZI, TURUNCU = "#009E73", "#D55E00", "#E69F00"
RENK = {"dogru": YESIL, "kacirilan": TURUNCU, "fazladan": KIRMIZI}
AD = {"dogru": "Doğru", "kacirilan": "Kaçırılan", "fazladan": "Fazladan"}
MAVI = "#257de0"
METIN, IKINCIL, IZGARA = "#191919", "#666666", "#e6e6e6"
ALT_YAZI = ("Test gecesi 1-2 Aralık 2026 · 98 sürücü işareti, 100 Claude noktası · eşleştirme: aynı geçiş, bire bir, "
            "10 m (eşik 29 Kasım'da sonuçlar görülmeden seçildi)")


def sayi(v, b=1):
    return f"{v:.{b}f}".replace(".", ",")


def veri_oku(klasor):
    """Gün verisi, karsilastir.py ile aynı okuma ve dışlama."""
    gunler = []
    for on, ham, insan, claude in ks.gunleri_bul([klasor]):
        g = ks.gun_oku(on, ham, insan, claude)
        g["dahil_i"], g["dahil_c"], g["disi_i"], g["disi_c"] = ks.dislama(g["isaretler"], g["noktalar"])
        gunler.append(g)
    I = [a for g in gunler for a in g["dahil_i"]]
    C = [b for g in gunler for b in g["dahil_c"]]
    return gunler, I, C


def en_yakin_ayni_gecis(p, digerleri):
    d = [mesafe_m(p["enlem"], p["boylam"], q["enlem"], q["boylam"]) for q in digerleri if q["kayit_no"] == p["kayit_no"]]
    return min(d) if d else None


def csv_yaz(yol, basliklar, satirlar_):
    with open(yol, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(basliklar)
        w.writerows(satirlar_)


def eksen_sade(ax, izgara="y"):
    for k in ("top", "right"):
        ax.spines[k].set_visible(False)
    for k in ("left", "bottom"):
        ax.spines[k].set_color("#bbbbbb")
    ax.tick_params(colors=IKINCIL, labelsize=8.5)
    ax.grid(axis=izgara, color=IZGARA, linewidth=0.6, zorder=0)
    ax.set_axisbelow(True)


# ------------------------------------------------------------------------------------------------ grafik 1

def grafik_1(I, C, cikti):
    s = ks.sayilar(I, C, ESIK_M)
    dogru = [d for _, _, d in s["ciftler"]]
    kac = [en_yakin_ayni_gecis(I[i], C) for i in s["kacirilan_i"]]
    faz = [en_yakin_ayni_gecis(C[c], I) for c in s["fazladan_c"]]
    kac_yok = sum(v is None for v in kac)
    faz_yok = sum(v is None for v in faz)
    kac_v = sorted(v for v in kac if v is not None)
    faz_v = sorted(v for v in faz if v is not None)

    satir = [("dogru", "cift", I[i]["kayit_no"], I[i]["t_s"], C[c]["t_s"], f"{d:.3f}") for i, c, d in s["ciftler"]]
    satir += [("kacirilan", "en_yakin_claude", I[i]["kayit_no"], I[i]["t_s"], "", "" if v is None else f"{v:.3f}")
              for i, v in zip(s["kacirilan_i"], kac)]
    satir += [("fazladan", "en_yakin_isaret", C[c]["kayit_no"], "", C[c]["t_s"], "" if v is None else f"{v:.3f}")
              for c, v in zip(s["fazladan_c"], faz)]
    csv_yaz(os.path.join(cikti, "hoca_1_konum_sapmasi.csv"),
            ["sinif", "mesafe_turu", "kayit_no", "isaret_t_s", "claude_t_s", "mesafe_m"], satir)

    fig, (a, b) = plt.subplots(1, 2, figsize=(12.5, 5.2), gridspec_kw=dict(width_ratios=[1, 1.3], wspace=0.42))
    fig.subplots_adjust(left=0.06, right=0.98, top=0.78, bottom=0.18)

    # A) 63 çift, 2 m bantlar
    bantlar = [(0, 2), (2, 4), (4, 6), (6, 8), (8, 10)]
    say = [sum(lo <= d < hi or (hi == 10 and d == 10) for d in dogru) for lo, hi in bantlar]
    n = len(dogru)
    x = range(len(bantlar))
    a.bar(x, say, width=0.68, color=YESIL, zorder=2)
    for xi, v in zip(x, say):
        a.text(xi, v + 0.6, f"{v} (%{sayi(100 * v / n, 0)})", ha="center", va="bottom", fontsize=8.5, color=METIN)
    a.set_xticks(list(x), [f"{lo}-{hi} m" for lo, hi in bantlar])
    a.set_ylim(0, max(say) * 1.15)
    a.set_ylabel("Çift sayısı", fontsize=9, color=METIN)
    eksen_sade(a)
    ilk4 = say[0] + say[1]
    a.set_title(f"A) {n} doğru çiftte işaret ile Claude noktası arası", fontsize=10.5, color=METIN, loc="left", pad=36)
    a.text(0, 1.03, f"ilk 4 m içinde {ilk4} çift (%{sayi(100 * ilk4 / n, 0)}) · ortanca "
                    f"{sayi(statistics.median(dogru), 1)} m · en büyük {sayi(max(dogru), 1)} m",
           transform=a.transAxes, fontsize=8.5, color=IKINCIL)

    # B) sınıflara göre, yatay kutu + noktalar
    gruplar = [("fazladan", faz_v, "en yakın işarete"), ("kacirilan", kac_v, "en yakın Claude noktasına"),
               ("dogru", sorted(dogru), "eşi olan Claude noktasına")]
    TABAN = 0.1  # logaritmik eksen 0'ı gösteremez: daha küçük değerler bu çizgide gösterilir
    alt = sum(d < TABAN for _, v, _ in gruplar for d in v)
    for y, (k, v, _) in enumerate(gruplar):
        v = [max(d, TABAN) for d in v]
        b.boxplot([v], positions=[y], orientation="horizontal", widths=0.5, showfliers=False, patch_artist=True,
                  boxprops=dict(facecolor=RENK[k], alpha=0.28, edgecolor=RENK[k], linewidth=1.2),
                  medianprops=dict(color=METIN, linewidth=2), whiskerprops=dict(color=RENK[k], linewidth=1.1),
                  capprops=dict(color=RENK[k], linewidth=1.1), zorder=2)
        # noktalar: belirlenimci dağıtma (sıraya göre)
        for j, d in enumerate(v):
            b.scatter(d, y + ((j * 0.618034) % 1 - 0.5) * 0.42, s=14, color=RENK[k], edgecolor="white", linewidth=0.4,
                      zorder=3)
        b.text(statistics.median(v), y + 0.31, f"ortanca {sayi(statistics.median(v), 1)} m", ha="center",
               va="bottom", fontsize=8, color=METIN, bbox=dict(facecolor="white", edgecolor="none", pad=0.6))
    b.axvline(ESIK_M, color=METIN, linestyle=(0, (4, 3)), linewidth=1.1, zorder=1)
    b.text(ESIK_M * 1.06, 2.66, "10 m eşiği", fontsize=8, color=METIN, va="center")
    etiket = []
    for k, v, ne in gruplar:
        ek = ""
        if k == "kacirilan" and kac_yok:
            ek = f"\n(+{kac_yok}: geçişinde Claude noktası yok)"
        if k == "fazladan" and faz_yok:
            ek = f"\n(+{faz_yok}: geçişinde işaret yok)"
        etiket.append(f"{AD[k]} (n = {len(v)})\n{ne} uzaklık{ek}")
    b.set_yticks(range(3), etiket)
    b.tick_params(axis="y", labelsize=8.5)
    b.set_ylim(-0.6, 2.8)
    b.set_xscale("log")
    b.set_xlim(0.08, 220)
    b.set_xticks([0.1, 0.5, 1, 2, 5, 10, 20, 50, 100, 200], ["≤ 0,1", "0,5", "1", "2", "5", "10", "20", "50", "100", "200"])
    b.minorticks_off()
    b.set_xlabel("Uzaklık (m, logaritmik eksen); yalnız aynı geçişin noktaları", fontsize=9, color=METIN)
    eksen_sade(b, izgara="x")
    b.set_title("B) Sınıflara göre uzaklık", fontsize=10.5, color=METIN, loc="left", pad=36)
    kac_ic = sum(v <= ESIK_M for v in kac_v)
    faz_ic = sum(v <= ESIK_M for v in faz_v)
    b.text(0, 1.03, f"10 m'nin solundaki kaçırılan ({kac_ic}) ve fazladan ({faz_ic}): yakındaki karşılık başka\n"
                    "bir noktayla eşleşmişti (eşleştirme bire bir)", transform=b.transAxes, fontsize=8.5,
           color=IKINCIL)

    fig.suptitle("Grafik 1 · Konum sapması: sürücü işareti ile Claude noktası arası uzaklık", fontsize=12.5,
                 color=METIN, weight="bold", x=0.06, ha="left", y=0.97)
    fig.text(0.06, 0.03, ALT_YAZI + "\nGemini'nin grafiğindeki 82 / 72 sayıları başka geçişlerin noktalarını da "
             "karşılık saydığı ve bire bir eşlemediği içindi; burada doğru 63."
             + (f" B'de {alt} çift 0,1 m'den yakın, '≤ 0,1' çizgisinde gösterildi." if alt else ""), fontsize=7.8, color=IKINCIL)
    yol = os.path.join(cikti, "hoca_1_konum_sapmasi.png")
    fig.savefig(yol, dpi=200)
    plt.close(fig)
    return yol, dict(dogru=n, ilk4=ilk4, kac_yok=kac_yok, faz_yok=faz_yok, kac_ic=kac_ic, faz_ic=faz_ic,
                     ort_d=statistics.median(dogru), ort_k=statistics.median(kac_v), ort_f=statistics.median(faz_v))


# ------------------------------------------------------------------------------------------------ grafik 2

def grafik_2(gunler, I, C, cikti):
    sans = ks.sans_duzeyi(gunler, ESIKLER)
    satir = []
    for e in ESIKLER:
        s = ks.sayilar(I, C, e)
        bek = sans[e]["beklenen"]
        f1 = 2 * s["dogru"] / (len(I) + len(C))
        duz = (s["dogru"] - bek) / (len(I) - bek)
        satir.append(dict(esik=e, dogru=s["dogru"], kacirilan=s["kacirilan"], fazladan=s["fazladan"],
                          duyarlilik=s["duyarlilik"], kesinlik=s["kesinlik"], f1=f1, beklenen=bek,
                          sans_duyarlilik=bek / len(I), duzeltilmis=duz, p=sans[e]["p"], on_kayitli=e in ON_KAYITLI))
    csv_yaz(os.path.join(cikti, "hoca_2_esik_duyarliligi.csv"), list(satir[0]),
            [[r[k] if not isinstance(r[k], float) else f"{r[k]:.4f}" for k in r] for r in satir])

    fig = plt.figure(figsize=(10.5, 7.4))
    ax = fig.add_axes([0.09, 0.42, 0.62, 0.43])
    e = [r["esik"] for r in satir]
    d = [100 * r["duyarlilik"] for r in satir]
    sd = [100 * r["sans_duyarlilik"] for r in satir]
    ax.fill_between(e, sd, d, color=MAVI, alpha=0.10, linewidth=0, zorder=1)
    ax.plot(e, d, color=MAVI, linewidth=2, zorder=3)
    ax.plot(e, sd, color=IKINCIL, linewidth=1.6, linestyle=(0, (4, 3)), zorder=3)
    for r, y in zip(satir, d):
        dolu = r["on_kayitli"]
        ax.scatter(r["esik"], y, s=58, zorder=4, color=MAVI if dolu else "white", edgecolor=MAVI, linewidth=1.6)
        ax.text(r["esik"], y + 3.2, f"%{sayi(y, 0)}", ha="center", fontsize=8.5, color=METIN,
                bbox=dict(facecolor="white", edgecolor="none", pad=0.5))
    for r, y in zip(satir, sd):
        ax.scatter(r["esik"], y, s=26, zorder=4, color=IKINCIL if r["on_kayitli"] else "white", edgecolor=IKINCIL,
                   linewidth=1.2)
        ax.text(r["esik"], y - 6.5, f"%{sayi(y, 0)}", ha="center", fontsize=8, color=IKINCIL,
                bbox=dict(facecolor="white", edgecolor="none", pad=0.5))
    ax.axvline(ESIK_M, color=METIN, linewidth=1, linestyle=":", zorder=2)
    ax.text(ESIK_M + 0.25, 97, "10 m: 29 Kasım'da sonuçlar\ngörülmeden seçilen eşik", fontsize=8, color=METIN,
            va="top")
    ax.set_xticks(e, [sayi(v, 1).replace(",0", "") for v in e])
    ax.set_xlim(2, 21)
    ax.set_ylim(0, 100)
    ax.set_yticks(range(0, 101, 20), [f"%{v}" for v in range(0, 101, 20)])
    ax.set_xlabel("Eşleştirme eşiği (m)", fontsize=9, color=METIN)
    ax.set_ylabel("Duyarlılık (işaretlerin bulunan payı)", fontsize=9, color=METIN)
    eksen_sade(ax)
    ogeler = [Line2D([], [], color=MAVI, linewidth=2, marker="o", markersize=7, label="Duyarlılık (Claude)"),
              Line2D([], [], color=IKINCIL, linewidth=1.6, linestyle=(0, (4, 3)), marker="o", markersize=5,
                     label="Şansla beklenen: aynı sayıda nokta\ngeçişin izine rastgele konsaydı"),
              Line2D([], [], color=METIN, linestyle="none", marker="o", markersize=7, label="Ön kayıtlı eşik (5 / 10 / 15)"),
              Line2D([], [], color=METIN, linestyle="none", marker="o", markersize=7, markerfacecolor="white",
                     label="Keşif (ön kayıtta yok)")]
    fig.legend(handles=ogeler, loc="upper left", bbox_to_anchor=(0.73, 0.85), frameon=False, fontsize=8.5,
               labelspacing=1.1)
    fig.text(0.73, 0.50, "Kesinlik ve F1 duyarlılıkla neredeyse\naynı (98 işaret, 100 Claude noktası;\nfark en çok "
             "1,3 puan): ayrı çizgi\nçizilmedi, tabloda.", fontsize=8, color=IKINCIL, va="top")

    # tablo
    ta = fig.add_axes([0.09, 0.07, 0.86, 0.27])
    ta.axis("off")
    basliklar = ["Eşik"] + [sayi(v, 1).replace(",0", "") + " m" for v in e]
    satirlar_ = [
        ("Doğru", [str(r["dogru"]) for r in satir]),
        ("Kaçırılan", [str(r["kacirilan"]) for r in satir]),
        ("Fazladan", [str(r["fazladan"]) for r in satir]),
        ("Duyarlılık", [f"%{sayi(100 * r['duyarlilik'], 1)}" for r in satir]),
        ("Kesinlik", [f"%{sayi(100 * r['kesinlik'], 1)}" for r in satir]),
        ("F1", [f"%{sayi(100 * r['f1'], 1)}" for r in satir]),
        ("Şansla beklenen doğru", [sayi(r["beklenen"], 1) for r in satir]),
        ("Şansa göre düzeltilmiş duyarlılık", [f"%{sayi(100 * r['duzeltilmis'], 0)}" for r in satir]),
    ]
    tablo = ta.table(cellText=[[ad] + v for ad, v in satirlar_], colLabels=basliklar, loc="upper left",
                     cellLoc="center", colWidths=[0.27] + [0.104] * len(e))
    tablo.auto_set_font_size(False)
    tablo.set_fontsize(8.3)
    tablo.scale(1, 1.32)
    for (r, c), h in tablo.get_celld().items():
        h.set_edgecolor(IZGARA)
        h.set_text_props(color=METIN)
        if c == 0:
            h.set_text_props(ha="left", color=METIN)
            h.PAD = 0.04
        if r == 0:
            h.set_text_props(weight="bold", color=METIN)
        if c > 0 and e[c - 1] == ESIK_M:
            h.set_facecolor("#f2f2f2")

    fig.suptitle("Grafik 2 · Eşleştirme eşiği değişseydi sonuç ne olurdu?", fontsize=12.5, color=METIN,
                 weight="bold", x=0.09, ha="left", y=0.965)
    fig.text(0.09, 0.905, "Eşik büyüdükçe rastgele noktalar da daha çok eşleşir; asıl bilgi mavi çizgi ile kesikli "
             "çizgi arasındaki fark.\nEşik bu sonuçlara göre değiştirilmez (ayar test verisine yapılmaz).",
             fontsize=8.8, color=IKINCIL, va="top")
    fig.text(0.09, 0.008, ALT_YAZI + "\nŞans düzeyi: 1000 tekrar, tohum 1; her eşikte p = 0,001", fontsize=7.6,
             color=IKINCIL)
    yol = os.path.join(cikti, "hoca_2_esik_duyarliligi.png")
    fig.savefig(yol, dpi=200)
    plt.close(fig)
    return yol, satir


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("klasor", nargs="?", default=os.path.join(ks.KOK, "veri", "test"))
    ap.add_argument("--grafik", nargs="+", type=int, default=[1, 2])
    ap.add_argument("--cikti")
    a = ap.parse_args()
    cikti = a.cikti or os.path.join(a.klasor, "grafikler")
    os.makedirs(cikti, exist_ok=True)
    gunler, I, C = veri_oku(a.klasor)
    print(f"{len(I)} işaret, {len(C)} Claude noktası")
    if 1 in a.grafik:
        yol, oz = grafik_1(I, C, cikti)
        print(yol, oz)
    if 2 in a.grafik:
        yol, satir = grafik_2(gunler, I, C, cikti)
        print(yol)
        for r in satir:
            print({k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items()})


if __name__ == "__main__":
    main()
