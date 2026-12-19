"""Resmî ön ve arka kapağı (Harita Müh. Bölümü docx'leri) şablon gövdesine yerleştirir.

Kullanım: python3 -I kapak_ekle.py <govde_acik> <onkapak_acik> <arkakapak_acik> <bilgiler.json>
bilgiler.json: {"ad": ..., "no": ..., "baslik": ..., "danisman": ..., "yil": ...}
"""
import json
import os
import re
import shutil
import sys

govde, onk, arka, bilgi_yol = sys.argv[1:5]
bilgi = json.load(open(bilgi_yol, encoding="utf-8"))


def oku(y):
    return open(y, encoding="utf-8").read()


def yaz(y, s):
    open(y, "w", encoding="utf-8").write(s)


def govde_ve_kok(doc):
    i, j = doc.index("<w:body>") + len("<w:body>"), doc.rindex("</w:body>")
    body = doc[i:j]
    son = body.rindex("<w:sectPr")  # gövde düzeyindeki son bölüm özellikleri
    return doc[:i], body[:son]


def stil_ekle2(xml):
    """Stilsiz paragraflara KapakNormal stilini verir (şablonun Normal'i kapak yerleşimini bozmasın)."""
    # kendi kendini kapatan boş paragrafları aç: <w:p .../> -> <w:p ...></w:p>
    xml = re.sub(r"<w:p((?:\s[^>]*?)?)/>", lambda m: "<w:p" + m.group(1) + "></w:p>", xml)
    out = []
    i = 0
    for m in re.finditer(r"<w:p(?:\s[^>]*)?>", xml):
        out.append(xml[i:m.end()])
        sonra = xml[m.end():]
        if sonra.startswith("<w:pPr><w:pStyle"):
            pass
        elif sonra.startswith("<w:pPr>"):
            out.append('<w:pPr><w:pStyle w:val="KapakNormal"/>')
            i = m.end() + len("<w:pPr>")
            continue
        elif sonra.startswith("<w:pPr/>"):
            out.append('<w:pPr><w:pStyle w:val="KapakNormal"/></w:pPr>')
            i = m.end() + len("<w:pPr/>")
            continue
        else:
            out.append('<w:pPr><w:pStyle w:val="KapakNormal"/></w:pPr>')
        i = m.end()
    out.append(xml[i:])
    return "".join(out)


def kutulari_temizle(xml):
    """Metin kutularında ilk boş paragraftan sonraki (eski şablondan kalan, görünmeyen) paragrafları atar."""
    def temizle(m):
        ic = m.group(1)
        ps = re.findall(r"<w:p\b.*?</w:p>", ic, re.S)
        kalan = []
        for p in ps:
            if not re.search(r"<w:t[^>]*>[^<]+</w:t>", p):
                break
            kalan.append(p)
        return "<w:txbxContent>" + "".join(kalan or ps[:1]) + "</w:txbxContent>"
    return re.sub(r"<w:txbxContent>(.*?)</w:txbxContent>", temizle, xml, flags=re.S)


def metin_degistir(xml, eski, yeni):
    yeni_xml = yeni.replace("&", "&amp;").replace("<", "&lt;")
    s, n = re.subn(r"(<w:t(?:\s[^>]*)?>)" + re.escape(eski) + r"(</w:t>)", lambda m: m.group(1) + yeni_xml + m.group(2), xml)
    if n == 0:
        sys.exit(f"HATA: kapakta '{eski}' bulunamadı")
    return s


# --- ön kapak
onk_doc = oku(os.path.join(onk, "word/document.xml"))
onk_kok, onk_govde = govde_ve_kok(onk_doc)
onk_govde = kutulari_temizle(onk_govde)
for eski, yeni in (("ÖĞRENCİ ADI SOYADI", bilgi["ad"]), ("ÖĞRENCİ NO", bilgi["no"]),
                   ("BİTİRME ÇALIŞMASI ADI", bilgi["baslik"]), ("UNVAN ADI SOYADI", bilgi["danisman"]),
                   ("İSTANBUL, 2019", "İSTANBUL, " + bilgi["yil"])):
    onk_govde = metin_degistir(onk_govde, eski, yeni)
