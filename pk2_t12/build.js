// Builds the PK-2 paper (.docx) from the text/*.txt sources.
// Usage: node build.js out.docx [pages.json]
const fs = require('fs');
const path = require('path');
const {
  Document, Packer, Paragraph, TextRun, FootnoteReferenceRun, AlignmentType,
  HeadingLevel, Footer, PageNumber, TabStopType, LeaderType, PageBreak, ExternalHyperlink, ImageRun,
  Table, TableRow, TableCell, WidthType,
} = require('docx');

// Non-breaking hyphen inside words and case numbers, so that a line never breaks at it
// (a PDF text extractor would otherwise glue the word and drop the hyphen).
const NBH = '\u2011';
const WCH = '0-9A-Za-zА-Яа-яЁёІіЇїЄєҐґ';
const nb = (s) => s.replace(new RegExp(`([${WCH}])-(?=[${WCH}])`, 'g'), '$1' + NBH);

function linked(text, size) {
  const out = [];
  const parts = text.split(/(https?:\/\/\S+)/);
  for (const p of parts) {
    if (!p) continue;
    if (/^https?:\/\//.test(p)) {
      out.push(new ExternalHyperlink({ link: p, children: [new TextRun({ text: p, font: FONT, size, color: '1F4E99', underline: {} })] }));
    } else {
      out.push(new TextRun({ text: nb(p), font: FONT, size }));
    }
  }
  return out;
}

const out = process.argv[2] || 'out.docx';
const pages = process.argv[3] && fs.existsSync(process.argv[3]) ? JSON.parse(fs.readFileSync(process.argv[3], 'utf8')) : {};

const FONT = 'Times New Roman';
const SZ = 28;          // 14 pt
const FN_SZ = 24;       // 12 pt in footnotes
const LINE = 360;       // 1.5 spacing
const INDENT = 709;     // 1.25 cm
const CM = 567;

const dir = path.join(__dirname, 'text');
const files = fs.readdirSync(dir).filter(f => f.endsWith('.txt')).sort();

const footnotes = {};
let fnId = 0;
const toc = [];
const body = [];
let bibNo = 0;
let inBib = false;

function runs(text, size = SZ, bold = false) {
  const parts = text.split(/(\[\[[\s\S]*?\]\])/);
  const res = [];
  for (const p of parts) {
    if (!p) continue;
    if (p.startsWith('[[')) {
      fnId += 1;
      const t = p.slice(2, -2).trim();
      footnotes[fnId] = {
        children: [new Paragraph({
          alignment: AlignmentType.LEFT,
          spacing: { line: 240, before: 0, after: 0 },
          children: linked(' ' + t, FN_SZ),
        })],
      };
      res.push(new FootnoteReferenceRun(fnId));
    } else {
      res.push(new TextRun({ text: nb(p), font: FONT, size, bold }));
    }
  }
  return res;
}

const TABLE_W = 9354;
function makeTable(rows) {
  const n = rows[0].length;
  const preset = { 4: [1900, 2600, 2600, 2254], 3: [2600, 3400, 3354], 2: [3000, 6354] };
  const widths = preset[n] || Array(n).fill(Math.floor(TABLE_W / n));
  return new Table({
    width: { size: TABLE_W, type: WidthType.DXA },
    columnWidths: widths,
    rows: rows.map((cells, ri) => new TableRow({
      tableHeader: ri === 0,
      cantSplit: true,
      children: cells.map((txt, ci) => new TableCell({
        width: { size: widths[ci], type: WidthType.DXA },
        margins: { top: 60, bottom: 60, left: 90, right: 90 },
        children: [new Paragraph({
          alignment: AlignmentType.LEFT,
          spacing: { line: 240, before: 0, after: 0 },
          children: runs(txt, 24, ri === 0),
        })],
      })),
    })),
  });
}

