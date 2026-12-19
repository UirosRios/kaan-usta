"""Sokak girişi ve çıkışındaki fazladan Claude noktaları (keşif, ön kayıtta yok).

Hocanın sorusu (19 Aralık 2026, kullanıcı iletti): fazladan (FP) Claude noktalarının kaçı sokağın başına ya da sonuna
yakın? Öngörü: sokağa girişte ve çıkışta hızlanma / frenleme dikey ivmeyi az da olsa etkileyebilir.

Tanım (geliştirmedeki "fazladanların yarısı geçiş uçlarının 5 sn'sinde" bulgusunun tanımı: geliştirmede 20'nin
10'unu yeniden üretir; testteki sayıya göre seçilmedi): hareketli kısım = GPS hızı >= 3 km/h (algoritmanın duruş
eşiği) olan ilk ve son GPS noktası arası. Giriş = hareketli kısmın ilk 5 sn'si, çıkış = son 5 sn'si, orta = geri kalanı.
Sürücü her geçişin başında ve sonunda durarak bekler; bu bekleme hareketli kısma girmez. Hareketli kısmın dışına düşen
(ör. basış duruşta) olay en yakın uca sayılır.
Olay anı: Claude noktası (TP ve FP) darbe anında, sürücü işareti (TP işareti ve FN) basış anında.
Gruplar karşılaştırmanın 10 m sonucundan (`*_karsilastirma.gpkg`: eslesmeler, eslesmeyenler).

Karşılaştırmalar (keşif; çoklu karşılaştırma düzeltmesi yok, aynı sokaktaki olaylar bağımsız değil):
  - süre payı: giriş ve çıkışın toplam hareket süresindeki payı (olaylar zamana düzgün dağılsaydı beklenen pay);
  - FP ile TP Claude noktası: ikisini de algoritma buldu, tek fark sürücünün basıp basmaması. Fisher kesin testi, iki
    yönlü; giriş ve çıkış ayrıca;
  - FP ile süre payı: binom, tek yönlü (uçta fazla mı?).
Her olay için (ortadakilerde en yakın uca): uca süre, uca yol boyu uzaklık (GPS izi boyunca, hareketin başladığı /
bittiği ana), hız ve hız değişimi (2 sn sonra − 2 sn önce; GPS hızı, `konum_at` ara değeri); testte neden sınıfı, tepe
ve zemin (`veri/test/neden_kacirilan_fazladan_20261201-02.csv`).

Kullanım: python3 analiz/uc_fazladan.py  → veri/test/uc_fazladan_20261201-02.md + .csv
Yalnız standart kütüphane.
"""

import csv
import math
import os
import statistics
import sys

BURASI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(BURASI, "..", "algoritma"))

import tespit  # noqa: E402
from ortak import ac, konum_at, mesafe_m, satirlar  # noqa: E402
from okuma import ham_oku  # noqa: E402

KOK = os.path.normpath(os.path.join(BURASI, ".."))
VERI = {"test": os.path.join(KOK, "veri", "test"), "gelistirme": os.path.join(KOK, "veri", "gelistirme")}
NEDEN_CSV = os.path.join(VERI["test"], "neden_kacirilan_fazladan_20261201-02.csv")
CIKTI = os.path.join(VERI["test"], "uc_fazladan_20261201-02")
UC_S = 5.0
ESIK_M = 10.0
HIZ_FARK_S = 2.0
HAREKET_KMH = tespit.PARAMETRELER["hareket_kmh"]
GRUPLAR = [("fazladan", "FP: fazladan Claude noktası"), ("dogru_claude", "TP: doğru eşleşen Claude noktası"),
           ("dogru_isaret", "TP: doğru eşleşen sürücü işareti"), ("kacirilan", "FN: kaçırılan sürücü işareti")]


def sayi(x, basamak=1):
    return f"{x:.{basamak}f}".replace(".", ",").replace("-", "−")


