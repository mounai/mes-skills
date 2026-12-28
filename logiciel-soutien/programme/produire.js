/* Production en série. node produire.js pptx|docx fr|ar|ma <sortie> [noms.json] [debut] [fin]
 * noms.json = {"fr":{"1":[…],"2":[…]},"ar":{…}} ; ce fichier contient des noms réels : ne jamais l'enregistrer dans le dépôt. */
const fs = require('fs'), path = require('path'); const [, , quoi, d, out, nj, a = 1, b = 99] = process.argv;
const ES = require(`./contenus/${d}-seances`), EV = require('./modeles/evaluations'), DIR = { fr: 'Français', ar: 'Arabe', ma: 'Mathématiques' };
const net = s => s.replace(/[\u064B-\u0652]/g, '').replace(/[\\/:*?"<>|؟]/g, '').replace(/\s+/g, ' ').trim().replace(/\.+$/, '');
const nom = Z => `${d.toUpperCase()} ${String(Z.n).padStart(2, '0')} - ${net(Z.t)}`;
module.exports = { nom };
if (require.main === module) (async () => {
  fs.mkdirSync(out, { recursive: true }); const N = nj && nj !== '-' ? JSON.parse(fs.readFileSync(nj))[d === 'ar' ? 'ar' : 'fr'] : {};
  for (const Z of ES) { if (Z.n < +a || Z.n > +b) continue; const f = path.join(out, nom(Z));
    if (quoi === 'pptx') { const D = Z.bilan ? await EV.presentation(d, Z.bilan, `${d.toUpperCase()} ${String(Z.n).padStart(2, '0')}`) : d === 'ma' ? await (Z.n === 1 ? null : require('./modeles/maths-pptx').construire(Z)) : await require('./modeles/langue-pptx').construire(d, Z);
      if (D) await D.ecrire(f + '.pptx'); else require('child_process').execFileSync('node', [__dirname + '/modeles/ma01-pptx.js', f + '.pptx']); }
    else if (!Z.bilan) { const G = require(d === 'ma' ? './modeles/maths-docs' : './modeles/langue-docs'), L = require('./modeles/lib-docx'), C = d.toUpperCase() + ' ' + String(Z.n).padStart(2, '0'); let k = await G.fiches(d, Z, N); await L.ecrire(f + '.docx', k, C, Z.t); }
    else continue; console.log(nom(Z)); }
})();