for (const f of files) {
  const lines = fs.readFileSync(path.join(dir, f), 'utf8').split('\n');
  let tableRows = [];
  const flushTable = () => {
    if (tableRows.length) { body.push(makeTable(tableRows)); tableRows = []; }
  };
  for (const raw of lines) {
    const line = raw.trimEnd();
    if (line.startsWith('|')) {
      const cells = line.replace(/^\|/, '').replace(/\|$/, '').split('|').map(x => x.trim());
      if (cells.every(x => /^-+$/.test(x))) continue;
      tableRows.push(cells);
      continue;
    }
    flushTable();
    if (!line.trim()) continue;
    if (line.startsWith('# ')) {
      const t = line.slice(2);
      inBib = t.startsWith('СПИСОК');
      toc.push({ level: 1, text: t });
      body.push(new Paragraph({
        heading: HeadingLevel.HEADING_1,
        alignment: AlignmentType.CENTER,
        spacing: { line: LINE, before: 0, after: 240 }, pageBreakBefore: true,
        children: [new TextRun({ text: t, font: FONT, size: SZ, bold: true })],
      }));
    } else if (line.startsWith('## ')) {
      const t = line.slice(3);
      if (!inBib) toc.push({ level: 2, text: t });
      body.push(new Paragraph({
        heading: HeadingLevel.HEADING_2,
        alignment: AlignmentType.JUSTIFIED, keepNext: true,
        indent: { firstLine: INDENT },
        spacing: { line: LINE, before: 240, after: 120 },
        children: [new TextRun({ text: t, font: FONT, size: SZ, bold: true })],
      }));
    } else if (line.startsWith('^ ')) {
      body.push(new Paragraph({
        alignment: AlignmentType.LEFT, keepNext: true,
        spacing: { line: LINE, before: 120, after: 60 },
        children: runs(line.slice(2)),
      }));
    } else if (line.startsWith('~ ')) {
      bibNo += 1;
      body.push(new Paragraph({
        alignment: AlignmentType.LEFT,
        indent: { firstLine: INDENT },
        spacing: { line: LINE, before: 0, after: 0 },
        children: linked(`${bibNo}. ` + line.slice(2), SZ),
      }));
    } else if (line.startsWith('- ')) {
      body.push(new Paragraph({
        alignment: AlignmentType.JUSTIFIED,
        indent: { firstLine: INDENT },
        spacing: { line: LINE, before: 0, after: 0 },
        children: runs('– ' + line.slice(2)),
      }));
    } else {
      body.push(new Paragraph({
        alignment: AlignmentType.JUSTIFIED,
        indent: { firstLine: INDENT },
        spacing: { line: LINE, before: 0, after: 0 },
        children: runs(line),
      }));
    }
  }
  flushTable();
}

// Title page
const c = (text, opts = {}) => new Paragraph({
  alignment: opts.align || AlignmentType.CENTER,
  spacing: { line: opts.line || LINE, before: opts.before || 0, after: opts.after || 0 },
  children: [new TextRun({ text: nb(text), font: FONT, size: opts.size || SZ, bold: !!opts.bold,
    characterSpacing: opts.cs || 0 })],
});
// Title page laid out after the template the student supplied: everything bold, single spacing.
const T1 = 276;
const R = AlignmentType.RIGHT;
const title = [
  c('ТАШКЕНТСКИЙ ГОСУДАРСТВЕННЫЙ ЮРИДИЧЕСКИЙ УНИВЕРСИТЕТ', { bold: true, line: T1, size: 24 }),
  new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 120, after: 0 },
    children: [new ImageRun({ type: 'png', data: fs.readFileSync(path.join(__dirname, 'logo.png')), transformation: { width: 170, height: 170 } })] }),
  c('Научно-исследовательская работа по дисциплине:', { bold: true, line: T1, before: 655 }),
  c('«Право международных договоров»', { bold: true, line: T1 }),
  c('Кафедра: «Международного права и прав человека»', { bold: true, line: T1 }),
  c('на дискуссионную тему №12:', { bold: true, line: T1 }),
  c('«ЗАЩИТА БОЛЬНИЦ, ОБРАЗОВАТЕЛЬНЫХ УЧРЕЖДЕНИЙ И ГРАЖДАНСКОЙ ИНФРАСТРУКТУРЫ ВО ВРЕМЯ ВООРУЖЁННЫХ КОНФЛИКТОВ: ПРИ КАКИХ ОБСТОЯТЕЛЬСТВАХ ОСОБО ОХРАНЯЕМЫЕ ОБЪЕКТЫ МОГУТ УТРАТИТЬ МЕЖДУНАРОДНО-ПРАВОВУЮ ЗАЩИТУ»', { bold: true, line: T1 }),
  c('Выполнил: студент 3 курса факультета', { bold: true, line: T1, align: R, before: 2400 }),
  c('Международного права и сравнительного правоведения', { bold: true, line: T1, align: R }),
  c('Нишонов Салохиддин Хусниддинович', { bold: true, line: T1, align: R }),
  c('Ташкент – 2026', { bold: true, line: T1, before: 2250 }),
];

