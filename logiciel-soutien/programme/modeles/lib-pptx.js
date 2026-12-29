/* s2@350_ : apparaît au clic 2, après 350 ms ; m2_ : suit la trajectoire api.traj[nom] = { d (ms), path }.
 * Aides communes aux présentations. Animation par le nom des formes :
 *   c3_xxx : apparaît au clic 3 (fondu) ; w3_xxx : apparaît au clic 3 en se traçant de gauche à droite ;
 *   r3_xxx : comme w3, de droite à gauche ; x3_… : disparaît au clic 3. Une forme peut combiner c1x3_xxx. */
const fs = require('fs'), JSZip = require('jszip'), PptxGen = require('pptxgenjs');
const PALETTE = {
  ma: { dk2: '6B3410', a1: 'C2571A', lt2: 'FDF1E3', a2: '2F6F8F' },
  fr: { dk2: '173F5F', a1: '2F6F9F', lt2: 'EAF2F9', a2: 'C2571A' },
  ar: { dk2: '1D4D33', a1: '2E7D4F', lt2: 'EAF5EE', a2: 'C2571A' }
};
function nouveau(disc, titre, pied, rtl) {
  const c = PALETTE[disc];
  const THEME = { name: 'Soutien ' + disc, headFontFace: 'Arial', bodyFontFace: 'Arial', colors: { dk1: '1F2933', lt1: 'FFFFFF', dk2: c.dk2, lt2: c.lt2, accent1: c.a1, accent2: c.a2, accent3: '2E7D4F', accent4: 'B3261E', accent5: 'F2B441', accent6: '7A8793', hlink: '2F6F9F', folHlink: '6B5B95' } };
  const p = new PptxGen(); p.layout = 'LAYOUT_WIDE'; p.title = titre; p.author = 'GHAZZAZ Abdelmounaim'; p.theme = { headFontFace: 'Arial', bodyFontFace: 'Arial' };
  const S = p.SchemeColor;
  p.defineSlideMaster({ title: 'Couverture', background: { color: S.text2 }, objects: [
    { placeholder: { options: { name: 'title', type: 'title', x: rtl ? 4.13 : .8, y: 1.5, w: 8.4, h: 1.8, fontSize: 40, margin: 0, bold: true, color: S.background1, align: rtl ? 'right' : 'left', valign: 'middle' }, text: '' } } ] });
  p.defineSlideMaster({ title: 'Seance', background: { color: S.background1 }, objects: [
    { placeholder: { options: { name: 'title', type: 'title', x: rtl ? 4 : .6, y: .35, w: 8.7, h: .9, fontSize: 36, bold: true, color: S.text2, align: rtl ? 'right' : 'left', valign: 'middle', margin: 0 }, text: '' } },
    { text: { text: pied, options: { x: .6, y: 7.02, w: 9, h: .3, fontSize: 11, color: S.accent6, margin: 0 } } } ],
    slideNumber: { x: 12.1, y: 7.02, w: .7, h: .3, fontSize: 11, color: S.accent6, align: 'right' } });
  const F = rtl ? { fontFace: 'Times New Roman' } : {}; const api = { p, S, THEME, n: 0, rtl, traj: {}, X: (x, w) => rtl ? 13.33 - x - w : x,
    slide(t, badge, notes, master = 'Seance') {
      const s = p.addSlide({ masterName: master }); s.addText(t, { placeholder: 'title', rtlMode: rtl || undefined, ...F });
      if (badge) s.addText(badge, { shape: p.ShapeType.roundRect, rectRadius: .2, x: rtl ? .6 : 9.6, y: .5, w: 3.1, h: .6, fontSize: 16, bold: true, color: S.text2, fill: { color: S.background2 }, align: 'center', valign: 'middle', rtlMode: rtl || undefined, objectName: 'Durée et modalité', ...F });
      s.addNotes(notes); return s;
    },
    runs: tx => Array.isArray(tx) && rtl ? tx.map(r => ({ ...r, options: { rtlMode: true, align: 'right', ...r.options } })) : tx,
    /* icône Lucide, en image nette */
    async icone(s, nom, x, y, c, col = 'FFFFFF') { const svg = fs.readFileSync(__dirname + '/../contenus/icones/' + nom + '.svg', 'utf8').replace(/currentColor/g, '#' + col).replace('stroke-width="2"', 'stroke-width="1.4"'); const b = await require('sharp')(Buffer.from(svg), { density: 1200 }).resize(480).png().toBuffer(); s.addImage({ data: 'image/png;base64,' + b.toString('base64'), x, y, w: c, h: c, objectName: 'Icône', altText: 'Icône du thème' }); },
    t(s, nom, texte, x, y, w, h, o = {}) { s.addText(api.runs(texte), { isTextBox: true, x, y, w, h, fontSize: 28, color: S.text1, valign: 'middle', margin: 0, objectName: nom, rtlMode: rtl || undefined, align: rtl ? 'right' : 'left', ...F, ...o }); },
    b(s, nom, texte, x, y, w, h, o = {}) { s.addText(o.align === 'right' ? api.runs(texte) : texte, { shape: p.ShapeType.roundRect, rectRadius: .12, x, y, w, h, fontSize: 28, color: S.text1, fill: { color: S.background2 }, align: 'center', valign: 'middle', objectName: nom, rtlMode: rtl || undefined, ...F, ...o }); },
    ligne(s, nom, x, y, w, h, o = {}) { s.addShape(p.ShapeType.line, { x, y, w, h, line: { color: S.text1, width: 3, ...o }, flipH: o.flipH, flipV: o.flipV, objectName: nom }); },
    async ecrire(f) { await p.writeFile({ fileName: f }); return animer(f, THEME, api.traj); },
    /* trace une lettre ou un mot : t = résultat de lettres.tracer/mot, u = pouces par unité, (x, y) = début sur la ligne d'écriture */
    trace(s, clic, nom, t, x, y, u, o = {}) {
      const ep = o.ep || Math.max(3, u * 11), col = o.color || S.text1, vit = o.vit || 950, q = p => [x + p[0] * u, y - p[1] * u];
      const pas = [], lev = []; let prev = null, tot = 0; const D = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1]);
      for (const r of t.traits) { const P = r.point ? [r.point] : r.pts; if (prev) tot += D(prev, P[0]); for (let i = 0; i < P.length; i++) { if (i) tot += D(P[i - 1], P[i]); lev.push([P[i], tot]); } prev = P.at(-1); pas.push(P); }
      const T = Math.round(tot / vit * 1000 * (o.lent || 1)) || 300; let k = 0; const nomme = i => clic ? `s${clic}@${Math.round(lev[i][1] / (tot || 1) * T)}_${nom} ${++api.n}` : `${nom} ${++api.n}`;
      let i0 = 0; for (const [j, r] of t.traits.entries()) { if (r.point) { const [a, b] = q(r.point), d = ep / 72 * 1.25; s.addShape(p.ShapeType.ellipse, { x: a - d / 2, y: b - d / 2, w: d, h: d, fill: { color: col }, line: { color: col, width: 0 }, objectName: nomme(i0) }); }
        else { const g = o.bloc ? r.pts.length : 3; for (let i = 0; i < r.pts.length - 1; i += g - 1) { const seg = r.pts.slice(i, i + g).map(q); if (seg.length < 2) break; const xs = seg.map(z => z[0]), ys = seg.map(z => z[1]), a = Math.min(...xs), b = Math.min(...ys), w = Math.max(.001, Math.max(...xs) - a), h = Math.max(.001, Math.max(...ys) - b); s.addShape(p.ShapeType.custGeom, { x: a, y: b, w, h, points: seg.map(([c, d], z) => ({ x: +(c - a).toFixed(4), y: +(d - b).toFixed(4), moveTo: z === 0 })), line: { color: col, width: ep }, objectName: nomme(i0 + i) }); } }
        i0 += pas[j].length; }
      if (clic && o.stylo !== false) { const [a, b] = q(lev[0][0]), n = `m${clic}_Stylo ${nom} ${++api.n}`, d = Math.max(.16, u * .22); s.addShape(p.ShapeType.ellipse, { x: a - d / 2, y: b - d / 2, w: d, h: d, fill: { color: S.accent2 }, line: { color: S.background1, width: 1 }, objectName: n });
        api.traj[n] = { d: T, path: 'M 0 0 ' + lev.slice(1).map(([z]) => { const [c, e] = q(z); return `L ${((c - a) / 13.333).toFixed(5)} ${((e - b) / 7.5).toFixed(5)}`; }).join(' ') + ' E' }; }
      return T; } };
  return api;
}
let id;
const cible = s => `<p:tgtEl><p:spTgt spid="${s}"/></p:tgtEl>`;
const vis = (s, v, d) => `<p:set><p:cBhvr><p:cTn id="${id++}" dur="1" fill="hold"><p:stCondLst><p:cond delay="${d}"/></p:stCondLst></p:cTn>${cible(s)}<p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr><p:to><p:strVal val="${v}"/></p:to></p:set>`;
function effet(e, premier) {
  const n = premier ? 'clickEffect' : 'withEffect', a = id++, f = (t, x, d) => `<p:animEffect transition="${t}" filter="${x}"><p:cBhvr><p:cTn id="${id++}" dur="${d}"/>${cible(e.s)}</p:cBhvr></p:animEffect>`;
  const [pid, cl, sub, corps] = e.k === 's' ? [1, 'entr', 0, () => vis(e.s, 'visible', 0)] : e.k === 'm' ? [0, 'path', 0, () => `<p:animMotion origin="layout" path="${e.t.path}" pathEditMode="relative" rAng="0" ptsTypes=""><p:cBhvr><p:cTn id="${id++}" dur="${e.t.d}" fill="hold"/>${cible(e.s)}<p:attrNameLst><p:attrName>ppt_x</p:attrName><p:attrName>ppt_y</p:attrName></p:attrNameLst></p:cBhvr><p:rCtr x="0" y="0"/></p:animMotion>`] : e.k === 'x' ? [10, 'exit', 0, () => f('out', 'fade', 500) + vis(e.s, 'hidden', 499)] : e.k === 'w' ? [22, 'entr', 8, () => vis(e.s, 'visible', 0) + f('in', 'wipe(left)', 900)] : e.k === 'r' ? [22, 'entr', 2, () => vis(e.s, 'visible', 0) + f('in', 'wipe(right)', 900)] : e.k==='d' ? [22, 'entr', 1, () => vis(e.s, 'visible', 0) + f('in', 'wipe(up)', 900)] : [10, 'entr', 0, () => vis(e.s, 'visible', 0) + f('in', 'fade', 500)];
  return `<p:par><p:cTn id="${a}" presetID="${pid}" presetClass="${cl}" presetSubtype="${sub}" fill="hold" grpId="${e.g}" nodeType="${n}"><p:stCondLst><p:cond delay="${e.d || 0}"/></p:stCondLst><p:childTnLst>${corps()}</p:childTnLst></p:cTn></p:par>`;
}
/* PowerPoint propose de « réparer » un fichier dès qu'un élément est mal placé. Corrige ce que pptxgenjs écrit de travers :
 * propriétés de paragraphe répétées au milieu d'un paragraphe, numéros de forme en double, axe de graphique et pièces déclarés mais absents. */
