"""Yavaş inip çıkma (gövdeyi indiren çökük / tümsek) sınaması: keşif, ön kayıtta yok.

Kullanıcının tanımı (18 Aralık 2026): kaçırılan işaretlerde "1-2 saniye (belki daha az) içinde yavaşça alçalıp yükselen"
bir çökük ya da tümsek; bütün gövde aşağı iner, sürücü hisseder ve basar, ama ani değişim olmadığı için algoritma bulmaz.
Önceki ölçü (0,25 sn ortalama, ±1 sn) darbenin boyunu izlediği için geri çekildi (tepe ile Spearman 0,70).

Ayarlar (gerçek verinin grup sonuçlarına bakmadan sabitlendi):
  1. Dikey ivme: algoritmanın `dikey_sarsinti`'si (0,4 Hz yüksek geçiren, yerçekimi yönüne izdüşüm).
  2. Kısa darbeleri silmek: 0,2 sn kayan ortanca (kısa sivrilikleri yok sayar), sonra 0,2 sn kayan ortalama. Kalan
     "yavaş ivme" 0,3 sn'den uzun süren hareketlerdir.
  3. Pencere: başvuru anından 3 sn önce ile 1 sn sonrası. Başvuru anı doğru ve kaçırılanda sürücünün basışı, fazladanda
     Claude noktası + 0,6 sn (basış − darbe ortancası 0,59 sn).
  4. Ölçü: penceredeki yavaş ivmenin en yüksek ile en alçak değeri arası (tepe-tepe, m/s²).
  5. Aynı geçişin olağanı: geçiş boyunca 0,5 sn adımla kaydırılan aynı uzunlukta pencereler (ilk ve son 3 sn hariç,
     pencere ortasında hız >= 3 km/h). Olayın değerinin bu dağılımdaki yüzdelik dilimi (0-100; 50 = sıradan).
  İlk tasarım aracın inip çıkmasını santimetre olarak (iki kez entegre ederek) ölçüyordu; yapay sinyalde yalnız gürültüye
  6 cm, yalnız darbeye 6,4 cm verdiği için gerçek veriye bakılmadan bırakıldı.
Yöntemin denenmesi: (a) yapay sinyal (bilinen çökük, keskin darbe, beyaz gürültü); (b) gerçek sokak gürültüsü: her
geçişin sıradan pencerelerine bilinen yapay çökükler eklenir, yüzdelik dilim ölçülür (grup etiketlerine bakılmaz).
Beklenti (açıklama doğruysa): kaçırılanda yüzdelik dilim doğrudan büyük, fazladanda küçük.

Kullanım: python3 analiz/yavas_hareket.py [veri/test]
  → veri/test/yavas_hareket_20261201-02.md + .csv; matplotlib varsa veri/test/grafikler/yavas_hareket_ornekler.png
"""

import bisect
import csv
import math
import os
import random
import statistics
import sys

BURASI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(BURASI, "..", "algoritma"))
sys.path.insert(0, BURASI)
from ortak import dikey_sarsinti, konum_at  # noqa: E402
from okuma import ham_oku  # noqa: E402
import tampon_grafikleri as tg  # noqa: E402

MEDYAN_S = 0.2
ORTALAMA_S = 0.2
ONCE_S, SONRA_S = 3.0, 1.0
FAZLADAN_GECIKME_S = 0.6
ADIM_S = 0.5
UC_S = 3.0
HAREKET_KMH = 3.0
# Gerçek gürültüyle deneme: eklenen çökükler (ad, süre sn, derinlik m); çöküğün sonu başvuru anından 0,6 sn önce
EKLENEN = (("2 cm, 1 sn", 1.0, 0.02), ("5 cm, 1 sn", 1.0, 0.05), ("5 cm, 2 sn", 2.0, 0.05), ("3 cm, 0,5 sn", 0.5, 0.03))
EKLEME_SAYISI = 5  # geçiş başına


# ------------------------------------------------------------------------------------------------ sinyal işleme

