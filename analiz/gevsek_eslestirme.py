"""Gevşek eşleştirme: geçiş sınırı ve bire bir koşulu olmadan en yakın komşu (keşif, 19 Aralık 2026).

Danışmana ilk iletilen %82 kesinlik / %73,5 duyarlılık bu yöntemle hesaplanmıştı (arkadaşın yaptığı, betiği depoda yok).
Tezde bu sayılar "eşleştirme kuralı sonucu ne kadar değiştiriyor" sorusuna bir iki cümleyle örnek olarak anılacak
(kullanıcı, 19 Aralık); tezdeki her sayı depodaki bir rapordan gelmeli, bu betik o raporu üretir.

Tanım (gevşek):
  - Algoritmanın bir noktası, iki günün bütün işaretleri arasında (geçiş ayrımı yok) en yakın işarete ≤ eşik ise "doğru".
  - Bir işaret, bütün algoritma noktaları arasında en yakın noktaya ≤ eşik ise "bulunmuş".
  - Bire bir değil: bir işaret birden çok noktayı doğru saydırabilir. Kesinlik = doğru nokta / nokta,
    duyarlılık = bulunmuş işaret / işaret (iki farklı pay).
Resmî yöntem (`karsilastir.eslestir`): aynı geçiş, bire bir, Macar; 10 m'de 63 / 35 / 37.

Şans düzeyi: `karsilastir.sans_duzeyi` ile aynı yerleştirme (her geçişte algoritmanın o geçişteki nokta sayısı kadar nokta,
hareket hâlindeki GPS izi boyunca düzgün dağılımla; 1000 tekrar, tohum 1), ama işaretsiz geçişlerin noktaları da konur
(gevşek yöntemde başka geçişin işaretiyle eşleşebilirler). Her tekrarda aynı rastgele noktalar iki yönteme ve bütün
eşiklere uygulanır. Resmî şans düzeyi `karsilastirma_raporu.md`'dedir (10 m'de 34,7); buradaki resmî satır aynı tanımın
başka rastgele sayılarla yinelenmesidir, küçük farklar bundandır.

Kullanım: python3 analiz/gevsek_eslestirme.py [veri/test] → veri/test/gevsek_eslestirme_20261201-02.md + .csv
Yalnız standart kütüphane.
"""

import argparse
import csv
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "algoritma"))
import karsilastir as ks  # noqa: E402
from ortak import mesafe_m  # noqa: E402

ESIKLER = [5.0, 7.5, 10.0, 12.5, 15.0, 20.0]
ON_KAYITLI = {5.0, 10.0, 15.0}
ANA_ESIK = 10.0
TEKRAR = 1000
TOHUM = 1


def sayi(v, b=1):
    return f"{v:.{b}f}".replace(".", ",")


def yuzde(pay, payda, b=1):
    return "-" if payda == 0 else "%" + sayi(100 * pay / payda, b)


def veri_oku(klasor):
    gunler = []
    for on, ham, insan, claude in ks.gunleri_bul([klasor]):
        g = ks.gun_oku(on, ham, insan, claude)
        g["dahil_i"], g["dahil_c"], g["disi_i"], g["disi_c"] = ks.dislama(g["isaretler"], g["noktalar"])
        gunler.append(g)
    return gunler


def en_yakin(p, digerleri):
    """(uzaklık m, nokta); digerleri boşsa (inf, None)."""
    en = (float("inf"), None)
    for q in digerleri:
        d = mesafe_m(p["enlem"], p["boylam"], q["enlem"], q["boylam"])
        if d < en[0]:
            en = (d, q)
    return en


def gevsek(I, C, esikler):
    """Her eşik için gevşek sayılar. En yakın komşular bir kez hesaplanır."""
    c_yakin = [en_yakin(c, I) for c in C]
    i_yakin = [en_yakin(a, C) for a in I]
    sonuc = {}
    for e in esikler:
        dogru_c = [k for k, (d, _) in enumerate(c_yakin) if d <= e]
        baska = [k for k in dogru_c if c_yakin[k][1]["kayit_no"] != C[k]["kayit_no"]]
        bulunan_i = [k for k, (d, _) in enumerate(i_yakin) if d <= e]
        # Aynı işareti en yakın komşu alan (doğru sayılan) noktalar: bir işaret kaç noktayı doğru saydırıyor
        kullanilan = {}
        for k in dogru_c:
            q = c_yakin[k][1]
            anahtar = (q["kayit_no"], q["t_s"])
            kullanilan[anahtar] = kullanilan.get(anahtar, 0) + 1
        sonuc[e] = {"dogru_c": len(dogru_c), "fazladan": len(C) - len(dogru_c), "bulunan_i": len(bulunan_i),
                    "kacirilan": len(I) - len(bulunan_i), "baska_gecis": len(baska),
                    "paylasilan_isaret": sum(1 for v in kullanilan.values() if v > 1),
                    "paylasan_nokta": sum(v for v in kullanilan.values() if v > 1)}
    return sonuc, c_yakin


