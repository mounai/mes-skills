/* Calendrier du soutien : créneaux officiels, alternance A/B, numérotation propre à chaque groupe.
 * Semaine = du dimanche au samedi. Une semaine sans aucun créneau (vacances) ne compte pas dans l'alternance.
 * Usage : const {construire}=require('./calendrier'); construire() → liste de séances datées. */
const REGLES = {
  debutTests: '2026-12-28', debutProgramme: '2027-01-10', fin: '2027-06-24', semaineA: '2026-12-27',
  vacances: [['2027-01-24', '2027-01-31'], ['2027-03-21', '2027-03-28'], ['2027-05-09', '2027-05-16']],
  feries: { '2027-01-11': "Manifeste de l'Indépendance", '2027-01-14': 'Nouvel an amazigh', '2027-05-01': 'Fête du Travail',
    '2027-03-09': 'Aïd al-Fitr (à confirmer)', '2027-03-10': 'Aïd al-Fitr (à confirmer)', '2027-03-11': 'Aïd al-Fitr (à confirmer)',
    '2027-05-17': 'Aïd al-Adha (à confirmer)', '2027-05-18': 'Aïd al-Adha (à confirmer)' },
  // Semaine A = répartition initiale. fm = enseignant de français et maths, ar = enseignant d'arabe ; g = groupe reçu.
  creneaux: [
    { jour: 0, debut: '09:00', fin: '10:30', fm: { d: 'fr', g: 2 }, ar: { g: 1 } },
    { jour: 0, debut: '10:45', fin: '12:15', fm: { d: 'fr', g: 1 }, ar: { g: 2 } },
    { jour: 1, debut: '13:00', fin: '14:30', fm: { d: 'fr', g: 1 }, ar: { g: 2 } },
    { jour: 4, debut: '13:00', fin: '14:30', fm: { d: 'ma', g: 2 }, ar: { g: 1 } },
    { jour: 6, debut: '13:00', fin: '14:30', fm: { d: 'ma', g: 1 }, ar: { g: 2 } } ]
};
const J = 864e5, d = s => new Date(s + 'T00:00:00Z'), iso = x => x.toISOString().slice(0, 10);
function construire(R = REGLES) {
  const vac = s => R.vacances.some(([a, b]) => s >= a && s <= b), out = [], n = {}, sautees = [];
  let rang = -1;
  for (let w = d(R.semaineA); iso(w) <= R.fin; w = new Date(+w + 7 * J)) {
    const jours = R.creneaux.map(c => iso(new Date(+w + c.jour * J)));
    if (jours.every(vac)) continue;
    rang++;
    const sem = rang % 2 ? 'B' : 'A';
    R.creneaux.forEach((c, i) => {
      const date = jours[i];
      if (date < R.debutTests || date > R.fin) return;
      const motif = vac(date) ? 'Vacances' : R.feries[date];
      for (const [prof, x] of [['fm', c.fm], ['ar', { d: 'ar', ...c.ar }]]) {
        const g = sem === 'A' ? x.g : 3 - x.g, base = { date, jour: c.jour, debut: c.debut, fin: c.fin, semaine: sem, prof, groupe: g, disc: x.d };
        if (motif) { sautees.push({ ...base, motif }); continue; }
        const phase = date < R.debutProgramme ? 'tests' : 'programme', k = `${phase}-${g}-${x.d}`;
        n[k] = (n[k] || 0) + 1;
        out.push({ ...base, phase, numero: n[k], code: `${x.d.toUpperCase()}${phase === 'tests' ? 'T' : ''}${String(n[k]).padStart(2, '0')}` });
      }
    });
  }
  return { seances: out, sautees };
}
module.exports = { REGLES, construire };
if (require.main === module) {
  const { seances, sautees } = construire(), t = {};
  seances.forEach(s => { const k = `${s.phase} G${s.groupe} ${s.disc}`; t[k] = (t[k] || 0) + 1; });
  if (process.argv[2] === '--json') console.log(JSON.stringify({ seances, sautees })); else console.table(t);
}