def kayan_ortanca(t, d, genislik):
    """Merkezli kayan ortanca (zaman penceresi)."""
    n = len(d)
    out = [0.0] * n
    pencere = []
    i0 = i1 = 0
    for i in range(n):
        while i1 < n and t[i1] <= t[i] + genislik / 2:
            bisect.insort(pencere, d[i1])
            i1 += 1
        while t[i0] < t[i] - genislik / 2:
            del pencere[bisect.bisect_left(pencere, d[i0])]
            i0 += 1
        m = len(pencere)
        out[i] = pencere[m // 2] if m % 2 else 0.5 * (pencere[m // 2 - 1] + pencere[m // 2])
    return out


def kayan_ortalama(t, d, genislik):
    on = [0.0]
    for v in d:
        on.append(on[-1] + v)
    out = [0.0] * len(d)
    for i in range(len(d)):
        a = bisect.bisect_left(t, t[i] - genislik / 2)
        b = bisect.bisect_right(t, t[i] + genislik / 2)
        out[i] = (on[b] - on[a]) / (b - a)
    return out


def yavas_ivme(t, d):
    return kayan_ortalama(t, kayan_ortanca(t, d, MEDYAN_S), ORTALAMA_S)


def tepe_tepe(t, ys, t0, t1):
    i0, i1 = bisect.bisect_left(t, t0), bisect.bisect_right(t, t1)
    return max(ys[i0:i1]) - min(ys[i0:i1]) if i1 - i0 >= 50 else None


def cukur_ivmesi(t, bas, sure, derin):
    """z = -derin/2 (1 - cos(2π(t-bas)/sure)) çöküğünün dikey ivmesi (z'')."""
    w = 2 * math.pi / sure
    return [-derin / 2 * w * w * math.cos(w * (ti - bas)) if bas <= ti <= bas + sure else 0.0 for ti in t]


def dikey(t, a):
    """Saf dikey ivmeyi (m/s², yerçekimsiz) uygulamanın dikey sarsıntısına çevirir (aynı süzgeç)."""
    sifir = [0.0] * len(t)
    return dikey_sarsinti(t, sifir, sifir, [9.81 + v for v in a])


# ------------------------------------------------------------------------------------------------ yapay sinyal

def yapay_deneme():
    """Bilinen çökük / darbe / beyaz gürültü (σ 2 ve 5 m/s²). Döner: {σ: [(ad, tepe-tepe)]}."""
    hz = 125.0
    t = [i / hz for i in range(int(12 * hz))]

    def darbe(t0, tepe):  # 8 ms'lik keskin darbe ve geri tepmesi
        return [tepe * math.exp(-((ti - t0) / 0.004) ** 2) - 0.6 * tepe * math.exp(-((ti - t0 - 0.012) / 0.004) ** 2)
                for ti in t]

    sonuc = {}
    for sigma in (2.0, 5.0):
        rng = random.Random(1)
        g = [rng.gauss(0, sigma) for _ in t]
        satir = []
        for ad, parcalar in (("yalnız gürültü", []),
                             ("yalnız 60 m/s² keskin darbe", [darbe(6.5, 60.0)]),
                             ("40 m/s²'lik üç keskin darbe", [darbe(5.6, 40.0), darbe(6.3, 40.0), darbe(7.0, 40.0)]),
                             ("2 cm, 1 sn çökük", [cukur_ivmesi(t, 6.0, 1.0, 0.02)]),
                             ("5 cm, 1 sn çökük", [cukur_ivmesi(t, 6.0, 1.0, 0.05)]),
                             ("5 cm, 1 sn çökük + 60 m/s² darbe", [cukur_ivmesi(t, 6.0, 1.0, 0.05), darbe(6.5, 60.0)]),
                             ("5 cm, 2 sn çökük", [cukur_ivmesi(t, 5.5, 2.0, 0.05)]),
                             ("3 cm, 0,5 sn çökük", [cukur_ivmesi(t, 6.25, 0.5, 0.03)])):
            a = [gi + sum(p[i] for p in parcalar) for i, gi in enumerate(g)]
            ys = yavas_ivme(t, dikey(t, a))
            satir.append((ad, tepe_tepe(t, ys, 7.1 - ONCE_S, 7.1 + SONRA_S)))
        sonuc[sigma] = satir
    return sonuc


# ------------------------------------------------------------------------------------------------ istatistik

def permutasyon(x, y, tekrar=10000, tohum=1):
    x, y = list(x), list(y)
    fark = statistics.median(x) - statistics.median(y)
    havuz, n = x + y, len(x)
    rng = random.Random(tohum)
    uc = 0
    for _ in range(tekrar):
        rng.shuffle(havuz)
        if abs(statistics.median(havuz[:n]) - statistics.median(havuz[n:])) >= abs(fark) - 1e-12:
            uc += 1
    return fark, (uc + 1) / (tekrar + 1)


def ozet(v, ondalik=1):
    v = sorted(v)
    q = statistics.quantiles(v, n=4)
    return f"{statistics.median(v):.{ondalik}f} ({q[0]:.{ondalik}f}–{q[2]:.{ondalik}f})".replace(".", ",")


def spearman(x, y):
    def sira(v):
        s = sorted(range(len(v)), key=lambda i: v[i])
        r = [0] * len(v)
        for k, i in enumerate(s):
            r[i] = k
        return r
    rx, ry = sira(x), sira(y)
    mx, my = sum(rx) / len(rx), sum(ry) / len(ry)
    c = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    return c / math.sqrt(sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry))


