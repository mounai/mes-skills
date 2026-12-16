/* Génère un diaporama PowerPoint modifiable (.pptx) par séance, à partir de data/seances*.js.
 * Construction « structurée » (skill pptx) : thème par discipline, dispositions nommées, sections,
 * puis thème appliqué au fichier (apply_theme.js).
 * - Motif : étoile à huit branches (zellige), icônes Lucide en pastilles de couleur.
 * - Contenu : cartes, rangées numérotées, texte de lecture avec groupes de sens, tableaux, bandes,
 *   droites graduées, grille de 100 ; tout reste modifiable dans PowerPoint.
 * - Mouvement : transition en fondu entre diapositives ; le contenu entre automatiquement
 *   (« Flottant entrant », l'un après l'autre) ; aide puis correction apparaissent au clic.
 * - Diapositives ajoutées : « Je retiens » (règles de la séance) et diapositive de fin.
 * Usage : node outils/generer-pptx.js [dossier_sortie] [id_séance]
 */
const path = require("path");
const fs = require("fs");
const pptxgen = require("pptxgenjs");
const React = require("react");
const { renderToStaticMarkup } = require("react-dom/server");
const LU = require("react-icons/lu");
const sharp = require("sharp");
const JSZip = require(require.resolve("jszip", { paths: [path.dirname(require.resolve("pptxgenjs"))] }));
const { applyTheme } = require("./apply_theme.js");

const RACINE = path.join(__dirname, "..");
const SEANCES = fs.readdirSync(path.join(RACINE, "data")).filter(f => /^seances.*\.js$/.test(f)).sort().reduce((t, f) => t.concat(require(path.join(RACINE, "data", f))), []);
const REF = require(path.join(RACINE, "data/referentiel.js"));
const SORTIE = process.argv[2] || path.join(RACINE, "ressources/pptx");
const seul = process.argv[3];
const W = 13.333, H = 7.5, M = 0.6;

/* Palettes : une couleur dominante par discipline, une teinte claire, un accent vif. */
const PALETTES = {
  fr: { pri: "1E4DB0", fonce: "142F6E", clair: "E8EFFC", acc: "EF6A43", sec: "3B82F6", icone: "LuBookOpen" },
  ar: { pri: "A8431F", fonce: "6B2610", clair: "FBEDE5", acc: "0C7C7E", sec: "E07A4F", icone: "LuLanguages" },
  ma: { pri: "137A4B", fonce: "0B4D2F", clair: "E3F5EC", acc: "F08A3C", sec: "3B82F6", icone: "LuCalculator" }
};
const CREME = "FFFBF2", CREME_BORD = "EEDDB8", JAUNE = "FFF3D1", JAUNE_BORD = "E2A600", VERT = "E3F5EC", VERT_BORD = "18905A", ENCRE = "15232A", GRIS = "5D6B72", GRIS_CLAIR = "F3F6F6";

function themePour(disc) {
  const p = PALETTES[disc];
  return { name: "Soutien " + disc, headFontFace: "Calibri", bodyFontFace: "Calibri",
    colors: { dk1: ENCRE, lt1: "FFFFFF", dk2: p.fonce, lt2: p.clair, accent1: p.pri, accent2: p.acc, accent3: p.sec, accent4: "F2B705", accent5: "18905A", accent6: "C8352A", hlink: p.pri, folHlink: p.fonce } };
}

/* ---------------------------------------------------------------- icônes (PNG) */
const cacheIcones = {};
async function icone(nom, couleur) {
  const k = nom + couleur;
  if (!cacheIcones[k]) {
    const svg = renderToStaticMarkup(React.createElement(LU[nom], { size: 256, color: "#" + couleur, strokeWidth: 2 }));
    cacheIcones[k] = "image/png;base64," + (await sharp(Buffer.from(svg)).png().toBuffer()).toString("base64");
  }
  return cacheIcones[k];
}

/* Étoile à huit branches : deux carrés tournés (motif zellige). */
function etoile(sl, cx, cy, r, couleur, transp, epaisseur, nom) {
  [0, 45].forEach((rot, k) => sl.addShape("rect", { x: cx - r, y: cy - r, w: 2 * r, h: 2 * r, rotate: rot, fill: { type: "none" }, line: { color: couleur, width: epaisseur, transparency: transp }, objectName: (nom || "Motif") + " " + (k + 1) }));
}

