"""Sokak girişi / çıkışındaki fazladan noktalar: fren mi, yoldaki bir nesne mi? (keşif, ön kayıtta yok)

Kullanıcının isteği (19 Aralık 2026): hocanın öngörüsünü (giriş-çıkıştaki frenleme dikey ivmeyi etkiler) sokak
ağzındaki gerçek darbelerden (kaldırım rampası, ızgara) ayırmak. Kurallar sonuçlar görülmeden yazıldı ve ayrı bir
commit'le GitHub'a gönderildi: veri/test/uc_nedeni_kurallar.md (ayrıntı orada). Yöntemi ayarlamak için yalnız doğru
eşleşen noktalara (TP) bakıldı.

Olaylar: analiz/uc_fazladan.py ile aynı (hareketli kısmın ilk / son 5 sn'si; 10 m sonucu).

SINAMA 1, aynı yer mi aynı evre mi: uçtaki olay için aynı kesitin ters yönlü geçişlerinde (B) olayın konumunun 10 m
  çevresi (aynı yer, ters evre) ve B'nin ilgili ucuna yol boyu aynı uzaklıktaki noktanın 10 m çevresi (aynı evre, sokağın
  öbür ucu); hareketli örneklerin en büyük |dikey|'i >= 30 m/s² → darbe var. Sınıf: yer / evre / ikisi / hiçbiri.
SINAMA 2, ön ve arka tekerleğin çift vuruşu: ana tepe (olay anı ±0,02 sn'deki en büyük |dikey|), v = GPS hızı (en az
  3 km/h); yakın pencere ana tepeden 1,05 / v ile 0,70 / v sn önce, uzak pencere (denetim) 1,75 / v ile 1,40 / v sn
  önce; pencerede ana tepenin >= %40'ı → iz var. Uzak pencere hareketli kısmın başından önceye taşarsa değerlendirilemez.

Kullanım: python3 analiz/uc_nedeni.py [--yalniz-tp]  → veri/test/uc_nedeni_20261201-02.md + .csv
  --yalniz-tp: yalnız TP'leri hesaplar, dosya yazmaz (kurallar gönderilmeden önce kodu denemek için).
Yalnız standart kütüphane.
"""

import bisect
import csv
import math
import os
import sys

BURASI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(BURASI, "..", "algoritma"))
sys.path.insert(0, BURASI)

from ortak import ac, dikey_sarsinti, konum_at, satirlar  # noqa: E402
from okuma import ham_oku  # noqa: E402
import uc_fazladan as uf  # noqa: E402

CIKTI = os.path.join(uf.VERI["test"], "uc_nedeni_20261201-02")
YARICAP_M = 10.0
DARBE_MS2 = 30.0
HAREKET_KMH = uf.HAREKET_KMH
YAKIN_M = (0.70, 1.05)
UZAK_M = (1.40, 1.75)
IZ_ORAN = 0.4
ANA_TEPE_S = 0.02
R = 6371000.0


def sayi(x, basamak=1):
    return uf.sayi(x, basamak)