def yuzdelik(arka, deger):
    return 100 * bisect.bisect_right(arka, deger) / len(arka)


# ------------------------------------------------------------------------------------------------ örnek grafik

def ornek_ciz(ornekler, sinyal, yol):
    """Her gruptan yüzdelik dilimi ortanca olan olay: üstte dikey ivme, altta yavaş ivme ve 5 cm / 1 sn çöküğün izi."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D
    from matplotlib.patches import Patch

    METIN, IKINCIL, IZGARA = "#191919", "#666666", "#e6e6e6"
    GRI, MAVI, TURUNCU = "#9a9a9a", "#257de0", "#f47230"
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8, "axes.edgecolor": IKINCIL,
                         "xtick.color": IKINCIL, "ytick.color": IKINCIL, "axes.labelcolor": METIN})
    fig, eks = plt.subplots(2, len(ornekler), figsize=(9.0, 5.4), dpi=300, sharex=True,
                            gridspec_kw={"height_ratios": [1.3, 1], "hspace": 0.12, "wspace": 0.12})
    for j, (ad, r) in enumerate(ornekler):
        t, d, ys, _ = sinyal[r["kayit_no"]]
        tref = r["t_ref"]
        i0, i1 = bisect.bisect_left(t, tref - 5.0), bisect.bisect_right(t, tref + 3.0)
        tt = [ti - tref for ti in t[i0:i1]]
        ust, alt = eks[0][j], eks[1][j]
        for ax in (ust, alt):
            ax.axvspan(-ONCE_S, SONRA_S, color="#f2f2f2", linewidth=0, zorder=0)
            ax.axvline(0, color=IKINCIL, linewidth=0.8, linestyle=(0, (2, 2)), zorder=1)
            ax.grid(axis="y", color=IZGARA, linewidth=0.5, zorder=0)
            for k in ("top", "right"):
                ax.spines[k].set_visible(False)
        ust.plot(tt, d[i0:i1], color=GRI, linewidth=0.4, zorder=2)
        ust.axhline(30, color=IKINCIL, linewidth=0.8, linestyle=(0, (4, 3)), zorder=1)
        ust.axhline(-30, color=IKINCIL, linewidth=0.8, linestyle=(0, (4, 3)), zorder=1)
        ust.set_ylim(-80, 80)
        ust.set_title(f"{ad}\n{r['kesit']}, yüzdelik dilim {r['gecis_yuzdelik']:.0f}", fontsize=7.8, color=METIN,
                      loc="left")
        alt.plot(tt, ys[i0:i1], color=MAVI, linewidth=1.4, zorder=3)
        # Başvuru: 5 cm / 1 sn çöküğün yavaş ivmedeki izi (gürültüsüz), çöküğün sonu başvuru anından 0,6 sn önce
        cuk = yavas_ivme(t[i0:i1], dikey(t[i0:i1], cukur_ivmesi(t[i0:i1], tref - 1.6, 1.0, 0.05)))
        alt.plot(tt, cuk, color=TURUNCU, linewidth=1.2, linestyle=(0, (3, 1.5)), zorder=4)
        alt.set_ylim(-5, 5)
        alt.set_xlim(-5, 3)
        alt.set_xlabel("Başvuru anına göre zaman (sn)", fontsize=7.5)
        if j == 0:
            ust.set_ylabel("Dikey ivme (m/s²)", fontsize=7.5)
            alt.set_ylabel("Yavaş ivme (m/s²)", fontsize=7.5)
        else:
            ust.tick_params(labelleft=False)
            alt.tick_params(labelleft=False)
    fig.text(0.07, 0.965, "Yavaş inip çıkma: telefon ne görüyor? Her gruptan ortanca bir örnek", fontsize=11.5,
             weight="bold", color=METIN, ha="left")
    fig.text(0.07, 0.928, "Test gecesi 1-2 Aralık 2026 · keşif amaçlı, ön kayıtta yok", fontsize=8, color=IKINCIL,
             ha="left")
    ogeler = [Line2D([], [], color=GRI, linewidth=0.8, label="Dikey ivme (algoritmanın gördüğü)"),
              Line2D([], [], color=IKINCIL, linewidth=0.8, linestyle=(0, (4, 3)), label="Darbe eşiği ±30 m/s²"),
              Line2D([], [], color=MAVI, linewidth=1.4, label="Yavaş ivme (kısa darbeler silinmiş)"),
              Line2D([], [], color=TURUNCU, linewidth=1.2, linestyle=(0, (3, 1.5)),
                     label="5 cm'lik, 1 sn'lik bir çöküğün izi (başvuru)"),
              Patch(facecolor="#f2f2f2", label="Ölçüm penceresi (−3 / +1 sn)")]
    fig.legend(handles=ogeler, loc="lower left", bbox_to_anchor=(0.06, 0.075), ncol=3, frameon=False, fontsize=7.2)
    fig.text(0.07, 0.012, "Başvuru anı (kesikli dikey çizgi): doğru ve kaçırılanda sürücünün basışı, fazladanda Claude noktası "
             "+ 0,6 sn. Örnek: grubun yüzdelik dilim ortancası;\nkaçırılan örnek, tepesi 30'u aşıp çevresinden ayrılmayan "
             "19 işaretten. Yavaş ivmedeki olağan dalgalanma, 5 cm'lik 1 sn'lik bir çöküğün izinden büyük:\ntelefon bu "
             "büyüklükteki yavaş hareketi gürültüden ayıramıyor.", fontsize=6.8, color=IKINCIL, ha="left", linespacing=1.35)
    fig.subplots_adjust(left=0.07, right=0.98, top=0.84, bottom=0.27)
    os.makedirs(os.path.dirname(yol), exist_ok=True)
    fig.savefig(yol, dpi=300, facecolor="white")
    plt.close(fig)
    print(f"-> {yol}")


# ------------------------------------------------------------------------------------------------ ana

def main():
    klasor = sys.argv[1] if len(sys.argv) > 1 else os.path.join("veri", "test")
    gps, isaretler, noktalar, olaylar, yon = tg.oku(klasor)
    onceki = {}
    yol = os.path.join(klasor, "neden_kacirilan_fazladan_20261201-02.csv")
    if os.path.exists(yol):
        for r in csv.DictReader(open(yol, encoding="utf-8")):
            onceki[(r["grup"], r["kayit_no"], round(float(r["t_olay"]), 3))] = r["sinif"]
    gecis = {}
    for gun in sorted(os.path.join(klasor, g) for g in os.listdir(klasor) if g.startswith("2")):
        ham = os.path.join(gun, "mikromobilite_" + os.path.basename(gun) + "_ham.gpkg")
        if os.path.exists(ham) and os.path.exists(ham.replace("_ham.gpkg", "_karsilastirma.gpkg")):
            h = ham_oku(ham)
            for no, k in h.kayitlar.items():
                gecis[no] = (h, k)

    rng = random.Random(1)
    sinyal, eklenen = {}, {ad: [] for ad, _, _ in EKLENEN}
    for no in sorted({o["kayit_no"] for o in olaylar}):
        h, k = gecis[no]
        t, x, y, z = h.ivme_yukle(k)
        k.ivme = None
        d = dikey_sarsinti(t, x, y, z)
        ys = yavas_ivme(t, d)
        merkezler, arka = [], []
        c = t[0] + UC_S + ONCE_S
        while c + SONRA_S <= t[-1] - UC_S:
            hiz = konum_at(k.gps, c - (ONCE_S - SONRA_S) / 2)[2]
            if hiz is not None and hiz >= HAREKET_KMH:
                m = tepe_tepe(t, ys, c - ONCE_S, c + SONRA_S)
                if m is not None:
                    merkezler.append(c)
                    arka.append(m)
            c += ADIM_S
        arka_sirali = sorted(arka)
        sinyal[no] = (t, d, ys, arka_sirali)
        # Gerçek gürültüyle deneme: sıradan pencerelere yapay çökük ekle (grup etiketine bakılmaz)
        for c in rng.sample(merkezler, min(EKLEME_SAYISI, len(merkezler))):
            i0 = bisect.bisect_left(t, c - ONCE_S - 1.0)
            i1 = bisect.bisect_right(t, c + SONRA_S + 1.0)
            tt = t[i0:i1]
            for ad, sure, derin in EKLENEN:
                ek = dikey(tt, cukur_ivmesi(tt, c - FAZLADAN_GECIKME_S - sure, sure, derin))
                ys2 = yavas_ivme(tt, [d[i0 + j] + ek[j] for j in range(len(tt))])
                eklenen[ad].append(yuzdelik(arka_sirali, tepe_tepe(tt, ys2, c - ONCE_S, c + SONRA_S)))

    satir = []
    for o in olaylar:
        t, d, ys, arka = sinyal[o["kayit_no"]]
        tref = o["t_s"] + (FAZLADAN_GECIKME_S if o["sinif"] == "fazladan" else 0.0)
        tt = tepe_tepe(t, ys, tref - ONCE_S, tref + SONRA_S)
        if tt is None or not arka:
            continue
        satir.append({"grup": o["sinif"], "sinif": onceki.get((o["sinif"], o["kayit_no"], round(o["t_s"], 3)), ""),
                      "kayit_no": o["kayit_no"], "kesit": o["kesit"], "t_olay": o["t_s"], "t_ref": tref,
                      "yavas_ivme_tt": tt, "gecis_yuzdelik": yuzdelik(arka, tt), "gecis_pencere": len(arka),
                      "gecis_ortanca_tt": statistics.median(arka)})

    cikti = os.path.join(klasor, "yavas_hareket_20261201-02")
    alanlar = list(satir[0])
    with open(cikti + ".csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(alanlar)
        for r in satir:
            w.writerow([round(r[a], 3) if isinstance(r[a], float) else r[a] for a in alanlar])

    def g(ad, sinif=None):
        return [r for r in satir if r["grup"] == ad and (sinif is None or r["sinif"] in sinif)]

    yapay = yapay_deneme()
    ytablo = ["| Yapay sinyal | Gürültü σ 2 m/s² | Gürültü σ 5 m/s² |", "|---|---|---|"]
    for (ad, a2), (_, a5) in zip(yapay[2.0], yapay[5.0]):
        ytablo.append(f"| {ad} | {a2:.2f} | {a5:.2f} |".replace(".", ","))
    etablo = ["| Eklenen yapay çökük | Pencere sayısı | Geçişteki yüzdelik dilim |", "|---|---|---|"]
    for ad, _, _ in EKLENEN:
        etablo.append(f"| {ad} | {len(eklenen[ad])} | {ozet(eklenen[ad], 0)} |")
    tablo = ["| Grup | n | Geçişteki yüzdelik dilim | Yavaş ivme tepe-tepe (m/s²) | Aynı geçişin sıradan penceresi (m/s²) |",
             "|---|---|---|---|---|"]
    for ad, rs in (("Doğru", g("dogru")), ("Kaçırılan, hepsi", g("kacirilan")),
                   ("Kaçırılan, tepe 30'u aşıyor ama çevresinden ayrılmıyor (C2)", g("kacirilan", ["C2"])),
                   ("Fazladan, hepsi", g("fazladan")), ("Fazladan, sürücü basmadı (C)", g("fazladan", ["C1", "C2"]))):
        tablo.append(f"| {ad} | {len(rs)} | {ozet((r['gecis_yuzdelik'] for r in rs), 0)} | "
                     f"{ozet(r['yavas_ivme_tt'] for r in rs)} | {ozet(r['gecis_ortanca_tt'] for r in rs)} |")
    testler = ["| Karşılaştırma | Ölçü | Ortanca farkı | p |", "|---|---|---|---|"]
    for ad, x in (("Kaçırılan − doğru", g("kacirilan")), ("Kaçırılan C2 − doğru", g("kacirilan", ["C2"])),
                  ("Fazladan − doğru", g("fazladan"))):
        for olcu, birim in (("gecis_yuzdelik", "yüzdelik dilim"), ("yavas_ivme_tt", "tepe-tepe (m/s²)")):
            fark, p = permutasyon([r[olcu] for r in x], [r[olcu] for r in g("dogru")])
            pm = "< 0,001" if p < 0.001 else f"{p:.3f}".replace(".", ",")
            testler.append(f"| {ad} | {birim} | {fark:+.1f} | {pm} |".replace(".", ",").replace("+-", "−")
                           .replace("| -", "| −"))

    # Ölçü darbenin boyunu izliyor mu? (önceki incelemedeki tepe ile sıra ilişkisi)
    tepe = {}
    if os.path.exists(yol):
        for r in csv.DictReader(open(yol, encoding="utf-8")):
            tepe[(r["grup"], r["kayit_no"], round(float(r["t_olay"]), 3))] = float(r["tepe"])
    ciftler = [(tepe[(r["grup"], r["kayit_no"], round(r["t_olay"], 3))], r["yavas_ivme_tt"]) for r in satir
               if (r["grup"], r["kayit_no"], round(r["t_olay"], 3)) in tepe]
    rho = spearman([a for a, _ in ciftler], [b for _, b in ciftler]) if len(ciftler) > 2 else None
    guc = statistics.median(eklenen["5 cm, 1 sn"])
    yorum = (f"Ölçü bu veride sürücünün tarif ettiği hareketi ayırt edemiyor: gerçek sokak gürültüsüne eklenen 5 cm, 1 sn'lik "
             f"yapay çökükler ortanca {guc:.0f}. yüzdelik dilimde kaldı (sıradan nokta = 50). Telefonun yavaş ivmesindeki olağan "
             f"dalgalanma (sıradan pencerede ortanca yaklaşık 4,5 m/s² tepe-tepe), böyle bir çöküğün ürettiği ivmeden (yaklaşık "
             f"2 m/s²) büyük. Üstelik ölçü gerçek veride hâlâ darbenin boyuyla ilişkili"
             + (" (önceki incelemedeki tepe ile Spearman " + f"{rho:.2f}".replace(".", ",") + ")" if rho is not None else "")
             + ": büyük darbelerin ardından gelen salınım (süspansiyon, sürücünün tepkisi) 0,2 sn'lik ortancadan geçiyor. "
             "Bu yüzden gruplar arasındaki farklar (doğruda en yüksek) yavaş çöküğün varlığı ya da yokluğu için kanıt sayılmaz. "
             "Sonuç: sürücünün \"yavaş, gövdeyi indiren çökük\" açıklaması bu veriyle ne doğrulanabildi ne çürütülebildi.")

    metin = f"""# Yavaş inip çıkma sınaması (test gecesi 1-2 Aralık 2026, 10 m)

