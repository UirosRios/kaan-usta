"""Seçilen kesitlerin gidiş geçişlerinde GPS noktalarının dikey tepe ivmesi, tek grafikte üst üste.

Hocanın isteği (18 Aralık 2026, kullanıcıyla netleştirildi). Test gecesi, 10 m eşiği.
Kesit seçme kuralı (sonuçlara bakılmadan): iki geçişli kesitler; sürücünün gidiş puanının her değerinden (1-4) en uzun
gidişli kesit, beşincisi kalanların en uzunu → K17, K21, K24, K28, K29. Her kesitte gidiş geçişi.

Yatay eksen: geçişin başından itibaren GPS noktası sırası (ilk nokta 1). Dikey eksen: `dikey_tepe` (m/s²): önceki GPS
noktasından o noktaya kadarki sürenin (~1 sn) en büyük dikey sarsıntısı. Her kesit kendi rengiyle.
Üst şerit: sürücü işaretleri, her kesit kendi satırında (dolu üçgen = doğru eşleşen, içi boş = kaçırılan).
Ana grafik: Claude noktaları kendi tepe ivmesinde (dolu yıldız = doğru eşleşen, içi boş = fazladan). İşaretlerin yatay
yeri zamanlarına göre iki GPS noktası arasına düşer. Kesikli çizgi: algoritmanın darbe eşiği (30 m/s²).
Sınıflar `karsilastir.py`'nin 10 m sonucundan (`*_karsilastirma.gpkg`).

Kullanım: python3 analiz/kesit_profil.py [veri/test] [--kesit K17 K21 K24 K28 K29] [--cikti veri/test/grafikler]
Gerekir: matplotlib.
"""

import argparse
import bisect
import glob
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "algoritma"))
from ortak import ac, satirlar  # noqa: E402
from okuma import claude_oku, insan_oku  # noqa: E402

ESIK_M = 10.0
DARBE_ESIGI = 30.0  # tespit.PARAMETRELER["tepe_ms2"]
KESITLER = ["K17", "K21", "K24", "K28", "K29"]
# dataviz başvuru paletinin ilk beş kategorik yuvası (ışık modu), kesit koduna göre sabit sırayla
RENKLER = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac"]
METIN, IKINCIL, IZGARA = "#191919", "#666666", "#e6e6e6"


def oku(klasor, kesitler):
    """Her kesitin gidiş geçişi: GPS noktaları, sürücü işaretleri ve Claude noktaları (10 m sınıflarıyla), puanlar."""
    sonuc = {}
    for gun in sorted(glob.glob(os.path.join(klasor, "2*"))):
        on = os.path.join(gun, "mikromobilite_" + os.path.basename(gun))
        if not os.path.exists(on + "_karsilastirma.gpkg"):
            continue
        db = ac(on + "_ham.gpkg")
        gecis = {r["kayit_no"]: r for r in satirlar(db, "kayitlar", ["kayit_no", "kesit", "kesit_adi", "yon"])
                 if r["kesit"] in kesitler and r["yon"] == "gidis"}
        gps = {}
        for r in satirlar(db, "gps_noktalari", ["kayit_no", "t_s", "dikey_tepe"], siralama="kayit_no, t_s, fid"):
            if r["kayit_no"] in gecis:
                gps.setdefault(r["kayit_no"], []).append((r["t_s"], r["dikey_tepe"]))
        db.close()
        isaretler, ipuan = insan_oku(on + "_insan.gpkg")
        noktalar, cpuan = claude_oku(on + "_claude.gpkg")
        db = ac(on + "_karsilastirma.gpkg")
        es = [r for r in satirlar(db, "eslesmeler", ["kayit_no", "insan_t_s", "claude_t_s", "esik_m"])
              if r["esik_m"] == ESIK_M]
        db.close()
        es_i = {(r["kayit_no"], round(r["insan_t_s"], 3)) for r in es}
        es_c = {(r["kayit_no"], round(r["claude_t_s"], 3)) for r in es}
        for k, g in gecis.items():
            sonuc[g["kesit"]] = {
                "kayit_no": k, "ad": g["kesit_adi"], "gps": gps[k],
                "isaret": [(a["t_s"], (k, round(a["t_s"], 3)) in es_i) for a in isaretler if a["kayit_no"] == k],
                "claude": [(b["t_s"], b["tepe_ms2"], (k, round(b["t_s"], 3)) in es_c) for b in noktalar
                           if b["kayit_no"] == k],
                "surucu_puan": ipuan[k]["puan"], "claude_puan": cpuan[k]["puan"]}
    eksik = [k for k in kesitler if k not in sonuc]
    if eksik:
        sys.exit(f"HATA: gidiş geçişi bulunamayan kesit: {eksik}")
    return sonuc


