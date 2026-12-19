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
  3  Sınıflara göre tepe, tepe / zemin (güven skoru yerine), hız (neden incelemesinin olay tablosundan; FN'de hissedilen
     darbe, farklı tanım: taralı, p yok). p: ortanca farkının permütasyonu (neden_kacirilan_fazladan.permutasyon).
  4  A) TP çiftlerinde basış − darbe; B) karar alanı (tepe × tepe / zemin, donmuş eşikler; TP / FP tanım gereği içeride).
  5  Her Claude noktasının / işaretin aynı geçişteki en yakın karşılığı, bantlar, sınıfa göre boyalı (TP sayısı değildir).
  6  10 m daire (TP / FN işaret, FP Claude merkezli; tampon_grafikleri.py kuralı): A) en büyük dikey_tepe (tanım gereği,
     p yok), B) ortalama dogruluk_m. Nokta sayısı çıkarıldı (hızın yansıması).
  7-9  Yakın planlar (TP, FP, FN): beş kesitin (K17 K21 K24 K28 K29) gidiş geçişlerinden kuralla seçilen beşer örnek
     (`ornek_sec`); ±15 m yerel harita, aynı geçişin GPS izi + dikey_tepe, işaret üçgen, Claude yıldız; TP dolu, FN / FP
     boş; çerçeve dışındaki en yakın karşılık okla.
Sınıf adlarında kısaltma (kullanıcı, 19 Aralık): Doğru (TP), Fazladan (FP), Kaçırılan (FN); sıra TP, FP, FN.
Grafiklerin üstünde Gemini'den düzeltilenler (güven skoru, 82 / 72, başka geçişler vb.) yazılmaz (kullanıcı, 19 Aralık).

Kullanım: grafikenv/bin/python analiz/hoca_grafikleri.py [veri/test] [--grafik 1 … 9] [--cikti veri/test/grafikler]
  → hoca_<n>_<ad>.png + hoca_<n>_<ad>.csv
