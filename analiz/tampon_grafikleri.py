"""10 m daire içindeki GPS noktalarının dikey tepe ivmesi: doğru, kaçırılan ve fazladan için ayrı grafik.

Hocanın isteği (18 Aralık 2026, kullanıcıyla netleştirildi). Test gecesi, 10 m eşiği; gruplar `karsilastir.py`'nin
10 m sonucundan (`*_karsilastirma.gpkg`):
  - doğru: eşleşen sürücü işaretleri; daire işaretin çevresinde,
  - kaçırılan: eşleşmeyen sürücü işaretleri; daire işaretin çevresinde,
  - fazladan: eşleşmeyen Claude noktaları; daire Claude noktasının çevresinde.
Kodda "olay" = dairenin merkezi (bir işaret ya da Claude noktası). Dairede yalnız olayın kendi geçişinin (`kayit_no`)
GPS noktaları kullanılır; mesafe `ortak.mesafe_m` (programla aynı).

Yatay eksen: GPS noktası sırası. 0 = olay anından (işaret ya da Claude noktası) sonraki ilk GPS noktası; öncekiler -1, -2,
sonrakiler +1, +2. Her GPS noktasının `dikey_tepe` değeri, önceki GPS noktasından o noktaya kadarki sürenin (~1 sn) en
büyük dikey sarsıntısıdır; olay anındaki sarsıntı bu yüzden 0 noktasında görünür.
Dikey eksen: `dikey_tepe` (m/s²). Her olayın noktaları ince çizgiyle birleşir; her sıra numarasında kutu grafiği.
Üstte: dairenin içindeki sürücü işaretleri (üst kenarda, yalnız yeri) ve Claude noktaları (kendi tepe ivmesinde).
Kesikli çizgi: algoritmanın darbe eşiği (30 m/s²). Üç grafik aynı eksen aralığıyla çizilir.

Kullanım: python3 analiz/tampon_grafikleri.py [veri/test] [--cikti veri/test/grafikler] [--grup dogru kacirilan fazladan]
          [--kesit K17 K21 K24 K28 K29 --yon gidis]  (yalnız bu kesitlerin o yöndeki geçişleri; eksenler yine bütün
          test verisinden, renk = kesit, sıra kesit_profil.py ile aynı)
          [--sade]  (sade biçim, kullanıcının isteği 18 Aralık: sürücü üçgenleri, kutu / bıyık, tek tek dairelerin
          çizgi ve noktaları yok; her sırada sıfırdan ortancaya saydam yeşil çubuk; 0'ın üstünde "Sürücü bu saniyede
          bastı" (fazladanda "Claude noktası bu saniyede"); yalnız dairenin kendi Claude noktası, turuncu yıldız (doğruda
          işaretle eşleşen, fazladanda dairenin merkezi, kaçırılanda yok); dosya adı ..._sade.png)
          [--karsilastirma]  (üç grubun sıra başına ortancası tek grafikte, üç çizgi; tampon_10m_karsilastirma.png +
          tampon_10m_karsilastirma_ortanca.csv)  [--karsilastirma --hizali]  (aynısı, ama her daire kendi olay noktasına
          göre kaydırılır: doğru / fazladanda dairenin Claude noktasının içinde olduğu GPS noktası, kaçırılanda basış
          saniyesi ile öncekinin daha serti; 0'da yalnız olay noktaları; ..._karsilastirma_hizali.png + _ortanca.csv)
Gerekir: matplotlib (algoritma/ yalnız standart kütüphane kullanır; bu betik yalnız çizim içindir).
"""

import argparse
import bisect
import csv
import glob
import math
import os
import random
import statistics
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "algoritma"))
from ortak import ac, mesafe_m, nokta_oku, satirlar  # noqa: E402
from okuma import claude_oku, insan_oku  # noqa: E402

YARICAP_M = 10.0
ESIK_M = 10.0
DARBE_ESIGI = 30.0  # tespit.PARAMETRELER["tepe_ms2"]
UZUN_ARALIK_S = 2.0  # önceki GPS noktasından bu kadar uzunsa değer daha uzun bir süreyi özetler

# grup: (başlık, dairenin merkezi, sıfırın tanımı, sayı birimi, mavi çizginin açıklaması)
GRUPLAR = {
    "dogru": ("Doğru eşleşen işaretler", "sürücü işaretinin", "işaretten", "işaret",
              "Bir işaretin dairesindeki GPS noktaları"),
    "kacirilan": ("Kaçırılan işaretler", "sürücü işaretinin", "işaretten", "işaret",
                  "Bir işaretin dairesindeki GPS noktaları"),
    "fazladan": ("Fazladan Claude noktaları", "Claude noktasının", "Claude noktasından", "Claude noktası",
                 "Bir Claude noktasının dairesindeki GPS noktaları"),
}

