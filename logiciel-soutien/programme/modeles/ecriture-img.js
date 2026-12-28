/* Bandes d'écriture en image : lignes, modèle, modèle en pointillé, point de départ. */
const sharp = require('sharp'), { tracer, mot } = require('../contenus/lettres');
const COUL = { base: '#2F6F9F', aide: '#B9C4CE' };
/* items : [{ t, x, style }] style = plein | gris | point ; largeur en unités (1 = hauteur d'une minuscule) */
async function bande({ items = [], larg = 24, u = 60, ar = false, haut = ar ? 2.75 : 2.2, bas = ar ? 1.55 : 1.2 }) {
  const W = larg * u, H = (haut + bas) * u, y0 = haut * u; let s = '';
  for (const [h, c, e, dash] of ar ? [[0, COUL.base, 3, '']] : [[2, COUL.aide, 1.5, '6 6'], [1, COUL.aide, 1.5, '6 6'], [0, COUL.base, 3, ''], [-1, COUL.aide, 1.5, '6 6']]) s += `<line x1="0" x2="${W}" y1="${y0 - h * u}" y2="${y0 - h * u}" stroke="${c}" stroke-width="${e}" stroke-dasharray="${dash}"/>`;
  for (const { t, x, style } of items) { const col = style === 'plein' ? '#1F2933' : style === 'gris' ? '#B8BEC5' : '#8A929B', e = u * (ar ? .13 : .12), q = (t.traits ? t : null);
    for (const r of q.traits) { if (r.point) s += `<circle cx="${(x + r.point[0]) * u}" cy="${y0 - r.point[1] * u}" r="${u * .1}" fill="${col}"/>`; else s += `<polyline points="${r.pts.map(p => `${((x + p[0]) * u).toFixed(1)},${(y0 - p[1] * u).toFixed(1)}`).join(' ')}" fill="none" stroke="${col}" stroke-width="${style === 'point' ? e * .7 : e}" stroke-linecap="round" stroke-linejoin="round" ${style === 'point' ? `stroke-dasharray="1 ${u * .16}"` : ''}/>`; }
    if (style !== 'plein') { const p = q.traits.find(r => r.pts)?.pts[0]; if (p) s += `<circle cx="${(x + p[0]) * u}" cy="${y0 - p[1] * u}" r="${u * .1}" fill="#2E7D4F"/>`; } }
  const b = await sharp(Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}"><rect width="100%" height="100%" fill="#fff"/>${s}</svg>`)).png({ palette: true, colours: 16 }).toBuffer();
  return { data: b, r: H / W };
}
/* modèle plein, puis tracés de plus en plus légers, puis lignes libres */
function lettre(l, ar, larg) { const t = tracer(l), pas = t.larg + (ar ? 1 : .9), it = []; for (let i = 0; i < 6 && .4 + (i + 1) * pas < larg; i++) it.push({ t, x: ar ? larg - .4 - t.larg - i * pas : .4 + i * pas, style: i === 0 ? 'plein' : i < 3 ? 'gris' : 'point' }); return bande({ items: it, larg, ar }); }
function texte(tx, larg, styles = ['plein', 'point']) { const t = mot(tx), it = []; let x = .4; for (const s of styles) { if (x + t.larg > larg) break; it.push({ t, x, style: s }); x += t.larg + 1; } return bande({ items: it, larg }); }
module.exports = { bande, lettre, texte };