const ombre = () => ({ type: "outer", color: "0B2A2C", opacity: 0.16, blur: 8, offset: 2.5, angle: 90 });
const motLong = (liste) => Math.max.apply(null, liste.map(m => Math.max.apply(null, String(m).split(/[\s-]+/).map(t => t.replace(/[ً-ٰٟـ]/g, "").length))));

/* ---------------------------------------------------------------- une séance */
async function genererSeance(s) {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_WIDE";
  pres.author = "Logiciel de soutien 5AEP-6AEP";
  pres.title = s.titre;
  pres.subject = s.niveau + " - " + REF.disciplines[s.discipline].nom;
  const THEME = themePour(s.discipline), P = PALETTES[s.discipline];
  pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
  const C = pres.SchemeColor;
  const rtl = s.dir === "rtl", al = rtl ? "right" : "left", police = rtl ? "Arial" : undefined;
  const disc = REF.disciplines[s.discipline].nom;
  const T = rtl ? { aide: "مساعدة", corr: "التصحيح", retiens: "أَتَذَكَّرُ", fin: "أَحْسَنْتُمْ!", finSous: "انْتَهَتِ الْحِصَّةُ" } : { aide: "Aide", corr: "Correction", retiens: "Je retiens", fin: "Bravo !", finSous: "Fin de la séance" };

  /* Dispositions : couverture (fond plein), activité (fond blanc), fin. */
  pres.defineSlideMaster({ title: "Couverture", background: { color: C.accent1 }, objects: [
    { placeholder: { options: { name: "title", type: "title", x: rtl ? W - M - 7.9 : M + 0.1, y: 2.35, w: 7.8, h: 2.3, fontSize: 36, bold: true, color: C.background1, align: al, valign: "middle", fontFace: police }, text: "" } },
    { placeholder: { options: { name: "body", type: "body", x: rtl ? W - M - 7.9 : M + 0.1, y: 4.75, w: 7.8, h: 1.6, fontSize: 16, color: C.background2, align: al, valign: "top", fontFace: police }, text: "" } }
  ] });
  pres.defineSlideMaster({ title: "Activite", background: { color: "FFFFFF" }, margin: [0.5, 0.6, 0.5, 0.6], objects: [
    { placeholder: { options: { name: "title", type: "title", x: rtl ? M : M + 1.0, y: 0.32, w: W - 2 * M - 1.0, h: 0.9, fontSize: 32, bold: true, color: C.accent1, align: al, valign: "middle", fontFace: police }, text: "" } },
    { text: { text: s.niveau + " · " + disc + " · Soutien", options: { x: rtl ? W - M - 5 : M, y: H - 0.42, w: 5, h: 0.3, fontSize: 10, color: GRIS, align: al } } }
  ], slideNumber: { x: rtl ? M : W - M - 0.6, y: H - 0.45, w: 0.6, h: 0.32, fontSize: 11, bold: true, color: C.accent1, align: rtl ? "left" : "right" } });
  pres.defineSlideMaster({ title: "Fin", background: { color: C.text2 }, objects: [
    { placeholder: { options: { name: "title", type: "title", x: M, y: 2.7, w: W - 2 * M, h: 1.3, fontSize: 54, bold: true, color: C.background1, align: "center", valign: "middle", fontFace: police }, text: "" } },
    { placeholder: { options: { name: "body", type: "body", x: M, y: 4.0, w: W - 2 * M, h: 0.8, fontSize: 20, color: C.background2, align: "center", valign: "top", fontFace: police }, text: "" } }
  ] });

  const plans = []; /* par diapositive : { auto: [[noms]], clic: [[noms]], transition } */

  /* --- Couverture */
  pres.addSection({ title: "Ouverture" });
  const t = pres.addSlide({ masterName: "Couverture", sectionTitle: "Ouverture" });
  const xr = rtl ? 2.5 : W - 2.5;
  etoile(t, xr, H / 2, 2.55, "FFFFFF", 82, 2.5, "Motif fond");
  etoile(t, xr, H / 2, 1.85, "FFFFFF", 70, 2, "Motif milieu");
  t.addShape("ellipse", { x: xr - 1.35, y: H / 2 - 1.35, w: 2.7, h: 2.7, fill: { color: "FFFFFF", transparency: 85 }, line: { type: "none" }, objectName: "A1_1" });
  t.addImage({ data: await icone(P.icone, "FFFFFF"), x: xr - 0.8, y: H / 2 - 0.8, w: 1.6, h: 1.6, objectName: "A1_2", altText: disc });
  t.addText([s.niveau, disc, s.duree + " min"].join("   ·   "), { shape: "roundRect", rectRadius: 0.2, x: rtl ? W - M - 4.6 : M + 0.1, y: 1.55, w: 4.6, h: 0.5, fill: { color: C.accent2 }, line: { type: "none" }, fontSize: 15, bold: true, color: "FFFFFF", align: "center", valign: "middle", objectName: "A2_1" });
  t.addText(s.titre, { placeholder: "title", rtlMode: rtl });
  t.addText((s.titreFr ? s.titreFr + "\n" : "") + (s.unite ? s.unite : "Séance de soutien"), { placeholder: "body" });
  t.addNotes("Objectif observable : " + s.objectif + "\nCompétence : " + s.competence);
  plans.push({ auto: [["A1_1", "A1_2"], ["A2_1"]], clic: [], transition: "fade" });

  /* --- Diapositives d'activité (+ « Je retiens » avant la dernière) */
  const diapos = s.diapos.slice();
  if (s.regles && s.regles.length) diapos.splice(Math.max(1, diapos.length - 1), 0, { titre: T.retiens, regles: s.regles.slice(0, 4) });
  pres.addSection({ title: "Activités" });
  for (let i = 0; i < diapos.length; i++) {
    const d = diapos[i];
    const sl = pres.addSlide({ masterName: "Activite", sectionTitle: "Activités" });
    const plan = { auto: [], clic: [], transition: "fade" };
    let pas = 0; const etape = () => ++pas;
    /* pastille numérotée et motif discret */
    const xPast = rtl ? W - M - 0.8 : M;
    sl.addText(String(i + 1), { shape: "roundRect", rectRadius: 0.16, x: xPast, y: 0.37, w: 0.8, h: 0.8, fill: { color: C.accent1 }, line: { type: "none" }, fontSize: 24, bold: true, color: "FFFFFF", align: "center", valign: "middle", objectName: "Numero", shadow: ombre() });
    etoile(sl, rtl ? M + 0.55 : W - M - 0.55, 0.77, 0.38, P.pri, 75, 1.5, "Motif");
    sl.addText(d.titre, { placeholder: "title", rtlMode: rtl });
    let y = 1.45;
    if (d.consigne) {
      const n = etape(), lignes = Math.ceil(d.consigne.length / 85);
      const hC = lignes > 1 ? 1.0 : 0.72;
      sl.addShape("roundRect", { x: M, y, w: W - 2 * M, h: hC, rectRadius: 0.16, fill: { color: C.background2 }, line: { type: "none" }, objectName: "A" + n + "_1" });
      sl.addImage({ data: await icone("LuTarget", P.pri), x: rtl ? W - M - 0.62 : M + 0.22, y: y + hC / 2 - 0.2, w: 0.4, h: 0.4, objectName: "A" + n + "_2", altText: "consigne" });
      sl.addText(d.consigne, { x: rtl ? M + 0.2 : M + 0.75, y, w: W - 2 * M - 0.95, h: hC, fontSize: lignes > 1 ? 19 : 21, bold: true, color: C.text1, align: al, valign: "middle", rtlMode: rtl, fontFace: police, isTextBox: true, margin: 0, objectName: "A" + n + "_3", fit: "shrink" });
      plan.auto.push(["A" + n + "_1", "A" + n + "_2", "A" + n + "_3"]);
      y += hC + 0.3;
    }
    const aBoites = !!(d.aide || d.correction);
    const bas = aBoites ? 5.6 : H - 0.7;
    if (d.regles) {
      await dessinerRegles(sl, d.regles, M, y, W - 2 * M, bas - y, { C, P, rtl, police, plan, etape });
    } else {
      let xB = M, wB0 = W - 2 * M;
      const vid = d.video && path.join(RACINE, d.video);
      if (vid && fs.existsSync(vid)) {
        /* animation Manim intégrée : lecture au clic, affiche = dernière image */
        const hv = Math.min(bas - y - 0.1, 4.1), wv = hv * 16 / 9, xv = rtl ? W - M - wv : M;
        const poster = vid.replace(/\.mp4$/, ".jpg");
        sl.addShape("roundRect", { x: xv - 0.06, y: y - 0.06, w: wv + 0.12, h: hv + 0.12, rectRadius: 0.12, fill: { color: C.background2 }, line: { type: "none" }, objectName: "Cadre video" });
        sl.addMedia({ type: "video", path: vid, x: xv, y, w: wv, h: hv, cover: fs.existsSync(poster) ? "image/jpeg;base64," + fs.readFileSync(poster).toString("base64") : undefined, objectName: "Animation" });
        xB = rtl ? M : M + wv + 0.35; wB0 = W - 2 * M - wv - 0.35;
      }
      const blocs = d.blocs || [];
      const poids = blocs.map(b => b.t === "p" ? 0.45 : 1), total = poids.reduce((a, b) => a + b, 0) || 1;
      for (let k = 0; k < blocs.length; k++) {
        const hb = (bas - y) * poids[k] / total;
        await dessinerBloc(sl, blocs[k], xB, y, wB0, hb - 0.15, { C, P, rtl, police, plan, etape });
        y += hb;
      }
    }
    /* aide et correction : cartes révélées au clic */
    const boites = [];
    if (d.aide) boites.push({ k: "Aide", lib: T.aide, txt: d.aide, fill: JAUNE, line: JAUNE_BORD, ico: "LuLightbulb", ic: "C98A00", dash: "dash" });
    if (d.correction) boites.push({ k: "Correction", lib: T.corr, txt: d.correction, fill: VERT, line: VERT_BORD, ico: "LuCircleCheck", ic: VERT_BORD, dash: "solid" });
    const wB = boites.length === 2 ? (W - 2 * M - 0.3) / 2 : W - 2 * M;
    boites.forEach((bx, k) => {
      const pos = rtl ? boites.length - 1 - k : k, x = M + pos * (wB + 0.3), yb = 5.72, hb = 1.18;
      sl.addShape("roundRect", { x, y: yb, w: wB, h: hb, rectRadius: 0.16, fill: { color: bx.fill }, line: { color: bx.line, width: 2, dashType: bx.dash }, objectName: bx.k + "_fond" });
      bx.icoPos = { x: rtl ? x + wB - 0.62 : x + 0.2, y: yb + hb / 2 - 0.21 };
      sl.addText([{ text: bx.lib + "  ", options: { bold: true, color: bx.ic } }, { text: bx.txt, options: { color: ENCRE } }], { x: rtl ? x + 0.15 : x + 0.72, y: yb, w: wB - 0.9, h: hb, fontSize: rtl ? 20 : 18, align: al, valign: "middle", rtlMode: rtl, fontFace: police, isTextBox: true, margin: 0.05, objectName: bx.k + "_texte", fit: "shrink" });
      plan.clic.push([bx.k + "_fond", bx.k + "_ico", bx.k + "_texte"]);
    });
    for (const bx of boites) sl.addImage({ data: await icone(bx.ico, bx.ic), x: bx.icoPos.x, y: bx.icoPos.y, w: 0.42, h: 0.42, objectName: bx.k + "_ico", altText: bx.lib });
    sl.addNotes([
      d.consigne ? "Consigne à dire : " + d.consigne : "",
      d.regles ? "Faire lire chaque règle, puis demander un exemple pris dans la séance." : "",
      "Le contenu apparaît tout seul, élément par élément.",
      d.aide ? "Clic 1 : faire apparaître l'aide seulement si des élèves bloquent." : "",
      d.correction ? "Clic " + (d.aide ? 2 : 1) + " : afficher la correction après les essais des élèves." : ""
    ].filter(Boolean).join("\n"));
    plans.push(plan);
  }

  /* --- Fin */
  pres.addSection({ title: "Clôture" });
  const f = pres.addSlide({ masterName: "Fin", sectionTitle: "Clôture" });
  etoile(f, W / 2, 1.55, 0.75, "FFFFFF", 40, 3, "A1_1");
  f.addShape("ellipse", { x: W / 2 - 0.28, y: 1.27, w: 0.56, h: 0.56, fill: { color: C.accent2 }, line: { type: "none" }, objectName: "A1_3" });
  f.addText(T.fin, { placeholder: "title", rtlMode: rtl });
  f.addText(T.finSous + " · " + s.niveau + " · " + disc, { placeholder: "body", rtlMode: rtl });
  plans.push({ auto: [["A1_1 1", "A1_1 2", "A1_3"]], clic: [], transition: "fade" });

  fs.mkdirSync(SORTIE, { recursive: true });
  const fichier = path.join(SORTIE, s.id + ".pptx");
  await pres.writeFile({ fileName: fichier });
  await applyTheme(fichier, THEME);
  await ajouterMouvement(fichier, plans);
  return fichier;
}

