"""Neden kaçırıldı, neden fazladan bulundu? Sürücünün açıklamasını ham ivme sinyaliyle sınama (keşif, ön kayıtta yok).

Kullanıcının isteği (18 Aralık 2026). Sürücünün açıklaması (şema: veri/test/grafikler/sema_kacirilan_fazladan.png):
  - kaçırılan: geniş, yumuşak çökük; bütün vücut aşağı iner, sürücü basar; sarsıntı eşiği aşabilir ama yavaş değişir,
    tepe çevresinden belirgin ayrılmaz, algoritma bulmaz,
  - fazladan: dar, keskin çatlak; biraz sarsıntılı zeminde ani ama küçük tepe; algoritma bulur, vücut etkilenmez,
    sürücü basmaz.
Algoritma 1.0 (algoritma/tespit.py) DEĞİŞTİRİLMEZ; yalnız kendi iç ölçüleriyle her olayın nerede takıldığına bakılır.
Gruplar karşılaştırmanın 10 m sonucundan (`*_karsilastirma.gpkg`; tampon_grafikleri.oku ile aynı okuma).

Pencereler (sonuçlara bakmadan seçildi; basış − darbe ortanca 0,59 sn, %90'ı 4,9 sn içinde):
  - KAÇIRILAN, hissedilen darbe: basıştan 2 sn önce ile 0,5 sn sonra arasındaki en büyük |dikey|.
  - Aynı darbe sayılabilecek Claude noktası / işaret: Claude noktası basıştan en çok 5 sn önce, en çok 1 sn sonra.
Kaçırılan sınıfları (ilk uyan): A) o pencerede eşleşmemiş Claude noktası var (darbeyi buldu, ama işaretten 10 m'den uzak);
  B) o pencerede başka işaretle eşleşmiş Claude noktası var; yoksa hissedilen darbenin ölçüleriyle C1) tepe < 30,
  C2) tepe >= 30 ama tepe / zemin < 7,5 (çevresinden belirgin ayrılmıyor), C3) iki koşul da tamam ama hız < 3 km/h,
  C4) diğer.
Fazladan sınıfları: A) o pencerede kaçırılan bir işaret var (sürücü bastı, ama 10 m'den uzak); B) o pencerede başka
  Claude noktasıyla eşleşmiş bir işaret var; C) sürücü basmadı: C1) sokak girişi / çıkışı: hareketli kısmın (GPS hızı
  >= 3 km/h olan ilk ve son GPS noktası arası) ilk ya da son 5 sn'si, C2) ortası.
  DÜZELTME (19 Aralık 2026): ilk sürüm 5 sn'yi ivme kaydının başından / sonundan sayıyordu. Sürücü başta ve sonda durarak
  beklediği (ortanca 6,7 / 5,8 sn) ve algoritma 3 km/h'in altında nokta koymadığı için o tanım hiçbir noktayı
  yakalayamazdı (C1 0 / 27 çıkmıştı). Doğru tanımla C1 10, C2 17. Geliştirmedeki "fazladanların yarısı geçiş uçlarının
  5 sn'sinde" bulgusu (20'nin 10'u) bu tanımla yeniden üretilir. Ayrıntılı uç analizi: analiz/uc_fazladan.py.
Ölçüler (her olayın darbesi için; doğruda eşleşen Claude noktası, fazladanda Claude noktası, kaçırılanda hissedilen darbe):
  tepe (|dikey|, m/s²), zemin (±5 sn ortanca, kendi ±0,5 sn'si hariç; algoritmanın tabanı), oran (tepe / zemin), hız.
  İlk sürümdeki "yavaş bileşen" (0,25 sn ortalama, ±1 sn) geri çekildi: darbenin boyunu izliyordu (tepe ile Spearman 0,70).
  Yavaş inip çıkma ayrıca sınandı: analiz/yavas_hareket.py.

Kullanım: python3 analiz/neden_kacirilan_fazladan.py [veri/test]
  → veri/test/neden_kacirilan_fazladan_20261201-02.md + .csv
Yalnız standart kütüphane.
"""

import bisect
import csv
import os
import random
import statistics
import sys

BURASI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(BURASI, "..", "algoritma"))
sys.path.insert(0, BURASI)
import tespit  # noqa: E402
from ortak import dikey_sarsinti, konum_at, mesafe_m  # noqa: E402
from okuma import ham_oku  # noqa: E402
import tampon_grafikleri as tg  # noqa: E402