# başlık kutusu: resmî kapakta 76,6 nk (iç boşluklarla 3 satır); uzun başlık 4 satıra sığsın diye büyütülür
YUKSEKLIK_PT = float(bilgi.get("baslik_kutu_pt", 96))
i = onk_govde.index(bilgi["baslik"].replace("&", "&amp;"))
a_, b_ = onk_govde.rfind("<mc:AlternateContent>", 0, i), onk_govde.index("</mc:AlternateContent>", i)
kutu = onk_govde[a_:b_]
kutu2 = kutu.replace('cy="972820"', f'cy="{int(YUKSEKLIK_PT * 12700)}"').replace("height:76.6pt", f"height:{YUKSEKLIK_PT:g}pt")
if kutu2.count(f'cy="{int(YUKSEKLIK_PT * 12700)}"') != 2 or f"height:{YUKSEKLIK_PT:g}pt" not in kutu2:
    sys.exit("HATA: başlık kutusu boyutu bulunamadı")
onk_govde = onk_govde[:a_] + kutu2 + onk_govde[b_:]
onk_rels = oku(os.path.join(onk, "word/_rels/document.xml.rels"))
onk_govde = stil_ekle2(onk_govde)

# --- arka kapak
arka_doc = oku(os.path.join(arka, "word/document.xml"))
arka_kok, arka_govde = govde_ve_kok(arka_doc)
arka_govde = stil_ekle2(arka_govde)
# çizim kimlikleri çakışmasın
arka_govde = re.sub(r'(<wp:docPr\b[^>]*\bid=")(\d+)"', lambda m: f'{m.group(1)}{int(m.group(2)) + 1000}"', arka_govde)


def ilişki_hedef(rels, rid):
    return re.search(r'Id="%s"[^>]*Target="([^"]+)"' % rid, rels).group(1) if re.search(r'Id="%s"[^>]*Target="([^"]+)"' % rid, rels) \
        else re.search(r'Target="([^"]+)"[^>]*Id="%s"' % rid, rels).group(1)


def resim_tasi(govde_xml, kaynak_klasor, kaynak_rels, yeni_ad, yeni_id):
    rids = set(re.findall(r'r:(?:embed|id|link)="(rId\d+)"', govde_xml))
    if len(rids) != 1:
        sys.exit(f"HATA: beklenmeyen ilişkiler {rids}")
    rid = rids.pop()
    hedef = ilişki_hedef(kaynak_rels, rid)
    shutil.copy(os.path.join(kaynak_klasor, "word", hedef), os.path.join(govde, "word/media", yeni_ad))
    return re.sub(r'r:(embed|id|link)="%s"' % rid, lambda m: f'r:{m.group(1)}="{yeni_id}"', govde_xml)


os.makedirs(os.path.join(govde, "word/media"), exist_ok=True)
onk_govde = resim_tasi(onk_govde, onk, onk_rels, "kapak_on.jpeg", "rIdKapakOn")
arka_govde = resim_tasi(arka_govde, arka, oku(os.path.join(arka, "word/_rels/document.xml.rels")), "kapak_arka.jpeg", "rIdKapakArka")

rels_yol = os.path.join(govde, "word/_rels/document.xml.rels")
rels = oku(rels_yol)
tip = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/image"
rels = rels.replace("</Relationships>",
                    f'<Relationship Id="rIdKapakOn" Type="{tip}" Target="media/kapak_on.jpeg"/>'
                    f'<Relationship Id="rIdKapakArka" Type="{tip}" Target="media/kapak_arka.jpeg"/></Relationships>')
yaz(rels_yol, rels)

ct_yol = os.path.join(govde, "[Content_Types].xml")
ct = oku(ct_yol)
if 'Extension="jpeg"' not in ct:
    ct = ct.replace("<Types ", "<Types ", 1).replace("</Types>", '<Default Extension="jpeg" ContentType="image/jpeg"/></Types>')