class Sinyal:
    """Bir geçişin ivme örnekleri: zaman, |dikey|, her örneğin konumu ve hızı (GPS izinde doğrusal ara değer)."""

    def __init__(self, gecis, ivme):
        self.gecis = gecis
        self.t = ivme[0]
        self.a = [abs(v) for v in dikey_sarsinti(*ivme)]
        g = gecis.gps
        self.enlem, self.boylam, self.hiz = [], [], []
        j = 1
        for ti in self.t:  # konum_at ile aynı kural, sıralı yürüyüşle
            while j < len(g) and ti > g[j]["t"]:
                j += 1
            if ti <= g[0]["t"] or j >= len(g):
                k = g[0] if ti <= g[0]["t"] else g[-1]
                e, b, hiz = k["enlem"], k["boylam"], k["hiz_kmh"]
            else:
                a, b_ = g[j - 1], g[j]
                f = (ti - a["t"]) / (b_["t"] - a["t"]) if b_["t"] > a["t"] else 0.0
                ha, hb = a["hiz_kmh"], b_["hiz_kmh"]
                hiz = (ha if ha is not None else hb) if ha is None or hb is None else ha + f * (hb - ha)
                e = a["enlem"] + f * (b_["enlem"] - a["enlem"])
                b = a["boylam"] + f * (b_["boylam"] - a["boylam"])
            self.enlem.append(e)
            self.boylam.append(b)
            self.hiz.append(hiz)

    def en_buyuk_yakin(self, enlem, boylam):
        """Konuma YARICAP_M'den yakın hareketli örneklerin en büyük |dikey|'i (yoksa None). Yerel düzlem, R = 6371 km."""
        kx = math.radians(1) * R * math.cos(math.radians(enlem))
        ky = math.radians(1) * R
        en = None
        for i in range(len(self.t)):
            h = self.hiz[i]
            if h is None or h < HAREKET_KMH:
                continue
            dx, dy = (self.boylam[i] - boylam) * kx, (self.enlem[i] - enlem) * ky
            if dx * dx + dy * dy <= YARICAP_M * YARICAP_M and (en is None or self.a[i] > en):
                en = self.a[i]
        return en

    def ana_tepe(self, t0):
        i0, i1 = bisect.bisect_left(self.t, t0 - ANA_TEPE_S), bisect.bisect_right(self.t, t0 + ANA_TEPE_S)
        return max(range(i0, i1), key=lambda i: (self.a[i], -i))

    def cift_vurus(self, t0):
        """(yakın iz, uzak iz, v_kmh, ana tepe) ya da değerlendirilemezse None."""
        i = self.ana_tepe(t0)
        h = self.hiz[i]
        v = max(h if h is not None else 0.0, HAREKET_KMH) / 3.6
        ti = self.t[i]
        if ti - UZAK_M[1] / v < self.gecis.h0:
            return None

        def iz(araligi):
            lo = bisect.bisect_left(self.t, ti - araligi[1] / v)
            hi = bisect.bisect_right(self.t, ti - araligi[0] / v)
            return (max(self.a[lo:hi]) if hi > lo else 0.0) >= IZ_ORAN * self.a[i]
        return iz(YAKIN_M), iz(UZAK_M), v * 3.6, self.a[i]


def mesafe_yakin(e1, b1, e2, b2):
    kx = math.radians(1) * R * math.cos(math.radians(e1))
    ky = math.radians(1) * R
    return math.hypot((b2 - b1) * kx, (e2 - e1) * ky)


def zamani_bul(gecis, s_hedef):
    """Yol boyu birikimli uzaklığın s_hedef olduğu an (GPS noktaları arasında doğrusal)."""
    g, yol = gecis.gps, gecis.yol
    if s_hedef <= yol[0]:
        return g[0]["t"]
    for i in range(1, len(g)):
        if yol[i] >= s_hedef:
            f = (s_hedef - yol[i - 1]) / (yol[i] - yol[i - 1]) if yol[i] > yol[i - 1] else 0.0
            return g[i - 1]["t"] + f * (g[i]["t"] - g[i - 1]["t"])
    return g[-1]["t"]


def yukle(veri):
    """uc_fazladan.oku + her geçişin sinyali + geçiş bilgileri (gün, kesit, yön)."""
    gecisler, olaylar, pay = uf.oku(veri)
    sinyal, bilgi = {}, {}
    klasor = uf.VERI[veri]
    for g in sorted(os.listdir(klasor)):
        ham = os.path.join(klasor, g, f"mikromobilite_{g}_ham.gpkg")
        kar = os.path.join(klasor, g, f"mikromobilite_{g}_karsilastirma.gpkg")
        if not (g.startswith("2") and os.path.exists(ham) and os.path.exists(kar)):
            continue
        h = ham_oku(ham)
        for no, k in h.kayitlar.items():
            sinyal[no] = Sinyal(gecisler[no], h.ivme_yukle(k))
            k.ivme = None
            bilgi[no] = {"gun": g, "kesit": k.oz["kesit"], "yon": k.oz["yon"]}
        db = ac(kar)
        for r in satirlar(db, "eslesmeler", ["esik_m", "kayit_no", "insan_t_s", "claude_t_s"]):
            if r["esik_m"] == uf.ESIK_M:
                bilgi[r["kayit_no"]].setdefault("claude", []).append(r["claude_t_s"])
                bilgi[r["kayit_no"]].setdefault("isaret", []).append(r["insan_t_s"])
        for r in satirlar(db, "eslesmeyenler", ["esik_m", "kayit_no", "taraf", "t_s"]):
            if r["esik_m"] == uf.ESIK_M:
                bilgi[r["kayit_no"]].setdefault("claude" if r["taraf"] == "claude" else "isaret", []).append(r["t_s"])
        db.close()
    return gecisler, olaylar, sinyal, bilgi, pay