# Renkler: dataviz başvuru paletinin ilk üç kategorik yuvası (ışık modu) + metin mürekkepleri
MAVI, TURUNCU, CAMGOBEGI = "#257de0", "#f47230", "#00b894"
KESIT_RENKLERI = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac"]  # kesit_profil.py ile aynı sıra
YON_ADI = {"gidis": "gidiş", "donus": "dönüş"}
METIN, IKINCIL, IZGARA = "#191919", "#666666", "#e6e6e6"
YESIL_KOYU = "#0b8a6c"  # (eski sade biçimin ortanca çizgisi)
# Sade biçimde sınıf renkleri, hoca grafikleriyle aynı (kullanıcı 19 Aralık: "renkleri uyumla"): doğru (TP) yeşil,
# kaçırılan (FN) turuncu, fazladan (FP) kırmızı; Okabe-Ito tonları (analiz/hoca_grafikleri.py)
SINIF_RENK = {"dogru": "#009E73", "kacirilan": "#E69F00", "fazladan": "#D55E00"}
YILDIZ = {"dogru": dict(color="#009E73", edgecolor=METIN, linewidth=0.6),
          "fazladan": dict(color="white", edgecolor="#D55E00", linewidth=1.4)}
# Sade biçimde 0 noktasının üstündeki yazı: 0 noktasının değeri olayın olduğu saniyeyi özetler
SIFIR_YAZISI = {"dogru": "Sürücü bu saniyede bastı", "kacirilan": "Sürücü bu saniyede bastı",
                "fazladan": "Claude noktası bu saniyede"}


def oku(klasor):
    """Gün klasörlerinden GPS noktaları, işaretler, Claude noktaları ve 10 m grupları."""
    gps, isaretler, noktalar, olaylar, yon = {}, [], [], [], {}
    for gun in sorted(glob.glob(os.path.join(klasor, "2*"))):
        on = os.path.join(gun, "mikromobilite_" + os.path.basename(gun))
        if not os.path.exists(on + "_karsilastirma.gpkg"):
            continue
        db = ac(on + "_ham.gpkg")
        yon.update({r["kayit_no"]: r["yon"] for r in satirlar(db, "kayitlar", ["kayit_no", "yon"])})
        for r in satirlar(db, "gps_noktalari", ["geom", "kayit_no", "t_s", "dikey_tepe"], siralama="kayit_no, t_s, fid"):
            enlem, boylam = nokta_oku(r["geom"])
            gps.setdefault(r["kayit_no"], []).append({"t": r["t_s"], "enlem": enlem, "boylam": boylam,
                                                      "dikey_tepe": r["dikey_tepe"]})
        db.close()
        isr, _ = insan_oku(on + "_insan.gpkg")
        cl, _ = claude_oku(on + "_claude.gpkg")
        isaretler += isr
        noktalar += cl
        db = ac(on + "_karsilastirma.gpkg")
        eslesen = {(r["kayit_no"], round(r["insan_t_s"], 3)): round(r["claude_t_s"], 3) for r in
                   satirlar(db, "eslesmeler", ["kayit_no", "insan_t_s", "claude_t_s", "esik_m"])
                   if r["esik_m"] == ESIK_M}
        eslesmeyen = [(r["taraf"], r["kayit_no"], round(r["t_s"], 3)) for r in
                      satirlar(db, "eslesmeyenler", ["taraf", "kayit_no", "t_s", "esik_m"]) if r["esik_m"] == ESIK_M]
        db.close()
        for a in isr:
            if a["enlem"] is None:
                continue
            k = (a["kayit_no"], round(a["t_s"], 3))
            if k in eslesen:
                olaylar.append(dict(a, sinif="dogru", es_claude_t=eslesen[k]))
            elif ("insan", *k) in eslesmeyen:
                olaylar.append(dict(a, sinif="kacirilan"))
        for b in cl:
            if ("claude", b["kayit_no"], round(b["t_s"], 3)) in eslesmeyen:
                olaylar.append(dict(b, sinif="fazladan", es_claude_t=round(b["t_s"], 3)))  # yıldızı kendisi
    return gps, isaretler, noktalar, olaylar, yon


def sira_konumu(zamanlar, k0, t):
    """t anının GPS sırası eksenindeki yeri (iki GPS noktası arasında doğrusal)."""
    j = bisect.bisect_right(zamanlar, t)
    if j == 0:
        return -k0 - 0.5
    if j == len(zamanlar):
        return (len(zamanlar) - 1 - k0) + 0.5
    return (j - 1 - k0) + (t - zamanlar[j - 1]) / (zamanlar[j] - zamanlar[j - 1])