Keşif amaçlı, ön kayıtta yok. Kullanıcının tanımıyla: kaçırılan işaretlerde "1-2 saniye (belki daha az) içinde yavaşça
alçalıp yükselen" bir çökük ya da tümsek, bütün gövde aşağı iner. Önceki "yavaş bileşen" ölçüsü (0,25 sn ortalama, ±1 sn)
darbenin boyunu izlediği için geri çekildi (tepe ile Spearman 0,70). Betik: `analiz/yavas_hareket.py`; olay başına
değerler: `{os.path.basename(cikti)}.csv`. Algoritma 1.0 değişmedi.

## Yöntem (ayarlar grup sonuçlarına bakmadan sabitlendi)

1. Dikey ivme algoritmanınki (0,4 Hz yüksek geçiren, yerçekimi yönüne izdüşüm).
2. Kısa darbeler silinir: 0,2 sn kayan ortanca (kısa sivrilikleri yok sayar), sonra 0,2 sn kayan ortalama. Geriye 0,3
   sn'den uzun süren hareketler kalır ("yavaş ivme").
3. Pencere: başvuru anından 3 sn önce ile 1 sn sonrası. Başvuru anı doğru ve kaçırılanda sürücünün basışı, fazladanda Claude
   noktası + 0,6 sn (basışın darbeden ortanca gecikmesi).
