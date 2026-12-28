/* Aperçu : node essai-docs.js fr|ar|ma <n> <dossier> [noms.json] */
const fs = require('fs'), L = require('./lib-docx'); const [, , d, n, out, nj] = process.argv, G = require(d === 'ma' ? './maths-docs' : './langue-docs'), Z = require(`../contenus/${d}-seances`)[n - 1], C = d.toUpperCase() + ' ' + String(n).padStart(2, '0'), noms = nj ? JSON.parse(fs.readFileSync(nj)) : {};
(async () => { const S = { ...G.cahier(d, Z), groupe: '…', creneau: '…' }; await L.ecrire(`${out}/${C}.docx`, [...L.cahier(S), ...await G.fiches(d, Z, noms)], C, Z.t); })();