/* ---------------------------------------------------------------- blocs */
async function dessinerRegles(sl, regles, x, y, w, h, o) {
  const n = regles.length, gap = 0.22, rh = Math.min(1.05, (h - gap * (n - 1)) / n);
  for (let i = 0; i < n; i++) {
    const s = o.etape(), yy = y + i * (rh + gap), xn = o.rtl ? x + w - 0.75 : x;
    sl.addShape("roundRect", { x: o.rtl ? x : x + 0.95, y: yy, w: w - 0.95, h: rh, rectRadius: 0.14, fill: { color: i % 2 ? "FFFFFF" : o.P.clair }, line: { color: o.P.clair, width: 1.5 }, objectName: "A" + s + "_1" });
    sl.addShape("ellipse", { x: xn, y: yy + rh / 2 - 0.4, w: 0.8, h: 0.8, fill: { color: o.C.accent2 }, line: { type: "none" }, objectName: "A" + s + "_2" });
    sl.addImage({ data: await icone("LuSparkles", "FFFFFF"), x: xn + 0.18, y: yy + rh / 2 - 0.22, w: 0.44, h: 0.44, objectName: "A" + s + "_ico", altText: "règle" });
    sl.addText(regles[i], { x: o.rtl ? x + 0.2 : x + 1.2, y: yy, w: w - 1.45, h: rh, fontSize: o.rtl ? 22 : 20, color: ENCRE, bold: false, align: o.rtl ? "right" : "left", valign: "middle", rtlMode: o.rtl, fontFace: o.police, isTextBox: true, margin: 0, objectName: "A" + s + "_3", fit: "shrink" });
    o.plan.auto.push(["A" + s + "_1", "A" + s + "_2", "A" + s + "_ico", "A" + s + "_3"]);
  }
}