def sinama1(o, gecisler, sinyal, bilgi):
    """Uçtaki olay için aynı yer / aynı evre. Ters yönlü geçiş yoksa None."""
    a = bilgi[o["kayit_no"]]
    bler = [no for no, b in bilgi.items() if b["gun"] == a["gun"] and b["kesit"] == a["kesit"] and b["yon"] != a["yon"]]
    if not bler:
        return None
    ga = gecisler[o["kayit_no"]]
    pe, pb, _ = konum_at(ga.gps, o["t_s"])
    d = o["uca_m"]
    sonuc = {"B": bler, "yer_ms2": None, "evre_ms2": None, "yer_claude": False, "evre_claude": False,
             "yer_isaret": False, "evre_isaret": False}
    for no in bler:
        gb, sb = gecisler[no], sinyal[no]
        if o["yer"] == "giris":
            t_evre = zamani_bul(gb, gb.yol_at(gb.h0) + d)
        else:
            t_evre = zamani_bul(gb, gb.yol_at(gb.h1) - d)
        qe, qb, _ = konum_at(gb.gps, t_evre)
        for ad, (e, b) in (("yer", (pe, pb)), ("evre", (qe, qb))):
            m = sb.en_buyuk_yakin(e, b)
            if m is not None and (sonuc[ad + "_ms2"] is None or m > sonuc[ad + "_ms2"]):
                sonuc[ad + "_ms2"] = m
            for tur in ("claude", "isaret"):
                for ts in bilgi[no].get(tur, []):
                    ke, kb, _ = konum_at(gb.gps, ts)
                    if mesafe_yakin(e, b, ke, kb) <= YARICAP_M:
                        sonuc[f"{ad}_{tur}"] = True
    yer = sonuc["yer_ms2"] is not None and sonuc["yer_ms2"] >= DARBE_MS2
    evre = sonuc["evre_ms2"] is not None and sonuc["evre_ms2"] >= DARBE_MS2
    sonuc["sinif"] = "ikisi" if yer and evre else "yer" if yer else "evre" if evre else "hiçbiri"
    return sonuc


def rastgele_isaret_payi(o, gecisler, bilgi, adim=300):
    """Olayın geçişinin son UC_S saniyesinde zamanda düzgün seçilen bir yerin 10 m'sinde ters yönden sürücü işareti bulunma
    payı (25 Aralık'ta eklendi: sınama 1'deki işaret sayısının kıyası)."""
    a, g = bilgi[o["kayit_no"]], gecisler[o["kayit_no"]]
    isaretler = [konum_at(gecisler[no].gps, ts)[:2] for no, b in bilgi.items()
                 if b["gun"] == a["gun"] and b["kesit"] == a["kesit"] and b["yon"] != a["yon"] for ts in b.get("isaret", [])]
    yerler = [konum_at(g.gps, g.h1 - uf.UC_S * (1 - (j + 0.5) / adim))[:2] for j in range(adim)]
    return sum(any(mesafe_yakin(e, b, *k) <= YARICAP_M for k in isaretler) for e, b in yerler) / adim