yaz(ct_yol, ct)

# --- belge: ad alanları, yer tutucular, bölüm sonu
doc_yol = os.path.join(govde, "word/document.xml")
doc = oku(doc_yol)
kok_bas = doc[:doc.index("<w:body>")]
eksik = []
for kok in (onk_kok, arka_kok):
    for ad, url in re.findall(r'xmlns:(\w+)="([^"]+)"', kok):
        if f"xmlns:{ad}=" not in kok_bas and ad not in [e[0] for e in eksik]:
            eksik.append((ad, url))
if eksik:
    ek = "".join(f' xmlns:{a}="{u}"' for a, u in eksik)
    doc = doc.replace("<w:document ", "<w:document" + ek + " ", 1)
    print("eklenen ad alanları:", [a for a, _ in eksik])
ign_onk = set(re.search(r'mc:Ignorable="([^"]*)"', onk_kok).group(1).split())
ign = re.search(r'mc:Ignorable="([^"]*)"', doc)
birlesik = " ".join(sorted(set(ign.group(1).split()) | ign_onk))
doc = doc[:ign.start(1)] + birlesik + doc[ign.end(1):]

YT = '<w:p><w:r><w:t xml:space="preserve">KAPAK_YER_TUTUCU</w:t></w:r></w:p>'
i = doc.index(YT)
sonra = doc[i + len(YT):]
m = re.match(r"<w:p><w:pPr>(<w:sectPr>.*?</w:sectPr>)</w:pPr></w:p>", sonra, re.S)
if not m:
    sys.exit("HATA: kapak bölümünün sectPr paragrafı bulunamadı")
sect = m.group(1)
# sectPr'yi kapağın son paragrafına taşı (ek boş paragraf ikinci sayfa açmasın)
son_p = list(re.finditer(r"<w:p(?:\s[^>]*)?>", onk_govde))[-1]
pp = onk_govde[son_p.end():]
assert pp.startswith("<w:pPr>"), pp[:80]
kapanis = pp.index("</w:pPr>")
onk_govde = onk_govde[:son_p.end()] + pp[:kapanis] + sect + pp[kapanis:]
doc = doc[:i] + onk_govde + sonra[m.end():]

YT2 = '<w:p><w:r><w:t xml:space="preserve">ARKA_KAPAK_YER_TUTUCU</w:t></w:r></w:p>'
if doc.count(YT2) != 1:
    sys.exit("HATA: arka kapak yer tutucusu")
doc = doc.replace(YT2, arka_govde)
yaz(doc_yol, doc)

# --- stiller
st_yol = os.path.join(govde, "word/styles.xml")
st = oku(st_yol)
kapak_stilleri = (
    '<w:style w:type="paragraph" w:customStyle="1" w:styleId="KapakNormal"><w:name w:val="Kapak Normal"/>'
    '<w:pPr><w:spacing w:before="0" w:after="160" w:line="259" w:lineRule="auto"/><w:ind w:left="0" w:firstLine="0"/><w:jc w:val="left"/></w:pPr>'
    '<w:rPr><w:rFonts w:ascii="Calibri" w:eastAsia="Calibri" w:hAnsi="Calibri" w:cs="Times New Roman"/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr></w:style>'
    '<w:style w:type="paragraph" w:customStyle="1" w:styleId="kapaksayfasstili"><w:name w:val="kapak sayfası stili"/><w:basedOn w:val="KapakNormal"/><w:qFormat/>'
    '<w:pPr><w:spacing w:after="0" w:line="240" w:lineRule="auto"/><w:jc w:val="center"/></w:pPr>'
    '<w:rPr><w:rFonts w:ascii="Calibri" w:eastAsia="Times New Roman" w:hAnsi="Calibri" w:cs="Times New Roman"/><w:b/><w:iCs/><w:sz w:val="28"/><w:szCs w:val="28"/></w:rPr></w:style>'
)
st = st.replace("</w:styles>", kapak_stilleri + "</w:styles>")
yaz(st_yol, st)
print("tamam")