P = tespit.PARAMETRELER
HISSEDILEN = (-2.0, 0.5)  # basışa göre
AYNI_DARBE = (-5.0, 1.0)  # Claude noktası − basış
UC_S = 5.0

KACIRILAN_AD = {"A": "Claude darbeyi buldu ama nokta işaretten 10 m'den uzak",
                "B": "yakındaki Claude noktası başka bir işaretle eşleşti",
                "C1": "hissedilen darbe zayıf: tepe 30'un altında",
                "C2": "tepe 30'u aşıyor ama çevresinden belirgin ayrılmıyor (tepe / zemin < 7,5)",
                "C3": "iki koşul tamam ama hız 3 km/h'in altında",
                "C4": "diğer"}
YAVAS_KMH = 7.0  # yalnız "araç yavaş" betimlemesi için (sonradan, veriye bakılarak)
OLCU_AD = {"tepe": "tepe (m/s²)", "zemin": "zemin (m/s²)", "oran": "tepe / zemin", "hiz": "hız (km/h)"}
FAZLADAN_AD = {"A": "sürücü bastı ama işaret 10 m'den uzak (kaçırılan olarak sayıldı)",
               "B": "sürücünün yakındaki basışı başka bir Claude noktasıyla eşleşti",
               "C1": "sürücü basmadı; nokta sokak girişinde ya da çıkışında (hareketin ilk ya da son 5 sn'si)",
               "C2": "sürücü basmadı; nokta geçişin ortasında"}


class Sinyal:
    def __init__(self, kayit, ivme):
        self.kayit = kayit
        self.t = ivme[0]
        self.d = dikey_sarsinti(*ivme)
        self.a = [abs(v) for v in self.d]
        # Hareketli kısım: GPS hızı >= 3 km/h olan ilk ve son GPS noktası (sürücü başta ve sonda durarak bekler)
        hareket = [g["t"] for g in kayit.gps if g["hiz_kmh"] is not None and g["hiz_kmh"] >= P["hareket_kmh"]]
        self.hareket = (hareket[0], hareket[-1])

    def aralik(self, t0, t1):
        return bisect.bisect_left(self.t, t0), bisect.bisect_right(self.t, t1)

    def en_buyuk(self, t0, t1):
        i0, i1 = self.aralik(t0, t1)
        return max(range(i0, i1), key=lambda i: (self.a[i], -i)) if i1 > i0 else None

    def olcu(self, i):
        t, a = self.t, self.a
        zemin = tespit.taban(t, a, t[i], P["taban_yari_s"], P["taban_haric_s"])
        hiz = konum_at(self.kayit.gps, t[i])[2]
        return {"t_darbe": t[i], "tepe": a[i], "zemin": zemin, "oran": a[i] / zemin if zemin > 0 else float("inf"),
                "hiz": hiz,
                "uc": t[i] - self.hareket[0] < UC_S or self.hareket[1] - t[i] < UC_S}

    def durus_payi(self, t0):
        """Tepenin ±5 sn'lik zemin penceresinde aracın durduğu (GPS hızı < 3 km/h) sürenin payı."""
        y = P["taban_yari_s"]
        anlar = [t0 - y + 2 * y * i / 100 for i in range(101)]
        return sum((konum_at(self.kayit.gps, t)[2] or 0) < P["hareket_kmh"] for t in anlar) / len(anlar)

    def indeks(self, ts):
        """Dosyadaki (3 ondalığa yuvarlanmış) zamana en yakın örnek."""
        j = bisect.bisect_left(self.t, ts)
        i = min((k for k in (j - 1, j) if 0 <= k < len(self.t)), key=lambda k: abs(self.t[k] - ts))
        if abs(self.t[i] - ts) <= 0.001:
            return i
        raise ValueError(f"{self.kayit.kayit_no}: {ts} anında örnek yok")


def permutasyon(x, y, tekrar=10000, tohum=1):
    """Ortanca farkı (x − y) ve iki yönlü permütasyon p değeri (tekrar, sabit tohum)."""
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


