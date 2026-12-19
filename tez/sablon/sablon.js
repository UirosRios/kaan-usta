// Tez şablonu (kılavuza göre): ön sayfalar + bölümler. Kapak ve arka kapak yer tutucu paragraflardır;
// resmî kapak sonra kapak_ekle.py ile yerine konur.
const fs = require("fs");
const {
  Document, Packer, Paragraph, TextRun, AlignmentType, HeadingLevel, Footer, PageNumber, NumberFormat,
  SectionType, TableOfContents, StyleLevel, Table, TableRow, TableCell, WidthType, BorderStyle, TabStopType, Tab,
} = require("docx");

const CIKTI = process.argv[2] || "sablon_govde.docx";
const YAZI = "Times New Roman";
const GRI = "808080";
const METIN_GENISLIGI = 11906 - 1985 - 1418; // 8503 twip = 15 cm

const ipucu = (metin, ek = {}) => new Paragraph({ ...ek, children: [new TextRun({ text: metin, italics: true, color: GRI })] });
const baslik1 = (metin) => new Paragraph({ heading: HeadingLevel.HEADING_1, children: [new TextRun(metin)] });
const baslik2 = (metin) => new Paragraph({ heading: HeadingLevel.HEADING_2, children: [new TextRun(metin)] });
const sayfaNo = () => new Footer({
  children: [new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 0, line: 240 },
    children: [new TextRun({ children: [PageNumber.CURRENT] })] })],
});
const bosAltBilgi = () => new Footer({ children: [new Paragraph({ spacing: { after: 0, line: 240 }, children: [] })] });

const ONSAYFA = {
  size: { width: 11906, height: 16838 },
  margin: { top: 1418, right: 1418, bottom: 1418, left: 1985, header: 708, footer: 708 },
};
const KAPAK = {
  size: { width: 11906, height: 16838 },
  margin: { top: 1417, right: 1417, bottom: 1417, left: 1417, header: 708, footer: 708 },
};

const hucre = (metin, kalin, genislik) => new TableCell({
  width: { size: genislik, type: WidthType.DXA },
  margins: { top: 40, bottom: 40, left: 100, right: 100 },
  children: [new Paragraph({ style: "CizelgeMetni", children: [new TextRun({ text: metin, bold: kalin })] })],
});
const kenar = { style: BorderStyle.SINGLE, size: 4, color: "000000" };
const ornekCizelge = new Table({
  width: { size: 6000, type: WidthType.DXA },
  columnWidths: [3000, 1200, 1800],
  alignment: AlignmentType.CENTER,
  borders: { top: kenar, bottom: kenar, left: kenar, right: kenar, insideHorizontal: kenar, insideVertical: kenar },
  rows: [
    new TableRow({ tableHeader: true, children: [hucre("Parametre", true, 3000), hucre("Birim", true, 1200), hucre("Değer", true, 1800)] }),
    new TableRow({ children: [hucre("[parametre]", false, 3000), hucre("[birim]", false, 1200), hucre("[değer]", false, 1800)] }),
  ],
});