def daire(olay, gps, isaretler, noktalar):
    """Bir olayın dairesi: GPS noktaları [(sıra, dikey_tepe, mesafe, uzun_aralik)], sürücü işaretleri ve Claude
    noktaları [(sıra konumu, tepe, dairenin kendi Claude noktası mı)]. Kendi Claude noktası: doğruda işaretle eşleşen,
    fazladanda dairenin merkezi; kaçırılanda yok."""
    iz = gps[olay["kayit_no"]]
    zamanlar = [g["t"] for g in iz]
    k0 = bisect.bisect_right(zamanlar, olay["t_s"])  # olay anından sonraki ilk GPS noktası
    noktalar_ = []
    for i, g in enumerate(iz):
        d = mesafe_m(olay["enlem"], olay["boylam"], g["enlem"], g["boylam"])
        if d <= YARICAP_M and g["dikey_tepe"] is not None:
            aralik = g["t"] - (iz[i - 1]["t"] if i > 0 else 0.0)
            noktalar_.append((i - k0, g["dikey_tepe"], d, aralik > UZUN_ARALIK_S))
    ic = lambda p: p["kayit_no"] == olay["kayit_no"] and \
        mesafe_m(olay["enlem"], olay["boylam"], p["enlem"], p["boylam"]) <= YARICAP_M  # noqa: E731
    surucu = [sira_konumu(zamanlar, k0, a["t_s"]) for a in isaretler if a["enlem"] is not None and ic(a)]
    claude = [(sira_konumu(zamanlar, k0, b["t_s"]), b["tepe_ms2"], round(b["t_s"], 3) == olay.get("es_claude_t"))
              for b in noktalar if ic(b)]
    return noktalar_, surucu, claude