def sans(gunler, I, esikler, tekrar=TEKRAR, tohum=TOHUM):
    """Rastgele yerleştirmede beklenen sayılar: gevşek (doğru nokta, bulunmuş işaret) ve resmî (çift)."""
    rng = random.Random(tohum)
    kayitlar = []
    for g in gunler:
        for n, k in g["gun"].kayitlar.items():
            m = sum(1 for b in g["dahil_c"] if b["kayit_no"] == n)
            iz = ks.hareket_izi(k.gps)
            if m and iz:
                kayitlar.append((n, m, iz))
    top = {e: {"dogru_c": 0, "bulunan_i": 0, "resmi": 0} for e in esikler}
    say_c = {e: [] for e in esikler}
    say_i = {e: [] for e in esikler}
    for _ in range(tekrar):
        R = []
        for n, m, iz in kayitlar:
            uzunluk = iz[0][-1]
            for _ in range(m):
                enlem, boylam = ks.iz_noktasi(iz, rng.random() * uzunluk)
                R.append({"kayit_no": n, "enlem": enlem, "boylam": boylam, "t_s": 0.0})
        g, _ = gevsek(I, R, esikler)
        for e in esikler:
            top[e]["dogru_c"] += g[e]["dogru_c"]
            top[e]["bulunan_i"] += g[e]["bulunan_i"]
            top[e]["resmi"] += len(ks.eslestir(I, R, e)[0])
            say_c[e].append(g[e]["dogru_c"])
            say_i[e].append(g[e]["bulunan_i"])
    n_nokta = sum(m for _, m, _ in kayitlar)
    return {e: {k: v / tekrar for k, v in top[e].items()} for e in esikler}, say_c, say_i, n_nokta


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("klasor", nargs="?", default="veri/test")
    ap.add_argument("--cikti", default=None, help="varsayılan: <klasor>/gevsek_eslestirme_20261201-02")
    a = ap.parse_args()
    cikti = a.cikti or os.path.join(a.klasor, "gevsek_eslestirme_20261201-02")

    gunler = veri_oku(a.klasor)
    I = [x for g in gunler for x in g["dahil_i"]]
    C = [x for g in gunler for x in g["dahil_c"]]
    G, c_yakin = gevsek(I, C, ESIKLER)
    resmi = {e: ks.sayilar(I, C, e) for e in ESIKLER}
    beklenen, say_c, say_i, n_nokta = sans(gunler, I, ESIKLER)
    if n_nokta != len(C):
        raise SystemExit(f"rastgele nokta sayısı {n_nokta}, algoritma noktası {len(C)}: hareket izi eksik")

    with open(cikti + ".csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["esik_m", "yontem", "dogru_nokta", "fazladan", "bulunan_isaret", "kacirilan", "kesinlik",
                    "duyarlilik", "baska_gecisle_dogru", "beklenen_dogru_nokta", "beklenen_bulunan_isaret"])
        for e in ESIKLER:
            g, r, b = G[e], resmi[e], beklenen[e]
            w.writerow([e, "gevsek", g["dogru_c"], g["fazladan"], g["bulunan_i"], g["kacirilan"],
                        f"{g['dogru_c'] / len(C):.4f}", f"{g['bulunan_i'] / len(I):.4f}", g["baska_gecis"],
                        f"{b['dogru_c']:.2f}", f"{b['bulunan_i']:.2f}"])
            w.writerow([e, "resmi", r["dogru"], r["fazladan"], r["dogru"], r["kacirilan"],
                        f"{r['dogru'] / len(C):.4f}", f"{r['dogru'] / len(I):.4f}", 0,
                        f"{b['resmi']:.2f}", f"{b['resmi']:.2f}"])

    e0 = ANA_ESIK
    g, r, b = G[e0], resmi[e0], beklenen[e0]
    p_c = (1 + sum(1 for x in say_c[e0] if x >= g["dogru_c"])) / (TEKRAR + 1)
    p_i = (1 + sum(1 for x in say_i[e0] if x >= g["bulunan_i"])) / (TEKRAR + 1)
    dd_resmi = (r["dogru"] - b["resmi"]) / (len(I) - b["resmi"])
    dd_gevsek = (g["bulunan_i"] - b["bulunan_i"]) / (len(I) - b["bulunan_i"])
    fk_g = 100 * (g["dogru_c"] - b["dogru_c"]) / len(C)
    fk_r = 100 * (r["dogru"] - b["resmi"]) / len(C)
    fd_g = 100 * (g["bulunan_i"] - b["bulunan_i"]) / len(I)
    fd_r = 100 * (r["dogru"] - b["resmi"]) / len(I)

    s = []
    s.append("# Gevşek eşleştirme: geçiş sınırı ve bire bir koşulu olmadan (test gecesi 1-2 Aralık 2026)")
    s.append("")
    s.append("Keşif analizi, ön kayıtta yok. Betik: `analiz/gevsek_eslestirme.py`. Veri: `veri/test/20261201` ve "
             "`20261202` (ham, algoritma ve sürücü dosyaları, `karsilastir.py` ile aynı okuma ve dışlama).")
    s.append("")
    s.append("Amaç: danışmana ilk iletilen %82 kesinlik ve %73,5 duyarlılık, aşağıdaki gevşek kuralla hesaplanmıştı. "
             "Bu rapor o sayıları depodaki veriden yeniden üretir ve aynı kuralın şansla ne verdiğini gösterir. "
             "Tezde eşleştirme kuralının sonucu ne kadar değiştirdiğine örnek olarak anılır.")
    s.append("")
    s.append("## Tanımlar")
    s.append("")
    s.append("- **Gevşek:** algoritmanın bir noktası, iki günün bütün işaretleri arasında en yakın işarete eşik ya da "
             "daha yakınsa doğru sayılır (geçiş ayrımı yok). Bir işaret, bütün algoritma noktaları arasında en yakın "
             "noktaya eşik ya da daha yakınsa bulunmuş sayılır. Bire bir değildir: bir işaret birden çok noktayı doğru "
             "saydırabilir. Kesinlik = doğru nokta / bütün noktalar, duyarlılık = bulunmuş işaret / bütün işaretler.")
    s.append("- **Resmî** (`karsilastir.py`, ön kayıtlı): aynı geçiş içinde, bire bir, olabildiğince çok çift, "
             "eşitlikte toplam uzaklık en küçük (Macar yöntemi).")
    s.append(f"- **Şansla beklenen:** her geçişte algoritmanın o geçişteki nokta sayısı kadar nokta, geçişin hareket "
             f"hâlindeki GPS izi boyunca rastgele ({TEKRAR} tekrar, tohum {TOHUM}); aynı rastgele noktalar iki yönteme "
             f"de uygulandı. İşaretsiz geçişlerin noktaları da kondu (gevşek yöntemde başka geçişin işaretiyle "
             f"eşleşebilirler). Resmî şans düzeyi `karsilastirma_raporu.md`'dedir; buradaki resmî satır aynı tanımın "
             f"başka rastgele sayılarla yinelenmesidir.")
    s.append("")
    s.append(f"İşaret {len(I)}, algoritma noktası {len(C)}.")
    s.append("")
    s.append(f"## {sayi(e0, 0)} m'de")
    s.append("")
    s.append("| | Gevşek | Resmî |")
    s.append("|---|---|---|")
    s.append(f"| Doğru sayılan algoritma noktası | {g['dogru_c']} | {r['dogru']} |")
    s.append(f"| Fazladan nokta | {g['fazladan']} | {r['fazladan']} |")
    s.append(f"| Bulunmuş işaret | {g['bulunan_i']} | {r['dogru']} |")
    s.append(f"| Kaçırılan işaret | {g['kacirilan']} | {r['kacirilan']} |")
    s.append(f"| Kesinlik | {yuzde(g['dogru_c'], len(C))} | {yuzde(r['dogru'], len(C))} |")
    s.append(f"| Duyarlılık | {yuzde(g['bulunan_i'], len(I))} | {yuzde(r['dogru'], len(I))} |")
    s.append(f"| Şansla beklenen doğru nokta | {sayi(b['dogru_c'])} ({yuzde(b['dogru_c'], len(C))}) | "
             f"{sayi(b['resmi'])} ({yuzde(b['resmi'], len(C))}) |")
    s.append(f"| Şansla beklenen bulunmuş işaret | {sayi(b['bulunan_i'])} ({yuzde(b['bulunan_i'], len(I))}) | "
             f"{sayi(b['resmi'])} ({yuzde(b['resmi'], len(I))}) |")
    s.append(f"| Kesinlikte şansın üstündeki fark (yüzde puanı) | {sayi(fk_g)} | {sayi(fk_r)} |")
    s.append(f"| Duyarlılıkta şansın üstündeki fark (yüzde puanı) | {sayi(fd_g)} | {sayi(fd_r)} |")
    s.append(f"| Düzeltilmiş duyarlılık | {yuzde(dd_gevsek * len(I), len(I))} | "
             f"{yuzde(dd_resmi * len(I), len(I))} |")
    s.append("")
    s.append("Düzeltilmiş duyarlılık = (bulunmuş − beklenen) / (işaret − beklenen); resmî yöntem için tezdeki denklem "
             "(2.10) ile aynı.")
    s.append("")
    s.append(f"- Gevşek yöntemde doğru sayılan {g['dogru_c']} noktanın {g['baska_gecis']}'ünde en yakın işaret başka "
             f"bir geçişteydi (aynı sokağın öbür yönü ya da öbür geçişi).")
    s.append(f"- {g['paylasilan_isaret']} işaret birden çok noktanın en yakın işaretiydi; bu işaretler toplam "
             f"{g['paylasan_nokta']} noktayı doğru saydırdı.")
    s.append(f"- Rastgele yerleştirmenin gevşek yöntemde gözlenen kadar ya da daha çok doğru nokta verme oranı "
             f"p = {sayi(p_c, 3)}, bulunmuş işaret için p = {sayi(p_i, 3)}.")
    s.append("")
    s.append("## Eşiklere göre")
    s.append("")
    s.append("Gevşek yöntemin bütün satırları keşiftir. Resmî yöntemde 5, 10 ve 15 m ön kayıtlı, 7,5, 12,5 ve 20 m "
             "keşif. Parantez içinde sayılar: gevşekte doğru nokta ve bulunmuş işaret, resmîde çift.")
    s.append("")
    s.append("| Eşik (m) | Gevşek kesinlik | Gevşek duyarlılık | Başka geçişle doğru | Gevşek şansla (kesinlik / "
             "duyarlılık) | Resmî kesinlik | Resmî duyarlılık | Resmî şansla beklenen çift |")
    s.append("|---|---|---|---|---|---|---|---|")
    for e in ESIKLER:
        g_, r_, b_ = G[e], resmi[e], beklenen[e]
        s.append(f"| {sayi(e, 1).replace(',0', '')}{'' if e in ON_KAYITLI else ' (keşif)'} | "
                 f"{yuzde(g_['dogru_c'], len(C))} ({g_['dogru_c']}) | {yuzde(g_['bulunan_i'], len(I))} "
                 f"({g_['bulunan_i']}) | {g_['baska_gecis']} | {yuzde(b_['dogru_c'], len(C))} / "
                 f"{yuzde(b_['bulunan_i'], len(I))} | {yuzde(r_['dogru'], len(C))} ({r_['dogru']}) | "
                 f"{yuzde(r_['dogru'], len(I))} | {sayi(b_['resmi'])} |")
    s.append("")
    s.append("## Okuma")
    s.append("")
    s.append(f"- Gevşek kuralla {sayi(e0, 0)} m'de kesinlik {yuzde(r['dogru'], len(C))} yerine "
             f"{yuzde(g['dogru_c'], len(C))}, duyarlılık {yuzde(r['dogru'], len(I))} yerine "
             f"{yuzde(g['bulunan_i'], len(I))} çıkıyor. Ama aynı kural rastgele konan noktalara da "
             f"{yuzde(b['dogru_c'], len(C))} kesinlik ve {yuzde(b['bulunan_i'], len(I))} duyarlılık veriyor; "
             f"resmî kuralda şansla beklenen {sayi(b['resmi'])} çift, yani yaklaşık %{sayi(100 * b['resmi'] / len(C), 0)}.")
    s.append(f"- Şansın üstündeki pay gevşek kuralda artmıyor: kesinlikte {sayi(fk_g)} puan (resmî {sayi(fk_r)}), "
             f"duyarlılıkta {sayi(fd_g)} puan (resmî {sayi(fd_r)}). Yükseliş algoritmadan değil kuraldan geliyor: aynı "
             f"sokak birkaç kez sürüldüğü için noktaların yakınında başka geçişlerin işaretleri de var ve bir işaret "
             f"birden çok noktayı doğru saydırabiliyor.")
    s.append("- Eşik büyüdükçe gevşek kuralın şansla verdiği değer hızla yükseliyor (20 m'de rastgele noktalar %80'in "
             "üstünde); resmî kuralda yükseliş daha yavaş.")
    s.append("")
    with open(cikti + ".md", "w", encoding="utf-8") as f:
        f.write("\n".join(s))
    print("\n".join(s))


if __name__ == "__main__":
    main()