const doc = new Document({
  creator: "",
  title: "Bitirme çalışması",
  features: { updateFields: true },
  styles: {
    default: {
      document: {
        run: { font: YAZI, size: 24 },
        paragraph: { alignment: AlignmentType.JUSTIFIED, spacing: { line: 360, before: 0, after: 360 } },
      },
      heading1: {
        run: { font: YAZI, size: 26, bold: true, color: "000000" },
        paragraph: { alignment: AlignmentType.LEFT, spacing: { before: 0, after: 360, line: 360 },
          keepNext: true, keepLines: true, pageBreakBefore: true, outlineLevel: 0 },
      },
      heading2: {
        run: { font: YAZI, size: 24, bold: true, color: "000000" },
        paragraph: { alignment: AlignmentType.LEFT, spacing: { before: 120, after: 240, line: 360 },
          keepNext: true, keepLines: true, outlineLevel: 1 },
      },
      heading3: {
        run: { font: YAZI, size: 24, bold: true, color: "000000" },
        paragraph: { alignment: AlignmentType.LEFT, spacing: { before: 120, after: 240, line: 360 },
          keepNext: true, keepLines: true, outlineLevel: 2 },
      },
    },
    paragraphStyles: [
      { id: "SekilGovdesi", name: "Şekil", basedOn: "Normal", quickFormat: true,
        paragraph: { alignment: AlignmentType.CENTER, keepNext: true, spacing: { before: 120, after: 120, line: 240 } } },
      { id: "SekilYazisi", name: "Şekil Yazısı", basedOn: "Normal", quickFormat: true,
        run: { size: 22 }, paragraph: { alignment: AlignmentType.CENTER, spacing: { before: 0, after: 360, line: 276 } } },
      { id: "CizelgeYazisi", name: "Çizelge Yazısı", basedOn: "Normal", quickFormat: true,
        run: { size: 22 }, paragraph: { alignment: AlignmentType.CENTER, keepNext: true, spacing: { before: 120, after: 120, line: 276 } } },
      { id: "CizelgeMetni", name: "Çizelge Metni", basedOn: "Normal", quickFormat: true,
        run: { size: 22 }, paragraph: { alignment: AlignmentType.LEFT, spacing: { before: 0, after: 0, line: 240 } } },
      { id: "Denklem", name: "Denklem", basedOn: "Normal", quickFormat: true,
        paragraph: { alignment: AlignmentType.LEFT, spacing: { before: 120, after: 240, line: 360 },
          tabStops: [{ type: TabStopType.CENTER, position: Math.round(METIN_GENISLIGI / 2) },
                     { type: TabStopType.RIGHT, position: METIN_GENISLIGI }] } },
      { id: "Kaynak", name: "Kaynak", basedOn: "Normal", quickFormat: true,
        paragraph: { alignment: AlignmentType.JUSTIFIED, indent: { left: 851, hanging: 851 }, spacing: { before: 0, after: 120, line: 360 } } },
      { id: "ListeSatiri", name: "Liste Satırı", basedOn: "Normal", quickFormat: true,
        paragraph: { alignment: AlignmentType.LEFT, indent: { left: 2268, hanging: 2268 }, spacing: { before: 0, after: 60, line: 360 },
          tabStops: [{ type: TabStopType.LEFT, position: 2268 }] } },
      { id: "AnahtarKelime", name: "Anahtar Kelimeler", basedOn: "Normal", quickFormat: true,
        paragraph: { alignment: AlignmentType.JUSTIFIED, spacing: { before: 240, after: 0, line: 360 } } },
      { id: "SayfaEtiketi", name: "Liste Sayfa Etiketi", basedOn: "Normal",
        paragraph: { alignment: AlignmentType.RIGHT, spacing: { before: 0, after: 120, line: 240 } } },
      { id: "TOC1", name: "toc 1", basedOn: "Normal", next: "Normal",
        paragraph: { alignment: AlignmentType.LEFT, spacing: { before: 60, after: 60, line: 300 } } },
      { id: "TOC2", name: "toc 2", basedOn: "Normal", next: "Normal",
        paragraph: { alignment: AlignmentType.LEFT, indent: { left: 284 }, spacing: { before: 0, after: 60, line: 300 } } },
      { id: "TOC3", name: "toc 3", basedOn: "Normal", next: "Normal",
        paragraph: { alignment: AlignmentType.LEFT, indent: { left: 567 }, spacing: { before: 0, after: 60, line: 300 } } },
    ],
  },
  sections: [
    // 0. Kapak (resmî kapak buraya konur; numarasız)
    { properties: { page: KAPAK }, footers: { default: bosAltBilgi() },
      children: [new Paragraph({ children: [new TextRun("KAPAK_YER_TUTUCU")] })] },
    // 1. Ön sayfalar (i, ii, ...)
    { properties: { type: SectionType.NEXT_PAGE, page: { ...ONSAYFA, pageNumbers: { start: 1, formatType: NumberFormat.LOWER_ROMAN } } },
      footers: { default: sayfaNo() },
      children: [
        baslik1("ÖNSÖZ"),
        ipucu("[Çalışmanın önemi, yöntemi ve kullanılan malzeme hakkında kısa bilgi. Çalışma bir proje kapsamındaysa projenin adı, numarası, destekleyen kurum, yürütücüsü ve destek miktarı. İsterseniz destek olan kişilere ve kurumlara unvanlarıyla teşekkür.]"),
        baslik1("İÇİNDEKİLER"),
        new TableOfContents("İçindekiler", { hyperlink: true, headingStyleRange: "1-3" }),
        baslik1("SİMGE LİSTESİ"),
        ipucu("[Metindeki simgeler, metinde ilk geçtikleri sırayla. Her satırda simge, sonra Tab, sonra açıklaması ve birimi.]"),
        new Paragraph({ style: "ListeSatiri", children: [new TextRun({ text: "[simge]", italics: true, color: GRI }), new TextRun({ children: [new Tab()] }), new TextRun({ text: "[açıklama, birim]", italics: true, color: GRI })] }),
        baslik1("KISALTMA LİSTESİ"),
        ipucu("[Metindeki kısaltmalar, metinde ilk geçtikleri sırayla. Her satırda kısaltma, sonra Tab, sonra açılımı.]"),
        new Paragraph({ style: "ListeSatiri", children: [new TextRun({ text: "[KISALTMA]", italics: true, color: GRI }), new TextRun({ children: [new Tab()] }), new TextRun({ text: "[açılımı]", italics: true, color: GRI })] }),
        baslik1("ŞEKİL LİSTESİ"),
        new Paragraph({ style: "SayfaEtiketi", children: [new TextRun("Sayfa")] }),
        new TableOfContents("Şekil Listesi", { hyperlink: true, stylesWithLevels: [new StyleLevel("Şekil Yazısı", 1)] }),
        baslik1("ÇİZELGE LİSTESİ"),
        new Paragraph({ style: "SayfaEtiketi", children: [new TextRun("Sayfa")] }),
        new TableOfContents("Çizelge Listesi", { hyperlink: true, stylesWithLevels: [new StyleLevel("Çizelge Yazısı", 1)] }),
        baslik1("ÖZET"),
        ipucu("[Çalışmanın amacı, kapsamı, özgün değeri ve yöntemi; önemli sonuçları açık ve öz biçimde. Şekil, çizelge ve kaynak gösterilmez. Kısaltma kullanılırsa ilk geçtiği yerde parantez içinde açılır, örneğin Yıldız Teknik Üniversitesi (YTÜ). Özet ve anahtar kelimeler birlikte bir sayfayı geçmez.]"),
        new Paragraph({ style: "AnahtarKelime", children: [new TextRun({ text: "Anahtar Kelimeler: ", bold: true }), new TextRun({ text: "[dört anahtar kelime, aralarında virgül]", italics: true, color: GRI })] }),
        baslik1("ABSTRACT"),
        ipucu("[Özetin İngilizcesi. Abstract ve keywords birlikte bir sayfayı geçmez.]"),
        new Paragraph({ style: "AnahtarKelime", children: [new TextRun({ text: "Keywords: ", bold: true }), new TextRun({ text: "[four keywords, separated by commas]", italics: true, color: GRI })] }),
      ] },
    // 2. Ana metin (1, 2, ...)
    { properties: { type: SectionType.NEXT_PAGE, page: { ...ONSAYFA, pageNumbers: { start: 1, formatType: NumberFormat.DECIMAL } } },
      footers: { default: sayfaNo() },
      children: [
        baslik1("BÖLÜM 1: GİRİŞ"),
        ipucu("[Bölüme kısa bir giriş.]"),
        baslik2("1.1 Bitirme Çalışmasının Amacı"),
        ipucu("[Çalışmanın amacı, kapsamı ve özgün değeri; bilimsel önemi, benzer çalışmalardan farkı, kullanılan malzeme ve yöntemin yenilikçi yanları.]"),
        baslik2("1.2 Literatür Özeti"),
        ipucu("[Konuyla ilgili tez, makale ve bildirilerin özeti; son yıllardaki çalışmalar ağırlıklı. Başka yayınlardan alınan şekil ve çizelgeler kaynak gösterilerek eklenebilir.]"),
        baslik1("BÖLÜM 2: MATERYAL VE YÖNTEM"),
        ipucu("[Kullanılan malzeme, donanım, ölçüm ve hesaplama yöntemleri, yazılımlar; tekrar sayısı ve varsa istatistiksel değerlendirme. Başka çalışmadan alınan yöntemlere atıf yapılır.]"),
        ipucu("[Aşağıdaki şekil, çizelge, denklem ve kaynak satırı biçim örneğidir; kendi içeriğinizi koyunca silin. Şekil Listesi ve Çizelge Listesi bu yazı biçimlerinden kendiliğinden oluşur (Word'de alanları güncelleyin).]"),
        new Paragraph({ style: "SekilGovdesi", children: [new TextRun({ text: "[şekil buraya]", italics: true, color: GRI })] }),
        new Paragraph({ style: "SekilYazisi", children: [new TextRun("Şekil 2.1 Şekil başlığı [kaynak numarası, alıntıysa]")] }),
        new Paragraph({ style: "CizelgeYazisi", children: [new TextRun("Çizelge 2.1 Çizelge başlığı [kaynak numarası, alıntıysa]")] }),
        ornekCizelge,
        new Paragraph({ style: "Denklem", children: [new TextRun({ children: [new Tab()] }), new TextRun({ text: "[denklem]", italics: true, color: GRI }), new TextRun({ children: [new Tab()] }), new TextRun("(2.1)")] }),
        ipucu("[Denklemden sonra: Burada; simge (birim) açıklaması, ... Denklemler kaynak gösterilerek yazılır.]"),
        baslik1("BÖLÜM 3: BULGULAR"),
        ipucu("[Elde edilen bulgular; şekil ve çizelgelere metinde atıf yapılarak.]"),
        baslik1("BÖLÜM 4: SONUÇLAR VE ÖNERİLER"),
        ipucu("[Sonuçlar ve açıklamaları; çalışmanın eksik kalan yanları ve sonraki çalışmalar için öneriler.]"),
        baslik1("KAYNAKLAR"),
        ipucu("[Metinde atıf sırasıyla numaralanır: [1], [2-6], [1,5].]"),
        new Paragraph({ style: "Kaynak", children: [new TextRun("[1]"), new TextRun({ children: [new Tab()] }), new TextRun({ text: "Soyadı, A., (Yıl). Makale başlığı. Dergi Adı, Cilt(Sayı), Sayfa.", italics: true, color: GRI })] }),
      ] },
    // 3. Arka kapak (numarasız)
    { properties: { type: SectionType.NEXT_PAGE, page: KAPAK }, footers: { default: bosAltBilgi() },
      children: [new Paragraph({ children: [new TextRun("ARKA_KAPAK_YER_TUTUCU")] })] },
  ],
});

Packer.toBuffer(doc).then((b) => { fs.writeFileSync(CIKTI, b); console.log("->", CIKTI); });
