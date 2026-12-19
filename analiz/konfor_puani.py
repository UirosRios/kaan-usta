"""Konfor puanı incelemesi (keşif, ön kayıtta yok): kıyas tabanı, sıralama mı ölçek mi, tutarlılık.

Kurallar sonuçlardan önce yazıldı ve ayrı commit'le gönderildi: veri/test/konfor_puani_kurallar.md (commit 3ec780b).
Algoritma 1.0 değişmez; hız ve RMS `tespit.hesapla` (donmuş kod) ile ham dosyadan yeniden hesaplanır ve indeksin Claude
dosyasındakiyle aynı çıktığı denetlenir.

Kullanım: python3 analiz/konfor_puani.py  → veri/test/konfor_puani_20261201-02.md + .csv
Yalnız standart kütüphane (grafik ayrı: analiz/konfor_puani_grafik.py).
"""

import csv
import math
import os
import random
import statistics
import sys

BURASI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(BURASI, "..", "algoritma"))

import tespit  # noqa: E402
from okuma import claude_oku, ham_oku, insan_oku  # noqa: E402

KOK = os.path.normpath(os.path.join(BURASI, ".."))
VERI = {"test": os.path.join(KOK, "veri", "test"), "gelistirme": os.path.join(KOK, "veri", "gelistirme")}
CIKTI = os.path.join(VERI["test"], "konfor_puani_20261201-02")
P = tespit.PARAMETRELER
TEKRAR, TOHUM = 10000, 1


def sayi(x, b=2):
    if x is None:
        return "–"
    return f"{x:.{b}f}".replace(".", ",").replace("-", "−")


def p_yaz(p):
    return "< 0,001" if p < 0.001 else sayi(p, 3)


def oku(veri):
    gecis = []
    klasor = VERI[veri]
    for g in sorted(os.listdir(klasor)):
        yol = lambda tur: os.path.join(klasor, g, f"mikromobilite_{g}_{tur}.gpkg")  # noqa: E731
        if not (g.startswith("2") and all(os.path.exists(yol(t)) for t in ("ham", "insan", "claude"))):
            continue
        h = ham_oku(yol("ham"))
        _, ip = insan_oku(yol("insan"))
        _, cp = claude_oku(yol("claude"))
        for no, k in h.kayitlar.items():
            ins = ip.get(no)
            if not ins or ins.get("durum") != "puanlandi" or no not in cp:
                continue
            _, konf = tespit.hesapla(k, h.ivme_yukle(k))
            k.ivme = None
            c = cp[no]
            if abs(konf["indeks_ms2"] - c["indeks_ms2"]) > 0.006 or abs(konf["puan_ondalik"] - c["puan_ondalik"]) > 0.006:
                sys.exit(f"HATA: {no} yeniden hesaplanan indeks / puan Claude dosyasıyla aynı değil")
            gecis.append({"veri": veri, "gun": g, "kayit_no": no, "kesit": k.oz["kesit"], "ad": ins.get("kesit_adi") or "",
                          "yon": k.oz["yon"], "surucu": int(ins["puan"]), "claude": int(c["puan"]),
                          "ondalik": konf["puan_ondalik"], "indeks": konf["indeks_ms2"], "rms": konf["rms_ms2"],
                          "hiz": konf["hiz_kmh"]})
    return gecis


def siralar(x):
    s = sorted(range(len(x)), key=lambda i: x[i])
    r = [0.0] * len(x)
    i = 0
    while i < len(s):
        j = i
        while j + 1 < len(s) and x[s[j + 1]] == x[s[i]]:
            j += 1
        for k in range(i, j + 1):
            r[s[k]] = (i + j) / 2 + 1
        i = j + 1
    return r