def ciz(sinif, kayitlar, xlim, ylim, yol, renkler=None, kapsam=None, sade=False):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D
    from matplotlib.patches import Patch

    baslik, merkez, sifir, birim, cizgi_adi = GRUPLAR[sinif]
    if sade:  # kullanıcının isteği (19 Aralık): sınıfın kısaltması da yazsın
        baslik += {"dogru": " (TP)", "kacirilan": " (FN)", "fazladan": " (FP)"}[sinif]
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.edgecolor": IKINCIL,
                         "axes.labelcolor": METIN, "xtick.color": IKINCIL, "ytick.color": IKINCIL})
    fig, ax = plt.subplots(figsize=(8.0, 5.2), dpi=300)
    rng = random.Random(1)
    sira_degerleri = {}
    uzun = 0
    for nk, _, _, kes in kayitlar:
        renk = renkler[kes] if renkler else MAVI
        xs, ys = [], []
        for s, v, _, u in sorted(nk):
            x = s + rng.uniform(-0.09, 0.09)
            xs.append(x)
            ys.append(v)
            sira_degerleri.setdefault(s, []).append(v)
            if u and not sade:
                uzun += 1
                ax.scatter([x], [v], s=14, facecolor="white", edgecolor=renk, linewidth=0.8, zorder=3)
        if sade:  # sade biçimde tek tek daireler çizilmez, yalnız sıranın ortancası
            continue
        ax.plot(xs, ys, color=renk, alpha=0.6 if renkler else 0.22, linewidth=1.0 if renkler else 0.7, zorder=2)
        ax.scatter(xs, ys, s=10 if renkler else 7, color=renk, alpha=0.8 if renkler else 0.55, linewidth=0, zorder=3)
    konum = sorted(s for s, v in sira_degerleri.items() if len(v) >= 3)
    if konum and sade:
        # Sade biçim: her sırada sıfırdan ortancaya saydam yeşil çubuk (kutu ve bıyık yok)
        for s in konum:
            med = statistics.median(sira_degerleri[s])
            ax.bar(s, med, width=0.6, color=SINIF_RENK[sinif], alpha=0.32, linewidth=0, zorder=1)
            ax.plot([s - 0.3, s + 0.3], [med, med], color=SINIF_RENK[sinif], linewidth=1.4, zorder=4,
                    solid_capstyle="butt")
    elif konum:
        ax.boxplot([sira_degerleri[s] for s in konum], positions=konum, widths=0.42, showfliers=False,
                   patch_artist=True, zorder=4, manage_ticks=False,
                   boxprops=dict(facecolor="none", edgecolor=METIN, linewidth=1.0),
                   whiskerprops=dict(color=METIN, linewidth=0.9), capprops=dict(color=METIN, linewidth=0.9),
                   medianprops=dict(color=METIN, linewidth=2.0))
    ax.axhline(DARBE_ESIGI, color=IKINCIL, linestyle=(0, (4, 3)), linewidth=1.0, zorder=1)
    ax.text(xlim[0] + 0.1, DARBE_ESIGI + 1.0, "Algoritmanın darbe eşiği (30 m/s²)", ha="left", va="bottom",
            fontsize=7.5, color=IKINCIL)
    ust = ylim[1] + 0.035 * (ylim[1] - ylim[0])  # grafik alanının hemen üstünde
    if sade:
        # Sürücü işaretleri yerine tek işaret: 0 noktası, olayın (basışın) olduğu saniyeyi özetler
        ax.annotate(SIFIR_YAZISI[sinif], xy=(0, ylim[1]), xytext=(0, ylim[1] + 0.065 * (ylim[1] - ylim[0])),
                    ha="center", va="bottom", fontsize=8, color=METIN, weight="bold", annotation_clip=False,
                    arrowprops=dict(arrowstyle="-|>", color=METIN, linewidth=1.0, shrinkA=1, shrinkB=0))
    for _, sur, _, kes in ([] if sade else kayitlar):
        for x in sur:
            ax.scatter([x], [ust], marker="v", s=30 if renkler else 26, color=renkler[kes] if renkler else TURUNCU,
                       edgecolor=METIN if renkler else "white", linewidth=0.5, alpha=0.9 if renkler else 0.85, zorder=5,
                       clip_on=False)
    for _, _, cl, kes in kayitlar:
        for x, y, eslesik in cl:
            if sade:  # yalnız dairenin kendi Claude noktası; haritalardaki gibi TP dolu yeşil, FP içi boş kırmızı yıldız
                if not eslesik:
                    continue
                ax.scatter([x], [y], marker="*", s=90, zorder=6, **YILDIZ[sinif])
                continue
            ax.scatter([x], [y], marker="*", s=80 if renkler else 70, color=renkler[kes] if renkler else CAMGOBEGI,
                       edgecolor=METIN if renkler else "#0b5d4c", linewidth=0.6 if renkler else 0.5, alpha=0.9,
                       zorder=6)
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ticks = list(range(int(xlim[0] + 0.5), int(xlim[1] - 0.5) + 1))
    ax.set_xticks(ticks)
    ax.set_xticklabels([f"{t:+d}".replace("+0", "0").replace("-", "−") + f"\nn={len(sira_degerleri.get(t, []))}"
                        for t in ticks], fontsize=7.5)
    ax.set_yticks(range(0, int(ylim[1]) + 1, 10))
    ax.grid(axis="y", color=IZGARA, linewidth=0.6, zorder=0)
    for k in ("top", "right"):
        ax.spines[k].set_visible(False)
    ax.set_xlabel(f"GPS noktası sırası (0 = {sifir} sonraki ilk GPS noktası; n = o sıradaki nokta sayısı)",
                  fontsize=8.5)
    ax.set_ylabel("Dikey tepe ivme, dikey_tepe (m/s²)", fontsize=8.5)
    nokta_sayisi = sum(len(k[0]) for k in kayitlar)
    fig.text(0.07, 0.965, f"{baslik}{' (' + kapsam + ')' if kapsam else ''}: {len(kayitlar)} {birim}, "
             f"{nokta_sayisi} GPS noktası", fontsize=11.5 if not kapsam else 10.5, color=METIN, weight="bold", ha="left")
    fig.text(0.07, 0.928, f"10 m'lik daire {merkez} çevresinde · yalnız aynı geçişin GPS noktaları · "
             "test gecesi 1-2 Aralık 2026, 10 m eşiği", fontsize=8, color=IKINCIL, ha="left")
    if renkler:
        ogeler = [Line2D([], [], color=r, marker="o", markersize=3, linewidth=1.2, label=k) for k, r in renkler.items()]
        ogeler += [Patch(facecolor="none", edgecolor=METIN, label="Sıradaki dağılım (kutu: çeyrekler, kalın: ortanca)"),
                   Line2D([], [], color=IKINCIL, marker="v", linestyle="none", markersize=6, markeredgecolor=METIN,
                          label="Sürücü işareti (yalnız yeri; renk: kesit)"),
                   Line2D([], [], color=IKINCIL, marker="*", linestyle="none", markersize=9, markeredgecolor=METIN,
                          label="Claude noktası (kendi tepe ivmesi; renk: kesit)"),
                   Line2D([], [], color=IKINCIL, linestyle=(0, (4, 3)), label="Darbe eşiği 30 m/s²")]
    elif sade:
        ogeler = [Patch(facecolor=SINIF_RENK[sinif], alpha=0.32, edgecolor="none",
                        label="O sıradaki GPS noktalarının ortancası (en az 3 nokta olan sıralarda)")]
        if any(e for _, _, cl, _ in kayitlar for *_, e in cl):
            ogeler.append(Line2D([], [], marker="*", linestyle="none", markersize=10,
                                 color=YILDIZ[sinif]["color"], markeredgecolor=YILDIZ[sinif]["edgecolor"],
                                 markeredgewidth=YILDIZ[sinif]["linewidth"], label=("Dairenin merkezindeki Claude noktası" if sinif ==
                                 "fazladan" else "İşaretle eşleşen Claude noktası") + " (kendi tepe ivmesi)"))
        ogeler.append(Line2D([], [], color=IKINCIL, linestyle=(0, (4, 3)), label="Darbe eşiği 30 m/s²"))
    else:
        ogeler = [Line2D([], [], color=MAVI, marker="o", markersize=3, linewidth=0.8, alpha=0.6,
                         label=cizgi_adi),
                  Patch(facecolor="none", edgecolor=METIN, label="Sıradaki dağılım (kutu: çeyrekler, kalın: ortanca)"),
                  Line2D([], [], color=TURUNCU, marker="v", linestyle="none", markersize=6,
                         label="Sürücü işareti (yalnız yeri)"),
                  Line2D([], [], color=CAMGOBEGI, marker="*", linestyle="none", markersize=9,
                         markeredgecolor="#0b5d4c", label="Claude noktası (kendi tepe ivmesi)"),
                  Line2D([], [], color=IKINCIL, linestyle=(0, (4, 3)), label="Darbe eşiği 30 m/s²")]
    ax.legend(handles=ogeler, loc="upper left", bbox_to_anchor=(0.0, -0.16), ncol=2 if sade else 3, frameon=False, fontsize=7.5,
              handlelength=2.2, columnspacing=1.4)
    not_ = ("Her GPS noktasının değeri, önceki GPS noktasından o noktaya kadarki sürenin (~1 sn) en büyük dikey "
            "sarsıntısıdır. İvmeölçer ~78 m/s²'de tavan yapar.")
    if sade and sinif != "fazladan":
        not_ += (" Sürücü darbeden sonra basar (ortanca 0,6 sn); darbe bu yüzden 0 ya da −1 noktasının değerinde "
                 "görünür.")
    elif sade:
        not_ += " Claude noktası darbe anındadır; darbe bu yüzden 0 noktasının değerinde görünür."
    if kapsam:
        not_ += " Eksenler bütün test verisinin grafikleriyle aynı."
    if uzun:
        not_ += f" İçi boş daire ({uzun}): önceki noktadan {UZUN_ARALIK_S:.0f} sn'den uzun süreyi özetleyen nokta."
    fig.text(0.07, 0.018, not_, fontsize=6.8, color=IKINCIL, ha="left", wrap=True)
    fig.subplots_adjust(left=0.07, right=0.98, top=0.83 if sade else 0.86, bottom=0.27)
    fig.savefig(yol, dpi=300, facecolor="white")
    plt.close(fig)