Gerekir: matplotlib (yalnız çizim için).
"""

import argparse
import csv
import math
import os
import statistics
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "algoritma"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import karsilastir as ks  # noqa: E402
import neden_kacirilan_fazladan as ns  # noqa: E402
from ortak import ac, mesafe_m, nokta_oku, satirlar  # noqa: E402

import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import Circle  # noqa: E402
from matplotlib.ticker import MaxNLocator  # noqa: E402

ESIK_M = 10.0
YARICAP_M = 10.0
ESIKLER = [3.0, 5.0, 7.5, 10.0, 12.5, 15.0, 20.0]
ON_KAYITLI = {5.0, 10.0, 15.0}

# Sınıf renkleri (Gemini'deki anlamlar, Okabe-Ito tonları; dataviz doğrulayıcısı: CVD ayrımı ΔE ≥ 11)
YESIL, KIRMIZI, TURUNCU = "#009E73", "#D55E00", "#E69F00"
RENK = {"dogru": YESIL, "kacirilan": TURUNCU, "fazladan": KIRMIZI}
AD = {"dogru": "Doğru (TP)", "kacirilan": "Kaçırılan (FN)", "fazladan": "Fazladan (FP)"}  # kullanıcı: kısaltma da yazsın
SIRA = ["dogru", "fazladan", "kacirilan"]  # Gemini'deki sıra: TP, FP, FN
MAVI = "#257de0"
# Yakın planlarda TP işareti ile TP Claude noktası ikisi de yeşil; ayırt edilsin diye iki ton (kullanıcı, 19 Aralık)
YESIL_ISARET, YESIL_YILDIZ = "#00603F", "#5FD4A6"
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
    a.set_title(f"A) {n} doğru çiftte (TP) işaret ile Claude noktası arası", fontsize=10.5, color=METIN, loc="left", pad=36)
    a.text(0, 1.03, f"ilk 4 m içinde {ilk4} çift (%{sayi(100 * ilk4 / n, 0)}) · ortanca "
                    f"{sayi(statistics.median(dogru), 1)} m · en büyük {sayi(max(dogru), 1)} m",
           transform=a.transAxes, fontsize=8.5, color=IKINCIL)

    # B) sınıflara göre, yatay kutu + noktalar
    gruplar = [("kacirilan", kac_v, "en yakın Claude noktasına"), ("fazladan", faz_v, "en yakın işarete"),
               ("dogru", sorted(dogru), "eşi olan Claude noktasına")]  # yukarıdan aşağı TP, FP, FN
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
    b.text(0, 1.03, f"10 m'nin solundaki FN ({kac_ic}) ve FP ({faz_ic}): yakındaki karşılık başka\n"
                    "bir noktayla eşleşmişti (eşleştirme bire bir)", transform=b.transAxes, fontsize=8.5,
           color=IKINCIL)

    fig.suptitle("Grafik 1 · Konum sapması: sürücü işareti ile Claude noktası arası uzaklık", fontsize=12.5,
                 color=METIN, weight="bold", x=0.06, ha="left", y=0.97)
    fig.text(0.06, 0.03, ALT_YAZI + (f"\nB'de {alt} çift 0,1 m'den yakın, '≤ 0,1' çizgisinde gösterildi." if alt
                                     else ""), fontsize=7.8, color=IKINCIL)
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
    ogeler = [Line2D([], [], color=MAVI, linewidth=2, marker="o", markersize=7, label="Duyarlılık (Claude)\n= TP / (TP + FN)"),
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
        ("Doğru (TP)", [str(r["dogru"]) for r in satir]),
        ("Fazladan (FP)", [str(r["fazladan"]) for r in satir]),
        ("Kaçırılan (FN)", [str(r["kacirilan"]) for r in satir]),
        ("Duyarlılık = TP / (TP + FN)", [f"%{sayi(100 * r['duyarlilik'], 1)}" for r in satir]),
        ("Kesinlik = TP / (TP + FP)", [f"%{sayi(100 * r['kesinlik'], 1)}" for r in satir]),
        ("F1", [f"%{sayi(100 * r['f1'], 1)}" for r in satir]),
        ("Şansla beklenen TP", [sayi(r["beklenen"], 1) for r in satir]),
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


# ------------------------------------------------------------------------------------------------ ortak: olay tablosu

NEDEN_CSV = os.path.join(ks.KOK, "veri", "test", "neden_kacirilan_fazladan_20261201-02.csv")
PERM_TEKRAR, PERM_TOHUM = 10000, 1
NEDEN_KISA = {
    "kacirilan": {"A": "A: Claude darbeyi buldu, ama nokta işaretten 10 m'den uzak",
                  "B": "B: yakındaki Claude noktası başka bir işaretle eşleşti",
                  "C1": "C1: hissedilen darbe zayıf, tepe 30'un altında",
                  "C2": "C2: tepe 30'u aşıyor, ama çevresinden ayrılmıyor (tepe / zemin < 7,5)",
                  "C3": "C3: iki koşul tamam, ama hız 3 km/h'in altında"},
    "fazladan": {"A": "A: sürücü bastı, ama işaret 10 m'den uzak (FN sayıldı)",
                 "B": "B: sürücünün yakındaki basışı başka Claude noktasıyla eşleşti",
                 "C1": "C1: sürücü basmadı; sokak girişi ya da çıkışı (ilk / son 5 sn)",
                 "C2": "C2: sürücü basmadı; geçişin ortası"},
}


def neden_oku():
    """Neden incelemesinin olay tablosu: {(grup, kayit_no, t_olay yuvarlak): satır}."""
    tablo = {}
    with open(NEDEN_CSV, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            for k in ("t_olay", "t_darbe", "tepe", "zemin", "oran", "hiz", "ilgili_m"):
                r[k] = float(r[k]) if r[k] not in ("", None) else None
            tablo[(r["grup"], r["kayit_no"], round(r["t_olay"], 3))] = r
    return tablo


def olaylar(I, C):
    """10 m sonucundan olaylar: TP (işaret + eşi), FN (işaret), FP (Claude noktası), neden satırıyla birlikte."""
    s = ks.sayilar(I, C, ESIK_M)
    nd = neden_oku()
    liste = []
    for i, c, d in s["ciftler"]:
        liste.append(dict(sinif="dogru", isaret=I[i], claude=C[c], mesafe=d,
                          neden=nd[("dogru", I[i]["kayit_no"], round(I[i]["t_s"], 3))]))
    for i in s["kacirilan_i"]:
        liste.append(dict(sinif="kacirilan", isaret=I[i], claude=None, mesafe=None,
                          neden=nd[("kacirilan", I[i]["kayit_no"], round(I[i]["t_s"], 3))]))
    for c in s["fazladan_c"]:
        liste.append(dict(sinif="fazladan", isaret=None, claude=C[c], mesafe=None,
                          neden=nd[("fazladan", C[c]["kayit_no"], round(C[c]["t_s"], 3))]))
    assert len(liste) == len(nd), "neden tablosu 10 m sonucuyla aynı olmalı"
    return liste, s


def isaretli(v, b=2):
    return ("+" if v >= 0 else "−") + sayi(abs(v), b)


def p_yazi(p):
    return "p < 0,001" if p < 0.001 else f"p = {sayi(p, 3)}"


def kutu_grafigi(ax, degerler, birim, taramali=(), sinir=None, b=1):
    """TP, FP, FN sırasıyla dikey kutu + noktalar; altta n ve ortanca. sinir: eksenin üstü (üstündekiler okla)."""
    for x, k in enumerate(SIRA):
        v = degerler[k]
        tar = k in taramali
        ax.boxplot([v], positions=[x], widths=0.55, showfliers=False, patch_artist=True,
                   boxprops=dict(facecolor=RENK[k], alpha=0.25, edgecolor=RENK[k], linewidth=1.2,
                                 hatch="////" if tar else None),
                   medianprops=dict(color=METIN, linewidth=2), whiskerprops=dict(color=RENK[k], linewidth=1.1),
                   capprops=dict(color=RENK[k], linewidth=1.1), zorder=2)
        disari = 0
        for j, d in enumerate(v):
            if sinir is not None and d > sinir:
                disari += 1
                continue
            ax.scatter(x + ((j * 0.618034) % 1 - 0.5) * 0.36, d, s=13, color="white" if tar else RENK[k],
                       edgecolor=RENK[k], linewidth=0.8 if tar else 0.4, zorder=3)
        if disari:
            ust = sorted(d for d in v if d > sinir)
            ax.scatter(x, sinir * 1.015, marker="^", s=36, color=RENK[k], clip_on=False, zorder=4)
            ax.text(x + 0.07, sinir * 1.015, "eksen dışı: " + ", ".join(f"{sayi(d, 1)} {birim}" for d in ust),
                    fontsize=7.5, color=METIN, va="center")
    ax.set_xticks(range(3), [f"{AD[k]}\nn = {len(degerler[k])}\nortanca {sayi(statistics.median(degerler[k]), b)}"
                             for k in SIRA], fontsize=8.3)
    ax.set_xlim(-0.6, 2.6)
    eksen_sade(ax)


# ------------------------------------------------------------------------------------------------ grafik 3

def grafik_3(olay, cikti):
    ol = {k: [o for o in olay if o["sinif"] == k] for k in SIRA}
    deger = {o: {k: [r["neden"][o] for r in ol[k]] for k in SIRA} for o in ("tepe", "oran", "hiz")}
    p = {}
    for o in ("tepe", "oran", "hiz"):
        p[("fazladan", o)] = ns.permutasyon(deger[o]["fazladan"], deger[o]["dogru"], PERM_TEKRAR, PERM_TOHUM)
    p[("kacirilan", "hiz")] = ns.permutasyon(deger["hiz"]["kacirilan"], deger["hiz"]["dogru"], PERM_TEKRAR, PERM_TOHUM)
    csv_yaz(os.path.join(cikti, "hoca_3_siniflara_gore.csv"),
            ["sinif", "neden_sinifi", "kayit_no", "kesit", "t_olay", "tepe", "zemin", "tepe_zemin", "hiz_kmh"],
            [[o["sinif"], o["neden"]["sinif"], o["neden"]["kayit_no"], o["neden"]["kesit"], o["neden"]["t_olay"],
              o["neden"]["tepe"], o["neden"]["zemin"], o["neden"]["oran"], o["neden"]["hiz"]] for o in olay])

    fig, eks = plt.subplots(1, 3, figsize=(14, 5.6), gridspec_kw=dict(wspace=0.32))
    fig.subplots_adjust(left=0.06, right=0.98, top=0.70, bottom=0.2)
    bilgi = [("tepe", "A) Darbenin tepe ivmesi", "Tepe ivme (m/s²)", "m/s²", None, 1),
             ("oran", "B) Tepe / zemin", "Tepe / zemin (zemin: ±5 sn ortanca)", "", None, 1),
             ("hiz", "C) Hız", "Hız (km/h)", "km/h", None, 1)]
    for ax, (o, baslik, ylab, birim, sinir, b) in zip(eks, bilgi):
        kutu_grafigi(ax, deger[o], birim, taramali=("kacirilan",) if o != "hiz" else (), sinir=sinir, b=b)
        ax.set_ylabel(ylab, fontsize=9, color=METIN)
        ax.set_title(baslik, fontsize=10.5, color=METIN, loc="left", pad=30)
        fark, pp = p[("fazladan", o)]
        satir = f"FP − TP: ortanca farkı {sayi(fark, 1)}, {p_yazi(pp)}"
        if o == "hiz":
            fk, pk = p[("kacirilan", "hiz")]
            satir += f"\nFN − TP: ortanca farkı {sayi(fk, 1)}, {p_yazi(pk)}"
        else:
            satir += "\nFN (taralı): farklı tanım, karşılaştırılmaz"
        ax.text(0, 1.02, satir, transform=ax.transAxes, fontsize=8, color=IKINCIL, va="bottom")
        if o == "tepe":
            ax.axhline(30, color=IKINCIL, linestyle=(0, (4, 3)), linewidth=1, zorder=1)
            ax.text(2.58, 30.8, "eşik 30", fontsize=7.5, color=IKINCIL, ha="right")
        if o == "oran":
            ax.axhline(7.5, color=IKINCIL, linestyle=(0, (4, 3)), linewidth=1, zorder=1)
            ax.text(2.58, 8.1, "eşik 7,5", fontsize=7.5, color=IKINCIL, ha="right")
    fig.suptitle("Grafik 3 · Sınıflara göre: darbenin büyüklüğü, zeminden ayrılması ve hız", fontsize=12.5,
                 color=METIN, weight="bold", x=0.06, ha="left", y=0.97)
    fig.text(0.06, 0.905, "TP ve FP'de değerler Claude noktasının darbesi; FN'de (Claude noktası yok) sürücünün "
             "basışından 2 sn önce ile 0,5 sn sonra arasındaki en büyük sarsıntı ('hissedilen darbe').\nFN'nin "
             "çoğu tanım gereği eşiğin altında kalır (algoritma o yüzden kaçırdı), bu yüzden TP / FP ile "
             "karşılaştırılmaz.",
             fontsize=8.5, color=IKINCIL, va="top")
    fig.text(0.06, 0.02, ALT_YAZI + "\nKeşif (ön kayıtta yok): p, ortanca farkının iki yönlü permütasyonu "
             f"({PERM_TEKRAR} tekrar, tohum 1); çoklu karşılaştırma düzeltmesi yok; olaylar geçişlerde kümeli, "
             "bağımsız değil.", fontsize=7.6, color=IKINCIL)
    yol = os.path.join(cikti, "hoca_3_siniflara_gore.png")
    fig.savefig(yol, dpi=200)
    plt.close(fig)
    return yol, {k: v for k, v in p.items()}


# ------------------------------------------------------------------------------------------------ grafik 4

def grafik_4(olay, cikti):
    tp = [o for o in olay if o["sinif"] == "dogru"]
    gec = sorted(o["isaret"]["t_s"] - o["claude"]["t_s"] for o in tp)
    ort = statistics.median(gec)
    q = statistics.quantiles(gec, n=4)
    once = sum(g < 0 for g in gec)
    csv_yaz(os.path.join(cikti, "hoca_4_gecikme_karar_alani.csv"),
            ["sinif", "neden_sinifi", "kayit_no", "kesit", "t_olay", "basis_eksi_darbe_s", "tepe", "tepe_zemin"],
            [[o["sinif"], o["neden"]["sinif"], o["neden"]["kayit_no"], o["neden"]["kesit"], o["neden"]["t_olay"],
              f"{o['isaret']['t_s'] - o['claude']['t_s']:.3f}" if o["sinif"] == "dogru" else "",
              o["neden"]["tepe"], o["neden"]["oran"]] for o in olay])

    fig, (a, b) = plt.subplots(1, 2, figsize=(13.5, 5.8), gridspec_kw=dict(width_ratios=[1, 1.15], wspace=0.22))
    fig.subplots_adjust(left=0.06, right=0.98, top=0.78, bottom=0.26)
    # A) gecikme
    kutular = [x / 4 for x in range(-14, 9)]  # -3,5 .. +2,0 sn, 0,25 sn
    a.hist(gec, bins=kutular, color=YESIL, edgecolor="white", linewidth=0.8, zorder=2)
    a.axvline(0, color=METIN, linewidth=1, zorder=3)
    a.axvline(ort, color=METIN, linewidth=1.4, linestyle=(0, (4, 3)), zorder=3)
    a.yaxis.set_major_locator(MaxNLocator(integer=True))
    a.annotate(f"ortanca +{sayi(ort, 2)} sn", xy=(ort, a.get_ylim()[1] * 0.9), xytext=(1.25, a.get_ylim()[1] * 0.9),
               fontsize=8.5, color=METIN, va="center", arrowprops=dict(arrowstyle="-|>", color=METIN, linewidth=0.8))
    a.text(-0.07, a.get_ylim()[1] * 0.95, "basış = darbe", fontsize=8, color=METIN, va="top", ha="right")
    a.set_xlabel("Basış − darbe (sn); + : sürücü darbeden sonra bastı", fontsize=9, color=METIN)
    a.set_ylabel("Çift sayısı", fontsize=9, color=METIN)
    eksen_sade(a)
    a.set_title(f"A) Sürücünün tepki gecikmesi ({len(gec)} TP çifti)", fontsize=10.5, color=METIN, loc="left",
                pad=30)
    a.text(0, 1.02, f"ortanca +{sayi(ort, 2)} sn, çeyrekler +{sayi(q[0], 2)} / +{sayi(q[2], 2)} sn; {once} çiftte "
                    "basış darbeden önce (sürücü çukuru görüp erken bastı)", transform=a.transAxes, fontsize=8,
           color=IKINCIL, va="bottom", wrap=True)
    # B) karar alanı
    b.axvspan(30, 95, ymin=7.5 / 40, ymax=1, color="#f2f2f2", zorder=0, linewidth=0)
    b.axvline(30, color=METIN, linewidth=1, linestyle=(0, (4, 3)), zorder=1)
    b.axhline(7.5, color=METIN, linewidth=1, linestyle=(0, (4, 3)), zorder=1)
    b.text(93, 38.5, "algoritmanın nokta koyduğu bölge\n(tepe ≥ 30 ve tepe / zemin ≥ 7,5)", fontsize=8,
           color=METIN, ha="right", va="top")
    b.text(30.6, 1.0, "tepe 30\n(donmuş eşik)", fontsize=7.5, color=IKINCIL)
    b.text(93, 6.7, "tepe / zemin 7,5 (donmuş eşik)", fontsize=7.5, color=IKINCIL, ha="right", va="top")
    for k, isaret_bicimi in (("dogru", "*"), ("fazladan", "*"), ("kacirilan", "^")):
        for o in (o for o in olay if o["sinif"] == k):
            x, y = o["neden"]["tepe"], min(o["neden"]["oran"], 39.5)
            if k == "dogru":
                st = dict(color=YESIL, edgecolor="white", linewidth=0.4, s=70)
            elif k == "fazladan":
                st = dict(color="white", edgecolor=KIRMIZI, linewidth=1.2, s=70)
            elif o["neden"]["sinif"] in ("A", "B"):
                st = dict(color="white", edgecolor=TURUNCU, linewidth=1.3, s=34)
            else:
                st = dict(color=TURUNCU, edgecolor="white", linewidth=0.4, s=34)
            b.scatter(x, y, marker=isaret_bicimi, zorder=3, **st)
    b.set_xlim(15, 95)
    b.set_ylim(0, 40)
    b.set_xlabel("Tepe ivme (m/s²)", fontsize=9, color=METIN)
    b.set_ylabel("Tepe / zemin", fontsize=9, color=METIN)
    eksen_sade(b, izgara="both")
    b.set_title("B) Algoritmanın karar alanı", fontsize=10.5, color=METIN, loc="left", pad=30)
    b.text(0, 1.02, "TP ve FP'nin hepsi gri bölgede: tanım gereği (algoritma ancak orada nokta koyar). Bilgi, "
                    "sınıra uzaklıkta\nve FN'lerin hangi koşulda takıldığında.", transform=b.transAxes, fontsize=8,
           color=IKINCIL, va="bottom")
    n = {k: sum(o["sinif"] == k for o in olay) for k in SIRA}
    nab = sum(o["sinif"] == "kacirilan" and o["neden"]["sinif"] in ("A", "B") for o in olay)
    ogeler = [Line2D([], [], marker="*", linestyle="none", color=YESIL, markersize=11, markeredgecolor="white",
                     label=f"Doğru (TP), Claude noktası (n = {n['dogru']})"),
              Line2D([], [], marker="*", linestyle="none", color="white", markersize=11, markeredgecolor=KIRMIZI,
                     label=f"Fazladan (FP), Claude noktası (n = {n['fazladan']})"),
              Line2D([], [], marker="^", linestyle="none", color=TURUNCU, markersize=7, markeredgecolor="white",
                     label=f"Kaçırılan (FN), hissedilen darbe (n = {n['kacirilan'] - nab})"),
              Line2D([], [], marker="^", linestyle="none", color="white", markersize=7, markeredgecolor=TURUNCU,
                     label=f"Kaçırılan (FN), eşleştirme kaynaklı: A / B (n = {nab})")]
    b.legend(handles=ogeler, loc="upper left", bbox_to_anchor=(0.0, -0.12), ncol=2, frameon=False, fontsize=8)
    fig.suptitle("Grafik 4 · Sürücünün tepki gecikmesi ve algoritmanın karar alanı", fontsize=12.5, color=METIN,
                 weight="bold", x=0.06, ha="left", y=0.97)
    fig.text(0.06, 0.02, ALT_YAZI + "\nFN'de değerler basıştan 2 sn önce ile 0,5 sn sonra arasındaki en büyük "
             "sarsıntı (Claude noktası yok). Eşikler algoritma 1.0'ınki, bu veriyle değiştirilmez. Keşif.",
             fontsize=7.6, color=IKINCIL)
    yol = os.path.join(cikti, "hoca_4_gecikme_karar_alani.png")
    fig.savefig(yol, dpi=200)
    plt.close(fig)
    return yol, dict(n=len(gec), ortanca=ort, q1=q[0], q3=q[2], once=once)


# ------------------------------------------------------------------------------------------------ grafik 5

BANTLAR5 = [(0, 2), (2, 4), (4, 6), (6, 8), (8, 10), (10, 15), (15, 30), (30, None)]


def grafik_5(I, C, s, cikti):
    sinif_i = {i: "dogru" for i, _, _ in s["ciftler"]} | {i: "kacirilan" for i in s["kacirilan_i"]}
    sinif_c = {c: "dogru" for _, c, _ in s["ciftler"]} | {c: "fazladan" for c in s["fazladan_c"]}
    nok = [(sinif_c[c], en_yakin_ayni_gecis(C[c], I)) for c in range(len(C))]
    isr = [(sinif_i[i], en_yakin_ayni_gecis(I[i], C)) for i in range(len(I))]
    csv_yaz(os.path.join(cikti, "hoca_5_en_yakin_karsilik.csv"), ["taraf", "sinif", "kayit_no", "t_s", "en_yakin_m"],
            [["claude", k, C[c]["kayit_no"], C[c]["t_s"], "" if d is None else f"{d:.3f}"]
             for c, (k, d) in enumerate(nok)] +
            [["isaret", k, I[i]["kayit_no"], I[i]["t_s"], "" if d is None else f"{d:.3f}"]
             for i, (k, d) in enumerate(isr)])

    def bant(d):
        if d is None:
            return len(BANTLAR5)
        for j, (lo, hi) in enumerate(BANTLAR5):
            if hi is None or d < hi or (hi == 10 and d == 10):
                return j

    adlar = [f"{lo}-{hi} m" if hi else f"> {lo} m" for lo, hi in BANTLAR5] + ["aynı geçişte\nkarşılık yok"]
    fig, ax = plt.subplots(figsize=(12, 5.8))
    fig.subplots_adjust(left=0.07, right=0.98, top=0.8, bottom=0.25)
    w = 0.38
    for taraf, veri, kay, siniflar, tarama in (("claude", nok, -w / 2 - 0.02, ("dogru", "fazladan"), None),
                                               ("isaret", isr, w / 2 + 0.02, ("dogru", "kacirilan"), "////")):
        alt = [0] * len(adlar)
        for k in siniflar:
            say = [0] * len(adlar)
            for kk, d in veri:
                if kk == k:
                    say[bant(d)] += 1
            ax.bar([x + kay for x in range(len(adlar))], say, width=w, bottom=alt, color=RENK[k],
                   edgecolor="white", hatch=tarama, linewidth=0.6, zorder=2)
            alt = [a_ + b_ for a_, b_ in zip(alt, say)]
        for x, v in enumerate(alt):
            if v:
                ax.text(x + kay, v + 0.5, str(v), ha="center", fontsize=8, color=METIN)
    ax.axvline(4.5, color=METIN, linestyle=(0, (4, 3)), linewidth=1.1, zorder=1)
    ust = ax.get_ylim()[1]
    ax.text(4.42, ust * 0.97, "← 10 m içinde", ha="right", va="top", fontsize=8.5, color=METIN)
    ax.text(4.58, ust * 0.97, "10 m dışında →", ha="left", va="top", fontsize=8.5, color=METIN)
    ax.set_xticks(range(len(adlar)), adlar, fontsize=8.5)
    ax.set_ylabel("Nokta sayısı", fontsize=9, color=METIN)
    ax.set_xlabel("Aynı geçişteki en yakın karşılığa uzaklık (Claude noktası → en yakın işaret; işaret → en yakın "
                  "Claude noktası)", fontsize=9, color=METIN)
    eksen_sade(ax)
    ic_c = sum(d is not None and d <= ESIK_M for _, d in nok)
    ic_i = sum(d is not None and d <= ESIK_M for _, d in isr)
    from matplotlib.patches import Patch
    ogeler = [Patch(facecolor=YESIL, edgecolor="white", label="Claude noktası: doğru (TP)"),
              Patch(facecolor=KIRMIZI, edgecolor="white", label="Claude noktası: fazladan (FP)"),
              Patch(facecolor=YESIL, edgecolor="white", hatch="////", label="Sürücü işareti: doğru (TP)"),
              Patch(facecolor=TURUNCU, edgecolor="white", hatch="////", label="Sürücü işareti: kaçırılan (FN)")]
    ax.legend(handles=ogeler, loc="upper left", bbox_to_anchor=(0.0, -0.17), ncol=4, frameon=False, fontsize=8.5)
    fig.suptitle("Grafik 5 · 10 m içi ve dışı: her noktanın aynı geçişteki en yakın karşılığı", fontsize=12.5,
                 color=METIN, weight="bold", x=0.07, ha="left", y=0.97)
    fig.text(0.07, 0.905, f"Her bantta sol çubuk Claude noktaları (100), sağ çubuk (taralı) sürücü işaretleri (98). "
             f"10 m içinde {ic_c} Claude noktası ve {ic_i} işaret var, ama TP 63:\nbir işarete iki Claude noktası "
             "yakın olabilir, eşleştirme bire bir olduğu için yalnız biri TP sayılır. Bu yüzden 10 m içindeki "
             "kırmızı / turuncu parçalar 'yakın ama eşi başka noktaya gitmiş' noktalardır.", fontsize=8.5,
             color=IKINCIL, va="top")
    fig.text(0.07, 0.02, ALT_YAZI + " · keşif", fontsize=7.6, color=IKINCIL)
    yol = os.path.join(cikti, "hoca_5_en_yakin_karsilik.png")
    fig.savefig(yol, dpi=200)
    plt.close(fig)
    return yol, dict(claude_ic=ic_c, isaret_ic=ic_i)


# ------------------------------------------------------------------------------------------------ grafik 6

def gps_oku(gunler):
    """Her kaydın GPS noktaları (dikey_tepe ve dogruluk_m ile) ve kayıtların yönü."""
    gps, yon = {}, {}
    for g in gunler:
        db = ac(g["on"] + "_ham.gpkg")
        yon.update({r["kayit_no"]: r["yon"] for r in satirlar(db, "kayitlar", ["kayit_no", "yon"])})
        for r in satirlar(db, "gps_noktalari", ["geom", "kayit_no", "t_s", "dikey_tepe", "dogruluk_m", "hiz_kmh"],
                          siralama="kayit_no, t_s, fid"):
            enlem, boylam = nokta_oku(r["geom"])
            gps.setdefault(r["kayit_no"], []).append(dict(r, enlem=enlem, boylam=boylam))
        db.close()
    return gps, yon


def merkez(o):
    """Dairenin merkezi (tampon_grafikleri.py ile aynı kural): TP ve FN'de sürücü işareti, FP'de Claude noktası."""
    return o["claude"] if o["sinif"] == "fazladan" else o["isaret"]


def grafik_6(olay, gps, cikti):
    deger = {"tepe": {k: [] for k in SIRA}, "dog": {k: [] for k in SIRA}}
    satir, bos = [], 0
    for o in olay:
        m = merkez(o)
        ic = [p for p in gps[m["kayit_no"]] if mesafe_m(m["enlem"], m["boylam"], p["enlem"], p["boylam"]) <= YARICAP_M]
        tepe = [p["dikey_tepe"] for p in ic if p["dikey_tepe"] is not None]
        dog = [p["dogruluk_m"] for p in ic if p["dogruluk_m"] is not None]
        if not tepe:
            bos += 1
            continue
        deger["tepe"][o["sinif"]].append(max(tepe))
        deger["dog"][o["sinif"]].append(statistics.mean(dog))
        satir.append([o["sinif"], m["kayit_no"], m["t_s"], len(ic), f"{max(tepe):.2f}", f"{statistics.mean(dog):.2f}"])
    csv_yaz(os.path.join(cikti, "hoca_6_daire_gps.csv"),
            ["sinif", "kayit_no", "merkez_t_s", "gps_nokta_sayisi", "en_buyuk_dikey_tepe", "ort_dogruluk_m"], satir)
    p = {k: ns.permutasyon(deger["dog"][k], deger["dog"]["dogru"], PERM_TEKRAR, PERM_TOHUM)
         for k in ("fazladan", "kacirilan")}

    fig, (a, b) = plt.subplots(1, 2, figsize=(12.5, 5.8), gridspec_kw=dict(wspace=0.25))
    fig.subplots_adjust(left=0.07, right=0.98, top=0.72, bottom=0.2)
    kutu_grafigi(a, deger["tepe"], "m/s²")
    a.axhline(30, color=IKINCIL, linestyle=(0, (4, 3)), linewidth=1, zorder=1)
    a.text(2.58, 30.8, "eşik 30", fontsize=7.5, color=IKINCIL, ha="right")
    a.set_ylabel("Dairedeki en büyük dikey_tepe (m/s²)", fontsize=9, color=METIN)
    a.set_title("A) Dairedeki en büyük sarsıntı", fontsize=10.5, color=METIN, loc="left", pad=30)
    a.text(0, 1.02, "Tanım gereği: FP dairesinin merkezi Claude noktası, orada 30'u aşan bir darbe zaten var;\nTP ve "
                    "FN'de merkez sürücü işareti. p verilmedi.", transform=a.transAxes, fontsize=8, color=IKINCIL,
           va="bottom")
    tum = sorted(v for k in SIRA for v in deger["dog"][k])
    sinir = 12.0 if tum[-1] > 12 else None
    kutu_grafigi(b, deger["dog"], "m", sinir=sinir, b=2)
    if sinir:
        b.set_ylim(top=sinir * 1.04)
    # (eksen dışı nokta kayıt başında, GPS'in ilk kilitlenmesi olabilir; değer hesaba dahil)
    b.set_ylabel("Dairedeki GPS noktalarının ortalama doğruluğu, dogruluk_m (m)", fontsize=9, color=METIN)
    b.set_title("B) GPS konum doğruluğu (telefonun bildirdiği)", fontsize=10.5, color=METIN, loc="left", pad=30)
    b.text(0, 1.02, f"FP − TP: ortanca farkı {sayi(p['fazladan'][0], 2)} m, {p_yazi(p['fazladan'][1])} · FN − TP: "
                    f"{sayi(p['kacirilan'][0], 2)} m, {p_yazi(p['kacirilan'][1])}\nİşaret ve Claude noktası aynı GPS "
                    "izinden konduğu için GPS'in mutlak hatası büyük ölçüde sadeleşir.", transform=b.transAxes,
           fontsize=8, color=IKINCIL, va="bottom")
    fig.suptitle("Grafik 6 · 10 m dairedeki ham GPS noktaları, sınıflara göre", fontsize=12.5, color=METIN,
                 weight="bold", x=0.07, ha="left", y=0.97)
    fig.text(0.07, 0.905, "Daire TP ve FN'de sürücü işaretinin, FP'de Claude noktasının çevresinde; yalnız aynı "
             "geçişin GPS noktaları (10 m daire grafikleriyle aynı kural).", fontsize=8.5,
             color=IKINCIL, va="top")
    fig.text(0.07, 0.02, ALT_YAZI + "\nKeşif: p, ortanca farkının iki yönlü permütasyonu (10000 tekrar, tohum 1); "
             "çoklu karşılaştırma düzeltmesi yok; olaylar bağımsız değil." + (f" Dairesinde GPS noktası olmayan "
                                                                             f"{bos} olay dışarıda." if bos else ""),
             fontsize=7.6, color=IKINCIL)
    yol = os.path.join(cikti, "hoca_6_daire_gps.png")
    fig.savefig(yol, dpi=200)
    plt.close(fig)
    return yol, dict(bos=bos, p=p, ort={k: statistics.median(deger["dog"][k]) for k in SIRA},
                     tepe={k: statistics.median(deger["tepe"][k]) for k in SIRA})


# ------------------------------------------------------------------------------------------------ grafik 7-9

BES_KESIT = ["K17", "K21", "K24", "K28", "K29"]
CERCEVE_M = 12.0  # 10 m daireye yakınlaştırılmış (kullanıcı, 19 Aralık)
NEDEN_SIRASI = ["A", "B", "C1", "C2", "C3"]


def ortanca_alt(liste, anahtar):
    s = sorted(liste, key=anahtar)
    return s[(len(s) - 1) // 2]


def ornek_sec(olay, yon):
    """Yakın plan örnekleri (kurallar 19 Aralık'ta kullanıcıyla kararlaştırıldı): beş kesitin gidiş geçişleri.
    TP (12 → 5): çift mesafesine göre sıralı, indeks floor((n − 1)·q + 0,5), q = 0 / 0,25 / 0,5 / 0,75 / 1.
    FN (7 → 5): bulunan her neden sınıfından bir (sınıf içinde tepeye göre alt ortanca), kalan yerler en kalabalık
    sınıfın seçilmemişlerinden sırayla tepe / zemini en küçük ve en büyük olan.
    FP (4 + 1): gidişteki dördü; beşinci bütün veriden, seçilenlerde bulunmayan ilk neden sınıfından (tepeye göre alt
    ortanca). Eşitlik bozucu: (değer, kayit_no, t_olay)."""
    def gidis(o):
        return o["neden"]["kesit"] in BES_KESIT and yon[o["neden"]["kayit_no"]] == "gidis"
    anah = lambda o, a: (o["neden"][a] if a != "mesafe" else o["mesafe"], o["neden"]["kayit_no"],  # noqa: E731
                         o["neden"]["t_olay"])
    tp = sorted((o for o in olay if o["sinif"] == "dogru" and gidis(o)), key=lambda o: anah(o, "mesafe"))
    n = len(tp)
    tp_sec = [tp[int((n - 1) * q + 0.5)] for q in (0, 0.25, 0.5, 0.75, 1)]

    fn = [o for o in olay if o["sinif"] == "kacirilan" and gidis(o)]
    fn_sec = []
    for s in NEDEN_SIRASI:
        sinif = [o for o in fn if o["neden"]["sinif"] == s]
        if sinif:
            fn_sec.append(ortanca_alt(sinif, lambda o: anah(o, "tepe")))
    en_kalabalik = max(NEDEN_SIRASI, key=lambda s: sum(o["neden"]["sinif"] == s for o in fn))
    kalan = sorted((o for o in fn if o["neden"]["sinif"] == en_kalabalik and o not in fn_sec),
                   key=lambda o: anah(o, "oran"))
    uc = True
    while len(fn_sec) < 5 and kalan:
        fn_sec.append(kalan.pop(0 if uc else -1))
        uc = not uc

    fp_sec = sorted((o for o in olay if o["sinif"] == "fazladan" and gidis(o)), key=lambda o: anah(o, "t_olay"))
    eksik = [s for s in NEDEN_SIRASI if s not in {o["neden"]["sinif"] for o in fp_sec}]
    for s in eksik:
        if len(fp_sec) >= 5:
            break
        sinif = [o for o in olay if o["sinif"] == "fazladan" and o["neden"]["sinif"] == s]
        if sinif:
            fp_sec.append(ortanca_alt(sinif, lambda o: anah(o, "tepe")))
    return tp_sec, fn_sec, fp_sec


def yerel(m, p):
    """m merkezli yerel düzlem (m): doğu, kuzey."""
    R = 6371008.8
    x = math.radians(p["boylam"] - m["boylam"]) * R * math.cos(math.radians(m["enlem"]))
    y = math.radians(p["enlem"] - m["enlem"]) * R
    return x, y


def yakin_plan(ax, o, harf, gps, I, C, s):
    m = merkez(o)
    k = m["kayit_no"]
    L = CERCEVE_M
    sinif_i = {id(I[i]): "dogru" for i, _, _ in s["ciftler"]} | {id(I[i]): "kacirilan" for i in s["kacirilan_i"]}
    sinif_c = {id(C[c]): "dogru" for _, c, _ in s["ciftler"]} | {id(C[c]): "fazladan" for c in s["fazladan_c"]}
    # daire
    ax.add_patch(Circle((0, 0), YARICAP_M, facecolor=RENK[o["sinif"]], alpha=0.06, edgecolor="none", zorder=0))
    ax.add_patch(Circle((0, 0), YARICAP_M, facecolor="none", edgecolor=RENK[o["sinif"]], linestyle=(0, (4, 3)),
                        linewidth=1, zorder=1))
    # GPS izi, yön okları, dikey_tepe değerleri
    iz = [(yerel(m, p), p) for p in gps[k]]
    xs = [q[0][0] for q in iz]
    ys = [q[0][1] for q in iz]
    ax.plot(xs, ys, color="#8a96a3", linewidth=1.3, zorder=2)
    for (p1, _), (p2, _) in zip(iz, iz[1:]):
        mx, my = (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2
        if abs(mx) < L and abs(my) < L and math.dist(p1, p2) > 1.5:
            dx, dy = (p2[0] - p1[0]) / math.dist(p1, p2), (p2[1] - p1[1]) / math.dist(p1, p2)
            ax.annotate("", xy=(mx + 0.6 * dx, my + 0.6 * dy), xytext=(mx - 0.6 * dx, my - 0.6 * dy),
                        arrowprops=dict(arrowstyle="-|>", color="#5b6773", linewidth=1, mutation_scale=9), zorder=2)
    son = None  # yavaş / duran sürüşte üst üste binen yazılar: son yazılan noktadan 2,5 m'den yakınsa (< 30) yazılmaz
    for j, ((x, y), p) in enumerate(iz):
        if abs(x) > L or abs(y) > L or p["dikey_tepe"] is None:
            continue
        ax.scatter(x, y, s=12, color="#3d4752", zorder=3)
        if son is not None and math.dist(son, (x, y)) < 2.5 and p["dikey_tepe"] < 30:
            continue
        son = (x, y)
        a_ = iz[max(j - 1, 0)][0]
        b_ = iz[min(j + 1, len(iz) - 1)][0]
        dx, dy = b_[0] - a_[0], b_[1] - a_[1]
        u = math.hypot(dx, dy) or 1.0
        nx, ny = dy / u, -dx / u  # izin sağı
        v = p["dikey_tepe"]
        # yazı çerçeveden taşacaksa izin öbür yanına yazılır (yazı ~3 m geniş)
        lx, ly = x + 2.2 * nx, y + 2.2 * ny
        if abs(lx) > L - 1.6 or abs(ly) > L - 0.6:
            lx, ly = x - 2.2 * nx, y - 2.2 * ny
        if abs(lx) > L - 1.6 or abs(ly) > L - 0.6:
            continue
        ax.text(lx, ly, f"{v:.0f} m/s²", fontsize=7.6, ha="center", va="center",
                color=METIN if v >= 30 else IKINCIL, weight="bold" if v >= 30 else "normal", zorder=4, clip_on=True)
    # aynı geçişin işaretleri ve Claude noktaları
    for c, cb in enumerate(C):
        if cb["kayit_no"] != k:
            continue
        x, y = yerel(m, cb)
        if abs(x) > L or abs(y) > L:
            continue
        kk = sinif_c[id(cb)]
        ben = cb is o["claude"]
        ax.scatter(x, y, marker="*", s=300 if ben else 170, zorder=7,  # yıldız üstte: üçgenle çakışınca ikisi de görünsün
                   color=YESIL_YILDIZ if kk == "dogru" else "white", edgecolor=METIN if kk == "dogru" else KIRMIZI,
                   linewidth=0.6 if kk == "dogru" else 1.6)
    for i, ib in enumerate(I):
        if ib["kayit_no"] != k:
            continue
        x, y = yerel(m, ib)
        if abs(x) > L or abs(y) > L:
            continue
        kk = sinif_i[id(ib)]
        ben = ib is o["isaret"]
        ax.scatter(x, y, marker="^", s=170 if ben else 100, zorder=6,
                   color=YESIL_ISARET if kk == "dogru" else "white", edgecolor=METIN if kk == "dogru" else TURUNCU,
                   linewidth=0.6 if kk == "dogru" else 1.6)
    for i, c, d in s["ciftler"]:
        if I[i]["kayit_no"] != k:
            continue
        (x1, y1), (x2, y2) = yerel(m, I[i]), yerel(m, C[c])
        if max(abs(x1), abs(y1), abs(x2), abs(y2)) <= L:
            ax.plot([x1, x2], [y1, y2], color=YESIL, linewidth=1.6, zorder=5)
            if I[i] is o["isaret"]:
                ax.text((x1 + x2) / 2 + 0.8, (y1 + y2) / 2 + 0.8, f"{sayi(d, 2)} m", fontsize=7.5, color=METIN,
                        zorder=7, bbox=dict(facecolor="white", edgecolor="none", pad=0.6))
    # çerçeve dışındaki en yakın karşılık: kenarda kısa ok, uzaklık alt başlıkta (yazı haritayı örtmesin)
    disarida = ""
    if o["sinif"] != "dogru":
        diger = C if o["sinif"] == "kacirilan" else I
        aday = [(mesafe_m(m["enlem"], m["boylam"], q["enlem"], q["boylam"]), q) for q in diger if q["kayit_no"] == k]
        ne = "Claude noktası" if o["sinif"] == "kacirilan" else "işaret"
        if not aday:
            disarida = f"bu geçişte hiç {ne} yok"
        else:
            d, q = min(aday, key=lambda t: t[0])
            x, y = yerel(m, q)
            if max(abs(x), abs(y)) > L:
                u = math.hypot(x, y)
                ux, uy = x / u, y / u
                sc = (L - 0.3) / max(abs(ux), abs(uy))
                ax.annotate("", xy=(ux * sc, uy * sc), xytext=(ux * (sc - 2.4), uy * (sc - 2.4)),
                            arrowprops=dict(arrowstyle="-|>", color=METIN, linewidth=1.6, mutation_scale=14), zorder=8)
                disarida = f"en yakın {ne} {sayi(d, 0)} m ötede (kenardaki ok yönünde)"
    ax.set_xlim(-L, L)
    ax.set_ylim(-L, L)
    ax.set_aspect("equal")
    ax.set_xticks(range(-10, 11, 5), [f"{v:+d}".replace("-", "−").replace("+0", "0") for v in range(-10, 11, 5)])
    ax.set_yticks(range(-10, 11, 5), [f"{v:+d}".replace("-", "−").replace("+0", "0") for v in range(-10, 11, 5)])
    ax.set_xlabel("Doğu (+) / batı (−) yönünde uzaklık (m)", fontsize=8.5, color=METIN)
    ax.set_ylabel("Kuzey (+) / güney (−) yönünde uzaklık (m)", fontsize=8.5, color=METIN)
    eksen_sade(ax, izgara="both")
    n = o["neden"]
    satir1 = f"{harf}) {n['kesit']} gidiş · {n['kayit_no']} · {sayi(m['t_s'], 1)} sn"
    if o["sinif"] == "dogru":
        satir2 = (f"çift {sayi(o['mesafe'], 2)} m · basış − darbe {isaretli(o['isaret']['t_s'] - o['claude']['t_s'])} sn"
                  f"\nhız {sayi(n['hiz'], 0)} km/h · tepe {sayi(n['tepe'], 0)} m/s² · tepe / zemin {sayi(n['oran'], 1)}")
    elif n["sinif"] == "A":
        if o["sinif"] == "fazladan":  # aynı darbeye basılmış, eşleşmemiş işaret (neden incelemesinin penceresi)
            es = [a_ for a_ in I if a_["kayit_no"] == k and -1.0 <= a_["t_s"] - m["t_s"] <= 5.0]
            dt = min((a_["t_s"] - m["t_s"] for a_ in es), key=abs)
        else:
            es = [c_ for c_ in C if c_["kayit_no"] == k and -1.0 <= m["t_s"] - c_["t_s"] <= 5.0]
            dt = min((m["t_s"] - c_["t_s"] for c_ in es), key=abs)
        satir2 = (NEDEN_KISA[o["sinif"]][n["sinif"]] + f"\nsürücü {sayi(dt, 1)} sn geç bastı, işaret "
                  f"{sayi(n['ilgili_m'], 1)} m ötede · hız {sayi(n['hiz'], 0)} km/h · tepe {sayi(n['tepe'], 0)} m/s²")
    else:
        satir2 = (NEDEN_KISA[o["sinif"]][n["sinif"]] + f"\nhız {sayi(n['hiz'], 0)} km/h · tepe {sayi(n['tepe'], 0)}"
                  f" m/s² · tepe / zemin {sayi(n['oran'], 1)}")
    if disarida:
        satir2 += "\n" + disarida
    ax.set_title(satir1, fontsize=10.5, color=METIN, loc="left", pad=52)
    ax.text(0, 1.015, satir2, transform=ax.transAxes, fontsize=8.6, color=IKINCIL, va="bottom")


def yakin_planlar(sinif, secim, gps, I, C, s, no, cikti, olay):
    fig, eks = plt.subplots(2, 3, figsize=(19, 13))  # yatay sayfa (kullanıcı, 19 Aralık)
    fig.subplots_adjust(left=0.05, right=0.985, top=0.84, bottom=0.07, wspace=0.22, hspace=0.42)
    for ax, o, harf in zip(eks.flat, secim, "ABCDE"):
        yakin_plan(ax, o, harf, gps, I, C, s)
    lej = eks.flat[5]
    lej.axis("off")
    ogeler = [Line2D([], [], marker="^", linestyle="none", markersize=11, color=YESIL_ISARET, markeredgecolor=METIN,
                     label="Sürücü işareti, eşleşti (TP)"),
              Line2D([], [], marker="*", linestyle="none", markersize=15, color=YESIL_YILDIZ, markeredgecolor=METIN,
                     label="Claude noktası, eşleşti (TP)"),
              Line2D([], [], color=YESIL, linewidth=1.6, label="Eşleşen çift"),
              Line2D([], [], marker="^", linestyle="none", markersize=10, color="white", markeredgecolor=TURUNCU,
                     markeredgewidth=1.6, label="Sürücü işareti, eşleşmedi (FN)"),
              Line2D([], [], marker="*", linestyle="none", markersize=13, color="white", markeredgecolor=KIRMIZI,
                     markeredgewidth=1.6, label="Claude noktası, eşleşmedi (FP)"),
              Line2D([], [], color="#8a96a3", linewidth=1.3, marker="o", markersize=4, markerfacecolor="#3d4752",
                     markeredgecolor="#3d4752", label="Aynı geçişin GPS izi (ok: gidiş yönü);\nyazı: o GPS noktasındaki "
                     "en büyük\ndikey sarsıntı (30 m/s² ve üstü koyu)"),
              Line2D([], [], color=RENK[sinif], linestyle=(0, (4, 3)), label="10 m daire (merkez: " +
                     ("Claude noktası" if sinif == "fazladan" else "sürücü işareti") + ")")]
    lej.legend(handles=ogeler, loc="upper left", frameon=False, fontsize=10, labelspacing=1.3)
    kural = {
        "dogru": "Seçim: beş kesitin gidişindeki 12 TP çifti mesafeye göre\nsıralandı; en küçük, %25, ortanca, %75 ve "
                 "en büyük.",
        "kacirilan": "Seçim: beş kesitin gidişindeki 7 FN'den, bulunan her neden\nsınıfından bir (tepeye göre ortanca), "
                     "kalan ikisi en kalabalık\nsınıfın (C2) tepe / zemini en küçük ve en büyük olanı.",
        "fazladan": "Seçim: beş kesitin gidişindeki 4 FP'nin hepsi; beşincisi\nbütün veriden, bu dördünde olmayan A "
                    "sınıfından (A: 37 FP'nin 3'ü;\ntepeye göre ortanca). 10 m eşiği sonuçlar görülmeden seçildi, "
                    "değişmez.",
    }[sinif]
    lej.text(0, 0.2, kural + "\nÖrnekler kuralla seçildi; temsilî örneklem değil, keşif.", transform=lej.transAxes,
             fontsize=9, color=IKINCIL, va="top")
    toplam = sum(x["sinif"] == sinif for x in olay)
    baslik = {"dogru": f"Grafik 7 · Doğru (TP) örnekleri: {toplam} TP'den 5 yakın plan",
              "kacirilan": f"Grafik 9 · Kaçırılan (FN) örnekleri: {toplam} FN'den 5 yakın plan",
              "fazladan": f"Grafik 8 · Fazladan (FP) örnekleri: {toplam} FP'den 5 yakın plan"}[sinif]
    fig.suptitle(baslik, fontsize=15, color=METIN, weight="bold", x=0.05, ha="left", y=0.975)
    fig.text(0.05, 0.945, "Kesitler K17, K21, K24, K28, K29 (sonuçlara bakmadan kuralla seçildi), yalnız gidiş geçişleri. "
             f"Her harita olayın çevresindeki ±{CERCEVE_M:.0f} m'yi gösterir; kuzey yukarıda, 0 noktası 10 m dairenin "
             "merkezi.", fontsize=10, color=IKINCIL, va="top")
    fig.text(0.05, 0.012, ALT_YAZI, fontsize=8.5, color=IKINCIL)
    ad = {"dogru": "7_yakin_plan_tp", "fazladan": "8_yakin_plan_fp", "kacirilan": "9_yakin_plan_fn"}[sinif]
    yol = os.path.join(cikti, f"hoca_{ad}.png")
    fig.savefig(yol, dpi=200)
    plt.close(fig)
    csv_yaz(os.path.join(cikti, f"hoca_{ad}.csv"),
            ["panel", "sinif", "neden_sinifi", "kesit", "kayit_no", "merkez_t_s", "mesafe_m", "tepe", "tepe_zemin",
             "hiz_kmh"],
            [[h, o["sinif"], o["neden"]["sinif"], o["neden"]["kesit"], o["neden"]["kayit_no"], merkez(o)["t_s"],
              "" if o["mesafe"] is None else f"{o['mesafe']:.3f}", o["neden"]["tepe"], o["neden"]["oran"],
              o["neden"]["hiz"]] for h, o in zip("ABCDE", secim)])
    return yol


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("klasor", nargs="?", default=os.path.join(ks.KOK, "veri", "test"))
    ap.add_argument("--grafik", nargs="+", type=int, default=list(range(1, 10)))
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
    if any(g >= 3 for g in a.grafik):
        olay, s = olaylar(I, C)
    if 3 in a.grafik:
        print(*grafik_3(olay, cikti))
    if 4 in a.grafik:
        print(*grafik_4(olay, cikti))
    if 5 in a.grafik:
        print(*grafik_5(I, C, s, cikti))
    if any(g >= 6 for g in a.grafik):
        gps, yon = gps_oku(gunler)
    if 6 in a.grafik:
        print(*grafik_6(olay, gps, cikti))
    if any(g >= 7 for g in a.grafik):
        tp, fn, fp = ornek_sec(olay, yon)
        for no, sinif, secim in ((7, "dogru", tp), (8, "fazladan", fp), (9, "kacirilan", fn)):
            if no in a.grafik:
                print(yakin_planlar(sinif, secim, gps, I, C, s, no, cikti, olay))
                for o in secim:
                    print("   ", o["neden"]["sinif"], o["neden"]["kesit"], o["neden"]["kayit_no"], merkez(o)["t_s"],
                          o["mesafe"], o["neden"]["tepe"], o["neden"]["oran"])


if __name__ == "__main__":
    main()
