"""Claude'un çukur ve konfor puanı algoritması.

SÜRÜM "1.0": kararlar 29 Kasım 2026 (eşik 10 m, basış gecikmesi payı yok), dondurma 30 Kasım 2026 (dondurma commit'i
CLAUDE.md'de). Parametreler geliştirme verisiyle (veri/gelistirme: 25 ve 28 Kasım, 19 geçiş, 51 işaret) `algoritma/ayar.py`
ile seçildi; betik aynı değerleri yeniden üretir. Test sürüşleri bu sürümle değerlendirilir; algoritma bir test gününe
bakılarak değiştirilmez (değişirse yeni sürüm ve yeni test verisi).

Bilinen sınır: geliştirme verisinde fazladan noktaların yarısı geçişin ilk ya da son 5 saniyesinde (bu bölümler sürenin
~%30'u). Tabanı yalnız hareketli örneklerden hesaplamak denendi: uçtaki fazladanlar azalmadı, sokak dışarıda bırakma
kestirimi kötüleşti; bu yüzden taban bütün örneklerden hesaplanır. Uçlardaki darbeler büyük olasılıkla gerçektir
(kaldırım kenarı, frenleme, sokağa giriş) ama sürücü işaretlememiştir.

Yalnızca ham veri kullanılır (ivme + GPS). Jiroskop kullanılmaz.

Çukur (ani sarsıntı):
  1. Dikey sarsıntı: uygulamadaki ve v1'deki `dikey_sarsinti` (yerçekimi yönüne izdüşüm, 0,4 Hz yüksek geçiren).
  2. Aday: |dikey|'in yerel tepeleri. Büyükten küçüğe gidilir; seçilmiş bir tepeye `ayrim_s`'den (1 sn) yakın tepe aynı
     darbenin parçası sayılır (ön ve arka teker). Uygulama da 1 sn içindeki ikinci basışı saymaz.
  3. Taban: tepenin ±5 sn çevresindeki |dikey| ortancası (tepenin kendi ±0,5 sn'si hariç). Zeminin olağan pürüzü.
  4. Çukur: tepe >= `tepe_ms2` VE tepe / taban >= `oran`; tepe anında GPS hızı >= 3 km/h (duruş ve BAŞLAT / DURDUR
     dokunuşları dışarıda; hıza göre, sabit saniyeye göre değil).
  5. Konum: tepe (darbe) anı, ham GPS izinde doğrusal ara değer (`konum_at`; sürücünün işaretiyle aynı kural). GPS
     gecikmesi ve basış gecikmesi payı uygulanmaz (kullanıcı kararı, 29 Kasım): nokta çukurun olduğu yerdedir.
  İvmeölçer sert darbede üst sınırına dayanır (bu telefonda ±78,45 m/s²): tepe kırpılır ama eşiğin çok üstündedir, tespiti
  etkilemez; `tepe_ms2` alanı kırpılmış değeri gösterebilir.

Konfor puanı (kayıt başına):
  1. Hareket halindeki (saniye ortasında GPS hızı >= 3 km/h) 1 sn'lik blokların dikey sarsıntı RMS'i ve ortalama hızı.
  2. İndeks = RMS × (15 / ortalama hız)^`hiz_ussu`: 15 km/h'e göre düzeltilmiş sarsıntı (hız üssü aynı sokağın farklı
     hızdaki geçişlerinden kestirildi).
  3. Puan = `puan_a` + `puan_b` × ln(indeks), 1-5 arasına sıkıştırılır; tam sayı puan yarım yukarı yuvarlanır.
"""

import bisect
import math

from ortak import dikey_sarsinti, konum_at

SURUM = "1.0"

PARAMETRELER = {
    # Çukur (ayar.py: 10 m eşikte F1 en büyük)
    "tepe_ms2": 30.0,  # darbe tepesi en az (|dikey|, m/s²)
    "oran": 7.5,  # tepe / taban en az
    # Sabit seçimler (ayarlanmadı)
    "ayrim_s": 1.0,  # aynı darbe sayılan en yakın tepe aralığı (uygulamanın basış aralığıyla aynı)
    "taban_yari_s": 5.0,  # taban penceresi: tepenin ±5 sn'si
    "taban_haric_s": 0.5,  # tabana katılmayan, tepenin kendi çevresi
    "hareket_kmh": 3.0,  # duruş eşiği
    # Konfor puanı (ayar.py: aynı sokağın geçişlerinden hız üssü; en küçük kareler)
    "ref_hiz_kmh": 15.0,
    "hiz_ussu": 1.05,
    "puan_a": 9.89,
    "puan_b": -3.43,
}


