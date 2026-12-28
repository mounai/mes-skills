/* Calculs vérifiés à la main sur un petit groupe fictif : node tests/calculs.js */
const A = require('assert'), path = require('path'), N = f => require(path.join('..', 'noyau', f)); const REF = N('referentiel.js'), C = N('calculs.js');
const items = REF.items('ma').map(i => ({ k: i.k, max: i.max, c: i.c, n: i.n })), ev = (id, type, date, f) => ({ id, type, date, disc: 'ma', groupe: 1, titre: type, items, notes: { a: f[0] === null ? { p: 0 } : { p: 1, v: Object.fromEntries(items.map(i => [i.k, i.max * f[0]])) }, b: { p: 1, v: Object.fromEntries(items.map(i => [i.k, i.max * f[1]])) } } });
const db = { eleves: { a: { id: 'a', groupe: 1, num: 1, latin: 'A', ar: 'أ', actif: true }, b: { id: 'b', groupe: 1, num: 2, latin: 'B', ar: 'ب', actif: true } }, evaluations: {}, presences: { s1: { id: 's1', date: '2027-01-10', disc: 'ma', groupe: 1, v: { a: 'P', b: 'A' } }, s2: { id: 's2', date: '2027-01-17', disc: 'ma', groupe: 1, v: { a: 'R', b: 'P' } } }, seances: {}, remediations: {}, rapports: {}, enseignants: {}, reglages: {} };
db.evaluations.t = ev('t', 'test', '2026-12-31', [.5, .25]); db.evaluations.i = ev('i', 'intermediaire', '2027-04-10', [.75, .25]);
A.equal(C.synthese(db, db.evaluations.t).moyenne, 37.5); A.equal(C.initial(db, 'a', 'ma').taux, 50); A.equal(C.actuel(db, 'a', 'ma').global, 75);
A.equal(C.progres(db, 'a', 'ma').ecart, 25); A.equal(C.progres(db, 'a', 'ma').sens, 'progression'); A.equal(C.progres(db, 'b', 'ma').sens, 'stagnation');
A.equal(C.persistantes(db, 'b', 'ma').comp.length, 10); A.equal(C.persistantes(db, 'a', 'ma').comp.length, 0);
A.equal(C.presence(db, { eleve: 'b' }).taux, 50); A.equal(C.presence(db, { eleve: 'a' }).taux, 100); A.equal(C.presence(db, { groupe: 1 }).taux, 75);
db.evaluations.i = ev('i', 'intermediaire', '2027-04-10', [null, .1]); A.equal(C.arr(C.synthese(db, db.evaluations.i).moyenne), 10, 'un absent ne compte pas zéro'); A.equal(C.progres(db, 'b', 'ma').sens, 'régression'); A.equal(C.progres(db, 'a', 'ma').ecart, null);
delete db.evaluations.t.notes.b.v[items[0].k]; A.equal(C.lire(db.evaluations.t, 'b').taux, null, 'une saisie incomplète ne donne pas de taux');
A.deepEqual([79.4, 80, 50, 49.4].map(x => C.niveau(x)), ['E', 'A', 'E', 'N'], 'seuils'); console.log('Calculs vérifiés');