async function dessinerBloc(sl, b, x, y, w, h, o) {
  const { C, P, rtl, police, plan } = o, al = rtl ? "right" : "left";
  switch (b.t) {
    case "p": {
      const s = o.etape();
      sl.addText(b.v, { x, y, w, h, fontSize: 22, color: ENCRE, align: al, valign: "top", rtlMode: rtl, fontFace: police, isTextBox: true, objectName: "A" + s + "_1", fit: "shrink", margin: 0 });
      plan.auto.push(["A" + s + "_1"]);
      break;
    }
    case "liste": {
      const n = b.v.length, gap = 0.16, rh = Math.min(0.9, (h - gap * (n - 1)) / n);
      const fs_ = rh < 0.6 ? 16 : rh < 0.75 ? 19 : rh < 0.85 ? 21 : 24;
      b.v.forEach((v, i) => {
        const s = o.etape(), yy = y + i * (rh + gap);
        const m = String(v).match(/^\s*(\d+|[a-z])[.)]\s*(.*)$/);
        const marque = m ? m[1] : String(i + 1), txt = m ? m[2] : v;
        const d = Math.min(0.56, rh - 0.12), xc = rtl ? x + w - 0.18 - d : x + 0.18;
        sl.addShape("roundRect", { x, y: yy, w, h: rh, rectRadius: 0.12, fill: { color: GRIS_CLAIR }, line: { type: "none" }, objectName: "A" + s + "_1" });
        sl.addText(marque, { shape: "ellipse", x: xc, y: yy + (rh - d) / 2, w: d, h: d, fill: { color: C.accent1 }, line: { type: "none" }, fontSize: Math.round(d * 30), bold: true, color: "FFFFFF", align: "center", valign: "middle", margin: 0, objectName: "A" + s + "_2" });
        sl.addText(txt, { x: rtl ? x + 0.2 : x + d + 0.4, y: yy, w: w - d - 0.6, h: rh, fontSize: rtl ? fs_ + 3 : fs_, color: ENCRE, align: al, valign: "middle", rtlMode: rtl, fontFace: police, isTextBox: true, margin: 0, objectName: "A" + s + "_3", fit: "shrink" });
        plan.auto.push(["A" + s + "_1", "A" + s + "_2", "A" + s + "_3"]);
      });
      break;
    }
    case "texte": {
      const s = o.etape();
      sl.addShape("roundRect", { x, y, w, h, rectRadius: 0.18, fill: { color: CREME }, line: { color: CREME_BORD, width: 1.5 }, objectName: "A" + s + "_1" });
      /* groupes de sens : barres en couleur claire, texte en encre */
      const morceaux = String(b.v).split(/(\s*\/\/\s*|\s*\/\s*)/).filter(t => t !== "");
      const runs = morceaux.map(t => /\//.test(t) ? { text: "  " + t.trim() + "  ", options: { color: "C9A56A", bold: true } } : { text: t, options: { color: ENCRE } });
      const nbCar = String(b.v).length, fsT = rtl ? (nbCar > 260 ? 24 : 28) : (nbCar > 330 ? 19 : nbCar > 240 ? 21 : 24);
      sl.addText(runs, { x: x + 0.3, y: y + 0.15, w: w - 0.6, h: h - 0.3, fontSize: fsT, align: al, valign: "middle", lineSpacingMultiple: rtl ? 1.45 : 1.35, rtlMode: rtl, fontFace: police, isTextBox: true, margin: 0, objectName: "A" + s + "_2", fit: "shrink" });
      plan.auto.push(["A" + s + "_1", "A" + s + "_2"]);
      break;
    }
    case "cartes": {
      const n = b.v.length, parLigne = Math.min(n, 5), lignesN = Math.ceil(n / parLigne), gap = 0.3;
      const cw = Math.min(2.9, (w - (parLigne - 1) * gap) / parLigne), ch = Math.min(1.35, (h - (lignesN - 1) * gap) / lignesN);
      const x0 = x + (w - (parLigne * cw + (parLigne - 1) * gap)) / 2;
      const fsC = Math.max(16, Math.min(rtl ? 34 : 28, Math.floor((cw - 0.3) * 72 / (0.58 * motLong(b.v)))));
      b.v.forEach((m, i) => {
        const s = o.etape();
        let col = i % parLigne; if (rtl) col = parLigne - 1 - col;
        const lig = Math.floor(i / parLigne), plein = i % 2 === 0;
        sl.addText(m, { shape: "roundRect", rectRadius: 0.2, x: x0 + col * (cw + gap), y: y + lig * (ch + gap) + 0.05, w: cw, h: ch, fill: { color: plein ? C.accent1 : "FFFFFF" }, line: { color: C.accent1, width: 2.5 }, fontSize: fsC, bold: true, color: plein ? "FFFFFF" : C.accent1, align: "center", valign: "middle", rtlMode: rtl, fontFace: police, objectName: "A" + s + "_1", shadow: ombre() });
        plan.auto.push(["A" + s + "_1"]);
      });
      break;
    }
    case "bandes": {
      const nB = b.v.length, gap = 0.35, bh = Math.min(0.85, (h - gap * (nB - 1)) / nB), bw = w - 1.9;
      const couleurs = [P.sec, P.acc, "18905A", "A855F7"];
      b.v.forEach((bd, k) => {
        const s = o.etape(), yy = y + k * (bh + gap), pw = bw / bd.d, noms = [];
        for (let i = 0; i < bd.d; i++) { const nm = "A" + s + "_" + (i + 1); noms.push(nm); sl.addShape("rect", { x: x + i * pw, y: yy, w: pw, h: bh, fill: { color: i < bd.n ? (bd.couleur || couleurs[k % 4]).replace("#", "") : "FFFFFF" }, line: { color: ENCRE, width: 2 }, objectName: nm }); }
        sl.addText(bd.label || bd.n + "/" + bd.d, { x: x + bw + 0.25, y: yy, w: 1.65, h: bh, fontSize: 24, bold: true, color: ENCRE, valign: "middle", isTextBox: true, margin: 0, objectName: "A" + s + "_t" });
        noms.push("A" + s + "_t"); plan.auto.push(noms);
      });
      break;
    }
    case "droite": {
      const s = o.etape(), v = b.v, n = v.d * (v.max || 1), L = w - 0.8, yy = y + h / 2 + 0.2, noms = [];
      sl.addShape("line", { x: x + 0.4, y: yy, w: L, h: 0, line: { color: ENCRE, width: 3, endArrowType: "triangle" }, objectName: "A" + s + "_0" }); noms.push("A" + s + "_0");
      for (let i = 0; i <= n; i++) {
        const xx = x + 0.4 + (L - 0.25) * i / n, gros = i % v.d === 0;
        sl.addShape("line", { x: xx, y: yy - (gros ? 0.2 : 0.11), w: 0, h: gros ? 0.4 : 0.22, line: { color: ENCRE, width: gros ? 3 : 1.75 }, objectName: "A" + s + "_g" + i }); noms.push("A" + s + "_g" + i);
        if (gros) { sl.addText(String(i / v.d), { x: xx - 0.4, y: yy + 0.26, w: 0.8, h: 0.45, fontSize: 22, bold: true, color: ENCRE, align: "center", isTextBox: true, objectName: "A" + s + "_n" + i }); noms.push("A" + s + "_n" + i); }
      }
      plan.auto.push(noms);
      (v.points || []).forEach((p, k) => {
        const s2 = o.etape(), xx = x + 0.4 + (L - 0.25) * (p.n / p.d) / (v.max || 1);
        sl.addShape("ellipse", { x: xx - 0.12, y: yy - 0.12, w: 0.24, h: 0.24, fill: { color: C.accent2 }, line: { color: "FFFFFF", width: 1.5 }, objectName: "A" + s2 + "_1" });
        sl.addText(p.label || p.n + "/" + p.d, { shape: "roundRect", rectRadius: 0.1, x: xx - 0.5, y: yy - 0.95, w: 1, h: 0.5, fill: { color: C.accent2 }, line: { type: "none" }, fontSize: 18, bold: true, color: "FFFFFF", align: "center", valign: "middle", margin: 0, objectName: "A" + s2 + "_2" });
        plan.auto.push(["A" + s2 + "_1", "A" + s2 + "_2"]);
      });
      break;
    }
    case "grille": {
      const s = o.etape(), c = Math.min(h, 3.6) / 10, x0 = x + (w - c * 10) / 2, noms = [];
      for (let i = 0; i < 100; i++) { const nm = "A" + s + "_" + i; noms.push(nm); sl.addShape("rect", { x: x0 + (i % 10) * c, y: y + Math.floor(i / 10) * c, w: c, h: c, fill: { color: i < b.v.cases ? P.acc : "FFFFFF" }, line: { color: ENCRE, width: 0.75 }, objectName: nm }); }
      plan.auto.push(noms);
      break;
    }
    case "tableau": {
      const s = o.etape();
      const fsT = (b.v.lignes.length > 4 ? 17 : 20) + (rtl ? 3 : 0);
      const rows = [b.v.entetes.map(e => ({ text: e, options: { bold: true, color: "FFFFFF", fill: { color: P.pri }, align: "center", valign: "middle", fontFace: police } }))]
        .concat(b.v.lignes.map((l, r) => l.map(c => ({ text: c, options: { align: "center", valign: "middle", fill: { color: r % 2 ? "FFFFFF" : P.clair }, color: ENCRE, fontFace: police } }))));
      if (rtl) rows.forEach(r => r.reverse());
      const rowH = Math.min(0.62, h / rows.length);
      sl.addTable(rows, { x, y, w, colW: Array(b.v.entetes.length).fill(w / b.v.entetes.length), border: { type: "solid", pt: 2, color: "FFFFFF" }, rowH, fontSize: fsT, objectName: "A" + s + "_1" });
      plan.auto.push(["A" + s + "_1"]);
      break;
    }
  }
}

