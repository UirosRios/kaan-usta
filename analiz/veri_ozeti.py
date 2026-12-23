"""Geliştirme ve test verisinin özeti (tez, Materyal ve Yöntem ile Bulgular için).

Kullanım: python3 analiz/veri_ozeti.py [çıktı.md]   (varsayılan veri/veri_ozeti.md)

Yalnız standart kütüphane. Gün klasörlerindeki ham, sürücü (insan) ve algoritma (claude) GeoPackage dosyalarını salt
okunur açar; hiçbir dosyayı değiştirmez. Hareketli GPS noktası: hiz_kmh >= 3 km/sa (algoritmanın duruş eşiği).
"""

import glob
import os
import sqlite3
import statistics
import sys

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KUMELER = [("Geliştirme", "veri/gelistirme"), ("Test", "veri/test")]
HAREKET_KMH = 3.0


def ac(yol):
    return sqlite3.connect(f"file:{yol}?mode=ro", uri=True)


def yuzdelik(degerler, q):
    s = sorted(degerler)
    if not s:
        return float("nan")
    k = (len(s) - 1) * q
    a, b = int(k), min(int(k) + 1, len(s) - 1)
    return s[a] + (s[b] - s[a]) * (k - a)


def sayi(x, basamak=1):
    if isinstance(x, int):
        return str(x)
    return f"{x:.{basamak}f}".replace(".", ",")


def gunler(klasor):
    return sorted(d for d in glob.glob(os.path.join(KOK, klasor, "2026*")) if os.path.isdir(d))


def kume_oku(klasor):
    kayitlar, gps, isaret, claude, puan, gun_adlari = [], [], [], [], [], []
    for d in gunler(klasor):
        ham = glob.glob(os.path.join(d, "*_ham.gpkg"))
        if not ham:
            continue
        gun_adlari.append(os.path.basename(d))
        c = ac(ham[0])
        alanlar = [r[1] for r in c.execute("pragma table_info(kayitlar)")]
        ad = "kesit_adi" if "kesit_adi" in alanlar else "NULL"
        for r in c.execute(f"select kayit_no, kesit, {ad}, yon, sure_s, uzunluk_m, ort_hiz_kmh, ivme_hz, cihaz, "
                           "ivme_sensoru, scooter, hava, sicaklik_c, uygulama_surumu, baslangic_yerel from kayitlar"):
            kayitlar.append(dict(zip(["kayit_no", "kesit", "kesit_adi", "yon", "sure_s", "uzunluk_m", "ort_hiz",
                                      "ivme_hz", "cihaz", "sensor", "scooter", "hava", "sicaklik", "surum",
                                      "baslangic"], r), gun=os.path.basename(d)))
        for r in c.execute("select kayit_no, hiz_kmh, dogruluk_m from gps_noktalari"):
            gps.append(r)
        for yol, liste, sorgu in (
                (glob.glob(os.path.join(d, "*_insan.gpkg")), isaret, "select kayit_no, kaynak from insan_cukurlar"),
                (glob.glob(os.path.join(d, "*_claude.gpkg")), claude, "select kayit_no, NULL from claude_cukurlar")):
            if yol:
                liste.extend(ac(yol[0]).execute(sorgu).fetchall())
        insan = glob.glob(os.path.join(d, "*_insan.gpkg"))
        if insan:
            puan.extend(ac(insan[0]).execute("select kayit_no, puan from insan_puanlar").fetchall())
    return gun_adlari, kayitlar, gps, isaret, claude, puan