def spearman(a, b):
    ra, rb = siralar(a), siralar(b)
    ma, mb = statistics.mean(ra), statistics.mean(rb)
    n = sum((x - ma) * (y - mb) for x, y in zip(ra, rb))
    d = math.sqrt(sum((x - ma) ** 2 for x in ra) * sum((y - mb) ** 2 for y in rb))
    return n / d if d else None


def kappa_kare(a, b, k=5):
    """Karesel ağırlıklı Cohen kappa, sınıflar 1..k."""
    n = len(a)
    w = lambda i, j: 1 - (i - j) ** 2 / (k - 1) ** 2  # noqa: E731
    po = sum(w(x, y) for x, y in zip(a, b)) / n
    pa = [sum(x == i for x in a) / n for i in range(1, k + 1)]
    pb = [sum(y == j for y in b) / n for j in range(1, k + 1)]
    pe = sum(w(i, j) * pa[i - 1] * pb[j - 1] for i in range(1, k + 1) for j in range(1, k + 1))
    return (po - pe) / (1 - pe) if pe < 1 else None


def olculer(s, c):
    n = len(s)
    return {"tam": sum(x == y for x, y in zip(s, c)), "pm1": sum(abs(x - y) <= 1 for x, y in zip(s, c)),
            "mae": sum(abs(x - y) for x, y in zip(s, c)) / n, "bias": sum(y - x for x, y in zip(s, c)) / n,
            "kappa": kappa_kare(s, c), "rho": spearman(s, c) if len(set(c)) > 1 else None, "n": n}


def permutasyon(s, c, olcu_fn, iyi="buyuk", tekrar=TEKRAR, tohum=TOHUM):
    """c'yi karıştırarak olcu_fn(s, c') dağılımı: (beklenen, p tek yönlü: en az gözlenen kadar iyi)."""
    gozlenen = olcu_fn(s, c)
    rng = random.Random(tohum)
    cc = list(c)
    toplam, uc = 0.0, 0
    for _ in range(tekrar):
        rng.shuffle(cc)
        v = olcu_fn(s, cc)
        toplam += v
        if (v >= gozlenen - 1e-12) if iyi == "buyuk" else (v <= gozlenen + 1e-12):
            uc += 1
    return toplam / tekrar, (uc + 1) / (tekrar + 1)


def en_sik(x):
    sayim = {v: x.count(v) for v in set(x)}
    m = max(sayim.values())
    return min(v for v, n in sayim.items() if n == m)


