/* Préparation et contrôle des demandes à l'IA. Aucun nom, école, enseignant ni date de naissance n'est transmis. */
(function (R, REF, C, RAP) {
  /* renvoie { charge, cles } : charge = données chiffrées avec « Élève 1 »…, cles = correspondance gardée sur l'ordinateur */
  function charge(db, ev) {
    const S = C.synthese(db, ev), d = ev.disc, ids = S.resultats.map(x => x.e); for (let i = ids.length - 1; i > 0; i--) { const j = (typeof crypto !== 'undefined' && crypto.getRandomValues ? crypto.getRandomValues(new Uint32Array(1))[0] : Math.floor(Math.random() * 1e9)) % (i + 1); [ids[i], ids[j]] = [ids[j], ids[i]]; }
    const cles = {}, inv = {}; ids.forEach((e, i) => { cles['Élève ' + (i + 1)] = e.id; inv[e.id] = 'Élève ' + (i + 1); }); const N = c => REF.comps(d)[c], pr = RAP.progression(db, d, ev.groupe, ev);
    return { cles, charge: { discipline: REF.DISC[d].nom, niveau: 'groupe mixte, référence 5AEP', evaluation: REF.TYPES[ev.type].nature, effectifs: { inscrits: S.inscrits, presents: S.presents, absents: S.absents.length }, seuils: { acquis: REF.SEUILS.acquis, en_cours: REF.SEUILS.encours }, moyenne: C.arr(S.moyenne), repartition: { acquis: S.repart.A, en_cours: S.repart.E, non_acquis: S.repart.N },
      competences: S.comp.map(c => ({ nom: N(c.c), taux: C.arr(c.moyenne), acquis: c.A.length, en_cours: c.E.length, non_acquis: c.N.length })), erreurs: S.codes.map(c => ({ erreur: RAP.err(d, c.k)[0].fr, eleves: c.l.map(e => inv[e.id]).filter(Boolean) })),
      eleves: ids.map(e => { const r = S.resultats.find(x => x.e.id === e.id).r; return { eleve: inv[e.id], taux: C.arr(r.taux), non_acquis: S.comp.filter(c => C.niveau(r.comp[c.c].taux) === 'N').map(c => N(c.c)) }; }), progression: pr ? { compares: pr.l.length, ecart_moyen: pr.m, en_progression: pr.q1, en_stagnation: pr.q2, en_regression: pr.q3 } : null } };
  }
  const CHAMPS = ['analyse', 'difficultes', 'recommandations', 'remediation', 'conclusion'];
  const instructions = mode => `Tu aides un enseignant du primaire marocain à rédiger l'analyse d'une évaluation de soutien. Règles : 1) utilise uniquement les données fournies ; 2) n'invente aucun chiffre, aucun progrès, aucune cause ; si une donnée manque, écris qu'elle manque ; 3) ne calcule rien, cite seulement les nombres fournis ; 4) désigne les élèves uniquement par « Élève n » ; 5) phrases courtes et simples, ton respectueux ; 6) propose des activités concrètes réalisables en 10 à 20 minutes. ${mode === 'fr' ? 'Écris en français.' : mode === 'ar' ? 'Écris en arabe standard, en gardant « Élève n » tel quel.' : 'Écris chaque champ en français, puis la même chose en arabe standard dans le champ correspondant.'}`;
  const schema = mode => { const t = { type: 'array', items: { type: 'string' } }, p = {}; for (const c of CHAMPS) { if (mode !== 'ar') p[c + '_fr'] = t; if (mode !== 'fr') p[c + '_ar'] = t; } return { type: 'object', properties: p, required: Object.keys(p), additionalProperties: false }; };
  const requete = (ch, mode, modele, max) => ({ model: modele, store: false, instructions: instructions(mode), input: JSON.stringify(ch), max_output_tokens: max, text: { format: { type: 'json_schema', name: 'analyse_pedagogique', strict: true, schema: schema(mode) } } });
  /* estimation prudente : un jeton pour trois caractères envoyés, et la totalité de la réponse autorisée */
  const cout = (q, prix) => { const e = Math.ceil((q.instructions.length + q.input.length + JSON.stringify(q.text).length) / 3), s = q.max_output_tokens; return { entree: e, sortie: s, usd: (e * prix.entree + s * prix.sortie) / 1e6 }; };
  /* contrôle : tout nombre écrit par l'IA doit exister dans les données transmises, tout élève cité aussi */
  function controler(rep, ch, cles) {
    const chif = s => (s.replace(/[٠-٩]/g, x => '٠١٢٣٤٥٦٧٨٩'.indexOf(x)).match(/\d+(?:[.,]\d+)?/g) || []).map(x => x.replace(',', '.')), permis = new Set(chif(JSON.stringify(ch)).concat(['10', '15', '20'])), alertes = [];
    for (const [k, l] of Object.entries(rep)) for (const s of l) { for (const m of s.match(/Élève \d+/g) || []) if (!cles[m]) alertes.push({ k, s, motif: `${m} n'existe pas` }); for (const x of chif(s.replace(/Élève \d+/g, ''))) if (!permis.has(x)) alertes.push({ k, s, motif: `nombre ${x} absent des données` }); }
    return alertes;
  }
  const reintegrer = (rep, cles, db, d) => Object.fromEntries(Object.entries(rep).map(([k, l]) => [k, l.map(s => s.replace(/Élève (\d+)/g, m => { const e = cles[m] && db.eleves[cles[m]]; return e ? RAP.nom(e, d) : m; }))]));
  /* dernier rempart : la demande ne doit contenir aucun nom connu */
  function fuite(q, db) { const t = JSON.stringify(q).toLowerCase(), l = []; for (const e of C.vals(db.eleves)) for (const n of [e.latin, e.ar]) if (n && t.includes(n.toLowerCase())) l.push(n); for (const e of C.vals(db.enseignants)) for (const n of [e.nom, e.nomAr]) if (n && t.includes(n.toLowerCase())) l.push(n); if (db.reglages.ecole && t.includes(db.reglages.ecole.toLowerCase())) l.push(db.reglages.ecole); return l; }
  Object.assign(R, { charge, requete, cout, controler, reintegrer, fuite, CHAMPS });
})(typeof module === 'object' ? module.exports : (window.IA = {}), typeof module === 'object' ? require('./referentiel') : window.REF, typeof module === 'object' ? require('./calculs') : window.CALC, typeof module === 'object' ? require('./rapports') : window.RAP);