async function nettoyer(z) {
  const lire = n => z.file(n).async('string');
  for (const n of Object.keys(z.files)) {
    if (/^ppt\/(slides|slideLayouts|slideMasters|notesSlides)\/[^/]+\.xml$/.test(n)) {
      let x = (await lire(n)).replace(/<a:p>[\s\S]*?<\/a:p>/g, p => { let i = 0; return p.replace(/<a:pPr\b(?:[^>]*\/>|[\s\S]*?<\/a:pPr>)/g, m => i++ ? '' : m); });
      const vus = new Set(), num = /<p:cNvPr id="(\d+)"/g; let max = Math.max(0, ...[...x.matchAll(num)].map(m => +m[1]));
      x = x.replace(num, (m, i) => { if (!vus.has(i)) { vus.add(i); return m; } return `<p:cNvPr id="${++max}"`; }); z.file(n, x);
    } else if (/^ppt\/charts\/chart\d+\.xml$/.test(n)) {
      const x = await lire(n), axes = new Set([...x.matchAll(/<c:(?:cat|val|ser|date)Ax>\s*<c:axId val="(\d+)"/g)].map(m => m[1])); z.file(n, x.replace(/<c:axId val="(\d+)"\s*\/>/g, (m, i) => axes.has(i) ? m : ''));
    }
  }
  const c = '[Content_Types].xml'; z.file(c, (await lire(c)).replace(/<Override PartName="\/([^"]+)"[^>]*\/>/g, (m, n) => z.files[n] ? m : ''));
}
async function ranger(z, f) { const p = new JSZip(); for (const k of Object.keys(z.files)) if (!z.files[k].dir) p.file(k, await z.files[k].async('uint8array'), { createFolders: false }); fs.writeFileSync(f, await p.generateAsync({ type: 'nodebuffer', compression: 'DEFLATE' })); }
async function reparer(f, sortie = f) { const z = await JSZip.loadAsync(fs.readFileSync(f)); await nettoyer(z); await ranger(z, sortie); }
async function animer(f, T, traj = {}) {
  const z = await JSZip.loadAsync(fs.readFileSync(f)), bilan = []; await nettoyer(z);
  for (const n of Object.keys(z.files).filter(n => /theme\/theme\d+\.xml$/.test(n))) {
    const cs = `<a:clrScheme name="${T.name}">` + ['dk1', 'lt1', 'dk2', 'lt2', 'accent1', 'accent2', 'accent3', 'accent4', 'accent5', 'accent6', 'hlink', 'folHlink'].map(k => `<a:${k}><a:srgbClr val="${T.colors[k]}"/></a:${k}>`).join('') + '</a:clrScheme>';
    z.file(n, (await z.file(n).async('string')).replace(/<a:clrScheme[\s\S]*?<\/a:clrScheme>/, cs));
  }
  for (let i = 1; z.file(`ppt/slides/slide${i}.xml`); i++) {
    const c = `ppt/slides/slide${i}.xml`; let x = await z.file(c).async('string'); const pas = {}, bld = [];
    for (const m of x.matchAll(/<p:cNvPr id="(\d+)" name="((?:[cwrdxsm]\d+(?:@\d+)?)+)_([^"]*)"/g)) {
      let g = 0; for (const q of m[2].matchAll(/([cwrdxsm])(\d+)(?:@(\d+))?/g)) { (pas[+q[2]] ||= []).push({ s: m[1], k: q[1], g, d: +q[3] || 0, t: traj[m[2] + '_' + m[3]] }); bld.push([m[1], g++]); }
    }
    const clics = Object.keys(pas).map(Number).sort((a, b) => a - b); bilan.push(clics.length);
    x = x.replace(/(<p:cNvPr id="\d+" name="[^"]*"(?:(?!<\/p:sp>)[\s\S])*?<a:custGeom>(?:(?!<\/p:sp>)[\s\S])*?)<a:ln w="(\d+)">([\s\S]*?)<\/a:ln>/g, (_, a, w, c) => `${a}<a:ln w="${w}" cap="rnd">${c.replace(/<a:prstDash[^>]*>/, '')}<a:round/></a:ln>`);
    let t = '<p:transition spd="med"><p:fade/></p:transition>';
    if (clics.length) {
      id = 3;
      const sp = new Set([...x.matchAll(/<p:sp>[\s\S]*?<\/p:sp>/g)].map(m => m[0].match(/<p:cNvPr id="(\d+)"/)[1]));
      const seq = clics.map(k => `<p:par><p:cTn id="${id++}" fill="hold"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst><p:childTnLst><p:par><p:cTn id="${id++}" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>${pas[k].map((e, j) => effet(e, j === 0)).join('')}</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>`).join('');
      t += `<p:timing><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst><p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>${seq}</p:childTnLst></p:cTn><p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst><p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq></p:childTnLst></p:cTn></p:par></p:tnLst><p:bldLst>${bld.filter(b => sp.has(b[0])).map(b => `<p:bldP spid="${b[0]}" grpId="${b[1]}" animBg="1"/>`).join('')}</p:bldLst></p:timing>`;
    }
    x = x.replace('</p:clrMapOvr>', '</p:clrMapOvr>' + t); z.file(c, x);
  }
  await ranger(z, f); return bilan;
}
module.exports = { nouveau, reparer };