def yuzde(a, b):
    return f"%{100 * a / b:.0f}" if b else "–"


def p_yaz(p):
    return "< 0,001" if p < 0.001 else sayi(p, 2 if p >= 0.01 else 3)


class Gecis:
    """Bir geçiş: hareketli kısım, yol boyu birikimli uzaklık, giriş / çıkış / orta."""

    def __init__(self, kayit):
        self.kayit = kayit
        self.gps = kayit.gps
        hareket = [g["t"] for g in self.gps if g["hiz_kmh"] is not None and g["hiz_kmh"] >= HAREKET_KMH]
        self.h0, self.h1 = hareket[0], hareket[-1]
        self.sure = self.h1 - self.h0
        self.yol = [0.0]
        for a, b in zip(self.gps, self.gps[1:]):
            self.yol.append(self.yol[-1] + mesafe_m(a["enlem"], a["boylam"], b["enlem"], b["boylam"]))

    def yer(self, t):
        if t - self.h0 < UC_S:
            return "giris"
        if self.h1 - t < UC_S:
            return "cikis"
        return "orta"

    def yol_at(self, t):
        g = self.gps
        if t <= g[0]["t"]:
            return 0.0
        for i in range(len(g) - 1):
            if g[i]["t"] <= t <= g[i + 1]["t"]:
                f = (t - g[i]["t"]) / (g[i + 1]["t"] - g[i]["t"]) if g[i + 1]["t"] > g[i]["t"] else 0.0
                return self.yol[i] + f * (self.yol[i + 1] - self.yol[i])
        return self.yol[-1]

    def hiz(self, t):
        return konum_at(self.gps, t)[2]

    def olcu(self, t):
        yer = self.yer(t)
        if yer == "orta":  # en yakın uç
            uc_t = self.h0 if t - self.h0 <= self.h1 - t else self.h1
        else:
            uc_t = self.h1 if yer == "cikis" else self.h0
        return {"yer": yer, "uca_s": abs(t - uc_t), "uca_m": abs(self.yol_at(t) - self.yol_at(uc_t)),
                "hiz_kmh": self.hiz(t), "hiz_degisimi_kmh": self.hiz(t + HIZ_FARK_S) - self.hiz(t - HIZ_FARK_S)}


def oku(veri):
    """Bir veri klasörünün geçişleri ve 10 m olayları."""
    gecisler, olaylar = {}, []
    klasor = VERI[veri]
    for g in sorted(os.listdir(klasor)):
        gun = os.path.join(klasor, g)
        ham = os.path.join(gun, f"mikromobilite_{g}_ham.gpkg")
        kar = os.path.join(gun, f"mikromobilite_{g}_karsilastirma.gpkg")
        if not (g.startswith("2") and os.path.exists(ham) and os.path.exists(kar)):
            continue
        for no, k in ham_oku(ham).kayitlar.items():
            gecisler[no] = Gecis(k)
        db = ac(kar)
        for r in satirlar(db, "eslesmeler", ["esik_m", "kayit_no", "kesit", "insan_t_s", "claude_t_s"]):
            if r["esik_m"] == ESIK_M:
                olaylar.append({"veri": veri, "grup": "dogru_claude", "kayit_no": r["kayit_no"], "kesit": r["kesit"],
                                "t_s": r["claude_t_s"]})
                olaylar.append({"veri": veri, "grup": "dogru_isaret", "kayit_no": r["kayit_no"], "kesit": r["kesit"],
                                "t_s": r["insan_t_s"]})
        for r in satirlar(db, "eslesmeyenler", ["esik_m", "kayit_no", "kesit", "taraf", "t_s"]):
            if r["esik_m"] == ESIK_M:
                olaylar.append({"veri": veri, "grup": "fazladan" if r["taraf"] == "claude" else "kacirilan",
                                "kayit_no": r["kayit_no"], "kesit": r["kesit"], "t_s": r["t_s"]})
        db.close()
    for o in olaylar:
        o.update(gecisler[o["kayit_no"]].olcu(o["t_s"]))
    giris = sum(min(UC_S, g.sure) for g in gecisler.values())
    cikis = sum(min(UC_S, g.sure - min(UC_S, g.sure)) for g in gecisler.values())
    toplam = sum(g.sure for g in gecisler.values())
    return gecisler, olaylar, {"giris": giris / toplam, "cikis": cikis / toplam, "uc": (giris + cikis) / toplam,
                               "toplam_s": toplam}