def ozet(degerler):
    v = sorted(x for x in degerler if x is not None)
    if not v:
        return "–"
    if len(v) < 4:
        return f"{statistics.median(v):.1f}".replace(".", ",")
    q = statistics.quantiles(v, n=4)
    return f"{statistics.median(v):.1f} ({q[0]:.1f}–{q[2]:.1f})".replace(".", ",")


def main():
    klasor = sys.argv[1] if len(sys.argv) > 1 else os.path.join("veri", "test")
    gps, isaretler, noktalar, olaylar, yon = tg.oku(klasor)
    # Ham günler (ivme için) ve algoritmanın yeniden hesabı (denetim: Claude dosyasıyla aynı olmalı)
    kayitlar = {}
    for gun in sorted(os.path.join(klasor, g) for g in os.listdir(klasor) if g.startswith("2")):
        ham = os.path.join(gun, "mikromobilite_" + os.path.basename(gun) + "_ham.gpkg")
        if os.path.exists(ham) and os.path.exists(ham.replace("_ham.gpkg", "_karsilastirma.gpkg")):
            h = ham_oku(ham)
            for no, k in h.kayitlar.items():
                kayitlar[no] = (h, k)
    sinyal = {}
    yeniden = set()
    for no, (h, k) in kayitlar.items():
        s = Sinyal(k, h.ivme_yukle(k))
        sinyal[no] = s
        darbeler, _ = tespit.hesapla(k, (s.t, *k.ivme[1:]))
        yeniden |= {(no, round(td, 3)) for td, _, _ in darbeler}
        k.ivme = None
    dosyadaki = {(b["kayit_no"], round(b["t_s"], 3)) for b in noktalar}
    if yeniden != dosyadaki:
        sys.exit(f"HATA: yeniden hesaplanan Claude noktaları dosyadakiyle aynı değil ({len(yeniden)} / {len(dosyadaki)})")

    dogru = [o for o in olaylar if o["sinif"] == "dogru"]
    kacirilan = [o for o in olaylar if o["sinif"] == "kacirilan"]
    fazladan = [o for o in olaylar if o["sinif"] == "fazladan"]
    eslesen_claude = {(o["kayit_no"], o["es_claude_t"]) for o in dogru}
    eslesen_isaret = {(o["kayit_no"], round(o["t_s"], 3)) for o in dogru}
    claude_kayit = {}
    for b in noktalar:
        claude_kayit.setdefault(b["kayit_no"], []).append(b)
    isaret_kayit = {}
    for a in isaretler:
        if a["enlem"] is not None:
            isaret_kayit.setdefault(a["kayit_no"], []).append(a)

    satir = []

    for o in dogru:
        s = sinyal[o["kayit_no"]]
        m = s.olcu(s.indeks(o["es_claude_t"]))
        satir.append(dict(grup="dogru", sinif="", kayit_no=o["kayit_no"], kesit=o["kesit"], t_olay=o["t_s"],
                          ilgili_m=None, **m))

    for o in kacirilan:
        s = sinyal[o["kayit_no"]]
        tp = o["t_s"]
        yakin = [b for b in claude_kayit.get(o["kayit_no"], []) if AYNI_DARBE[0] <= b["t_s"] - tp <= AYNI_DARBE[1]]
        bos = [b for b in yakin if (b["kayit_no"], round(b["t_s"], 3)) not in eslesen_claude]
        i = s.en_buyuk(tp + HISSEDILEN[0], tp + HISSEDILEN[1])
        m = s.olcu(i)
        ilgili = None
        if bos:
            sinif = "A"
            ilgili = min(mesafe_m(o["enlem"], o["boylam"], b["enlem"], b["boylam"]) for b in bos)
        elif yakin:
            sinif = "B"
            ilgili = min(mesafe_m(o["enlem"], o["boylam"], b["enlem"], b["boylam"]) for b in yakin)
        elif m["tepe"] < P["tepe_ms2"]:
            sinif = "C1"
        elif m["oran"] < P["oran"]:
            sinif = "C2"
        elif m["hiz"] is None or m["hiz"] < P["hareket_kmh"]:
            sinif = "C3"
        else:
            sinif = "C4"
        satir.append(dict(grup="kacirilan", sinif=sinif, kayit_no=o["kayit_no"], kesit=o["kesit"], t_olay=tp,
                          ilgili_m=ilgili, **m))

    for o in fazladan:
        s = sinyal[o["kayit_no"]]
        tc = o["t_s"]
        m = s.olcu(s.indeks(tc))
        yakin = [a for a in isaret_kayit.get(o["kayit_no"], []) if AYNI_DARBE[0] <= tc - a["t_s"] <= AYNI_DARBE[1]]
        bos = [a for a in yakin if (a["kayit_no"], round(a["t_s"], 3)) not in eslesen_isaret]
        ilgili = None
        if bos:
            sinif = "A"
            ilgili = min(mesafe_m(o["enlem"], o["boylam"], a["enlem"], a["boylam"]) for a in bos)
        elif yakin:
            sinif = "B"
            ilgili = min(mesafe_m(o["enlem"], o["boylam"], a["enlem"], a["boylam"]) for a in yakin)
        else:
            sinif = "C1" if m["uc"] else "C2"
        satir.append(dict(grup="fazladan", sinif=sinif, kayit_no=o["kayit_no"], kesit=o["kesit"], t_olay=tc,
                          ilgili_m=ilgili, **m))

    # CSV
    cikti = os.path.join(klasor, "neden_kacirilan_fazladan_20261201-02")
    alanlar = ["grup", "sinif", "kayit_no", "kesit", "t_olay", "t_darbe", "tepe", "zemin", "oran", "hiz", "uc",
               "ilgili_m"]
    with open(cikti + ".csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(alanlar)
        for r in satir:
            w.writerow([round(r[k], 3) if isinstance(r[k], float) else ("" if r[k] is None else r[k]) for k in alanlar])

    # Rapor
    def grup(g, sinif=None):
        return [r for r in satir if r["grup"] == g and (sinif is None or r["sinif"] in sinif)]

    def sayi(x):
        return f"{x:.1f}".replace(".", ",")

    c1 = grup("kacirilan", ["C1"])
    c1_hiz = sorted(r["hiz"] for r in c1)
    c1_durus = [d for d in (sinyal[r["kayit_no"]].durus_payi(r["t_darbe"]) for r in c1) if d > 0]
    b_oran = sorted(r["oran"] for r in grup("kacirilan", ["B"]))
    isaret = grup("dogru") + grup("kacirilan")
    yavas = [r for r in isaret if r["hiz"] < YAVAS_KMH]
    hizli = [r for r in isaret if r["hiz"] >= YAVAS_KMH]

    def bulunan(rs):
        return sum(r["grup"] == "dogru" for r in rs)
    c1_yavas = [r for r in c1 if r["hiz"] < YAVAS_KMH]
    kalkis = sorted(r["t_olay"] - sinyal[r["kayit_no"]].hareket[0] for r in c1)
    kalkis = [x for x in kalkis if x < UC_S]
    durus = [sinyal[r["kayit_no"]].hareket[1] - r["t_olay"] for r in c1]
    durus = [x for x in durus if x < UC_S]
    assert b_oran[-1] < P["oran"], "B sınıfında oran koşulunu sağlayan darbe var: aşağıdaki cümle geçersiz"

    def say(g, adlar):
        rs = grup(g)
        out = ["| Sınıf | Açıklama | Sayı | Pay |", "|---|---|---|---|"]
        for k, ad in adlar.items():
            n = sum(r["sinif"] == k for r in rs)
            out.append(f"| {k} | {ad} | {n} | %{100 * n / len(rs):.0f} |")
        out.append(f"| | **Toplam** | **{len(rs)}** | |")
        return "\n".join(out)

    def olcu_tablosu(gruplar):
        out = ["| Grup | n | Tepe (m/s²) | Zemin (m/s²) | Tepe / zemin | Hız (km/h) |", "|---|---|---|---|---|---|"]
        for ad, rs in gruplar:
            out.append(f"| {ad} | {len(rs)} | {ozet(r['tepe'] for r in rs)} | {ozet(r['zemin'] for r in rs)} | "
                       f"{ozet(min(r['oran'], 999) for r in rs)} | {ozet(r['hiz'] for r in rs)} |")
        return "\n".join(out)

    def testler():
        out = ["| Karşılaştırma | Ölçü | Ortanca farkı | p |", "|---|---|---|---|"]
        d, k, f = grup("dogru"), grup("kacirilan"), grup("fazladan")
        for ad, x, y, olculer in (("Fazladan − doğru", f, d, ["tepe", "zemin", "oran", "hiz"]),
                                  ("Kaçırılan − doğru", k, d, ["hiz"])):
            for o in olculer:
                fark, p = permutasyon([min(r[o], 999) for r in x], [min(r[o], 999) for r in y])
                pm = "< 0,001" if p < 0.001 else f"{p:.3f}".replace(".", ",")
                out.append(f"| {ad} | {OLCU_AD[o]} | {fark:+.1f} | {pm} |".replace(".", ",").replace("-", "−"))
        return "\n".join(out)

    kA = grup("kacirilan", ["A"])
    fA = grup("fazladan", ["A"])
    metin = f"""# Neden kaçırıldı, neden fazladan bulundu? (test gecesi 1-2 Aralık 2026, 10 m)

Keşif amaçlı, ön kayıtta yok. Kullanıcının isteği (18 Aralık 2026): sürücünün açıklamasını
(`veri/test/grafikler/sema_kacirilan_fazladan.png`) ham ivme sinyaliyle sınamak. Algoritma 1.0 değişmedi; yalnız kendi
iç ölçüleri (tepe, zemin, tepe / zemin, hız) okundu. Algoritma ham dosyalardan yeniden çalıştırıldı ve {len(yeniden)}
Claude noktasının hepsi Claude dosyalarıyla aynı çıktı. Betik: `analiz/neden_kacirilan_fazladan.py`; olay başına
değerler: `{os.path.basename(cikti)}.csv`.

**Pencereler** (sonuçlara bakmadan seçildi; basış − darbe ortanca 0,59 sn, %90'ı 4,9 sn içinde): kaçırılanda hissedilen
darbe = basıştan 2 sn önce ile 0,5 sn sonra arasındaki en büyük dikey sarsıntı; aynı darbe sayılabilecek Claude noktası
ile işaret = Claude noktası basıştan en çok 5 sn önce, en çok 1 sn sonra.

**Algoritmanın iki koşulu:** tepe ≥ 30 m/s² ve tepe / zemin ≥ 7,5 (zemin: tepenin ±5 sn çevresindeki sarsıntının
ortancası, kendi ±0,5 sn'si hariç). "Ani değişim" ikinci koşuldur. Hız ≥ 3 km/h.

## Kaçırılan işaretler (35)

{say("kacirilan", KACIRILAN_AD)}

A sınıfında işaret ile Claude noktası arası (en yakın): {ozet(r["ilgili_m"] for r in kA)} m (ortanca, çeyrekler).

## Fazladan Claude noktaları (37)

{say("fazladan", FAZLADAN_AD)}

A sınıfında Claude noktası ile işaret arası (en yakın): {ozet(r["ilgili_m"] for r in fA)} m.

C1 / C2 ayrımı: hareketli kısım GPS hızının 3 km/h'i aştığı ilk ve son GPS noktası arasıdır; C1 bunun ilk ya da son
5 sn'si. **Düzeltme (19 Aralık 2026):** ilk sürüm 5 sn'yi ivme kaydının başından ve sonundan sayıyordu ve C1'i 0 buldu.
Sürücü başta ve sonda durarak beklediği, algoritma da 3 km/h'in altında nokta koymadığı için o tanım hiçbir noktayı
yakalayamazdı. Sokak girişi ve çıkışının ayrıntılı analizi: `uc_fazladan_20261201-02.md`.

## Darbe ölçüleri (ortanca, parantezde çeyrekler)

Doğruda eşleşen Claude noktası, fazladanda Claude noktası, kaçırılanda hissedilen darbe. İlk sürümdeki "yavaş bileşen"
ölçüsü geri çekildi: darbenin boyunu izliyordu (tepe ile Spearman 0,70), yavaş hareketi değil. Sürücünün "yavaş, gövdeyi
indiren çökük" açıklaması ayrı bir yöntemle sınandı: `yavas_hareket_20261201-02.md` (sonuç: bu veriyle ayırt edilemiyor).

{olcu_tablosu([
        ("Doğru", grup("dogru")),
        ("Kaçırılan, hepsi", grup("kacirilan")),
        ("Kaçırılan, Claude yakında değil (C)", grup("kacirilan", ["C1", "C2", "C3", "C4"])),
        ("Kaçırılan, tepe / zemin koşuluna takıldı (C2)", grup("kacirilan", ["C2"])),
        ("Kaçırılan, tepe koşuluna takıldı (C1)", grup("kacirilan", ["C1"])),
        ("Fazladan, hepsi", grup("fazladan")),
        ("Fazladan, sürücü basmadı (C)", grup("fazladan", ["C1", "C2"])),
    ])}

**Kaçırılanların iki türü (25 Aralık'ta eklendi, betimleme):** C2'de darbe doğru bulunanlara yakın sertlikte ama zemin
daha sarsıntılı; C1'de araç yavaş ve darbe zayıf (zeminin düşük çıkması, ±5 sn'lik pencereye duruş anının da girmesinden
olabilir, yolun düzgün olduğunu göstermez). Geçişin hareketli kısmının ilk ya da son 5 sn'sine düşen: C2'nin
{sum(r["uc"] for r in grup("kacirilan", ["C2"]))} / {len(grup("kacirilan", ["C2"]))}'u, C1'in {sum(r["uc"] for r in grup("kacirilan", ["C1"]))} / {len(grup("kacirilan", ["C1"]))}'si. Tepe ve oran koşulları sınıfı tanımladığı için bu iki ölçüdeki farklar
sınanmadı (aşağıdaki döngüsellik notu). C1'de hız {sayi(c1_hiz[0])}-{sayi(c1_hiz[-1])} km/h; {len(c1)} işaretin {len(c1_durus)}'sında zemin penceresinin
%{100 * min(c1_durus):.0f}-{100 * max(c1_durus):.0f}'ünde araç duruyordu. B sınıfındaki {len(b_oran)} işarette de basıştan önceki darbe oran koşulunun altında ({sayi(b_oran[0])}-{sayi(b_oran[-1])}).

**"Araç yavaş" açıklaması ne kadar geçerli? (26 Aralık'ta eklendi, betimleme; {YAVAS_KMH:.0f} km/h sınırı veriye bakılarak seçildi)** C1'deki {len(c1)} işaretin
{len(c1_yavas)}'ünde araç çok yavaş ({sayi(min(r["hiz"] for r in c1_yavas))}-{sayi(max(r["hiz"] for r in c1_yavas))} km/h), öteki {len(c1) - len(c1_yavas)}'ünde hız 10-12 km/h. Bütün işaretlerde {YAVAS_KMH:.0f} km/h'in altında {len(yavas)} işaretin {bulunan(yavas)}'ü,
üstünde {len(hizli)} işaretin {bulunan(hizli)}'ı bulunmuş; {YAVAS_KMH:.0f} km/h'in üstünde bulunma payı hızla düzenli değişmiyor. C1'deki basışların {len(kalkis)}'i araç
hareket ettikten sonraki {sayi(kalkis[0])}-{sayi(kalkis[-1])} sn'de, {len(durus)}'i durmadan {sayi(durus[0])} sn önce. Kesin olan, bu darbelerin 30 m/s²'nin altında ölçülmüş
olması; hız yalnız bir kısmını açıklar.

## Hangi farklar anlamlı?

Döngüsellik: doğru, kaçırılan ve fazladan algoritmanın kararıyla ayrıldığı için algoritmanın kullandığı ölçüler (tepe,
zemin, oran) **kaçırılan ile doğru** arasında karşılaştırılamaz: fark zaten tanımdan gelir (ör. kaçırılanın oranı
düşüktür çünkü algoritma oranı düşük olanı saymaz). Karşılaştırılabilir olanlar:
- **Fazladan ile doğru**: ikisini de algoritma buldu; tek fark sürücünün basıp basmaması. Bütün ölçüler karşılaştırılabilir
  ("sürücüye neyin bastırdığı").
- **Kaçırılan ile doğru**: ikisine de sürücü bastı; algoritmanın kullanmadığı ölçüler (hız) karşılaştırılabilir.

Permütasyon testi (ortanca farkı, iki yönlü, 10 000 tekrar, tohum 1). Keşif amaçlı; çoklu karşılaştırma düzeltmesi yok,
olaylar bağımsız değil (aynı sokakta birden çok olay).

{testler()}
"""
    with open(cikti + ".md", "w", encoding="utf-8") as f:
        f.write(metin)
    print(metin)
    print(f"-> {cikti}.md, .csv")


if __name__ == "__main__":
    main()
