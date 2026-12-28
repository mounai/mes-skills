/* Tous les calculs du logiciel. Aucune valeur estimée : une donnée absente donne null, jamais 0. */
(function (R, REF) {
  const vals = o => Object.values(o || {}).filter(x => x && !x.sup), arr = x => x === null || x === undefined ? null : Math.round(x), moy = l => { l = l.filter(x => x !== null && x !== undefined); return l.length ? l.reduce((a, b) => a + b) / l.length : null; };
  const niveau = (t, S = REF.SEUILS) => t === null || t === undefined ? null : arr(t) >= S.acquis ? 'A' : arr(t) >= S.encours ? 'E' : 'N';
  const NIV = { A: 'Acquis', E: 'En cours', N: 'Non acquis' }, NIVAR = { A: 'مكتسب', E: 'في طور الاكتساب', N: 'غير مكتسب' };
  const present = (ev, id) => ev.notes?.[id]?.p === 1;
  /* points d'un élève : { pts, max, saisis, complet, comp: { c: { pts, max, taux } } } */
  function lire(ev, id) {
    const n = ev.notes?.[id]; if (!n || n.p !== 1) return null;
    const r = { pts: 0, max: 0, saisis: 0, complet: true, comp: {} };
    for (const it of ev.items) { const v = n.v?.[it.k], c = r.comp[it.c] ||= { pts: 0, max: 0, plein: true }; if (v === null || v === undefined || v === '') { r.complet = false; c.plein = false; continue; } r.saisis++; r.pts += +v; r.max += it.max; c.pts += +v; c.max += it.max; }
    for (const c of Object.values(r.comp)) c.taux = c.plein && c.max ? 100 * c.pts / c.max : null;
    r.taux = r.complet && r.max ? 100 * r.pts / r.max : null; return r;
  }
  const evals = (db, f = {}) => vals(db.evaluations).filter(e => (!f.disc || e.disc === f.disc) && (!f.groupe || +e.groupe === +f.groupe) && (!f.type || e.type === f.type) && (!f.au || e.date <= f.au) && (!f.du || e.date >= f.du) && (!f.bilan || REF.TYPES[e.type].bilan)).sort((a, b) => a.date.localeCompare(b.date) || (a.cree || 0) - (b.cree || 0));
  /* niveau d'un élève par compétence : dernier test ou bilan, remplacé par les évaluations plus récentes dès qu'elles totalisent au moins 4 points */
  function actuel(db, id, disc, au) {
    const es = evals(db, { disc, au }).filter(e => present(e, id)), out = {};
    REF.comps(disc).forEach((_, c) => {
      let base = null, pts = 0, max = 0, date = null, ds = null;
      for (const e of es) { const r = lire(e, id).comp[c]; if (!r || r.taux === null) continue; if (REF.TYPES[e.type].bilan) { base = r.taux; pts = max = 0; date = e.date; ds = null; } else { pts += r.pts; max += r.max; ds = e.date; } }
      out[c] = max >= 4 ? { taux: 100 * pts / max, date: ds, source: 'formatives' } : base === null ? null : { taux: base, date, source: 'bilan' };
    });
    const l = Object.values(out).filter(Boolean).map(x => x.taux); return { comp: out, global: moy(l), nb: l.length };
  }
  const initial = (db, id, disc) => { const e = evals(db, { disc, type: 'test' }).find(e => present(e, id)); return e ? { ev: e, ...lire(e, id) } : null; };
  const dernierBilan = (db, id, disc, type) => { const e = evals(db, { disc, bilan: 1 }).filter(e => present(e, id) && (!type || e.type === type) && lire(e, id).taux !== null).at(-1); return e ? { ev: e, ...lire(e, id) } : null; };
  const tendance = (d, S = REF.SEUILS) => d === null ? null : arr(d) >= S.ecart ? 'progression' : arr(d) <= -S.ecart ? 'régression' : 'stagnation';
  function progres(db, id, disc) { const a = initial(db, id, disc), b = dernierBilan(db, id, disc); if (!a || a.taux === null || !b || b.ev.id === a.ev.id) return { avant: a?.taux ?? null, apres: null, ecart: null, sens: null }; const ecart = arr(b.taux) - arr(a.taux); return { avant: a.taux, apres: b.taux, ecart, sens: tendance(ecart), ev: b.ev }; }
  const serie = (db, id, disc) => evals(db, { disc }).filter(e => present(e, id)).map(e => ({ ev: e, taux: lire(e, id).taux })).filter(x => x.taux !== null);
  /* difficulté persistante : compétence non acquise dans les deux dernières évaluations qui la contiennent, ou même code d'erreur relevé dans deux évaluations */
  function persistantes(db, id, disc) {
    const es = evals(db, { disc }).filter(e => present(e, id)), out = { comp: [], codes: [] };
    REF.comps(disc).forEach((_, c) => { const t = es.map(e => lire(e, id).comp[c]?.taux).filter(x => x !== null && x !== undefined); if (t.length >= 2 && t.slice(-2).every(x => niveau(x) === 'N')) out.comp.push(c); });
    const n = {}; es.forEach(e => new Set(e.notes[id].codes || []).forEach(k => n[k] = (n[k] || 0) + 1)); out.codes = Object.keys(n).filter(k => n[k] >= 2); return out;
  }
  const eleves = (db, g) => vals(db.eleves).filter(e => e.actif !== false && (!g || +e.groupe === +g)).sort((a, b) => a.groupe - b.groupe || a.num - b.num);
  /* synthèse d'une évaluation pour un groupe */
  function synthese(db, ev) {
    const ins = Object.keys(ev.notes || {}).length ? eleves(db, ev.groupe).concat(vals(db.eleves).filter(e => (e.actif === false || +e.groupe !== +ev.groupe) && ev.notes[e.id]?.p)) : eleves(db, ev.groupe), pr = ins.filter(e => present(ev, e.id)), ab = ins.filter(e => ev.notes?.[e.id]?.p === 0), R_ = pr.map(e => ({ e, r: lire(ev, e.id) })), cs = [...new Set(ev.items.map(i => i.c))].sort((a, b) => a - b);
    const comp = cs.map(c => { const l = R_.map(x => ({ e: x.e, t: x.r.comp[c].taux })).filter(x => x.t !== null), de = k => l.filter(x => niveau(x.t) === k).map(x => x.e); return { c, moyenne: moy(l.map(x => x.t)), n: l.length, A: de('A'), E: de('E'), N: de('N') }; });
    const tt = R_.filter(x => x.r.taux !== null), codes = {}; pr.forEach(e => new Set(ev.notes[e.id].codes || []).forEach(k => (codes[k] ||= []).push(e)));
    return { inscrits: ins.length, presents: pr.length, absents: ab, nonSaisis: ins.filter(e => ev.notes?.[e.id]?.p !== 1 && ev.notes?.[e.id]?.p !== 0), incomplets: R_.filter(x => !x.r.complet).map(x => x.e), resultats: R_, moyenne: moy(tt.map(x => x.r.taux)), min: tt.length ? Math.min(...tt.map(x => x.r.taux)) : null, max: tt.length ? Math.max(...tt.map(x => x.r.taux)) : null, repart: { A: tt.filter(x => niveau(x.r.taux) === 'A').length, E: tt.filter(x => niveau(x.r.taux) === 'E').length, N: tt.filter(x => niveau(x.r.taux) === 'N').length }, n: tt.length, comp, codes: Object.entries(codes).map(([k, l]) => ({ k, l })).sort((a, b) => b.l.length - a.l.length) };
  }
  /* présences : P présent, R retard (compté présent), A absent, J absence justifiée */
  function presence(db, f = {}) { let p = 0, a = 0, j = 0, r = 0; for (const s of vals(db.presences)) { if ((f.groupe && +s.groupe !== +f.groupe) || (f.disc && s.disc !== f.disc) || (f.du && s.date < f.du) || (f.au && s.date > f.au)) continue; for (const [id, v] of Object.entries(s.v || {})) { if (f.eleve && id !== f.eleve) continue; if (v === 'P') p++; else if (v === 'R') { p++; r++; } else if (v === 'A') a++; else if (v === 'J') { a++; j++; } } } const n = p + a; return { n, presents: p, absents: a, justifiees: j, retards: r, taux: n ? 100 * p / n : null, tauxAbs: n ? 100 * a / n : null }; }
  function avancement(db, cal, f = {}, auj) { const l = cal.filter(s => (!f.disc || s.disc === f.disc) && (!f.groupe || s.groupe === +f.groupe) && (!f.prof || s.prof === f.prof)); const st = s => db.seances?.[s.cle]?.statut; const fait = l.filter(s => st(s) === 'faite').length, prevu = l.filter(s => s.date <= auj).length; return { total: l.length, faites: fait, prevues: prevu, nonTenues: l.filter(s => st(s) === 'non tenue').length, taux: l.length ? 100 * fait / l.length : null, retard: Math.max(0, prevu - fait - l.filter(s => st(s) === 'non tenue').length) }; }
  /* objectif d'une séance : atteint quand au moins 80 % des élèves évalués réussissent tout le billet de sortie */
  function objectifs(db, cal, f = {}) { const l = cal.filter(s => s.phase === 'programme' && !s.bilan && (!f.disc || s.disc === f.disc) && (!f.groupe || s.groupe === +f.groupe)); let ok = 0, ko = 0; const detail = l.map(s => { const e = vals(db.evaluations).find(e => e.type === 'billet' && e.cle === s.cle); let t = null; if (e) { const r = Object.keys(e.notes || {}).map(id => lire(e, id)).filter(x => x && x.taux !== null); if (r.length) t = 100 * r.filter(x => x.taux === 100).length / r.length; } const at = t === null ? null : arr(t) >= REF.SEUILS.objectif; if (at) ok++; else if (at === false) ko++; return { s, taux: t, atteint: at }; }); return { total: l.length, atteints: ok, nonAtteints: ko, restants: l.length - ok - ko, detail }; }
  /* groupes de besoins : « avec aide », « commun », « défi » d'après le niveau actuel moyen des compétences demandées */
  function besoins(db, g, disc, cs, au) { const o = { aide: [], commun: [], defi: [], inconnu: [] }; for (const e of eleves(db, g)) { const a = actuel(db, e.id, disc, au), t = moy((cs?.length ? cs : Object.keys(a.comp)).map(c => a.comp[c]?.taux ?? null)), n = niveau(t); (n === 'N' ? o.aide : n === 'E' ? o.commun : n === 'A' ? o.defi : o.inconnu).push(e); } return o; }
  Object.assign(R, { vals, arr, moy, niveau, NIV, NIVAR, lire, evals, actuel, initial, dernierBilan, progres, tendance, serie, persistantes, eleves, synthese, presence, avancement, objectifs, besoins, present });
})(typeof module === 'object' ? module.exports : (window.CALC = {}), typeof module === 'object' ? require('./referentiel') : window.REF);