def ozet(baslik, gun_adlari, kayitlar, gps, isaret, claude, puan):
    o = [f"## {baslik}", ""]
    kesitler = sorted({(k["gun"], k["kesit"]) for k in kayitlar})
    hareketli = [g[2] for g in gps if g[1] is not None and g[1] >= HAREKET_KMH and g[2] is not None]
    uzun = [k["uzunluk_m"] for k in kayitlar]
    kaynaklar = {}
    for _, kay in isaret:
        kaynaklar[kay] = kaynaklar.get(kay, 0) + 1
    puanli = sum(1 for _, p in puan if p is not None)
    tekil = lambda alan: ", ".join(sorted({str(k[alan]) for k in kayitlar if k[alan] is not None}))
    o += [
        f"- Günler: {', '.join(gun_adlari)}; ilk kayıt {min(k['baslangic'] for k in kayitlar)}, "
        f"son kayıt {max(k['baslangic'] for k in kayitlar)} (İstanbul saati)",
        f"- Geçiş (kayıt): {len(kayitlar)}; kesit (gün içinde kod): {len(kesitler)}",
        f"- Kayıt süresi toplamı: {sayi(sum(k['sure_s'] for k in kayitlar) / 60)} dk; geçiş uzunlukları toplamı: "
        f"{sayi(sum(uzun) / 1000, 2)} km; geçiş uzunluğu ortanca {sayi(statistics.median(uzun), 0)} m "
        f"(en kısa {sayi(min(uzun), 0)}, en uzun {sayi(max(uzun), 0)})",
        f"- Geçiş başına ortalama hız: {sayi(min(k['ort_hiz'] for k in kayitlar))}-"
        f"{sayi(max(k['ort_hiz'] for k in kayitlar))} km/sa",
        f"- GPS noktası: {len(gps)}; hareketli ({sayi(HAREKET_KMH, 0)} km/sa ve üstü) {len(hareketli)}; "
        f"telefonun bildirdiği doğruluk (hareketli): ortanca {sayi(statistics.median(hareketli))} m, "
        f"%95 {sayi(yuzdelik(hareketli, 0.95))} m, en büyük {sayi(max(hareketli))} m",
        f"- İvme örnekleme hızı: {sayi(min(k['ivme_hz'] for k in kayitlar))}-{sayi(max(k['ivme_hz'] for k in kayitlar))} Hz",
        f"- Sürücü işareti: {len(isaret)} ({', '.join(f'{k} {v}' for k, v in sorted(kaynaklar.items()))}); "
        f"puanlı geçiş: {puanli} / {len(kayitlar)}",
        f"- Algoritma noktası: {len(claude)}",
        f"- Cihaz: {tekil('cihaz')}; ivmeölçer: {tekil('sensor')}; scooter (kayıttaki): {tekil('scooter')}",
        f"- Uygulama sürümü: {tekil('surum')}; hava servisinin kaydı: {tekil('hava')}, {tekil('sicaklik')} °C",
        "",
        "| Gün | Kesit | Ad (kayıttaki gibi) | Başlangıç | Geçiş | Yön | Uzunluk ortanca (m) | Sürülen yol (m) | "
        "Süre toplamı (sn) | Ortalama hız (km/sa) | Sürücü işareti | Algoritma noktası |",
        "|---|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    ortancalar = []
    for gun, kesit in kesitler:
        ks = [k for k in kayitlar if k["gun"] == gun and k["kesit"] == kesit]
        nolar = {k["kayit_no"] for k in ks}
        adlar = sorted({k["kesit_adi"] for k in ks if k["kesit_adi"]})
        yonler = ", ".join(sorted({k["yon"] for k in ks if k["yon"]}))
        hiz = sum(k["ort_hiz"] * k["sure_s"] for k in ks) / sum(k["sure_s"] for k in ks)
        ortancalar.append(statistics.median(k["uzunluk_m"] for k in ks))
        bas = min(k["baslangic"] for k in ks)[11:16].replace(":", ".")
        o.append(f"| {gun} | {kesit} | {' / '.join(adlar) or '-'} | {bas} | {len(ks)} | {yonler} | "
                 f"{sayi(ortancalar[-1], 0)} | {sayi(sum(k['uzunluk_m'] for k in ks), 0)} | "
                 f"{sayi(sum(k['sure_s'] for k in ks), 0)} | "
                 f"{sayi(hiz)} | {sum(1 for n, _ in isaret if n in nolar)} | {sum(1 for n, _ in claude if n in nolar)} |")
    hiz = sum(k["ort_hiz"] * k["sure_s"] for k in kayitlar) / sum(k["sure_s"] for k in kayitlar)
    o.append(f"| Toplam | {len(kesitler)} | | | {len(kayitlar)} | | {sayi(sum(ortancalar), 0)} | {sayi(sum(uzun), 0)} | "
             f"{sayi(sum(k['sure_s'] for k in kayitlar), 0)} | {sayi(hiz)} | {len(isaret)} | {len(claude)} |")
    o.append("")
    return o


def main():
    cikis = sys.argv[1] if len(sys.argv) > 1 else os.path.join(KOK, "veri", "veri_ozeti.md")
    satirlar = ["# Veri özeti: geliştirme ve test sürüşleri", "",
                "`python3 analiz/veri_ozeti.py` üretir. Kaynak: gün klasörlerindeki ham, sürücü ve algoritma "
                "dosyaları. Ortalama hız kesitte ve toplamda süreyle ağırlıklı; başlangıç, kesitin ilk kaydının "
                "saati; yön telefonun verdiği kesit yönüne göredir.", ""]
    for baslik, klasor in KUMELER:
        satirlar += ozet(baslik, *kume_oku(klasor))
    with open(cikis, "w", encoding="utf-8") as f:
        f.write("\n".join(satirlar))
    print(cikis)


if __name__ == "__main__":
    main()
