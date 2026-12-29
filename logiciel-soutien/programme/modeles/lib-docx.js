/* Aides Word : cahier journal (21 rubriques) et fiches. Texte arabe détecté automatiquement. */
const D = require('docx'), fs = require('fs'), JSZip = require('jszip');
const { Paragraph, TextRun, Table, TableRow, TableCell, WidthType, AlignmentType, BorderStyle, ShadingType, HeadingLevel, Footer, PageNumber, VerticalAlign, HeightRule } = D;
const W = 10206, FONT = { ascii: 'Arial', hAnsi: 'Arial', eastAsia: 'Arial', cs: process.env.POLICE_AR || 'Times New Roman' };
const none = { style: BorderStyle.NONE, size: 0, color: 'auto' }, bd = { style: BorderStyle.SINGLE, size: 4, color: '7A8793' };
const NOB = { top: none, bottom: none, left: none, right: none, insideHorizontal: none, insideVertical: none };
const isAr = s => /[\u0600-\u06FF]/.test(s), nb = s => s.replace(/« /g, '«\u00a0').replace(/ ([»?!:;%])/g, '\u00a0$1').replace(/(\d) (DH|kg|min|cm)\b/g, '$1\u00a0$2');
const run = (s, o = {}) => { s = nb(String(s)); const a = o.rtl ?? isAr(s), z = o.size || 21; if (a) s = s.replace(/(\d[\d:]*-\d)/g, '\u200E$1'); return new TextRun({ text: s, font: FONT, size: z, sizeComplexScript: a ? Math.round(z * 1.2) : z, bold: o.bold, boldComplexScript: o.bold, color: o.color, rightToLeft: a || undefined }); };
const p = (s, o = {}) => { const a = o.rtl ?? (typeof s === 'string' && isAr(s)); return new Paragraph({ children: Array.isArray(s) ? s : [run(s, { ...o, rtl: a })], bidirectional: a || undefined, alignment: o.align, spacing: { before: o.before ?? 0, after: o.after ?? 60, line: o.line }, keepNext: o.keep, keepLines: true, heading: o.heading, pageBreakBefore: o.saut, border: o.border }); };
const li = (s, o = {}) => { const a = o.rtl ?? isAr(s); return new Paragraph({ children: [run(s, { size: 20, ...o, rtl: a })], bidirectional: a || undefined, numbering: { reference: 'b', level: 0 }, spacing: { after: 30 }, keepLines: true }); };
const corps = (x, o) => (Array.isArray(x) ? x : [x]).map(y => typeof y === 'string' ? (y.startsWith('- ') ? li(y.slice(2), o) : p(y, { after: 20, size: 20, ...o })) : y);
const cell = (x, w, o = {}) => new TableCell({ children: corps(x, o), width: { size: w, type: WidthType.DXA }, columnSpan: o.span, borders: o.borders, verticalAlign: o.va || VerticalAlign.CENTER, shading: o.fill ? { type: ShadingType.CLEAR, color: 'auto', fill: o.fill } : undefined, margins: { top: o.pad ?? 50, bottom: o.pad ?? 50, left: 90, right: 90 } });
const table = (ws, rows, o = {}) => new Table({ width: { size: ws.reduce((a, b) => a + b), type: WidthType.DXA }, columnWidths: ws, borders: o.borders, visuallyRightToLeft: o.rtl || undefined, alignment: o.align, rows: rows.map((r, i) => new TableRow({ cantSplit: true, tableHeader: o.head && i === 0, height: o.h ? { value: Array.isArray(o.h) ? o.h[i] : o.h, rule: HeightRule.ATLEAST } : undefined, children: r })) });
const larg = fr => { const w = fr.map(x => Math.floor(W * x / fr.reduce((a, b) => a + b))); w[w.length - 1] += W - w.reduce((a, b) => a + b); return w; };
const grille = (fr, d, o = {}) => { const ws = larg(fr); return table(ws, d.map((r, i) => r.map((c, j) => cell(c, ws[j], { size: 19, rtl: o.rtl, ...(o.cell || {}), bold: i === 0, fill: i === 0 ? o.fill || 'E3EAF0' : undefined, align: o.center?.includes(j) ? AlignmentType.CENTER : undefined, va: i ? o.va : undefined }))), { head: true, ...o }); };
const sp = (n = 80) => new Paragraph({ children: [], spacing: { before: 0, after: n, line: 120, lineRule: 'exact' } });
const lignes = (n, h = 420) => table([W], Array.from({ length: n }, () => [cell('', W, { borders: { top: none, left: none, right: none, bottom: bd } })]), { h, borders: NOB });
const h1 = (s, o = {}) => p(s, { size: 28, bold: true, color: o.color || '1F4E66', before: 60, after: 80, keep: true, heading: HeadingLevel.HEADING_1, ...o });
const h2 = (s, o = {}) => p(s, { size: 23, bold: true, color: o.color || '1F4E66', before: 140, after: 60, keep: true, heading: HeadingLevel.HEADING_2, ...o });