def main():
    yalniz_tp = "--yalniz-tp" in sys.argv
    veriler = {v: yukle(v) for v in ("test", "gelistirme")}
    satir = []
    for v, (gecisler, olaylar, sinyal, bilgi, _) in veriler.items():
        for o in olaylar:
            if o["grup"] not in ("fazladan", "dogru_claude"):
                continue
            if yalniz_tp and o["grup"] != "dogru_claude":
                continue
            r = {"veri": v, "grup": o["grup"], "kayit_no": o["kayit_no"], "kesit": o["kesit"], "t_s": o["t_s"],
                 "yer": o["yer"], "uca_m": o["uca_m"]}
            cv = sinyal[o["kayit_no"]].cift_vurus(o["t_s"])
            r["cift"] = None if cv is None else {"yakin": cv[0], "uzak": cv[1], "v_kmh": cv[2], "tepe": cv[3]}
            r["s1"] = sinama1(o, gecisler, sinyal, bilgi) if o["yer"] != "orta" else None
            satir.append(r)

    def grup(v, g, yerler):
        return [r for r in satir if r["veri"] == v and r["grup"] == g and r["yer"] in yerler]

    UC, ORTA, HEPSI = ("giris", "cikis"), ("orta",), ("giris", "cikis", "orta")
    gruplar = [("TP Claude noktası, hepsi", "dogru_claude", HEPSI), ("TP, uçta", "dogru_claude", UC),
               ("FP, ortada", "fazladan", ORTA), ("FP, uçta", "fazladan", UC), ("FP, girişte", "fazladan", ("giris",)),
               ("FP, çıkışta", "fazladan", ("cikis",))]

    def oran(rs, anahtar):
        d = [r for r in rs if r["cift"] is not None]
        n = sum(r["cift"][anahtar] for r in d)
        return f"{n} / {len(d)} ({uf.yuzde(n, len(d))})"

    tab2 = ["| Grup | Veri | Olay | Değerlendirilemez | Yakın pencerede iz (0,70-1,05 m) | Uzak pencerede iz "
            "(1,40-1,75 m) |", "|---|---|---|---|---|---|"]
    for ad, g, yerler in gruplar:
        for v in ("test", "gelistirme"):
            rs = grup(v, g, yerler)
            if not rs:
                continue
            tab2.append(f"| {ad} | {v} | {len(rs)} | {sum(r['cift'] is None for r in rs)} | {oran(rs, 'yakin')} | "
                        f"{oran(rs, 'uzak')} |")

    tab1 = ["| Grup | Veri | Olay | Ters geçiş yok | yer | evre | ikisi | hiçbiri |", "|---|---|---|---|---|---|---|---|"]
    for ad, g, yerler in gruplar[1:2] + gruplar[3:]:
        for v in ("test", "gelistirme"):
            rs = grup(v, g, yerler)
            if not rs:
                continue
            s = [r["s1"] for r in rs if r["s1"] is not None]
            tab1.append(f"| {ad} | {v} | {len(rs)} | {len(rs) - len(s)} | "
                        + " | ".join(str(sum(x["sinif"] == k for x in s)) for k in ("yer", "evre", "ikisi", "hiçbiri"))
                        + " |")

    if yalniz_tp:
        print("\n".join(tab2))
        print()
        print("\n".join(tab1))
        return

    # Sonradan bakılan (kurallarda yok): uçlarda algoritma mı fazla nokta koyuyor, sürücü mü az basıyor?
    kim = ["| Veri | Claude noktası: giriş / çıkış (uç payı) | Sürücü işareti: giriş / çıkış (uç payı) | Hareket süresinin "
           "payı: giriş / çıkış |", "|---|---|---|---|"]
    for v in ("test", "gelistirme"):
        _, olaylar, _, _, pay = veriler[v]
        hucre = []
        for gruplar_ in (("dogru_claude", "fazladan"), ("dogru_isaret", "kacirilan")):
            rs = [o for o in olaylar if o["grup"] in gruplar_]
            gi, ci = sum(o["yer"] == "giris" for o in rs), sum(o["yer"] == "cikis" for o in rs)
            hucre.append(f"{gi} / {ci} (uçta {uf.yuzde(gi + ci, len(rs))}, toplam {len(rs)})")
        kim.append(f"| {v} | {hucre[0]} | {hucre[1]} | %{100 * pay['giris']:.0f} / %{100 * pay['cikis']:.0f} |")

    # Nokta nokta: test, uçtaki FP'ler
    nokta = ["| Kayıt | Kesit | Yer | Uca (m) | S1: aynı yer (m/s²) | S1: aynı evre (m/s²) | S1 sınıf | B'de aynı yerde "
             "Claude / işaret | S2: yakın / uzak iz |", "|---|---|---|---|---|---|---|---|---|"]
    for r in sorted(grup("test", "fazladan", UC), key=lambda r: (r["yer"] != "giris", r["kayit_no"], r["t_s"])):
        s1, cv = r["s1"], r["cift"]
        if s1 is None:
            s1y = s1e = s1s = s1b = "ters geçiş yok"
        else:
            s1y = sayi(s1["yer_ms2"]) if s1["yer_ms2"] is not None else "–"
            s1e = sayi(s1["evre_ms2"]) if s1["evre_ms2"] is not None else "–"
            s1s = s1["sinif"]
            s1b = f"{'var' if s1['yer_claude'] else 'yok'} / {'var' if s1['yer_isaret'] else 'yok'}"
        s2 = "değerlendirilemez" if cv is None else f"{'var' if cv['yakin'] else 'yok'} / {'var' if cv['uzak'] else 'yok'}"
        nokta.append(f"| {r['kayit_no']} | {r['kesit']} | {'giriş' if r['yer'] == 'giris' else 'çıkış'} | "
                     f"{sayi(r['uca_m'])} | {s1y} | {s1e} | {s1s} | {s1b} | {s2} |")

    # CSV
    alanlar = ["veri", "grup", "kayit_no", "kesit", "t_s", "yer", "uca_m", "s1_sinif", "s1_yer_ms2", "s1_evre_ms2",
               "s1_yer_claude", "s1_evre_claude", "s1_yer_isaret", "s1_evre_isaret", "s2_yakin_iz", "s2_uzak_iz",
               "s2_hiz_kmh", "s2_tepe_ms2"]
    with open(CIKTI + ".csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(alanlar)
        for r in sorted(satir, key=lambda r: (r["veri"] != "test", r["grup"], r["kayit_no"], r["t_s"])):
            s1, cv = r["s1"] or {}, r["cift"] or {}
            deger = [r["veri"], r["grup"], r["kayit_no"], r["kesit"], round(r["t_s"], 3), r["yer"], round(r["uca_m"], 2),
                     s1.get("sinif", ""), s1.get("yer_ms2"), s1.get("evre_ms2"), s1.get("yer_claude"),
                     s1.get("evre_claude"), s1.get("yer_isaret"), s1.get("evre_isaret"), cv.get("yakin"),
                     cv.get("uzak"), cv.get("v_kmh"), cv.get("tepe")]
            w.writerow(["" if x is None else round(x, 2) if isinstance(x, float) else x for x in deger])

    # Sonradan eklenen kıyas: çıkıştaki fazladanların ters yönde işaretli olması rastlantıdan ayrılıyor mu?
    gec, _, _, bil, _ = veriler["test"]
    ters = [r for r in grup("test", "fazladan", ("cikis",)) if r["s1"] is not None]
    beklenen = sum(rastgele_isaret_payi(r, gec, bil) for r in ters)
    isaretli = sum(r["s1"]["yer_isaret"] for r in ters)

    metin = f"""# Sokak girişi / çıkışındaki fazladan noktalar: fren mi, yoldaki bir nesne mi? (test gecesi 1-2 Aralık 2026)

Keşif amaçlı, ön kayıtta yok. Kurallar sonuçlardan önce yazılıp ayrı bir commit'le gönderildi:
`uc_nedeni_kurallar.md`. Betik: `analiz/uc_nedeni.py`; olay başına değerler: `{os.path.basename(CIKTI)}.csv`. Olaylar ve
giriş / çıkış tanımı `uc_fazladan_20261201-02.md` ile aynı. Asıl veri test gecesi; geliştirme verisi aynı kurallarla
yanına kondu.

## Sınama 1: aynı yer mi, aynı evre mi?

Ters yönlü geçişte (B) olayın yerinin 10 m çevresi (aynı yer, ters evre) ile sokağın öbür ucunda aynı evredeki nokta
(aynı evre); darbe = en büyük dikey sarsıntı ≥ 30 m/s². "yer": yalnız aynı yerde darbe (nesneye uyar); "evre": yalnız
aynı evrede (frene / kalkışa uyar).

{chr(10).join(tab1)}

## Sınama 2: ön ve arka tekerleğin çift vuruşu

Ana tepeden önce, yol boyunca 0,70-1,05 m'de (yakın) ve 1,40-1,75 m'de (uzak, denetim) ana tepenin ≥ %40'ı kadar bir
tepe. Yakın oranın uzak orandan büyük olması iki tekerleğin bir nesneyi aşmasının izidir. Test TP'lerinin oranları
pencereyi seçmek için kullanıldı (iyimser); geliştirme TP'leri bağımsız denetimdir.

{chr(10).join(tab2)}

## Uçtaki fazladan noktalar, nokta nokta (test)

{chr(10).join(nokta)}

"–": B'de o noktanın 10 m çevresinde hareketli örnek yok. S1: sınama 1, S2: sınama 2.

## Uçlarda kim fazla? (sonradan bakıldı, kurallarda yok)

TP ve FP Claude noktaları ile TP ve FN sürücü işaretleri. Uçta: giriş ve çıkıştakilerin bütün noktalara oranı.

{chr(10).join(kim)}

## Okuma

- **Sınama 1 zayıf kanıt.** Olumlu denetimde uçtaki 15 test TP'sinin yalnız 4'ü "yer" çıktı, 3'ü "evre"; bu sınama sürücünün onayladığı darbeleri de ayıramıyor. Uçtaki FP'lerde giriş ile çıkış ayrışıyor: çıkıştaki 8 FP'nin hiçbiri "evre" değil (2 yer, 5 ikisi, 1 hiçbiri), girişteki 5 FP'nin 3'ü "evre". Ters geçişte aynı yerin 10 m çevresinde sürücü işareti çıkıştaki 8 FP'nin 6'sında var, sokağın öbür ucunda 1'inde. Ama bu fark kısmen evreden geliyor: test gecesinde sürücü girişte 16, çıkışta 9 kez basmış.
- **Rastgele yerle kıyas (25 Aralık'ta eklendi, kurallarda yok).** Aynı {len(ters)} geçişin son 5 sn'sinde rastgele bir yer seçilseydi, 10 m'sinde ters yönden sürücü işareti {len(ters)} yerin ortalama {sayi(beklenen)}'inde bulunurdu. Gözlenen {isaretli} bundan ayrılmıyor: ters yöndeki sürücü işareti, bu noktaların gerçek darbe olduğuna kanıt sayılmaz. "Birlikte" maddesinin bu kısmı geçersiz.
- **Sınama 2.** Test gecesinde çıkıştaki 9 FP'nin 8'inde ön tekerlek izi var, uzak pencerede 4'ünde. Bu, TP'lerin örüntüsüne (%75 ve %33), yani iki tekerleğin bir nesneyi aşmasına benziyor. Geliştirmede çıkıştaki 6 FP'nin 5'inde iki pencerede de iz var, fark yok. Girişte yalnız 3 FP değerlendirilebildi; öbür ikisi kalkıştan sonraki ilk 1 m içinde.
- **Uçlarda kim fazla? (sonradan bakıldı, kurallarda yok)** Algoritma uçlara belirgin fazla nokta koymuyor: test gecesinde Claude noktalarının %31'i uçta, hareket süresinin payı %28. Çıkışta Claude 15 nokta koymuş, sürücü 9 kez basmış; girişte ikisi de 16. Testteki çıkış fazlalığı daha çok sürücünün çıkışta az basmasından geliyor. Geliştirmede çıkışta Claude 12, sürücü 7.
- **Birlikte.** Test gecesinde çıkıştaki fazladan noktalar frenlemenin kendisinden çok sokak ağzındaki gerçek darbelere uyuyor. İki tekerleğin izi var, ters yönde aynı yerde de darbe ve çoğunlukla sürücü işareti var; sürücü bu darbeleri dururken işaretlememiş. Girişteki birkaç nokta ise yere değil kalkışa bağlı görünüyor: sürücünün itmesi ya da ayağını basamağa koyması olabilir. Sayılar küçük ve geliştirme verisi çift vuruş kısmını doğrulamıyor, bu yüzden kesin hüküm verilemez.
"""
    with open(CIKTI + ".md", "w", encoding="utf-8") as f:
        f.write(metin)
    print(metin)
    print(f"-> {CIKTI}.md, .csv")


if __name__ == "__main__":
    main()