def sira(zamanlar, t):
    """t anının GPS sırası eksenindeki yeri (ilk nokta 1; iki nokta arasında doğrusal)."""
    j = bisect.bisect_right(zamanlar, t)
    if j == 0:
        return 0.5
    if j == len(zamanlar):
        return len(zamanlar) + 0.5
    return j + (t - zamanlar[j - 1]) / (zamanlar[j] - zamanlar[j - 1])


def ciz(veri, kesitler, yol):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D

    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.edgecolor": IKINCIL,
                         "axes.labelcolor": METIN, "xtick.color": IKINCIL, "ytick.color": IKINCIL})
    fig, (ust, ax) = plt.subplots(2, 1, figsize=(9.0, 6.4), dpi=300, sharex=True,
                                  gridspec_kw={"height_ratios": [1.0, 5.0], "hspace": 0.04})
    en_uzun = max(len(veri[k]["gps"]) for k in kesitler)
    tum_y = [v for k in kesitler for _, v in veri[k]["gps"] if v is not None] + \
            [c[1] for k in kesitler for c in veri[k]["claude"]]
    ytepe = 10 * (int(max(tum_y) // 10) + 1)
    for n, k in enumerate(kesitler):
        d, renk = veri[k], RENKLER[n]
        zaman = [t for t, _ in d["gps"]]
        xs = [i + 1 for i, (_, v) in enumerate(d["gps"]) if v is not None]
        ys = [v for _, v in d["gps"] if v is not None]
        ax.plot(xs, ys, color=renk, linewidth=1.3, alpha=0.9, zorder=3)
        ax.scatter(xs, ys, s=8, color=renk, linewidth=0, zorder=3)
        for t, tepe, dogru in d["claude"]:
            ax.scatter([sira(zaman, t)], [tepe], marker="*", s=95, zorder=6, linewidth=0.9,
                       facecolor=renk if dogru else "white", edgecolor=METIN if dogru else renk)
        satir = len(kesitler) - n
        for t, dogru in d["isaret"]:
            ust.scatter([sira(zaman, t)], [satir], marker="v", s=40, zorder=4, linewidth=1.0,
                        facecolor=renk if dogru else "white", edgecolor=renk if not dogru else METIN)
    ax.axhline(DARBE_ESIGI, color=IKINCIL, linestyle=(0, (4, 3)), linewidth=1.0, zorder=1)
    ax.set_xlim(0, en_uzun + 1)
    ax.set_ylim(0, ytepe)
    ax.set_yticks(range(0, ytepe + 1, 10))
    ax.set_xticks([1] + list(range(5, en_uzun + 1, 5)))
    ax.grid(axis="y", color=IZGARA, linewidth=0.6, zorder=0)
    for k in ("top", "right"):
        ax.spines[k].set_visible(False)
    ax.set_xlabel("GPS noktası sırası (geçişin başından itibaren; ilk nokta 1)", fontsize=8.5)
    ax.set_ylabel("Dikey tepe ivme, dikey_tepe (m/s²)", fontsize=8.5)
    ust.set_ylim(0.4, len(kesitler) + 0.6)
    ust.set_yticks(range(1, len(kesitler) + 1))
    ust.set_yticklabels(list(reversed(kesitler)), fontsize=7.5)
    ust.set_title("Sürücü işaretleri (her kesit kendi satırında)", fontsize=8, color=METIN, loc="left", pad=3)
    for k in ("top", "right", "bottom"):
        ust.spines[k].set_visible(False)
    ust.tick_params(axis="x", length=0)
    ust.grid(axis="y", color=IZGARA, linewidth=0.6, zorder=0)
    fig.text(0.08, 0.968, "Beş kesit boyunca GPS noktalarının dikey tepe ivmesi (gidiş geçişleri)", fontsize=11.5,
             color=METIN, weight="bold", ha="left")
    fig.text(0.08, 0.940, "Test gecesi 1-2 Aralık 2026 · 10 m eşiği · kesitler sonuçlara bakılmadan kuralla seçildi "
             "(her sürücü puanının en uzun kesiti + kalanların en uzunu)", fontsize=7.8, color=IKINCIL, ha="left")
    kesit_ogeleri = [Line2D([], [], color=RENKLER[n], linewidth=1.6, marker="o", markersize=3,
                            label=f"{k} {veri[k]['ad'].strip()} (sürücü {veri[k]['surucu_puan']}, "
                                  f"Claude {veri[k]['claude_puan']}; {len(veri[k]['gps'])} nokta)")
                     for n, k in enumerate(kesitler)]
    isaret_ogeleri = [
        Line2D([], [], marker="v", linestyle="none", markersize=7, markerfacecolor=IKINCIL, markeredgecolor=METIN,
               label="Sürücü işareti, doğru eşleşen"),
        Line2D([], [], marker="v", linestyle="none", markersize=7, markerfacecolor="white", markeredgecolor=IKINCIL,
               label="Sürücü işareti, kaçırılan"),
        Line2D([], [], marker="*", linestyle="none", markersize=10, markerfacecolor=IKINCIL, markeredgecolor=METIN,
               label="Claude noktası, doğru eşleşen"),
        Line2D([], [], marker="*", linestyle="none", markersize=10, markerfacecolor="white", markeredgecolor=IKINCIL,
               label="Claude noktası, fazladan"),
        Line2D([], [], color=IKINCIL, linestyle=(0, (4, 3)), label="Darbe eşiği 30 m/s²")]
    l1 = ax.legend(handles=kesit_ogeleri, loc="upper left", bbox_to_anchor=(0.0, -0.13), frameon=False, fontsize=7.3,
                   title="Kesit (puanlar 1 çok sarsıntılı … 5 çok rahat)", title_fontsize=7.5, alignment="left")
    ax.add_artist(l1)
    ax.legend(handles=isaret_ogeleri, loc="upper left", bbox_to_anchor=(0.62, -0.13), frameon=False, fontsize=7.3,
              title="İşaretler (renk: kesit)", title_fontsize=7.5, alignment="left")
    fig.text(0.08, 0.012, "Her GPS noktasının değeri, önceki GPS noktasından o noktaya kadarki sürenin (~1 sn) en büyük "
             "dikey sarsıntısıdır; bu yüzden Claude yıldızı (darbe anı)\nçizgide bir sonraki GPS noktasında görünür. "
             "İvmeölçer ~78 m/s²'de tavan yapar. Geçişin başı ve sonu duruşu kapsar.",
             fontsize=6.8, color=IKINCIL, ha="left", linespacing=1.4)
    fig.subplots_adjust(left=0.08, right=0.97, top=0.89, bottom=0.28)
    fig.savefig(yol, dpi=300, facecolor="white")
    plt.close(fig)


def main():
    ap = argparse.ArgumentParser(description="Seçilen kesitlerin gidiş geçişlerinde GPS noktalarının dikey tepe ivmesi.")
    ap.add_argument("klasor", nargs="?", default="veri/test")
    ap.add_argument("--kesit", nargs="+", default=KESITLER)
    ap.add_argument("--cikti", default=None, help="varsayılan: <klasör>/grafikler")
    a = ap.parse_args()
    if len(a.kesit) > len(RENKLER):
        sys.exit(f"HATA: en çok {len(RENKLER)} kesit")
    cikti = a.cikti or os.path.join(a.klasor, "grafikler")
    os.makedirs(cikti, exist_ok=True)
    veri = oku(a.klasor, a.kesit)
    for k in a.kesit:
        d = veri[k]
        print(f"{k} {d['ad'].strip()}: kayıt {d['kayit_no']}, {len(d['gps'])} GPS noktası, işaret {len(d['isaret'])} "
              f"(doğru {sum(x[1] for x in d['isaret'])}), Claude {len(d['claude'])} (doğru {sum(x[2] for x in d['claude'])}),"
              f" puan sürücü {d['surucu_puan']} / Claude {d['claude_puan']}")
    yol = os.path.join(cikti, "kesit_profil_" + "_".join(a.kesit) + ".png")
    ciz(veri, a.kesit, yol)
    print(f"-> {yol}")


if __name__ == "__main__":
    main()