def ortancalar(kayitlar):
    """Her sıra için (sıra, nokta sayısı, ortanca); yalnız en az 3 noktalı sıralar (çubuklarla aynı kural)."""
    deger = {}
    for nk, *_ in kayitlar:
        for s, v, *_ in nk:
            deger.setdefault(s, []).append(v)
    return [(s, len(v), statistics.median(v)) for s, v in sorted(deger.items()) if len(v) >= 3]


def olay_noktasi(sinif, nk, cl):
    """Dairede sarsıntının olduğu GPS noktasının sırası (olay noktası). Doğru ve fazladanda dairenin kendi Claude
    noktasının içinde olduğu GPS noktası (o noktadan sonraki ilk GPS noktası); kaçırılanda Claude noktası olmadığı için
    basış saniyesi (0) ile bir önceki saniyenin (−1) daha serti (eşitlikte −1)."""
    if sinif == "kacirilan":
        d = {s: v for s, v, *_ in nk}
        return -1 if d.get(-1, -1.0) >= d.get(0, -1.0) else 0
    kendi = [x for x, _, e in cl if e]
    assert len(kendi) == 1, "dairenin kendi Claude noktası tek olmalı"
    return math.floor(kendi[0]) + 1


def hizala(sinif, kayitlar):
    """Daireleri olay noktası 0'a gelecek biçimde kaydırır. Döner: kaydırılmış kayıtlar, olay noktası dairenin
    dışında kalan daire sayısı, sıradan (olay noktası olmayan) noktaların değerleri."""
    yeni, disarida, sirada = [], 0, []
    for nk, sur, cl, *kalan in kayitlar:
        e = olay_noktasi(sinif, nk, cl)
        if e not in {s for s, *_ in nk}:
            disarida += 1
        sirada += [v for s, v, *_ in nk if s != e]
        yeni.append(([(s - e, v, d, u) for s, v, d, u in nk], sur, cl, *kalan))
    return yeni, disarida, sirada


