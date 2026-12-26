"""Basit eşik ve değerlendirme kuralı kıyasları (test sonrası inceleme, 26 Aralık 2026).

Kurallar hesaptan önce ayrı bir commit'le gönderildi: `veri/test/basit_esik_kurallar.md`.

1. Basit eşik: çukur = |dikey| tepesi >= E, oran koşulu yok; geri kalan her şey algoritmayla aynı (`tespit.adaylar`). E yalnız
   eğitim verisinden, `ayar.py`'nin ızgarası ve ölçütüyle seçilir, testte bir kez çalıştırılır.
2. Değerlendirme kuralı: aynı algoritma ve işaretler, farklı değerlendirme (gevşek eşleştirme, pencere doğruluğu).
Kurallarda olmayıp sonradan eklenen (yalnız raporda, ayrı başlıklarla): F1 farkının aralığı öteki basit eşiklerde de (bağımsız
denetimden sonra); aralığın bu kıyasa uygun olup olmadığının üç yolla sınanması (`saglamlik`, sürücünün sorusu üzerine).

Kullanım: python3 analiz/basit_esik.py → veri/test/basit_esik_20261201-02.md + .csv, degerlendirme_kurali_20261201-02.csv
Tez şekilleri: tez/sekiller/bolum3_sekilleri.py --sekil 3.10 3.11
Yalnız standart kütüphane; donmuş kod (tespit, okuma, ortak) değiştirilmez, yalnız çağrılır.
"""

import csv
import math
import os
import random
import sys

KOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(KOK, "algoritma"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ayar  # noqa: E402
import gevsek_eslestirme as gv  # noqa: E402
import karsilastir as ks  # noqa: E402
import tespit  # noqa: E402
from ortak import dikey_sarsinti, konum_at  # noqa: E402

TEST = os.path.join(KOK, "veri", "test")
EGITIM = os.path.join(KOK, "veri", "gelistirme")
CIKTI = os.path.join(TEST, "basit_esik_20261201-02")
P = tespit.PARAMETRELER
ALGORITMA = (P["tepe_ms2"], P["oran"])
ANA_ESIK = 10.0
ESIKLER = [5.0, 10.0, 15.0]
PENCERELER = [1.0, 2.0, 4.0]
ONYUKLEME, TOHUM = 10000, 1


def sayi(x, b=1):
    return f"{x:.{b}f}".replace(".", ",").replace("-", "−")


def yuzde(pay, payda, b=1):
    return "%" + sayi(100 * pay / payda, b) if payda else "–"


def f1(d, k, f):
    return 2 * d / (2 * d + k + f) if d else 0.0


def aday_ekle(gunler):
    """Her güne bütün darbe adaylarını ekler (`ayar.yukle` ile aynı kural); konum `konum_at` ile."""
    for g in gunler:
        g["adaylar"] = []
        for n, k in g["gun"].kayitlar.items():
            t, x, y, z = g["gun"].ivme_yukle(k)
            a = [abs(v) for v in dikey_sarsinti(t, x, y, z)]
            for c in tespit.adaylar(k, t, a, P, ayar.ADAY_EN_AZ) if t and k.gps else []:
                c["enlem"], c["boylam"], _ = konum_at(k.gps, c["t_s"])
                c["kayit_no"] = n
                g["adaylar"].append(c)
            k.ivme = None
    return gunler


def sec(gunler, tepe, oran=0.0):
    return [c for g in gunler for c in g["adaylar"] if c["tepe"] >= tepe and c["oran"] >= oran]


def say(isaretler, noktalar, esik=ANA_ESIK):
    s = ks.sayilar(isaretler, noktalar, esik)
    return s["dogru"], s["kacirilan"], s["fazladan"]


def kesit_sayilari(isaretler, noktalar, kesit):
    """{kesit: (doğru, kaçırılan, fazladan)} (10 m)."""
    ciftler, kacirilan, fazladan = ks.eslestir(isaretler, noktalar, ANA_ESIK)  # dizin olarak döner
    r = {}
    for yer, kaynak, dizinler in ((0, isaretler, [i for i, _, _ in ciftler]), (1, isaretler, kacirilan),
                                  (2, noktalar, fazladan)):
        for i in dizinler:
            r.setdefault(kesit[kaynak[i]["kayit_no"]], [0, 0, 0])[yer] += 1
    return r


def f1_farki_araligi(x, y, kesitler):
    """Kesitler yeniden örneklenerek F1(x) − F1(y): (%2,5, %97,5, farkın > 0 olduğu pay)."""
    rng = random.Random(TOHUM)
    bos = (0, 0, 0)
    farklar = []
    for _ in range(ONYUKLEME):
        sx, sy = [0, 0, 0], [0, 0, 0]
        for _ in kesitler:
            q = kesitler[rng.randrange(len(kesitler))]
            for i in range(3):
                sx[i] += x.get(q, bos)[i]
                sy[i] += y.get(q, bos)[i]
        farklar.append(f1(*sx) - f1(*sy))
    farklar.sort()
    return (farklar[int(0.025 * ONYUKLEME)], farklar[int(0.975 * ONYUKLEME) - 1],
            sum(v > 0 for v in farklar) / ONYUKLEME)


def saglamlik(x, y, kesitler):
    """F1(x) − F1(y) için kesit bootstrap'ine karşı üç yol: her seferinde bir kesit dışarıda (en küçük, en büyük fark), jackknife + t
    dağılımının %95 aralığı ve iki kuralın adını kesit kesit değiştirmenin bütün olasılıkları (iki yönlü p)."""
    bos, n = (0, 0, 0), len(kesitler)
    c = [(x.get(k, bos), y.get(k, bos)) for k in kesitler]

    def fark(ciftler):
        return f1(*(sum(a[i] for a, _ in ciftler) for i in range(3))) - f1(*(sum(b[i] for _, b in ciftler) for i in range(3)))
    d0 = fark(c)
    biri = [fark(c[:i] + c[i + 1:]) for i in range(n)]
    ort = sum(biri) / n
    hata = math.sqrt((n - 1) / n * sum((v - ort) ** 2 for v in biri))
    assert n == 17  # t dağılımının 16 serbestlik derecesindeki %97,5 değeri: 2,120
    # olasılıklar tek tek: her kesit için iki kuralın sayıları yer değiştirir ya da değiştirmez
    toplamlar = [((0, 0, 0), (0, 0, 0))]
    for a, b in c:
        toplamlar = [(tuple(map(sum, zip(s, u))), tuple(map(sum, zip(r, v)))) for s, r in toplamlar for u, v in ((a, b), (b, a))]
    p = sum(abs(f1(*s) - f1(*r)) >= abs(d0) - 1e-12 for s, r in toplamlar) / len(toplamlar)
    return min(biri), max(biri), d0 - 2.120 * hata, d0 + 2.120 * hata, p, len(toplamlar)


def pencere_dogrulugu(gunler, noktalar, w):
    """(olumlu uyum, olumsuz uyum, pencere, işaretli pencere). Hareketli kısmın dışındaki an en yakın uç pencereye sayılır."""
    tp = tn = toplam = isaretli = 0
    for g in gunler:
        for n, k in g["gun"].kayitlar.items():
            h = [q["t"] for q in k.gps if (q["hiz_kmh"] or 0) >= P["hareket_kmh"]]
            if not h:
                continue
            adet = max(1, math.ceil((h[-1] - h[0]) / w))

            def yer(ts):
                return min(max(int((ts - h[0]) // w), 0), adet - 1)
            gercek = {yer(a["t_s"]) for a in g["dahil_i"] if a["kayit_no"] == n}
            tahmin = {yer(b["t_s"]) for b in noktalar if b["kayit_no"] == n}
            toplam += adet
            isaretli += len(gercek)
            tp += len(gercek & tahmin)
            tn += adet - len(gercek | tahmin)
    return tp, tn, toplam, isaretli


def main():
    # ---- 1. eğitim: E'nin seçimi
    eg = ayar.yukle(ayar.GELISTIRME_KLASORU)
    assert ayar.sayim(eg, *ALGORITMA) == (42, 9, 20), "algoritmanın eğitim sonucu beklenen değil"
    egri_eg = {E: ayar.sayim(eg, E, 0.0) for E in ayar.IZGARA_TEPE}
    E = min(egri_eg, key=lambda v: (-f1(*egri_eg[v]), -egri_eg[v][0], v))

    # ---- test
    gunler = aday_ekle(gv.veri_oku(TEST))
    I = [a for g in gunler for a in g["dahil_i"]]
    kesit = {n: k.oz["kesit"] for g in gunler for n, k in g["gun"].kayitlar.items()}
    kesitler = sorted(set(kesit.values()))
    A, B = sec(gunler, *ALGORITMA), sec(gunler, E)
    assert say(I, A) == (63, 35, 37) and len(kesitler) == 17, "algoritmanın test sonucu beklenen değil"
    egri = {v: say(I, sec(gunler, v)) for v in ayar.IZGARA_TEPE}
    en_iyi = min(egri, key=lambda v: (-f1(*egri[v]), -egri[v][0], v))
    a_kesit = kesit_sayilari(I, A, kesit)
    alt, ust, pay = f1_farki_araligi(a_kesit, kesit_sayilari(I, B, kesit), kesitler)
    # denetimden sonra eklendi: algoritmanın tepe eşiğinden (30) başlayarak her basit eşikte aynı yeniden örnekleme
    aralik = {v: f1_farki_araligi(a_kesit, kesit_sayilari(I, sec(gunler, v), kesit), kesitler)[:2]
              for v in ayar.IZGARA_TEPE if v >= ALGORITMA[0]}
    assert aralik[E] == (alt, ust)
    fark = f1(*say(I, A)) - f1(*say(I, B))
    sag = saglamlik(a_kesit, kesit_sayilari(I, B, kesit), kesitler)
    sans = {}
    for ad, nk in (("algoritma", A), ("basit", B)):
        gg = [dict(g, dahil_c=[c for c in nk if c["kayit_no"] in g["gun"].kayitlar]) for g in gunler]
        sans[ad] = ks.sans_duzeyi(gg, [ANA_ESIK])[ANA_ESIK]

    # ---- 2. değerlendirme kuralı
    eg_gun = gv.veri_oku(EGITIM)
    Ie, Ce = [a for g in eg_gun for a in g["dahil_i"]], [c for g in eg_gun for c in g["dahil_c"]]
    assert len(Ie) == 51 and len(Ce) == 62
    gevsek = {"test": gv.gevsek(I, A, [10.0, 15.0])[0], "eğitim": gv.gevsek(Ie, Ce, [10.0, 15.0])[0]}
    siki = {"test": {e: say(I, A, e) for e in (10.0, 15.0)}, "eğitim": {e: say(Ie, Ce, e) for e in (10.0, 15.0)}}
    n_i = {"test": (len(I), len(A)), "eğitim": (len(Ie), len(Ce))}
    pencere = {w: pencere_dogrulugu(gunler, A, w) for w in PENCERELER}

    # ---- çıktı
    with open(CIKTI + ".csv", "w", newline="", encoding="utf-8") as fd:
        w = csv.writer(fd)
        w.writerow(["veri", "kural", "tepe_esigi", "oran_esigi", "dogru", "kacirilan", "fazladan", "duyarlilik", "kesinlik", "f1"])
        for veri, kural, te, oe, s in (
                [("egitim", "algoritma", *ALGORITMA, (42, 9, 20)), ("test", "algoritma", *ALGORITMA, say(I, A))]
                + [("egitim", "basit", v, 0, egri_eg[v]) for v in ayar.IZGARA_TEPE]
                + [("test", "basit", v, 0, egri[v]) for v in ayar.IZGARA_TEPE]):
            d, k, fz = s
            w.writerow([veri, kural, te, oe, d, k, fz, round(d / (d + k), 4), round(d / (d + fz), 4) if d + fz else "",
                        round(f1(*s), 4)])
        b = sans["algoritma"]["beklenen"]  # algoritmanın nokta sayısı kadar rastgele nokta (şansla beklenen)
        s = (b, len(I) - b, len(A) - b)
        w.writerow(["test", "rastgele", "", "", *(round(x, 1) for x in s), round(b / len(I), 4), round(b / len(A), 4),
                    round(f1(*s), 4)])
    with open(os.path.join(TEST, "degerlendirme_kurali_20261201-02.csv"), "w", newline="", encoding="utf-8") as fd:
        w = csv.writer(fd)
        w.writerow(["veri", "eslestirme", "esik_m", "kesinlik", "duyarlilik"])
        for veri, (ni, nc) in n_i.items():
            for e in (10.0, 15.0):
                w.writerow([veri, "bire bir", e, round(siki[veri][e][0] / nc, 6), round(siki[veri][e][0] / ni, 6)])
                q = gevsek[veri][e]
                w.writerow([veri, "gevşek", e, round(q["dogru_c"] / nc, 6), round(q["bulunan_i"] / ni, 6)])

    def satir(ad, s):
        d, k, fz = s
        return f"| {ad} | {d + fz} | {d} | {k} | {fz} | {yuzde(d, d + k)} | {yuzde(d, d + fz)} | {yuzde(f1(*s), 1)} |"
    okuma = ("algoritma basit eşikten daha başarılı" if alt > 0 else "algoritma basit eşikten daha başarısız" if ust < 0
             else "algoritmanın basit eşikten daha başarılı olduğu gösterilemedi")
    bas = "| Kural | Nokta | Doğru | Kaçırılan | Fazladan | Duyarlılık | Kesinlik | F1 |\n|---|---|---|---|---|---|---|---|"
    m = [f"""# Basit eşik ve değerlendirme kuralı kıyasları (test gecesi 1-2 Aralık 2026)

Test sonrası inceleme, önceden yazılan planda yok. Kurallar hesaptan önce gönderildi: `basit_esik_kurallar.md`. Betik:
`analiz/basit_esik.py`; bütün eşiklerin değerleri `{os.path.basename(CIKTI)}.csv`.

## 1. Basit eşik

Basit kural: dikey sarsıntı tepesi ≥ E ise çukur (oran koşulu yok, geri kalanı algoritmayla aynı). Eğitim verisinden seçilen E =
**{E:.0f} m/s²**. Algoritma: tepe ≥ {ALGORITMA[0]:.0f} ve tepe / taban ≥ {sayi(ALGORITMA[1])}.

**Test, 10 m:**

{bas}
{satir("Algoritma", say(I, A))}
{satir(f"Basit eşik ({E:.0f} m/s²)", say(I, B))}

**Eğitim, 10 m (ayarın yapıldığı veri, iyimser):**

{bas}
{satir("Algoritma", (42, 9, 20))}
{satir(f"Basit eşik ({E:.0f} m/s²)", egri_eg[E])}

- F1 farkı testte {sayi(100 * fark)} puan; kesitler yeniden örneklenerek %95 aralığı {sayi(100 * alt)} ile {sayi(100 * ust)}
  ({ONYUKLEME} tekrar; farkın sıfırdan büyük olduğu tekrar payı {yuzde(pay, 1)}). Önceden yazılan okuma kuralına göre: **{okuma}**.
- Şansla beklenen doğru eşleşme (10 m): algoritma {sayi(sans["algoritma"]["beklenen"])} (gözlenen {sans["algoritma"]["gozlenen"]}), basit eşik
  {sayi(sans["basit"]["beklenen"])} (gözlenen {sans["basit"]["gozlenen"]}).
- Testin kendisinde en iyi F1'i veren basit eşik (seçime girmez, basit eşiğin lehine, iyimser): {en_iyi:.0f} m/s², F1 {yuzde(f1(*egri[en_iyi]), 1)}
  ({egri[en_iyi][0]} doğru, {egri[en_iyi][1]} kaçırılan, {egri[en_iyi][2]} fazladan).

Öteki eşikler, test:

| Eşik (m) | Algoritma: doğru / kaçırılan / fazladan | F1 | Basit eşik: doğru / kaçırılan / fazladan | F1 |
|---|---|---|---|---|"""]
    for e in ESIKLER:
        a, b = say(I, A, e), say(I, B, e)
        m.append(f"| {e:.0f} | {a[0]} / {a[1]} / {a[2]} | {yuzde(f1(*a), 1)} | {b[0]} / {b[1]} / {b[2]} | {yuzde(f1(*b), 1)} |")
    m.append(f"""
Testte bütün basit eşikler (10 m):

{bas.replace("Kural", "E (m/s²)")}""")
    m += [satir(f"{v:.0f}", egri[v]) for v in ayar.IZGARA_TEPE]
    belirsiz = [v for v, q in aralik.items() if q[0] <= 0]
    m.append(f"""
**Denetimden sonra eklendi (26 Aralık, kurallarda yoktu):** algoritma ile öteki basit eşiklerin F1 farkı, aynı yeniden örneklemeyle. {E:.0f} m/s²
dışındaki eşikler teste bakılarak seçilmiş sayılır, yani basit eşiğin lehinedir. Algoritmanın F1 puanı hepsininkinden yüksek, ama aralık
{", ".join(f"{v:.0f}" for v in belirsiz)} m/s²'de sıfırı içeriyor: bu eşiklerde farkın kesin olduğu söylenemez.

| E (m/s²) | F1 farkı (puan) | %95 aralığı |
|---|---|---|""")
    a_f1 = f1(*say(I, A))
    m += [f"| {v:.0f} | {sayi(100 * (a_f1 - f1(*egri[v])))} | {sayi(100 * q[0])} ile {sayi(100 * q[1])} |" for v, q in aralik.items()]
    assert all(a_f1 > f1(*s) for s in egri.values())
    m.append(f"""
**Sonradan eklendi (26 Aralık, sürücünün sorusu üzerine): güven aralığı bu kıyasa uygun mu?** İki kural aynı kesitlerde ölçüldüğü ve bir
kesitteki işaretler birbirinden bağımsız olmadığı için kesitler yeniden örneklenir. {E:.0f} m/s²'deki {sayi(100 * fark)} puanlık fark üç yolla daha sınandı:

- Her seferinde bir kesit dışarıda bırakılınca fark {sayi(100 * sag[0])} ile {sayi(100 * sag[1])} puan arasında: sonuç tek bir kesite bağlı değil.
- Jackknife ve t dağılımıyla (16 serbestlik derecesi) %95 aralık {sayi(100 * sag[2])} ile {sayi(100 * sag[3])}: biraz daha geniş, yine sıfırın üstünde.
- İki kuralın adı kesit kesit değiştirilince (bütün {sag[5]} olasılık) bu kadar büyük bir farkın payı p = {sayi(sag[4], 3)}.
- Sınırlar: 17 kesit az, aralık yaklaşıktır. Kesitler kurayla değil gözle seçildi, aralık yalnız benzer sokaklar için okunur; başka sürücü,
  telefon ya da geceyi kapsamaz.""")
    m.append("""
## 2. Değerlendirme kuralı başarıyı ne kadar değiştirir?

Aynı algoritma, aynı işaretler; yalnız değerlendirme değişir. Bu çalışmanın sonucu ilk satırdır, ötekiler örnektir.

| Değerlendirme | Kesinlik | Duyarlılık |
|---|---|---|""")
    for ad, veri, kural, e in (("**Test, bu çalışmanın kuralı, 10 m**", "test", "siki", 10.0), ("Test, gevşek eşleştirme, 10 m", "test", "gevsek", 10.0),
                               ("Test, gevşek eşleştirme, 15 m", "test", "gevsek", 15.0), ("Eğitim, bu çalışmanın kuralı, 10 m", "eğitim", "siki", 10.0),
                               ("Eğitim, gevşek eşleştirme, 10 m", "eğitim", "gevsek", 10.0), ("Eğitim, gevşek eşleştirme, 15 m", "eğitim", "gevsek", 15.0)):
        ni, nc = n_i[veri]
        if kural == "siki":
            d = siki[veri][e][0]
            m.append(f"| {ad} | {yuzde(d, nc)} | {yuzde(d, ni)} |")
        else:
            q = gevsek[veri][e]
            m.append(f"| {ad} | {yuzde(q['dogru_c'], nc)} | {yuzde(q['bulunan_i'], ni)} |")
    m.append("""
Pencere doğruluğu (accuracy), test: hareketli süre pencerelere bölünür, "çukur yok" denen boş pencereler de doğru sayılır.

| Pencere (s) | Pencere sayısı | İşaretli pencere | Algoritmanın doğruluğu | Hiç nokta koymayan kuralın doğruluğu |
|---|---|---|---|---|""")
    for w_, (tp, tn, top, isr) in pencere.items():
        m.append(f"| {w_:.0f} | {top} | {isr} | {yuzde(tp + tn, top)} | {yuzde(top - isr, top)} |")
    metin = "\n".join(m) + "\n"
    with open(CIKTI + ".md", "w", encoding="utf-8") as fd:
        fd.write(metin)
    print(metin)


if __name__ == "__main__":
    main()