const RUB = { fr: { t: 'Cahier journal du soutien', s: 'Séance', id: 'Identification', et: 'École ELHOUAOUES · Direction provinciale d\'Ouezzane · Année scolaire 2026-2027', ens: 'Enseignant', gr: 'Groupe', niv: 'Niveau', disc: 'Discipline', num: 'Numéro de séance', date: 'Date', cre: 'Créneau officiel', duree: 'Durée', dom: 'Domaine', comp: 'Compétences', obj: 'Objectifs', pre: 'Prérequis', dif: 'Difficultés ciblées', der: 'Déroulement', et2: 'Étape et durée', aens: 'Activités de l\'enseignant', aapp: 'Activités des apprenants', mod: 'Modalités de travail', sup: 'Supports', diff: 'Différenciation', ev: 'Évaluation', rem: 'Remédiation', jus: 'Justification pédagogique', obs: 'Observations', sig: 'Signature de l\'enseignant', visa: 'Visa du responsable ou de l\'inspecteur' },
  ar: { t: 'المذكرة اليومية للدعم', s: 'الحصة', id: 'التعريف', et: 'مدرسة ELHOUAOUES · المديرية الإقليمية بوزان · السنة الدراسية 2026-2027', ens: 'الأستاذ', gr: 'الفوج', niv: 'المستوى', disc: 'المادة', num: 'رقم الحصة', date: 'التاريخ', cre: 'الحصة الرسمية', duree: 'المدة', dom: 'المجال', comp: 'الكفايات', obj: 'الأهداف', pre: 'المكتسبات السابقة', dif: 'الصعوبات المستهدفة', der: 'سير الحصة', et2: 'المرحلة والمدة', aens: 'أنشطة الأستاذ', aapp: 'أنشطة المتعلمين', mod: 'صيغ العمل', sup: 'الوسائل', diff: 'التفييء', ev: 'التقويم', rem: 'المعالجة', jus: 'التعليل البيداغوجي', obs: 'ملاحظات', sig: 'توقيع الأستاذ', visa: 'تأشيرة المسؤول أو المفتش' } };
function cahier(S) {
  const r = S.rtl, z = r ? 17 : 19, L = RUB[r ? 'ar' : 'fr'], F = S.fill, k = [], a = larg([.2, .8]), g = larg([1, 1, 1, 1]);
  const lab = (t, w, o = {}) => cell(t, w, { bold: true, size: z, fill: F, rtl: r, ...o });
  k.push(p(L.et, { size: 18, rtl: r, align: AlignmentType.CENTER }), p(`${L.t} · ${L.s} ${S.numero} : ${S.titre}`, { size: 28, bold: true, rtl: r, align: AlignmentType.CENTER, before: 40, after: 80, color: S.color }));
  const deux = ps => ps.map(q => q.flatMap(([l, v], i) => [lab(l, g[2 * i]), cell(v, g[2 * i + 1], { size: z, rtl: r })]));
  k.push(table(g, deux([[[L.ens, S.enseignant], [L.gr, S.groupe]], [[L.disc, S.discipline], [L.niv, S.niveau]], [[L.num, S.num], [L.date, S.date || '……… / ……… / …………']], [[L.cre, S.creneau], [L.duree, S.duree]]]), { rtl: r }), sp(60));
  const bloc = xs => table(a, xs.map(([l, v]) => [lab(l, a[0]), cell(v, a[1], { size: z, rtl: r })]), { rtl: r });
  k.push(bloc([[L.dom, S.domaine], [L.comp, S.competences], [L.obj, S.objectifs], [L.pre, S.prerequis], [L.dif, S.difficultes]]), h2(L.der, { rtl: r, color: S.color }));
  const c = [.17, .33, .3, .2];
  k.push(grille(c, [[L.et2, L.aens, L.aapp, L.mod + (r ? ' و' + L.sup : ' et supports')], ...S.deroulement], { rtl: r, fill: F, va: VerticalAlign.TOP, cell: { size: r ? 16 : 18 } }), sp(80));
  if (S.coupe) k.push(p('', { saut: true, after: 0 })); k.push(bloc([[L.sup, S.supports], [L.diff, S.differenciation], [L.ev, S.evaluation], [L.rem, S.remediation], [L.jus, S.justification]]), h2(L.obs, { rtl: r, color: S.color }), lignes(r ? 2 : 3), sp(100));
  const m = larg([1, 1]); k.push(table(m, [[lab(L.sig, m[0]), lab(L.visa, m[1])], [cell('', m[0]), cell('', m[1])]], { rtl: r, h: [300, r ? 750 : 900] }));
  return k;
}
async function ecrire(f, kids, pied, titre, marges = {}) {
  const doc = new D.Document({ creator: 'Programme de soutien', title: titre, styles: { default: { document: { run: { font: FONT, size: 21 } } } },
    numbering: { config: [{ reference: 'b', levels: [{ level: 0, format: D.LevelFormat.BULLET, text: '•', alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 340, hanging: 220 } } } }] }] },
    sections: [{ properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 680, bottom: 680, left: 850, right: 850, footer: 340, ...marges } } },
      footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, bidirectional: isAr(pied) || undefined, children: [run(pied + ' · ', { size: 16 }), new TextRun({ children: [PageNumber.CURRENT, '/', PageNumber.TOTAL_PAGES], font: FONT, size: 16, sizeComplexScript: 16 })] })] }) }, children: kids }] });
  const z = await JSZip.loadAsync(await D.Packer.toBuffer(doc)), q = new JSZip();
  for (const n of Object.keys(z.files)) if (!z.files[n].dir) q.file(n, await z.files[n].async('uint8array'), { createFolders: false });
  fs.writeFileSync(f, await q.generateAsync({ type: 'nodebuffer', compression: 'DEFLATE' }));
}
module.exports = { RUB, D, W, NOB, bd, none, run, p, li, cell, table, larg, grille, sp, lignes, h1, h2, cahier, ecrire, AlignmentType, VerticalAlign, isAr };