def tepeler(t, a, en_az, ayrim):
    """|dikey| (a) yerel tepeleri, en az `en_az`; büyükten küçüğe, seçilmiş bir tepeye `ayrim`'dan yakın olan atlanır.
    Döner: zamana göre sıralı indeksler."""
    aday = [i for i in range(1, len(a) - 1) if a[i] >= en_az and a[i] >= a[i - 1] and a[i] >= a[i + 1]]
    aday.sort(key=lambda i: (-a[i], i))
    secilen, zaman = [], []
    for i in aday:
        ti = t[i]
        j = bisect.bisect_left(zaman, ti)
        if (j < len(zaman) and zaman[j] - ti < ayrim) or (j > 0 and ti - zaman[j - 1] < ayrim):
            continue
        zaman.insert(j, ti)
        secilen.append(i)
    secilen.sort()
    return secilen


def taban(t, a, ti, yari, haric):
    """t anının çevresindeki |dikey| ortancası (±yari sn, kendi ±haric sn'si hariç)."""
    b0 = bisect.bisect_left(t, ti - yari)
    b1 = bisect.bisect_right(t, ti + yari)
    arka = sorted(a[i] for i in range(b0, b1) if abs(t[i] - ti) > haric)
    return arka[len(arka) // 2] if arka else 0.0


def adaylar(kayit, t, a, p, en_az):
    """Hareket halindeki darbe adayları: [{'t_s', 'tepe', 'taban', 'oran', 'hiz'}] (zamana göre). `en_az` tepe alt
    sınırıdır; ayar.py ızgara için daha küçük bir değerle çağırır (seçim aynı kalır: bir tepeyi yalnız daha büyüğü atlatır)."""
    sonuc = []
    for i in tepeler(t, a, en_az, p["ayrim_s"]):
        hiz = konum_at(kayit.gps, t[i])[2]
        if hiz is None or hiz < p["hareket_kmh"]:
            continue
        tb = taban(t, a, t[i], p["taban_yari_s"], p["taban_haric_s"])
        sonuc.append({"t_s": t[i], "tepe": a[i], "taban": tb, "oran": a[i] / tb if tb > 0 else math.inf, "hiz": hiz})
    return sonuc


def cukur_mu(aday, p):
    return aday["tepe"] >= p["tepe_ms2"] and aday["oran"] >= p["oran"]


def konfor(kayit, t, d, p):
    """Döner: {'puan_ondalik', 'indeks_ms2', 'rms_ms2', 'hiz_kmh'} veya None (hareket yoksa)."""
    bloklar = {}
    for ti, di in zip(t, d):
        q = bloklar.setdefault(math.floor(ti), [0.0, 0])
        q[0] += di * di
        q[1] += 1
    kare, n, hizlar = 0.0, 0, []
    for b in sorted(bloklar):
        hiz = konum_at(kayit.gps, b + 0.5)[2]
        if hiz is not None and hiz >= p["hareket_kmh"]:
            kare += bloklar[b][0]
            n += bloklar[b][1]
            hizlar.append(hiz)
    if not n:
        return None
    rms = math.sqrt(kare / n)
    hiz = sum(hizlar) / len(hizlar)
    indeks = rms * (p["ref_hiz_kmh"] / hiz) ** p["hiz_ussu"]
    pd = p["puan_a"] + p["puan_b"] * math.log(indeks) if indeks > 0 else 5.0
    return {"puan_ondalik": min(5.0, max(1.0, pd)), "indeks_ms2": indeks, "rms_ms2": rms, "hiz_kmh": hiz}


def hesapla(kayit, ivme, p=PARAMETRELER):
    """Döner: (darbeler [(t_s, tepe_ms2, oran)], puan bilgisi {'puan_ondalik', 'indeks_ms2', ...} veya None)."""
    t, x, y, z = ivme
    if not t or not kayit.gps:
        return [], None
    d = dikey_sarsinti(t, x, y, z)
    a = [abs(v) for v in d]
    darbeler = [(c["t_s"], c["tepe"], c["oran"]) for c in adaylar(kayit, t, a, p, p["tepe_ms2"]) if cukur_mu(c, p)]
    return darbeler, konfor(kayit, t, d, p)


def guven(tepe, oran, p=PARAMETRELER):
    """0,5: iki eşiğin tam sınırında; 1: ikisi de eşiğin en az iki katı."""
    return min(1.0, 0.5 * min(tepe / p["tepe_ms2"], oran / p["oran"]))