def fisher(a, b, c, d):
    """2×2 tablo [[a, b], [c, d]], iki yönlü Fisher kesin testi (olasılığı gözlenenden büyük olmayanların toplamı)."""
    n1, n2, k = a + b, c + d, a + c

    def p(x):
        return math.comb(n1, x) * math.comb(n2, k - x) / math.comb(n1 + n2, k)
    p0 = p(a)
    return min(1.0, sum(p(x) for x in range(max(0, k - n2), min(k, n1) + 1) if p(x) <= p0 * (1 + 1e-9)))


def binom_ust(k, n, p):
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k, n + 1))


def binom_iki(k, n, p):
    """İki yönlü kesin binom testi (olasılığı gözlenenden büyük olmayanların toplamı)."""
    def pk(i):
        return math.comb(n, i) * p ** i * (1 - p) ** (n - i)
    p0 = pk(k)
    return min(1.0, sum(pk(i) for i in range(n + 1) if pk(i) <= p0 * (1 + 1e-9)))


def neden_oku():
    tablo = {}
    with open(NEDEN_CSV, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            tablo[(r["grup"], r["kayit_no"], round(float(r["t_olay"]), 3))] = r
    return tablo


def main():
    veriler = {v: oku(v) for v in ("test", "gelistirme")}
    neden = neden_oku()
    for o in veriler["test"][1]:
        anahtar = {"fazladan": "fazladan", "kacirilan": "kacirilan", "dogru_isaret": "dogru"}.get(o["grup"])
        r = neden.get((anahtar, o["kayit_no"], round(o["t_s"], 3))) if anahtar else None
        if anahtar and r is None:
            sys.exit(f"HATA: neden tablosunda yok: {o['grup']} {o['kayit_no']} {o['t_s']}")
        o["neden_sinifi"] = r["sinif"] if r and o["grup"] != "dogru_isaret" else ""
        o["tepe"] = float(r["tepe"]) if r and o["grup"] == "fazladan" else None
        o["zemin"] = float(r["zemin"]) if r and o["grup"] == "fazladan" else None
    # Denetim: neden incelemesindeki C1 (sürücü basmadı, uçta) bu tanımla aynı olmalı
    for o in veriler["test"][1]:
        if o["grup"] == "fazladan" and o["neden_sinifi"] in ("C1", "C2"):
            if (o["neden_sinifi"] == "C1") != (o["yer"] != "orta"):
                sys.exit(f"HATA: neden sınıfı ile uç tanımı uyuşmuyor: {o['kayit_no']} {o['t_s']}")

    # CSV
    alanlar = ["veri", "grup", "kayit_no", "kesit", "t_s", "yer", "uca_s", "uca_m", "hiz_kmh", "hiz_degisimi_kmh",
               "neden_sinifi", "tepe", "zemin"]
    with open(CIKTI + ".csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(alanlar)
        for v in ("test", "gelistirme"):
            for o in sorted(veriler[v][1], key=lambda o: ([g for g, _ in GRUPLAR].index(o["grup"]), o["kayit_no"],
                                                          o["t_s"])):
                w.writerow([round(o[k], 3) if isinstance(o.get(k), float) else ("" if o.get(k) is None else o[k])
                            for k in alanlar])

    # Rapor
    def grup(v, g):
        return [o for o in veriler[v][1] if o["grup"] == g]

    def hucre(v, g):
        rs = grup(v, g)
        gi, ci = sum(o["yer"] == "giris" for o in rs), sum(o["yer"] == "cikis" for o in rs)
        return f"{gi + ci} / {len(rs)} ({yuzde(gi + ci, len(rs))}): giriş {gi}, çıkış {ci}"

    sonuc = ["| | Test (1-2 Aralık) | Geliştirme (25 ve 28 Kasım) |", "|---|---|---|"]
    for g, ad in GRUPLAR:
        satir = f"| {ad} | {hucre('test', g)} | {hucre('gelistirme', g)} |"
        sonuc.append(f"| **{ad}** | **{hucre('test', g)}** | **{hucre('gelistirme', g)}** |" if g == "fazladan"
                     else satir)
    pay = {v: veriler[v][2] for v in veriler}
    sonuc.append("| Hareket süresinin payı (olaylar zamana düzgün dağılsaydı) | "
                 + " | ".join(f"%{100 * pay[v]['uc']:.0f}: giriş %{100 * pay[v]['giris']:.0f}, çıkış "
                              f"%{100 * pay[v]['cikis']:.0f}" for v in ("test", "gelistirme")) + " |")
    gecis_sayisi = {v: len(veriler[v][0]) for v in veriler}
    sure_ortanca = {v: statistics.median(g.sure for g in veriler[v][0].values()) for v in veriler}

    test_tab = ["| Karşılaştırma | Test | p | Geliştirme | p |", "|---|---|---|---|---|"]
    for yer_ad, yerler in (("Giriş ya da çıkış", ("giris", "cikis")), ("Giriş", ("giris",)), ("Çıkış", ("cikis",))):
        hucreler = []
        for v in ("test", "gelistirme"):
            f, t = grup(v, "fazladan"), grup(v, "dogru_claude")
            fu, tu = sum(o["yer"] in yerler for o in f), sum(o["yer"] in yerler for o in t)
            hucreler += [f"FP {fu} / {len(f)} ({yuzde(fu, len(f))}), TP {tu} / {len(t)} ({yuzde(tu, len(t))})",
                         p_yaz(fisher(fu, len(f) - fu, tu, len(t) - tu))]
        test_tab.append(f"| {yer_ad}: FP ile TP Claude noktası (Fisher, iki yönlü) | " + " | ".join(hucreler) + " |")
    hucreler = []
    for v in ("test", "gelistirme"):
        f = grup(v, "fazladan")
        fu = sum(o["yer"] != "orta" for o in f)
        hucreler += [f"FP {fu} / {len(f)}, beklenen {sayi(pay[v]['uc'] * len(f))}",
                     p_yaz(binom_ust(fu, len(f), pay[v]["uc"]))]
    test_tab.append("| Giriş ya da çıkış: FP ile süre payı (binom, tek yönlü) | " + " | ".join(hucreler) + " |")

    # Sonradan bakılan (19 Aralık): uçta algoritma mı fazla nokta koyuyor, sürücü mü az basıyor?
    YER_AD = {"giris": "Giriş (ilk 5 sn)", "cikis": "Çıkış (son 5 sn)", "orta": "Orta"}

    def kim_tablosu(v):
        _, olaylar, pv = veriler[v]
        toplam_s = pv["toplam_s"]
        sure = {"giris": pv["giris"] * toplam_s, "cikis": pv["cikis"] * toplam_s}
        sure["orta"] = toplam_s - sure["giris"] - sure["cikis"]
        c = {}
        for o in olaylar:
            c[(o["grup"], o["yer"])] = c.get((o["grup"], o["yer"]), 0) + 1
        n_cl = sum(1 for o in olaylar if o["grup"] in ("dogru_claude", "fazladan"))
        n_is = sum(1 for o in olaylar if o["grup"] in ("dogru_isaret", "kacirilan"))
        out = ["| Bölüm | Hareket süresi | Claude noktası | Sürücü işareti | TP (Claude / işaret) | FP | FN |",
               "|---|---|---|---|---|---|---|"]
        pler = []
        for y in ("giris", "cikis", "orta"):
            cl = c.get(("dogru_claude", y), 0) + c.get(("fazladan", y), 0)
            is_ = c.get(("dogru_isaret", y), 0) + c.get(("kacirilan", y), 0)
            dk = sure[y] / 60
            out.append(f"| {YER_AD[y]} | {sayi(sure[y], 0)} sn ({yuzde(sure[y], toplam_s)}) | "
                       f"{cl} ({yuzde(cl, n_cl)}), dakikada {sayi(cl / dk)} | "
                       f"{is_} ({yuzde(is_, n_is)}), dakikada {sayi(is_ / dk)} | "
                       f"{c.get(('dogru_claude', y), 0)} / {c.get(('dogru_isaret', y), 0)} | {c.get(('fazladan', y), 0)} | "
                       f"{c.get(('kacirilan', y), 0)} |")
            if y != "orta":
                pay_y = sure[y] / toplam_s
                pler.append(f"{YER_AD[y].split(' ')[0].lower()}: Claude {cl} (beklenen {sayi(n_cl * pay_y)}, p = "
                            f"{p_yaz(binom_iki(cl, n_cl, pay_y))}), sürücü {is_} (beklenen {sayi(n_is * pay_y)}, p = "
                            f"{p_yaz(binom_iki(is_, n_is, pay_y))})")
        out.append(f"| Toplam | {sayi(toplam_s, 0)} sn | {n_cl}, dakikada {sayi(n_cl / (toplam_s / 60))} | "
                   f"{n_is}, dakikada {sayi(n_is / (toplam_s / 60))} | | | |")
        return "\n".join(out), "; ".join(pler)

    kim_test, kim_test_p = kim_tablosu("test")
    kim_gel, kim_gel_p = kim_tablosu("gelistirme")

    uc_fp = sorted((o for o in grup("test", "fazladan") if o["yer"] != "orta"),
                   key=lambda o: (o["yer"] != "giris", o["kayit_no"], o["t_s"]))
    nokta = ["| Kayıt | Kesit | Yer | Uca (sn) | Uca, yol boyu (m) | Hız (km/h) | Hız değişimi (km/h, ±2 sn) | "
             "Neden sınıfı | Tepe (m/s²) | Zemin (m/s²) |", "|---|---|---|---|---|---|---|---|---|---|"]
    for o in uc_fp:
        nokta.append(f"| {o['kayit_no']} | {o['kesit']} | {'giriş' if o['yer'] == 'giris' else 'çıkış'} | "
                     f"{sayi(o['uca_s'])} | {sayi(o['uca_m'])} | {sayi(o['hiz_kmh'])} | "
                     f"{'+' if o['hiz_degisimi_kmh'] > 0 else ''}{sayi(o['hiz_degisimi_kmh'])} | {o['neden_sinifi']} | "
                     f"{sayi(o['tepe'])} | {sayi(o['zemin'])} |")
    siniflar = {s: sum(o["neden_sinifi"] == s for o in uc_fp) for s in ("C1", "A", "B")}
    a_tum = [o for o in grup("test", "fazladan") if o["neden_sinifi"] == "A"]
    a_uc = sum(o["yer"] != "orta" for o in a_tum)
    giris_fp = [o for o in uc_fp if o["yer"] == "giris"]
    cikis_fp = [o for o in uc_fp if o["yer"] == "cikis"]
    orta_fp = [o for o in grup("test", "fazladan") if o["yer"] == "orta"]
    en_uzak = max(o["uca_m"] for o in uc_fp)

    def ort(rs, k):
        return sayi(statistics.median(o[k] for o in rs))

    f_test, f_gel = grup("test", "fazladan"), grup("gelistirme", "fazladan")
    fu_test, fu_gel = sum(o["yer"] != "orta" for o in f_test), sum(o["yer"] != "orta" for o in f_gel)
    metin = f"""# Sokak girişi ve çıkışındaki fazladan noktalar (test gecesi 1-2 Aralık 2026, 10 m)

Keşif amaçlı, ön kayıtta yok. Hocanın sorusu (19 Aralık 2026): fazladan (FP) Claude noktalarının kaçı sokağın başına ya
da sonuna yakın? Öngörü: sokağa girişte ve çıkışta hızlanma ve frenleme dikey ivmeyi az da olsa etkileyebilir. Algoritma
1.0 değişmedi. Betik: `analiz/uc_fazladan.py`; olay başına değerler: `{os.path.basename(CIKTI)}.csv`.

**Tanım** (geliştirmedeki "fazladanların yarısı geçiş uçlarının 5 sn'sinde" bulgusunun tanımı; testteki sayıya göre
seçilmedi): hareketli kısım, GPS hızının 3 km/h'i (algoritmanın duruş eşiği) aştığı ilk ve son GPS noktası arasıdır.
**Giriş** hareketli kısmın ilk 5 sn'si, **çıkış** son 5 sn'si, **orta** geri kalanı. Sürücü her geçişin başında ve
sonunda durarak bekler; bekleme hareketli kısma girmez. Claude noktası darbe anında, sürücü işareti basış anında
alındı. Gruplar karşılaştırmanın 10 m sonucundan. Test {gecis_sayisi['test']} geçiş (hareketli kısım ortanca
{sayi(sure_ortanca['test'])} sn), geliştirme {gecis_sayisi['gelistirme']} geçiş ({sayi(sure_ortanca['gelistirme'])} sn).

## Sonuç

{chr(10).join(sonuc)}

Test gecesinde {len(f_test)} fazladan noktanın **{fu_test}'ü ({yuzde(fu_test, len(f_test))})** sokak girişinde ya da
çıkışında: {len(giris_fp)}'i girişte, {len(cikis_fp)}'u çıkışta. Geliştirmede {len(f_gel)} noktanın {fu_gel}'u. Doğru
eşleşen Claude noktalarında bu pay hareket süresinin payına yakın.

## FP uçta daha mı sık?

{chr(10).join(test_tab)}

Doğru ve fazladan noktaların ikisini de algoritma buldu; aralarındaki tek fark sürücünün basıp basmaması. Bu yüzden
asıl karşılaştırma FP ile TP Claude noktası arasındadır. Fark iki veri setinde de aynı yönde, ama sayılar küçük ve
istatistiksel olarak kesin değil. Giriş ve çıkış ayrımı sonradan bakılmış bir alt kırılımdır. Geliştirme verisi
algoritmanın ayarlandığı veridir (ayar bu ölçüte göre yapılmadı).

## FP uçta neden fazla: algoritma mı, sürücü mü? (sonradan bakıldı)

Fazladan nokta, sürücünün 10 m içinde basmadığı Claude noktasıdır. Bir bölümde FP iki yoldan artabilir: Claude orada
olağandan çok nokta koyar ya da sürücü orada olağandan az basar. İkisi ayrı ayrı hareket süresiyle karşılaştırıldı:
her geçişin girişi ve çıkışı 5'er sn olduğu için iki uç eşit süre tutar. Bölüm payı, o bölümdeki noktaların bütün
noktalara oranı; TP'deki iki sayı, bir çiftin Claude noktası ile basışının bölüm sınırının iki yanına düşebilmesinden.

**Test gecesi**

{kim_test}

Süre payına göre beklenenle karşılaştırma (binom, iki yönlü): {kim_test_p}.

**Geliştirme**

{kim_gel}

Süre payına göre: {kim_gel_p}.

Test gecesinde Claude üç bölümde de süre payına yakın oranda nokta koydu; sürücü ise çıkışta dakikada 3,5 kez bastı,
girişte ve ortada 5-6 kez. Çıkışta Claude 15, sürücü 9: bu açık 9 FP'ye karşı 3 FN olarak görünüyor. Yani testteki
çıkış fazlalığı algoritmanın frende fazla sinyal görmesinden çok sürücünün dururken daha seyrek basmasından geliyor.
Geliştirmede iki taraf birlikte katkı yaptı: Claude çıkışta biraz fazla nokta koydu, sürücü iki uçta da ortadan seyrek
bastı. Farkların hepsi şansla açıklanabilecek büyüklükte.

## Uçtaki fazladan noktalar (test, {len(uc_fp)})

{chr(10).join(nokta)}

- **Sokak ucuna uzaklık:** hepsi hareketin başladığı ya da bittiği yere yol boyunca {sayi(en_uzak)} m'den yakın.
- **Hız:** girişteki {len(giris_fp)} noktanın {sum(o['hiz_degisimi_kmh'] > 0 for o in giris_fp)}'inde hız artıyor,
  çıkıştaki {len(cikis_fp)} noktanın {sum(o['hiz_degisimi_kmh'] < 0 for o in cikis_fp)}'unda düşüyor (2 sn sonraki ile
  2 sn önceki GPS hızının farkı).
- **Neden sınıfı** (`neden_kacirilan_fazladan_20261201-02.md`): {siniflar['C1']}'unda sürücü yakında hiç basmadı (C1);
  {siniflar['A']}'ünde bastı ama işaret 10 m'den uzakta kaldı (A, sürücü geç bastı); {siniflar['B']}'inde basışı başka
  bir Claude noktasıyla eşleşti (B). A sınıfının {len(a_tum)} noktasının {a_uc}'ü de uçta.
- **Darbe:** uçtaki {len(uc_fp)} FP'de tepe ortancası {ort(uc_fp, 'tepe')}, zemin {ort(uc_fp, 'zemin')} m/s²; ortadaki
  {len(orta_fp)} FP'de {ort(orta_fp, 'tepe')} ve {ort(orta_fp, 'zemin')} m/s² (yalnız betimleme, sınanmadı).

## Yorum ve sınırlar

- Fazladan noktaların azımsanmayacak bir kısmı sokak girişinde ve çıkışında; pay, doğru eşleşen noktalardan ve hareket
  süresinin payından biraz yüksek. Fark en çok çıkışta, yani yavaşlayıp dururken. Hocanın öngörüsü de bu yöndeydi,
  ama test farkı tek başına şansla açıklanabilir.
- Algoritma uçlarda olağandan belirgin fazla nokta koymuyor (yukarıdaki "algoritma mı, sürücü mü?" tabloları); testteki
  çıkış fazlalığı büyük ölçüde sürücünün çıkışta seyrek basmasından geliyor. Fren ile yoldaki nesneyi ayırmak için
  yapılan iki sınama: `uc_nedeni_20261201-02.md`.
- Bu veri nedeni tek başına ayıramıyor. Olasılıklar: (1) frenleme ya da hızlanmanın kendisi; (2) sokak ağzındaki gerçek darbeler
  (kaldırım rampası, ızgara, kavşak kenarı) sürücünün işaretlemediği; (3) sürücünün dikkatinin o anda frende olması
  (geç basmaların üçü de uçta); (4) algoritmanın ±5 sn'lik zemin penceresinin çıkışta duruş anını da içine alması,
  zemin düşük kalınca oranın büyümesi (geliştirmede zemini yalnız hareketli örneklerden hesaplamak denendi, uçtaki
  fazladanları azaltmadı).
- Tek gece, tek sürücü, tek telefon. Aynı sokaktaki olaylar bağımsız değil; p değerleri yalnız yön gösterir.
  Algoritma bu bulguya göre değiştirilmez; değişiklik ancak yeni sürüm ve yeni test verisiyle olur.
"""
    with open(CIKTI + ".md", "w", encoding="utf-8") as f:
        f.write(metin)
    print(metin)
    print(f"-> {CIKTI}.md, .csv")


if __name__ == "__main__":
    main()
