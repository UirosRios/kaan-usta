"""ISO 2631-1 ek ölçüleri: tepe çarpanı, MTVV, VDV ve üç eksenin toplamı (keşif, 22 Aralık 2026; test gecesi 1-2 Aralık).

`konfor_oneriler.py`'deki öneri 6'nın (dikey a_w) tamamlayıcısı. Standardın metni 22 Aralık'ta okundu; standart, ani tepeli
titreşimde a_w'nin yanında ek ölçü istiyor ve konfor tepkilerini üç eksenin toplam değeri için veriyor. Bu ölçüler
`konfor_oneriler_kurallar.md`'de yok: SONRADAN eklendi, sonuçları bir deneme hesabında görüldükten sonra betiğe yazıldı.

Tanımlar (ISO 2631-1:1997; madde numaraları):
  a_w    Wk ağırlıklı dikey ivmenin etkin değeri, hareketli 1 sn'lik blokların örnekleri (konfor_oneriler ile aynı) (6.1)
  tepe çarpanı  ağırlıklı ivmenin en büyük mutlak değeri / a_w (6.2.1); > 9 ise a_w tek başına yetmez (6.2.2, C.2.2.3)
  MTVV   1 sn'lik kayan etkin değerin en büyüğü; bütünü hareketli pencereler (6.3.1); MTVV / a_w > 1,5 (6.3.3)
  VDV    (∫ a_w(t)^4 dt)^(1/4), hareketli örnekler (6.3.2); VDV / (a_w T^(1/4)) > 1,75 (6.3.3)
  a_v    √(a_wx² + a_wy² + a_wz²); yatay eksenlere Wd, dikeye Wk, çarpanlar 1 (ayakta duran kişi, 8.2.2.2; 6.5)
Yatay eksenler: geçişin ortalama yerçekimi yönüne dik iki yön (hangi iki yön olduğu kareler toplamını değiştirmez); ham
ivme tespit.py'deki 0,4 Hz'lik yüksek geçiren filtreden geçirilir.

Kullanım: python3 analiz/iso_ek_olculer.py → veri/test/iso_ek_olculer_20261201-02.md + .csv   (numpy gerekir)
"""

import csv
import math
import os
import statistics
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import konfor_oneriler as ko  # noqa: E402
from okuma import ham_oku  # noqa: E402
from tespit import dikey_sarsinti  # noqa: E402

CIKTI = os.path.join(ko.VERI["test"], "iso_ek_olculer_20261201-02")
TEPE_SINIR, MTVV_SINIR, VDV_SINIR = 9.0, 1.5, 1.75
F_KESIM = 0.4
sayi = ko.sayi


def wd(f):
    """ISO 2631-1 Wd ağırlığının büyüklüğü (Ek A; bant sınırlama 0,4-100 Hz dahil, basamak yok)."""
    s = 2j * np.pi * np.asarray(f, float)
    w1, w2, w3, w4 = (2 * np.pi * v for v in (0.4, 100, 2.0, 2.0))
    q, q4 = 1 / math.sqrt(2), 0.63
    hh = s ** 2 / (s ** 2 + w1 * s / q + w1 ** 2)
    hl = w2 ** 2 / (s ** 2 + w2 * s / q + w2 ** 2)
    ht = (1 + s / w3) / (1 + s / (q4 * w4) + s ** 2 / w4 ** 2)
    return np.abs(hh * hl * ht)


def agirlikla(d, fs, agirlik):
    n = len(d)
    n2 = 1 << int(math.ceil(math.log2(2 * n)))
    f = np.fft.rfftfreq(n2, 1 / fs)
    w = np.zeros(len(f))
    w[1:] = agirlik(f[1:])
    return np.fft.irfft(np.fft.rfft(np.asarray(d, float), n2) * w, n2)[:n]


def yuksek_geciren(t, a):
    """tespit.py'deki 0,4 Hz'lik birinci dereceden filtre (tezdeki denklem 2.1), tek eksen."""
    tau = 1 / (2 * math.pi * F_KESIM)
    y = np.zeros(len(a))
    for i in range(1, len(a)):
        dt = t[i] - t[i - 1]
        if 0 < dt <= 1:
            k = 2 * tau / dt
            y[i] = k / (k + 1) * (a[i] - a[i - 1]) + (k - 1) / (k + 1) * y[i - 1]
    return y