4. Ölçü: penceredeki yavaş ivmenin tepe-tepe genliği (m/s²).
5. Aynı geçişin olağanı: geçiş boyunca 0,5 sn adımla kaydırılan aynı uzunlukta pencereler (ilk ve son 3 sn hariç, hareket
   halinde). Olayın değerinin bu dağılımdaki yüzdelik dilimi: 50 = o sokağın sıradan bir noktası, 90 = o sokağın en çok
   inip çıkan %10'u.

İlk tasarım aracın inip çıkmasını santimetre olarak (iki kez entegre ederek) ölçüyordu; yapay sinyalde yalnız gürültüye
6 cm, yalnız keskin darbeye 6,4 cm verdi (gürültüyü çöküğün kendisi kadar büyüttü). Bu yüzden gerçek veriye bakılmadan
bırakıldı.

Fizik notu: 5 cm'lik bir çökük 1 sn'de inip çıkarsa en büyük ivme yaklaşık 1 m/s² (0,1 g), 2 sn'de 0,25 m/s², 0,5 sn'de
(3 cm) yaklaşık 2,4 m/s²'dir; keskin bir kenar birkaç milisaniyede 30-80 m/s² üretir. Yavaş hareket bu yüzden küçük bir
ivmedir ve algoritmanın 30 m/s² eşiği onu yapısı gereği görmez.

