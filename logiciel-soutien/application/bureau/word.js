/* Exports Word : cahier journal et rapports, avec la même mise en page que les documents livrés. */
const L = require('./lib-docx'), { p, li, h1, h2, grille, table, larg, cell, lignes, sp, D } = L;
const saut = () => new D.Paragraph({ pageBreakBefore: true, spacing: { before: 0, after: 0, line: 20, lineRule: 'exact' }, children: [] });
const cahier = l => l.flatMap((S, i) => [...(i ? [saut()] : []), ...L.cahier(S)]);
function rapport(R) {
  const m = R.mode, ar = m === 'ar', bi = m === 'bi', o = { rtl: ar }, X = (t, f) => bi ? (t.fr === t.ar ? [f(t.fr, false)] : [f(t.fr, false), f(t.ar, true)]) : [f(ar ? t.ar : t.fr, ar)], lig = t => bi && t.fr !== t.ar ? [String(t.fr), String(t.ar)] : String(ar ? t.ar : t.fr), k = [];
  k.push(...X(R.titre, (s, r) => p(s, { size: 32, bold: true, rtl: r, align: L.AlignmentType.CENTER, color: '1F4E66', after: 120 })));
  for (const b of R.blocs) {
    if (b.h) k.push(...X(b.h, (s, r) => h2(s, { rtl: r }))); if (b.p) k.push(...X(b.p, (s, r) => p(s, { rtl: r, after: 80 }))); if (b.l) b.l.forEach(t => k.push(...X(t, (s, r) => li(s, { rtl: r }))));
    if (b.t && b.cle) { const w = larg([1, 2]); k.push(table(w, b.t.map(([a, c]) => [cell(lig(a), w[0], { bold: true, fill: 'E8EEF2', size: 19, ...(ar ? { rtl: true } : {}) }), cell(lig(c), w[1], { size: 19, ...(ar ? { rtl: true } : {}) })]), { rtl: ar }), sp()); }
    else if (b.t) { const n = b.entete.length, f = b.entete.map((_, i) => i === 0 ? 1.7 : n > 3 && b.t.every(r => String(r[i].fr).length < 13) ? .8 : 1.6); k.push(grille(f, [b.entete.map(lig), ...b.t.map(r => r.map(lig))], { rtl: ar || undefined, fill: 'E8EEF2' }), sp()); }
    if (b.vide) k.push(lignes(b.vide), sp(160)); if (b.sig) { const w = larg(b.sig.map(() => 1)); k.push(table(w, [b.sig.map((t, i) => cell(lig(t), w[i], { bold: true, fill: 'E8EEF2', size: 19 })), b.sig.map((_, i) => cell('', w[i]))], { rtl: ar, h: [300, 1100] })); }
  }
  return k;
}
const ecrire = (f, type, d, pied, titre) => L.ecrire(f, type === 'cahier' ? cahier(d) : d.flatMap((r, i) => [...(i ? [saut()] : []), ...rapport(r)]), pied, titre);
module.exports = { ecrire };