/* ---------------------------------------------------------------- mouvement (XML) */
let idTn;
function effetFlottant(spid, noeud, delai) {
  const a = idTn; idTn += 4;
  const cible = '<p:tgtEl><p:spTgt spid="' + spid + '"/></p:tgtEl>';
  return '<p:par><p:cTn id="' + a + '" presetID="42" presetClass="entr" presetSubtype="0" fill="hold" grpId="0" nodeType="' + noeud + '"><p:stCondLst><p:cond delay="' + (delai || 0) + '"/></p:stCondLst><p:childTnLst>' +
    '<p:set><p:cBhvr><p:cTn id="' + (a + 1) + '" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn>' + cible + '<p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr><p:to><p:strVal val="visible"/></p:to></p:set>' +
    '<p:animEffect transition="in" filter="fade"><p:cBhvr><p:cTn id="' + (a + 2) + '" dur="500"/>' + cible + "</p:cBhvr></p:animEffect>" +
    '<p:anim calcmode="lin" valueType="num"><p:cBhvr><p:cTn id="' + (a + 3) + '" dur="500" fill="hold"/>' + cible + '<p:attrNameLst><p:attrName>ppt_y</p:attrName></p:attrNameLst></p:cBhvr><p:tavLst><p:tav tm="0"><p:val><p:strVal val="#ppt_y+.06"/></p:val></p:tav><p:tav tm="100000"><p:val><p:strVal val="#ppt_y"/></p:val></p:tav></p:tavLst></p:anim>' +
    "</p:childTnLst></p:cTn></p:par>";
}
/* Une étape = un groupe de formes qui entrent ensemble (la première « après la précédente », les autres « avec »). */
function groupeEtapes(etapes, declenchement) {
  const a = idTn++;
  let t = 0;
  const pars = etapes.map((ids, k) => {
    const b = idTn++;
    const effets = ids.map((spid, j) => effetFlottant(spid, j === 0 ? (declenchement === "clic" && k === 0 ? "clickEffect" : "afterEffect") : "withEffect", 0)).join("");
    const p = '<p:par><p:cTn id="' + b + '" fill="hold"><p:stCondLst><p:cond delay="' + t + '"/></p:stCondLst><p:childTnLst>' + effets + "</p:childTnLst></p:cTn></p:par>";
    t += declenchement === "auto" ? 250 : 500;
    return p;
  }).join("");
  const debut = declenchement === "auto" ? '<p:cond delay="indefinite"/><p:cond evt="onBegin" delay="0"><p:tn val="2"/></p:cond>' : '<p:cond delay="indefinite"/>';
  return '<p:par><p:cTn id="' + a + '" fill="hold"><p:stCondLst>' + debut + "</p:stCondLst><p:childTnLst>" + pars + "</p:childTnLst></p:cTn></p:par>";
}