def main():
    test, gel = oku("test"), oku("gelistirme")
    s, c = [g["surucu"] for g in test], [g["claude"] for g in test]
    n = len(test)
    mod_test, mod_gel = en_sik(s), en_sik([g["surucu"] for g in gel])

    # --- 1. kıyas tabanı
    o_cl = olculer(s, c)
    o_a = olculer(s, [mod_test] * n)
    o_b = olculer(s, [mod_gel] * n)
    perm = {
        "tam": permutasyon(s, c, lambda a, b: sum(x == y for x, y in zip(a, b))),
        "pm1": permutasyon(s, c, lambda a, b: sum(abs(x - y) <= 1 for x, y in zip(a, b))),
        "mae": permutasyon(s, c, lambda a, b: sum(abs(x - y) for x, y in zip(a, b)) / len(a), iyi="kucuk"),
        "kappa": permutasyon(s, c, kappa_kare),
        "rho": permutasyon(s, c, spearman),
    }

    def satir(ad, o, beklenen=None):
        def h(anahtar, f):
            return f(o[anahtar]) if o[anahtar] is not None else "tanımsız"
        return (f"| {ad} | {h('tam', lambda v: f'{v} / {n} (%{100 * v / n:.0f})')} | {h('pm1', lambda v: f'{v} / {n} (%{100 * v / n:.0f})')} | "
                f"{h('mae', sayi)} | {h('bias', sayi)} | {h('kappa', sayi)} | {h('rho', sayi)} |")

    tab1 = ["| Tahmin | Tam uyum | ±1 içinde | Ortalama mutlak fark | Ortalama fark (tahmin − sürücü) | Karesel ağırlıklı kappa | Spearman |",
            "|---|---|---|---|---|---|---|",
            satir("**Claude (Algoritma 1.0)**", o_cl),
            satir(f"Her geçişe {mod_test} (testte sürücünün en sık puanı; cevabı bilen taban)", o_a),
            satir(f"Her geçişe {mod_gel} (geliştirmede sürücünün en sık puanı)", o_b)]
    tab1.append(f"| Claude puanları rastgele karıştırılınca (beklenen) | {sayi(perm['tam'][0], 1)} | {sayi(perm['pm1'][0], 1)} | "
                f"{sayi(perm['mae'][0])} | {sayi(o_cl['bias'])} | {sayi(perm['kappa'][0])} | {sayi(perm['rho'][0])} |")
    tab1.append(f"| p (rastgele karıştırma en az Claude kadar iyi) | {p_yaz(perm['tam'][1])} | {p_yaz(perm['pm1'][1])} | "
                f"{p_yaz(perm['mae'][1])} | | {p_yaz(perm['kappa'][1])} | {p_yaz(perm['rho'][1])} |")

    capraz = ["| Sürücü ↓ / Claude → | 1 | 2 | 3 | 4 | 5 | Toplam |", "|---|---|---|---|---|---|---|"]
    for i in range(1, 6):
        r = [sum(1 for x, y in zip(s, c) if x == i and y == j) for j in range(1, 6)]
        capraz.append(f"| {i} | " + " | ".join(str(v) if v else "·" for v in r) + f" | {sum(r)} |")
    capraz.append("| Toplam | " + " | ".join(str(sum(1 for y in c if y == j)) for j in range(1, 6)) + f" | {n} |")

    # sokak düzeyi
    sokaklar = {}
    for g in test:
        sokaklar.setdefault(g["kesit"], []).append(g)
    sk = sorted(sokaklar)
    s_ort = [statistics.mean(g["surucu"] for g in sokaklar[k]) for k in sk]
    c_ort = [statistics.mean(g["ondalik"] for g in sokaklar[k]) for k in sk]
    li_ort = [statistics.mean(-math.log(g["indeks"]) for g in sokaklar[k]) for k in sk]
    rho_sk, p_sk = spearman(s_ort, c_ort), permutasyon(s_ort, c_ort, spearman)[1]
    mae_sk = statistics.mean(abs(a - b) for a, b in zip(s_ort, c_ort))
    mae_sk_a = statistics.mean(abs(a - mod_test) for a in s_ort)

    # --- 2. sıralama mı ölçek mi
    li = [-math.log(g["indeks"]) for g in test]
    rho_li, p_li = spearman(s, li), permutasyon(s, li, spearman)[1]
    rho_li_sk, p_li_sk = spearman(s_ort, li_ort), permutasyon(s_ort, li_ort, spearman)[1]
    duzey = ["| Sürücünün puanı | Geçiş | Claude ondalık puanı: ortanca (en az-en çok) | İndeks, m/s²: ortanca (en az-en çok) |",
             "|---|---|---|---|"]
    for i in range(1, 6):
        gg = [g for g in test if g["surucu"] == i]
        if gg:
            od, ix = [g["ondalik"] for g in gg], [g["indeks"] for g in gg]
            duzey.append(f"| {i} | {len(gg)} | {sayi(statistics.median(od))} ({sayi(min(od))}-{sayi(max(od))}) | "
                         f"{sayi(statistics.median(ix), 1)} ({sayi(min(ix), 1)}-{sayi(max(ix), 1)}) |")

    def egim(xs, ys):
        mx, my = statistics.mean(xs), statistics.mean(ys)
        b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
        return my - b * mx, b
    a_t, b_t = egim([math.log(g["indeks"]) for g in test], s)
    a_g, b_g = egim([math.log(g["indeks"]) for g in gel], [g["surucu"] for g in gel])
    sd_s, sd_c = statistics.pstdev(s), statistics.pstdev([g["ondalik"] for g in test])
    sd_gs = statistics.pstdev([g["surucu"] for g in gel])
    ix_t = [g["indeks"] for g in test]
    ix_g = [g["indeks"] for g in gel]

    # --- 3. tutarlılık
    iki = {k: v for k, v in sokaklar.items() if len(v) == 2}
    tut = ["| Kesit | Ad | Sürücü (gidiş / dönüş) | Claude (gidiş / dönüş) | Claude ondalık | Hız, km/h | RMS, m/s² |",
           "|---|---|---|---|---|---|---|"]
    d_on, d_hiz, d_rms = [], [], []
    ayni_s = ayni_c = pm1_s = pm1_c = 0
    for k in sorted(iki):
        gd = sorted(iki[k], key=lambda g: (g["yon"] != "gidis", g["kayit_no"]))
        a, b = gd
        ayni_s += a["surucu"] == b["surucu"]
        ayni_c += a["claude"] == b["claude"]
        pm1_s += abs(a["surucu"] - b["surucu"]) <= 1
        pm1_c += abs(a["claude"] - b["claude"]) <= 1
        d_on.append(b["ondalik"] - a["ondalik"])
        d_hiz.append(b["hiz"] - a["hiz"])
        d_rms.append(b["rms"] - a["rms"])
        tut.append(f"| {k} | {a['ad']} | {a['surucu']} / {b['surucu']} | {a['claude']} / {b['claude']} | "
                   f"{sayi(a['ondalik'])} / {sayi(b['ondalik'])} | {sayi(a['hiz'], 1)} / {sayi(b['hiz'], 1)} | "
                   f"{sayi(a['rms'], 1)} / {sayi(b['rms'], 1)} |")
    rho_hiz = spearman(d_on, d_hiz)
    rho_rms = spearman(d_on, d_rms)
    ort_abs_on = statistics.mean(abs(x) for x in d_on)
    # geliştirme: aynı gün aynı sokaktaki geçişler
    gsok = {}
    for g in gel:
        gsok.setdefault((g["gun"], g["kesit"]), []).append(g)
    gel_tut = ["| Gün | Kesit | Geçiş | Sürücü puanları | Claude puanları | Claude ondalık |", "|---|---|---|---|---|---|"]
    for (gun, k), v in sorted(gsok.items()):
        if len(v) < 2:
            continue
        v = sorted(v, key=lambda g: g["kayit_no"])
        gel_tut.append(f"| {gun} | {k} | {len(v)} | {', '.join(str(g['surucu']) for g in v)} | "
                       f"{', '.join(str(g['claude']) for g in v)} | {', '.join(sayi(g['ondalik']) for g in v)} |")

    # CSV
    with open(CIKTI + ".csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        alan = ["veri", "gun", "kayit_no", "kesit", "ad", "yon", "surucu", "claude", "ondalik", "indeks", "rms", "hiz"]
        w.writerow(alan)
        for g in test + gel:
            w.writerow([round(g[a], 3) if isinstance(g[a], float) else g[a] for a in alan])

    metin = f"""# Konfor puanı incelemesi (test gecesi 1-2 Aralık 2026)

Keşif amaçlı, ön kayıtta yok. Kurallar sonuçlardan önce yazılıp ayrı commit'le gönderildi: `konfor_puani_kurallar.md`
(commit `3ec780b`; kurallardan önce görülen birkaç sayı orada yazılı). Betik: `analiz/konfor_puani.py`; geçiş başına
değerler: `{os.path.basename(CIKTI)}.csv`. Algoritma 1.0 değişmedi; ortalama hız ve RMS donmuş kodla ham dosyadan yeniden
hesaplandı, indeks ve ondalık puan {n} geçişin hepsinde Claude dosyasıyla aynı çıktı.

**Konfor puanı nasıl hesaplanıyor:** hareket hâlindeki 1 sn'lik blokların dikey sarsıntı RMS'i, 15 km/h'e göre düzeltilir
(indeks = RMS × (15 / ortalama hız)^{sayi(P['hiz_ussu'])}); puan = {sayi(P['puan_a'])} − {sayi(-P['puan_b'])} × ln(indeks),
1-5 arasına sıkıştırılıp yuvarlanır. Hız üssü ve çeviri doğrusu geliştirme verisinden (19 geçiş) seçildi.

Test gecesinde {n} geçiş, {len(sokaklar)} sokak. Sürücü puanları: {', '.join(f'{i}: {s.count(i)}' for i in range(1, 6))};
Claude puanları: {', '.join(f'{i}: {c.count(i)}' for i in range(1, 6))}.

## 1. Kıyas tabanı

{chr(10).join(tab1)}

Rastgele karıştırma: Claude'un 31 puanı geçişler arasında {TEKRAR} kez karıştırıldı (tohum {TOHUM}); p, karıştırılmış
puanların en az gözlenen kadar iyi çıkma payı (tek yönlü). Geçişler bağımsız değil, bu p'ler iyimserdir.

**Çapraz çizelge (geçiş sayısı):**

{chr(10).join(capraz)}

**Sokak düzeyi ({len(sk)} sokak, geçişlerin ortalaması):** Spearman {sayi(rho_sk)} (permütasyon p {p_yaz(p_sk)}); sürücü
ortalaması ile Claude ondalık ortalaması arasındaki ortalama mutlak fark {sayi(mae_sk)} puan (her sokağa {mod_test}
demek: {sayi(mae_sk_a)}).

## 2. Sıralama mı, ölçek mi?

- **Sıralama:** sürücü puanı ile sarsıntı indeksi (yuvarlanmamış; büyük indeks = sarsıntılı) arasında Spearman, geçiş
  düzeyinde {sayi(rho_li)} (p {p_yaz(p_li)}), sokak düzeyinde {sayi(rho_li_sk)} (p {p_yaz(p_li_sk)}). Yuvarlanmış Claude
  puanıyla geçiş düzeyinde {sayi(o_cl['rho'])}.
- **Ölçek:** sürücü puanlarının yayılımı (standart sapma) {sayi(sd_s)}, Claude ondalık puanlarınınki {sayi(sd_c)}.
  Geliştirmede sürücü puanlarının yayılımı {sayi(sd_gs)} idi.
- **İndeks aralığı:** testte {sayi(min(ix_t), 1)}-{sayi(max(ix_t), 1)} m/s² (ortanca {sayi(statistics.median(ix_t), 1)}),
  geliştirmede {sayi(min(ix_g), 1)}-{sayi(max(ix_g), 1)} m/s² (ortanca {sayi(statistics.median(ix_g), 1)}).
- **Doğrular (yalnız betimleme):** geliştirmedeki çeviri puan = {sayi(P['puan_a'])} − {sayi(-P['puan_b'])} × ln I;
  geliştirme verisine en küçük kareler (bu betikte, kırpmasız) {sayi(a_g)} − {sayi(-b_g)} × ln I; test verisine
  {sayi(a_t)} − {sayi(-b_t)} × ln I.

{chr(10).join(duzey)}

## 3. Tutarlılık

İki geçişli {len(iki)} sokakta gidiş ve dönüş: sürücü {ayni_s} sokakta aynı puanı verdi (±1 içinde {pm1_s}); Claude
{ayni_c} sokakta (±1 içinde {pm1_c}). Claude ondalık puanının gidiş ile dönüş arasındaki ortalama mutlak farkı
{sayi(ort_abs_on)} puan. Bu farkın (dönüş − gidiş) hız farkıyla Spearman'ı {sayi(rho_hiz)}, RMS farkıyla {sayi(rho_rms)}.
Puan RMS'ten hesaplandığı için ikincisi beklenen bir ilişki; asıl bilgi, aynı sokağın iki yönünde ölçülen sarsıntının
farklı çıkması ve bunun hızla açıklanmaması.

{chr(10).join(tut)}

**Tavan:** sürücü iki yöne {len(iki)} sokağın {ayni_s}'sinde (%{100 * ayni_s / len(iki):.0f}) aynı puanı verdi; Claude'un
puanı sürücününkiyle {n} geçişin {o_cl['tam']}'unda (%{100 * o_cl['tam'] / n:.0f}) aynı. Uyumun düşüklüğünü sürücünün
tutarsızlığı açıklamıyor.

**Geliştirme (aynı gün aynı sokak):**

{chr(10).join(gel_tut)}

## Okuma

- **Kıyas:** Claude'un puanı sokakları kabaca doğru sıralıyor: karesel ağırlıklı kappa {sayi(o_cl['kappa'])}, ±1 içinde
  rastgele karıştırmadan iyi (p {p_yaz(perm['pm1'][1])}), sokak düzeyinde Spearman {sayi(rho_sk)}. Ama tam uyumu
  rastgeleden iyi değil ({o_cl['tam']} / {n}; rastgele beklenen {sayi(perm['tam'][0], 1)}) ve her geçişe {mod_test} demek
  ortalama farkta daha iyi ({sayi(o_a['mae'])} / {sayi(o_cl['mae'])}). Geliştirmede de sürücünün en sık puanı {mod_gel}
  idi: cevabı bilmeyen biri de "hep {mod_gel}" diyebilirdi. Tezde "±1 içinde %{100 * o_cl['pm1'] / n:.0f}" tek başına
  yazılmamalı.
- **Sıralama mı, ölçek mi:** İkisi de var, ama asıl sorun indekste. İndeks tek düzgün sokağı (K17 Moda Cad., sürücü puanı
  4) ayırıyor, ama sürücünün 1, 2 ve 3 verdiği sarsıntılı sokakları ayıramıyor (indeks ortancaları yukarıdaki çizelgede).
  Testteki sokakların çoğu sarsıntılıydı ve sürücü puanları 1-3'te toplandı; geliştirmede 1'den 5'e yayılıyordu. Bu
  yüzden testte puan ile indeks arasındaki eğim geliştirmedekinin yaklaşık yarısı ({sayi(b_t)} / {sayi(b_g)}). Yuvarlama da
  bilgi kaybettiriyor (Spearman {sayi(rho_li)} → {sayi(o_cl['rho'])}).
- **Tutarlılık:** Claude aynı sokağın iki yönüne sürücüden daha sık farklı puan veriyor ({ayni_c} / {len(iki)}'e karşı
  {ayni_s} / {len(iki)}). Bu fark hızdan gelmiyor (Spearman {sayi(rho_hiz)}): hız düzeltmesi işini görüyor. Fark, iki yönde
  ölçülen sarsıntının farklı çıkmasından; gidiş ve dönüş yolun farklı yanlarından geçiyor, sürücü ise sokağı bir bütün
  olarak puanlıyor.
- **2.0 için yön (sınanmadı):** sürücünün sarsıntılı sokaklar arasındaki ayrımı genel sarsıntı düzeyinden başka bir şeye,
  örneğin tek tek sert darbelerin sayısına dayanıyor olabilir (4. öneriyle bakılabilir). Sokak puanı iki yönün
  ortalamasından verilirse daha kararlı olur. Her öneri ancak yeni bir test gecesiyle sınanabilir; Algoritma 1.0 değişmez.

Grafik: `grafikler/konfor_puani.png` (`analiz/konfor_puani_grafik.py`).
"""
    with open(CIKTI + ".md", "w", encoding="utf-8") as f:
        f.write(metin)
    print(metin)


if __name__ == "__main__":
    main()