def gecis_hesapla(kayit, t, x, y, z):
    t = np.asarray(t)
    ham = np.stack([x, y, z], 1).astype(float)
    fs = 1 / float(np.median(np.diff(t)))
    m = ko.hareketli_maske(kayit, t)
    aw_t = agirlikla(dikey_sarsinti(list(t), x, y, z), fs, ko.wk)
    h = aw_t[m]
    a_w = float(np.sqrt(np.mean(h ** 2)))
    pencere = int(round(fs))
    kare = np.cumsum(np.r_[0.0, aw_t ** 2])
    adet = np.cumsum(np.r_[0, m.astype(int)])
    tam = (adet[pencere:] - adet[:-pencere]) == pencere
    mtvv = float(np.sqrt(np.max(((kare[pencere:] - kare[:-pencere]) / pencere)[tam])))
    sure = m.sum() / fs
    vdv = float((np.sum(h ** 4) / fs) ** 0.25)
    g = ham[m].mean(0)
    g /= np.linalg.norm(g)
    e1 = np.cross(g, [1, 0, 0] if abs(g[0]) < 0.9 else [0, 1, 0])
    e1 /= np.linalg.norm(e1)
    e2 = np.cross(g, e1)
    suz = np.stack([yuksek_geciren(t, ham[:, i]) for i in range(3)], 1)
    yatay2 = [float(np.mean(agirlikla(suz @ e, fs, wd)[m] ** 2)) for e in (e1, e2)]
    return {"a_w": a_w, "tepe_carpani": float(np.max(np.abs(h))) / a_w, "mtvv": mtvv, "mtvv_oran": mtvv / a_w,
            "vdv": vdv, "vdv_oran": vdv / (a_w * sure ** 0.25), "a_yatay": math.sqrt(sum(yatay2)),
            "a_v": math.sqrt(a_w ** 2 + sum(yatay2)), "sure_s": float(sure)}


def oku():
    satir = []
    for g in sorted(os.listdir(ko.VERI["test"])):
        yol = os.path.join(ko.VERI["test"], g, f"mikromobilite_{g}_ham.gpkg")
        if not (g.startswith("2") and os.path.exists(yol)):
            continue
        h = ham_oku(yol)
        for no, k in h.kayitlar.items():
            r = gecis_hesapla(k, *h.ivme_yukle(k))
            k.ivme = None
            satir.append({"kayit_no": no, "kesit": k.oz["kesit"], "yon": k.oz["yon"], **r})
    return satir


def aw_denetle(satir):
    """a_w, konfor_oneriler'in CSV'sindekiyle aynı olmalı."""
    with open(ko.CIKTI + ".csv", encoding="utf-8") as f:
        eski = {r["kayit_no"]: float(r["a_w"]) for r in csv.DictReader(f) if r["veri"] == "test"}
    fark = max(abs(r["a_w"] - eski[r["kayit_no"]]) for r in satir)
    if len(eski) != len(satir) or fark > 1e-3:
        sys.exit(f"HATA: a_w önceki raporla aynı değil ({len(eski)} / {len(satir)} geçiş, en büyük fark {fark:.4f})")