async function ajouterMouvement(fichier, plans) {
  const zip = await JSZip.loadAsync(fs.readFileSync(fichier));
  for (let i = 0; i < plans.length; i++) {
    const chemin = "ppt/slides/slide" + (i + 1) + ".xml";
    let xml = await zip.file(chemin).async("string");
    const idDe = nom => { const m = xml.match(new RegExp('<p:cNvPr id="(\\d+)" name="' + nom.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + '"')); return m ? m[1] : null; };
    const resoudre = groupe => groupe.map(idDe).filter(Boolean);
    const auto = plans[i].auto.map(resoudre).filter(g => g.length);
    const clics = plans[i].clic.map(resoudre).filter(g => g.length);
    const transition = '<p:transition spd="med"><p:fade/></p:transition>';
    let timing = "";
    if (auto.length || clics.length) {
      idTn = 3;
      let seq = "";
      if (auto.length) seq += groupeEtapes(auto, "auto");
      clics.forEach(g => { seq += groupeEtapes([g], "clic"); });
      const tous = [].concat.apply([], auto.concat(clics));
      const formes = {}; (xml.match(/<p:sp>[\s\S]*?<\/p:sp>/g) || []).forEach(sp => { const m = sp.match(/<p:cNvPr id="(\d+)"/); if (m) formes[m[1]] = true; });
      const avecTexte = tous.filter(id => formes[id]);
      timing = '<p:timing><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst><p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>' + seq +
        '</p:childTnLst></p:cTn><p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst><p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq></p:childTnLst></p:cTn></p:par></p:tnLst>' +
        (avecTexte.length ? "<p:bldLst>" + avecTexte.filter((v, k, t) => t.indexOf(v) === k).map(id => '<p:bldP spid="' + id + '" grpId="0" animBg="1"/>').join("") + "</p:bldLst>" : "") + "</p:timing>";
    }
    /* Ordre imposé par le schéma : cSld, clrMapOvr, transition, timing, extLst. */
    const ajout = transition + timing;
    if (xml.indexOf("</p:clrMapOvr>") >= 0) xml = xml.replace("</p:clrMapOvr>", "</p:clrMapOvr>" + ajout);
    else xml = xml.replace("</p:cSld>", "</p:cSld>" + ajout);
    zip.file(chemin, xml);
  }
  /* Retire les entrées « dossier » du ZIP. */
  const propre = new JSZip();
  for (const k of Object.keys(zip.files)) if (!zip.files[k].dir) propre.file(k, await zip.files[k].async("uint8array"), { createFolders: false });
  fs.writeFileSync(fichier, await propre.generateAsync({ type: "nodebuffer", compression: "DEFLATE" }));
}

(async () => {
  for (const s of SEANCES) {
    if (seul && !s.id.startsWith(seul)) continue;
    console.log("PPTX :", await genererSeance(s));
  }
})().catch(e => { console.error(e); process.exit(1); });