// Table of contents (page numbers filled in on the second pass)
const tocParas = [new Paragraph({
  alignment: AlignmentType.CENTER,
  spacing: { line: LINE, after: 240 }, pageBreakBefore: true,
  children: [new TextRun({ text: 'ОГЛАВЛЕНИЕ', font: FONT, size: SZ, bold: true })],
})];
const tabPos = 11906 - 3 * CM - 1.5 * CM - 10; // text width in twips (A4 width minus margins)
for (const e of toc) {
  const p = pages[e.text] || '00';
  tocParas.push(new Paragraph({
    alignment: AlignmentType.LEFT,
    indent: e.level === 2 ? { left: INDENT, right: 500 } : { right: 500 },
    spacing: { line: 300, before: 0, after: 60 },
    tabStops: [{ type: TabStopType.RIGHT, position: tabPos - (e.level === 2 ? 0 : 0), leader: LeaderType.DOT }],
    children: [
      new TextRun({ text: e.text, font: FONT, size: SZ, bold: e.level === 1 }),
      new TextRun({ text: '\t' + p, font: FONT, size: SZ }),
    ],
  }));
}

const doc = new Document({
  creator: 'Нишонов С. Х.',
  title: 'ПК-2. Защита больниц, школ и гражданской инфраструктуры в вооружённых конфликтах',
  styles: {
    default: { document: { run: { font: FONT, size: SZ } } },
    paragraphStyles: [
      { id: 'Heading1', name: 'Heading 1', basedOn: 'Normal', next: 'Normal', quickFormat: true,
        run: { font: FONT, size: SZ, bold: true, color: '000000' },
        paragraph: { spacing: { before: 0, after: 240, line: LINE }, keepNext: true, outlineLevel: 0 } },
      { id: 'Heading2', name: 'Heading 2', basedOn: 'Normal', next: 'Normal', quickFormat: true,
        run: { font: FONT, size: SZ, bold: true, color: '000000' },
        paragraph: { spacing: { before: 240, after: 120, line: LINE }, keepNext: true, outlineLevel: 1 } },
    ],
  },
  footnotes,
  sections: [{
    properties: {
      titlePage: true,
      page: {
        size: { width: 11906, height: 16838 },
        margin: { top: 2 * CM, bottom: 2 * CM, left: 3 * CM, right: Math.round(1.5 * CM) },
        pageNumbers: { start: 1 },
      },
    },
    footers: {
      default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER,
        children: [new TextRun({ children: [PageNumber.CURRENT], font: FONT, size: 24 })] })] }),
      first: new Footer({ children: [new Paragraph({ children: [] })] }),
    },
    children: [...title, ...tocParas, ...body],
  }],
});

Packer.toBuffer(doc).then(b => {
  fs.writeFileSync(out, b);
  fs.writeFileSync(out + '.toc.json', JSON.stringify(toc.map(t => t.text)));
  console.log('written', out, 'footnotes:', fnId, 'bib:', bibNo);
});