## Yöntemin denenmesi

**Yapay sinyal** (yavaş ivme tepe-tepe, m/s²; başvuru anı çöküğün ortasından 0,6 sn sonra):

{chr(10).join(ytablo)}

Keskin darbeler tamamen silinir (gürültüyle aynı değer). Düşük gürültüde 1 sn'lik 5 cm'lik çökük ayırt edilir, 5 m/s²
beyaz gürültüde edilmez.

**Gerçek sokak gürültüsüyle** (her geçişte rastgele {EKLEME_SAYISI} sıradan pencereye, tohum 1, yapay çökük eklendi; çöküğün sonu
başvuru anından 0,6 sn önce; ortanca, parantezde çeyrekler):

{chr(10).join(etablo)}

Bu tablo ölçünün gücünü gösterir: eklenen çöküğün yüzdelik dilimi 50'den ne kadar yüksekse, o büyüklükteki bir yavaş
hareket o kadar iyi ayırt edilir.

## Sonuç

{chr(10).join(tablo)}

Ortanca, parantezde çeyrekler. Permütasyon testi (ortanca farkı, iki yönlü, 10 000 tekrar, tohum 1; keşif, çoklu
karşılaştırma düzeltmesi yok, aynı sokaktaki olaylar bağımsız değil):

{chr(10).join(testler)}

