/* Cahier journal daté et complet. node cahier-journal.js fm|ar <sortie.docx> [index.json]
 * L'ordre est celui des créneaux officiels ; la numérotation est propre à chaque groupe. */
const fs = require('fs'), L = require('./modeles/lib-docx'), EV = require('./modeles/evaluations'), { construire } = require('./calendrier');
const MOIS = { fr: ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre'], ar: ['يناير', 'فبراير', 'مارس', 'أبريل', 'ماي', 'يونيو', 'يوليوز', 'غشت', 'شتنبر', 'أكتوبر', 'نونبر', 'دجنبر'] };
const JOUR = { fr: ['Dimanche', 'Lundi', 'Mardi', 'Mercredi', 'Jeudi', 'Vendredi', 'Samedi'], ar: ['الأحد', 'الاثنين', 'الثلاثاء', 'الأربعاء', 'الخميس', 'الجمعة', 'السبت'] };
const C = { fr: require('./contenus/fr-seances'), ma: require('./contenus/ma-seances'), ar: require('./contenus/ar-seances') };
const [, , prof, out, idx] = process.argv, r = prof === 'ar', l = r ? 'ar' : 'fr';
const dateT = (iso, j) => { const [a, m, d] = iso.split('-').map(Number); return `${JOUR[l][j]} ${d === 1 && !r ? '1er' : d} ${MOIS[l][m - 1]} ${a}`; };
function fiche(s) {
  const Z = C[s.disc][s.numero - 1], S = s.phase === 'tests' ? EV.cahierTest(s.code, s.disc, s.numero) : Z.bilan ? EV.cahierBilan(s.disc, Z) : require(s.disc === 'ma' ? './modeles/maths-docs' : './modeles/langue-docs').cahier(s.disc, Z);
  S.titre = S.titre[0].toUpperCase() + S.titre.slice(1); return { ...S, date: dateT(s.date, s.jour), creneau: r ? `${JOUR.ar[s.jour]} ${s.debut}-${s.fin}، أسبوع ${s.semaine === 'A' ? 'أ' : 'ب'}` : `${JOUR.fr[s.jour]} ${s.debut}-${s.fin}, semaine ${s.semaine}`, groupe: r ? `الفوج ${s.groupe}` : `Groupe ${s.groupe}` };
}
(async () => {
  const SE = construire().seances.filter(s => s.prof === prof), F = SE.map(fiche), { p, grille, h1, AlignmentType: A } = L, o = { rtl: r, align: A.CENTER }, k = [];
  k.push(p(r ? 'مدرسة ELHOUAOUES · المديرية الإقليمية بوزان' : 'École ELHOUAOUES · Direction provinciale d\'Ouezzane', { ...o, size: 24, before: 2600, after: 500 }), p(r ? 'المذكرة اليومية للدعم' : 'Cahier journal du soutien', { ...o, size: 56, bold: true, after: 200 }), p(r ? 'اللغة العربية' : 'Français et mathématiques', { ...o, size: 34, after: 200 }), p(r ? 'السنة الدراسية 2026-2027' : 'Année scolaire 2026-2027', { ...o, size: 26, after: 700 }),
    p(`${r ? 'الأستاذ' : 'Enseignant'} : ${F[0].enseignant}`, { ...o, size: 28, bold: true, after: 200 }), p(r ? `الفوجان 1 و2 · ${F.length} حصة، مدة كل حصة 90 دقيقة` : `Groupes 1 et 2 · ${F.length} séances de 90 minutes`, { ...o, size: 24, after: 200 }), p(r ? `من ${F[0].date} إلى ${F.at(-1).date}` : `Du ${F[0].date.toLowerCase()} au ${F.at(-1).date.toLowerCase()}`, { ...o, size: 24 }));
  const H = r ? ['ص', 'التاريخ', 'الحصة', 'الأسبوع', 'الفوج', 'الرقم', 'الموضوع'] : ['Page', 'Date', 'Horaire', 'Sem.', 'Gr.', 'N°', 'Séance'];
  const NP = +process.env.PAGES_SOMMAIRE || (r ? 3 : 2);
  k.push(p([L.run(r ? 'فهرس الحصص' : 'Sommaire des séances', { size: 28, bold: true, rtl: r })], { rtl: r, saut: true, after: 100 }), grille(r ? [.6, 1.8, 1.3, .9, .8, .9, 3.6] : [.6, 1.9, 1.2, .7, .5, .9, 4], [H, ...SE.map((s, i) => [String(2 + NP + 2 * i), dateT(s.date, s.jour).replace(/ 20\d\d/, ''), `${s.debut}-${s.fin}`, r ? (s.semaine === 'A' ? 'أ' : 'ب') : s.semaine, String(s.groupe), s.code, F[i].titre])], { rtl: r, center: [0, 2, 3, 4, 5], cell: { size: r ? 16 : 17, pad: 15 } }));
  F.forEach(S => { const c = L.cahier(S); k.push(new L.D.Paragraph({ pageBreakBefore: true, spacing: { before: 0, after: 0, line: 20, lineRule: 'exact' }, children: [] }), ...c); });
  await L.ecrire(out, k, r ? 'المذكرة اليومية للدعم' : 'Cahier journal du soutien', r ? 'المذكرة اليومية' : 'Cahier journal');
  if (idx) fs.writeFileSync(idx, JSON.stringify(SE.map((s, i) => ({ ...s, titre: F[i].titre })))); console.log(prof, F.length);
})();