# Karşılaştırma grafiği: grup -> (ad, renk, işaret biçimi); renkler dataviz başvuru paletinin ilk üç yuvası, sırayla.
# Biçim ikinci kodlama: doğru daire, kaçırılan üçgen (sürücü işareti), fazladan yıldız (Claude noktası).
KARSILASTIRMA = {"dogru": ("Doğru eşleşen", MAVI, "o"), "kacirilan": ("Kaçırılan", TURUNCU, "^"),
                 "fazladan": ("Fazladan", CAMGOBEGI, "*")}


def ciz_karsilastirma(veri, yol, hizali=False):
    """Üç grubun sıra başına ortancası tek grafikte (çizgi); kullanıcının isteği 18 Aralık. hizali: her daire kendi
    olay noktasına göre kaydırılır (0'da yalnız olay noktaları, yanlarda sıradan GPS noktaları)."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.edgecolor": IKINCIL,
                         "axes.labelcolor": METIN, "xtick.color": IKINCIL, "ytick.color": IKINCIL})
    fig, ax = plt.subplots(figsize=(8.0, 5.2), dpi=300)
    if hizali:
        hz = {g: hizala(g, veri[g]) for g in KARSILASTIRMA}
        dizi = {g: ortancalar(hz[g][0]) for g in KARSILASTIRMA}
        ax.axvspan(-0.35, 0.35, color="#f0f0f0", linewidth=0, zorder=0)  # olay noktası sütunu
    else:
        dizi = {g: ortancalar(veri[g]) for g in KARSILASTIRMA}
    tum_s = [s for d in dizi.values() for s, _, _ in d]
    xlim = (min(tum_s) - 0.6, max(tum_s) + 0.6)
    ylim = (0, 10 * (int(max(m for d in dizi.values() for *_, m in d) // 10) + 2))
    ax.axhline(DARBE_ESIGI, color=IKINCIL, linestyle=(0, (4, 3)), linewidth=1.0, zorder=1)
    ax.text(xlim[0] + 0.1, DARBE_ESIGI + 0.6, "Algoritmanın darbe eşiği (30 m/s²)", ha="left", va="bottom",
            fontsize=7.5, color=IKINCIL)
    for g, (ad, renk, bicim) in KARSILASTIRMA.items():
        xs = [s for s, _, _ in dizi[g]]
        ys = [m for *_, m in dizi[g]]
        sayi = len(veri[g])
        etiket = f"{ad} ({sayi} {'Claude noktası' if g == 'fazladan' else 'işaret'})"
        ax.plot(xs, ys, color=renk, linewidth=2.0, zorder=3, label=etiket, marker=bicim,
                markersize=8 if bicim == "*" else 5.5, markeredgecolor="white", markeredgewidth=0.8)
    ax.annotate("0: olay noktası\n(sarsıntının olduğu GPS noktası)" if hizali else
                "0: sürücünün bastığı saniye\n(fazladanda Claude noktasının saniyesi)", xy=(0, ylim[1]),
                xytext=(0, ylim[1] + 0.085 * (ylim[1] - ylim[0])), ha="center", va="bottom", fontsize=7.5,
                color=METIN, weight="bold", annotation_clip=False,
                arrowprops=dict(arrowstyle="-|>", color=METIN, linewidth=1.0, shrinkA=1, shrinkB=0))
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ticks = list(range(round(xlim[0] + 0.6), round(xlim[1] - 0.6) + 1))
    ax.set_xticks(ticks)
    ax.set_xticklabels([f"{t:+d}".replace("+0", "0").replace("-", "−") for t in ticks], fontsize=7.5)
    ax.set_yticks(range(0, int(ylim[1]) + 1, 10))
    ax.grid(axis="y", color=IZGARA, linewidth=0.6, zorder=0)
    for k in ("top", "right"):
        ax.spines[k].set_visible(False)
    ax.set_xlabel("GPS noktası sırası (0 = olay noktası; −1, +1 … ondan önceki ve sonraki GPS noktaları)" if hizali
                  else "GPS noktası sırası (0 = işaretten ya da Claude noktasından sonraki ilk GPS noktası)", fontsize=8.5)
    ax.set_ylabel("O sıradaki GPS noktalarının ortancası, dikey_tepe (m/s²)", fontsize=8.5)
    fig.text(0.07, 0.965, "Doğru, kaçırılan ve fazladan: olay noktasına göre hizalanmış ortanca sarsıntı" if hizali
             else "Doğru, kaçırılan ve fazladan: 10 m'lik dairelerde sıra başına ortanca sarsıntı",
             fontsize=11.5, color=METIN, weight="bold", ha="left")
    fig.text(0.07, 0.928, "Yalnız aynı geçişin GPS noktaları · test gecesi 1-2 Aralık 2026, 10 m eşiği · "
             "keşif amaçlı, ön kayıtta yok", fontsize=8, color=IKINCIL, ha="left")
    ax.legend(loc="upper left", frameon=False, fontsize=8, handlelength=2.6)
    if hizali:
        sirada = ", ".join(f"{KARSILASTIRMA[g][0].split()[0].lower()} {statistics.median(hz[g][2]):.1f}".replace(".", ",")
                           for g in KARSILASTIRMA)
        disari = "; ".join(f"{KARSILASTIRMA[g][0].split()[0].lower()}da {hz[g][1]} dairede olay noktası 10 m'nin dışında "
                           "kaldı" for g in KARSILASTIRMA if hz[g][1])
        not_ = ("Her daire, sarsıntının olduğu GPS noktası (olay noktası) 0'a gelecek biçimde kaydırıldı. Doğruda eşleşen "
                "Claude noktasının, fazladanda\nClaude noktasının içinde olduğu GPS noktası; kaçırılanda Claude noktası "
                "olmadığı için basış saniyesi ile bir önceki saniyenin daha serti (bu seçim\nkaçırılanın 0 değerini biraz "
                "yukarı çekebilir). 0'da yalnız olay noktaları, yanlarda sıradan GPS noktaları var. Her nokta o sıradaki "
                "GPS noktalarının\nortancası (en az 3 nokta olan sıralarda). Sıradan noktaların ortancası (m/s²): "
                f"{sirada}." + (f"\n{disari[0].upper()}{disari[1:]}." if disari else ""))
        fig.text(0.07, 0.018, not_, fontsize=6.8, color=IKINCIL, ha="left", linespacing=1.35)
    else:
        fig.text(0.07, 0.018, "Her nokta, o gruptaki dairelerin o sıradaki GPS noktalarının ortancasıdır (en az 3 nokta "
                 "olan sıralarda; ayrı grafiklerdeki yeşil\nçubuklarla aynı değerler). Uçlardaki noktalar az daireye "
                 "dayanır (doğruda +4: 3 nokta). Doğru ve kaçırılanda daire sürücü işaretinin, fazladanda\nClaude "
                 "noktasının çevresindedir. Sürücü darbeden ortanca 0,6 sn sonra bastığı için doğru ve kaçırılanda darbe "
                 "0 ya da −1'de, fazladanda\n(Claude noktası darbe anında) 0'da görünür.",
                 fontsize=6.8, color=IKINCIL, ha="left", linespacing=1.35)
    fig.subplots_adjust(left=0.07, right=0.98, top=0.80, bottom=0.235 if hizali else 0.2)
    fig.savefig(yol, dpi=300, facecolor="white")
    plt.close(fig)
    return dizi


def main():
    ap = argparse.ArgumentParser(description="10 m daire içindeki GPS noktalarının dikey tepe ivmesi (üç grup).")
    ap.add_argument("klasor", nargs="?", default="veri/test")
    ap.add_argument("--cikti", default=None, help="varsayılan: <klasör>/grafikler")
    ap.add_argument("--grup", nargs="+", choices=list(GRUPLAR), default=list(GRUPLAR))
    ap.add_argument("--kesit", nargs="+", help="yalnız bu kesitler (en çok 5; renk sırası kesit_profil.py ile aynı)")
    ap.add_argument("--yon", choices=["gidis", "donus"], help="yalnız bu yöndeki geçişler")
    ap.add_argument("--sade", action="store_true",
                    help="sade biçim: üçgen ve kutu yok, sıfırdan ortancaya yeşil çubuk, 0'da işaret (dosya adı _sade)")
    ap.add_argument("--karsilastirma", action="store_true",
                    help="yalnız üç grubun sıra başına ortancasını tek grafikte çiz (tampon_10m_karsilastirma.png + "
                         "_ortanca.csv); bütün kesitler")
    ap.add_argument("--hizali", action="store_true",
                    help="--karsilastirma ile: her daire kendi olay noktasına göre hizalanır (..._hizali.png)")
    a = ap.parse_args()
    if a.hizali and not a.karsilastirma:
        sys.exit("HATA: --hizali yalnız --karsilastirma ile")
    if a.karsilastirma and (a.kesit or a.yon or a.sade):
        sys.exit("HATA: --karsilastirma yalnız tek başına (bütün kesitler)")
    if a.sade and a.kesit:
        sys.exit("HATA: --sade şimdilik yalnız bütün kesitler için (yeşil çubuk kesit renkleriyle karışır)")
    if a.kesit and len(a.kesit) > len(KESIT_RENKLERI):
        sys.exit(f"HATA: en çok {len(KESIT_RENKLERI)} kesit")
    cikti = a.cikti or os.path.join(a.klasor, "grafikler")
    os.makedirs(cikti, exist_ok=True)
    gps, isaretler, noktalar, olaylar, yon = oku(a.klasor)
    veri = {s: [] for s in GRUPLAR}
    satirlar_csv = []
    for n, o in enumerate(sorted(olaylar, key=lambda o: (o["sinif"], o["kayit_no"], o["t_s"])), 1):
        nk, sur, cl = daire(o, gps, isaretler, noktalar)
        veri[o["sinif"]].append((nk, sur, cl, o["kesit"], yon[o["kayit_no"]]))
        for s, v, d, u in sorted(nk):
            satirlar_csv.append([o["sinif"], n, o["kayit_no"], o["kesit"], round(o["t_s"], 3), s, v, round(d, 2),
                                 int(u)])
    # Ortak eksenler (bütün test verisinden; alt kümelerin grafikleri de aynı aralıkla)
    tum_s = [s for v in veri.values() for k in v for s, *_ in k[0]]
    tum_y = [y for v in veri.values() for k in v for y in [p[1] for p in k[0]] + [c[1] for c in k[2]]]
    xlim = (min(tum_s) - 0.6, max(tum_s) + 0.6)
    ylim = (0, 10 * (int(max(tum_y) // 10) + 1))
    renkler, kapsam, ek = None, None, ""
    if a.kesit or a.yon:
        secili = lambda k: (not a.kesit or k[3] in a.kesit) and (not a.yon or k[4] == a.yon)  # noqa: E731
        veri = {s: [k for k in v if secili(k)] for s, v in veri.items()}
        satirlar_csv = [r for r in satirlar_csv if (not a.kesit or r[3] in a.kesit) and
                        (not a.yon or yon[r[2]] == a.yon)]
        if a.kesit:
            renkler = {k: KESIT_RENKLERI[i] for i, k in enumerate(a.kesit)}
        kapsam = (f"{len(a.kesit)} kesit" if a.kesit else "bütün kesitler") + \
            (f", {YON_ADI[a.yon]} geçişleri" if a.yon else "")
        ek = ("_" + "_".join(a.kesit) if a.kesit else "") + ("_" + a.yon if a.yon else "")
    if a.karsilastirma:
        ad = "tampon_10m_karsilastirma" + ("_hizali" if a.hizali else "")
        yol = os.path.join(cikti, ad + ".png")
        dizi = ciz_karsilastirma(veri, yol, a.hizali)
        with open(os.path.join(cikti, ad + "_ortanca.csv"), "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["grup", "sira", "nokta_sayisi", "ortanca_dikey_tepe"])
            w.writerows([g, s, n, round(m, 2)] for g, d in dizi.items() for s, n, m in d)
        print(f"  -> {yol}")
        return
    for sira, s in enumerate(GRUPLAR, 1):
        nok = sum(len(k[0]) for k in veri[s])
        print(f"{s}: {len(veri[s])} daire, {nok} GPS noktası, sürücü işareti {sum(len(k[1]) for k in veri[s])}, "
              f"Claude noktası {sum(len(k[2]) for k in veri[s])}")
        if s in a.grup:
            yol = os.path.join(cikti, f"tampon_10m{ek}_{sira}_{s}{'_sade' if a.sade else ''}.png")
            ciz(s, [k[:4] for k in veri[s]], xlim, ylim, yol, renkler, kapsam, a.sade)
            print(f"  -> {yol}")
    with open(os.path.join(cikti, f"tampon_10m{ek}_veri.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["grup", "daire_no", "kayit_no", "kesit", "merkez_t_s", "sira", "dikey_tepe", "merkeze_mesafe_m",
                    "uzun_aralik"])
        w.writerows(satirlar_csv)
    print(f"eksenler: sıra {xlim[0] + 0.6:.0f}..{xlim[1] - 0.6:.0f}, ivme 0..{ylim[1]}")


if __name__ == "__main__":
    main()