## Yorum

{yorum}

## Sınırlar

Telefon aracın hareketini ölçer, sürücünün gövdesini değil. 0,4 Hz süzgeç 2 sn'lik harekette genliğin yaklaşık beşte
birini siler. Pencere sabit 4 sn: sürücü çok geç bastıysa hareket pencerenin dışında kalabilir. Doğru eşleşenlerde de
sürücü bastığı için onların penceresinde de yavaş hareket olabilir; karşılaştırma "kaçırılanda daha çok mu" sorusunu sınar.
"""
    with open(cikti + ".md", "w", encoding="utf-8") as f:
        f.write(metin)
    print(metin)
    import importlib.util
    if importlib.util.find_spec("matplotlib") is None:
        print("matplotlib yok: örnek grafik çizilmedi")
    else:
        ornekler = []
        for ad, rs in (("Doğru eşleşen işaret", g("dogru")),
                       ("Kaçırılan işaret", g("kacirilan", ["C2"])),
                       ("Fazladan Claude noktası", g("fazladan"))):
            rs = sorted(rs, key=lambda r: (r["gecis_yuzdelik"], r["kayit_no"], r["t_olay"]))
            ornekler.append((ad, rs[(len(rs) - 1) // 2]))
        ornek_ciz(ornekler, sinyal, os.path.join(klasor, "grafikler", "yavas_hareket_ornekler.png"))
    print(f"-> {cikti}.md, .csv")


if __name__ == "__main__":
    main()
