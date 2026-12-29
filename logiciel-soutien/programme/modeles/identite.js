/* Identité visuelle commune, en noir et blanc : pastilles, pictogrammes, bulles. Images PNG nettes, prêtes pour Word et PowerPoint. */
const fs = require('fs'), path = require('path'), sharp = require('sharp');
const dir = path.dirname(require.resolve('lucide-static/package.json')) + '/icons/', memo = {};
const png = (svg, px) => sharp(Buffer.from(svg), { density: 300 }).resize(px).png({ compressionLevel: 9 }).toBuffer();
/* pictogramme Lucide (licence ISC) : trait noir, ou blanc sur rond noir si plein */
async function picto(nom, plein = false, px = 160) {
  const k = nom + plein + px; if (memo[k]) return memo[k]; const c = fs.readFileSync(dir + nom + '.svg', 'utf8').replace(/<!--[\s\S]*?-->/, '').replace(/^[\s\S]*?<svg[\s\S]*?>/, '').replace('</svg>', '');
  return memo[k] = await png(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="240" height="240">${plein ? '<circle cx="12" cy="12" r="12" fill="#000"/>' : ''}<g ${plein ? 'transform="translate(5.2 5.2) scale(.567)"' : ''} fill="none" stroke="${plein ? '#fff' : '#000'}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">${c}</g></svg>`, px);
}
/* pastille : numéro blanc sur rond noir, ou noir sur rond blanc */
async function pastille(n, vide = false, px = 160) { const k = 'p' + n + vide + px; return memo[k] ||= await png(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="240" height="240"><circle cx="50" cy="50" r="${vide ? 45 : 49}" fill="${vide ? '#fff' : '#000'}" stroke="#000" stroke-width="${vide ? 7 : 0}"/><text x="50" y="${String(n).length > 1 ? 67 : 70}" font-family="Arial, Liberation Sans" font-weight="bold" font-size="${String(n).length > 1 ? 48 : 58}" text-anchor="middle" fill="${vide ? '#000' : '#fff'}">${n}</text></svg>`, px); }
module.exports = { picto, pastille, png };