def main():
    s = oku()
    aw_denetle(s)
    n = len(s)
    kesit = sorted({r["kesit"] for r in s})

    def ort(k, a):
        return statistics.mean(r[a] for r in s if r["kesit"] == k)

    def ozet(a, b=1):
        v = [r[a] for r in s]
        return f"{sayi(min(v), b)} | {sayi(statistics.median(v), b)} | {sayi(max(v), b)}"
    tepe = [r["tepe_carpani"] > TEPE_SINIR for r in s]
    mt = [r["mtvv_oran"] > MTVV_SINIR for r in s]
    vd = [r["vdv_oran"] > VDV_SINIR for r in s]
    biri = sum(a or b or c for a, b, c in zip(tepe, mt, vd))
    av = {k: ort(k, "a_v") for k in kesit}
    aw = {k: ort(k, "a_w") for k in kesit}
    ust = sum(v > 2 for v in av.values())

    alan = ["kayit_no", "kesit", "yon", "sure_s", "a_w", "tepe_carpani", "mtvv", "mtvv_oran", "vdv", "vdv_oran", "a_yatay", "a_v"]
    with open(CIKTI + ".csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(alan)
        for r in s:
            w.writerow([round(r[a], 4) if isinstance(r[a], float) else r[a] for a in alan])

    tab = ["| Kesit | a_w (dikey), m/s² | a_v (üç eksen), m/s² | Tepe çarpanı | MTVV, m/s² | VDV, m/s^1,75 |", "|---|---|---|---|---|---|"]
    for k in sorted(kesit, key=lambda k: av[k]):
        tab.append(f"| {k} | {sayi(aw[k], 1)} | {sayi(av[k], 1)} | {sayi(ort(k, 'tepe_carpani'), 1)} | {sayi(ort(k, 'mtvv'), 1)} | "
                   f"{sayi(ort(k, 'vdv'), 1)} |")
    metin = f"""# ISO 2631-1 ek ölçüleri: ani tepeler ve üç eksenin toplamı (test gecesi 1-2 Aralık 2026)

Keşif, ön kayıtta yok. **Sonradan eklendi (22 Aralık):** standardın metni okununca `konfor_oneriler_20261201-02.md`'deki öneri
6'nın iki eksiği görüldü. Standart, ani tepeli titreşimde ağırlıklı ivmenin (a_w) yanında ek ölçü istiyor ve konfor
tepkilerini üç eksenin toplam değeri için veriyor. Bu ölçüler `konfor_oneriler_kurallar.md`'de yok; sonuçları bir deneme
hesabında görüldükten sonra betiğe yazıldı. Betik: `analiz/iso_ek_olculer.py` (tanımlar ve madde numaraları orada); geçiş
başına değerler: `{os.path.basename(CIKTI)}.csv`. a_w değerleri önceki raporla aynı.

## Ani tepeler: a_w tek başına yeter mi?

{n} geçiş; her ölçü yalnız hareketli bölümden.

| Ölçü | En az | Ortanca | En çok | Standardın ölçütü | Aşan geçiş |
|---|---|---|---|---|---|
| Tepe çarpanı | {ozet('tepe_carpani')} | > 9 | {sum(tepe)} / {n} |
| MTVV / a_w | {ozet('mtvv_oran', 2)} | > 1,5 | {sum(mt)} / {n} |
| VDV / (a_w · T^¼) | {ozet('vdv_oran', 2)} | > 1,75 | {sum(vd)} / {n} |

- {n} geçişin {biri}'{'u' if biri % 10 == 0 else 'i'} ölçütlerden en az birini aşıyor. Standarda göre böyle bir titreşimde a_w tek başına verilmez, çünkü
  rahatsızlığı olduğundan az gösterebilir. Ek ölçüler: MTVV {sayi(min(r['mtvv'] for r in s), 1)}-{sayi(max(r['mtvv'] for r in s), 1)} m/s² (ortanca {sayi(statistics.median(r['mtvv'] for r in s), 1)}),
  VDV {sayi(min(r['vdv'] for r in s), 1)}-{sayi(max(r['vdv'] for r in s), 1)} m/s^1,75 (ortanca {sayi(statistics.median(r['vdv'] for r in s), 1)}).
- Ölçütün aşılması titreşimin şiddetini değil, ani tepeli olduğunu gösterir. Çukurlu sokaklarda beklenen budur.
- VDV süreyle büyür: farklı uzunluktaki geçişlerin VDV'si doğrudan kıyaslanmaz.

## Üç eksenin toplamı

Sokak başına a_v {sayi(min(av.values()), 1)}-{sayi(max(av.values()), 1)} m/s² (ortanca {sayi(statistics.median(av.values()), 1)}); yalnız dikey a_w {sayi(min(aw.values()), 1)}-{sayi(max(aw.values()), 1)} idi. Yatay eksenler toplamı
geçişlerde ortanca %{100 * (statistics.median(r['a_v'] / r['a_w'] for r in s) - 1):.0f} büyütüyor. {f"{len(kesit)} kesitin hepsi" if ust == len(kesit) else f"{len(kesit)} kesitten {ust} tanesi"} yine 2 m/s²'nin üstünde.

{chr(10).join(tab)}

## Okuma ve sınırlar

- **Standart konfor için sınır değer koymaz.** Ek C bilgilendiricidir: toplu taşımada beklenen yaklaşık tepkileri verir ve
  tepkinin yolcunun beklentisine göre değiştiğini söyler. "En üst aralık" bu yüzden "sınır aşıldı" diye okunmaz.
- **Ölçüm yeri uymuyor.** Ayakta duran kişide standart ayakların bastığı yüzeyi esas alır, bizim telefon gidonda. Uzuvlara
  doğrudan iletilen titreşimin zararları standardın kapsamı dışında. Yatay eksenlere gidonun dönüşü ve frenleme de karışır.
- 125 Hz örnekleme 62,5 Hz'in üstünü görmez, standardın konfor aralığı 80 Hz'e kadar.
- Tek gece, tek sürücü, {len(kesit)} kesit. Yeni test sürüşü yapılmayacak; algoritma 1.0 değişmez.
"""
    with open(CIKTI + ".md", "w", encoding="utf-8") as f:
        f.write(metin)
    print(metin)


if __name__ == "__main__":
    main()
