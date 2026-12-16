/* Génère un diaporama PowerPoint modifiable (.pptx) par séance pilote, à partir de data/seances.js.
 * - Titres, consignes, exercices : zones de texte modifiables.
 * - Bandes de fractions, droites graduées, grilles de 100 : formes PowerPoint modifiables.
 * - Aides et corrections : apparaissent au clic (animation « Apparaître »).
 * - Séances en arabe : texte de droite à gauche.
 * Usage : node outils/generer-pptx.js [dossier_sortie]
 */
const path = require("path");
const fs = require("fs");
const pptxgen = require("pptxgenjs");
const JSZip = require(require.resolve("jszip", { paths: [path.dirname(require.resolve("pptxgenjs"))] }));

const RACINE = path.join(__dirname, "..");
const SEANCES = fs.readdirSync(path.join(RACINE, "data")).filter(f => /^seances.*\.js$/.test(f)).sort().reduce((t, f) => t.concat(require(path.join(RACINE, "data", f))), []);
const REF = require(path.join(RACINE, "data/referentiel.js"));
const SORTIE = process.argv[2] || path.join(RACINE, "ressources/pptx");
const seul = process.argv[3];

const COULEURS = {
  fr: { accent: "1F6F8B", clair: "E3F0F5", fonce: "123F50" },
  ar: { accent: "8A4F1D", clair: "F6EADF", fonce: "4E2C10" },
  ma: { accent: "2E7D32", clair: "E6F3E7", fonce: "1B4A1E" }
};
const W = 13.333, H = 7.5;

function themePour(disc) {
  const c = COULEURS[disc];
  return {
    name: "Soutien " + disc,
    headFontFace: "Arial",
    bodyFontFace: "Arial",
    colors: { dk1: "1D2733", lt1: "FFFFFF", dk2: c.fonce, lt2: c.clair, accent1: c.accent, accent2: "E67E22", accent3: "D9A400", accent4: "2E7D32", accent5: "4F9FD6", accent6: "B3261E", hlink: c.accent, folHlink: c.fonce }
  };
}

function texteSansBarres(t) { return t.replace(/\s*\/\/\s*/g, "  //  ").replace(/\s*\/\s*/g, "  /  "); }

async function genererSeance(s) {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_WIDE";
  pres.author = "Logiciel de soutien 5AEP-6AEP";
  pres.title = s.titre;
  pres.subject = s.niveau + " - " + REF.disciplines[s.discipline].nom;
  const THEME = themePour(s.discipline);
  pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
  const C = pres.SchemeColor;
  const rtl = s.dir === "rtl";
  const al = rtl ? "right" : "left";
  const pied = s.niveau + " · " + REF.disciplines[s.discipline].nom + " · Soutien";

  pres.defineSlideMaster({
    title: "Titre",
    background: { color: C.accent1 },
    objects: [
      { placeholder: { options: { name: "title", type: "title", x: 0.8, y: 2.3, w: W - 1.6, h: 1.6, fontSize: 44, bold: true, color: C.background1, align: "center", valign: "middle" }, text: "" } },
      { placeholder: { options: { name: "body", type: "body", x: 0.8, y: 4.1, w: W - 1.6, h: 1.4, fontSize: 22, color: C.background1, align: "center", valign: "top" }, text: "" } }
    ]
  });
  pres.defineSlideMaster({
    title: "Activite",
    background: { color: C.background1 },
    objects: [
      { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 0.3, w: W - 1.2, h: 0.85, fontSize: 36, bold: true, color: C.accent1, align: al, valign: "middle" }, text: "" } },
      { text: { text: pied, options: { x: 0.6, y: H - 0.45, w: 6, h: 0.3, fontSize: 11, color: C.text2 } } }
    ],
    slideNumber: { x: W - 1.2, y: H - 0.45, w: 0.6, h: 0.3, fontSize: 11, color: C.text2 }
  });

  pres.addSection({ title: "Séance" });
  const t = pres.addSlide({ masterName: "Titre", sectionTitle: "Séance" });
  t.addText(s.titre, { placeholder: "title", rtlMode: rtl });
  t.addText(s.niveau + " · " + REF.disciplines[s.discipline].nom + " · " + s.duree + " min", { placeholder: "body" });
  t.addNotes("Objectif observable : " + s.objectif);

  const animations = [];
  s.diapos.forEach((d, i) => {
    const sl = pres.addSlide({ masterName: "Activite", sectionTitle: "Séance" });
    sl.addText(d.titre, { placeholder: "title", rtlMode: rtl });
    let y = 1.25;
    if (d.consigne) {
      sl.addText(d.consigne, { x: 0.6, y, w: W - 1.2, h: 0.9, fontSize: 24, bold: true, color: C.text1, align: al, valign: "top", rtlMode: rtl, isTextBox: true, objectName: "Consigne", margin: 0, fit: "shrink" });
      y += 1.0;
    }
    const bas = (d.aide || d.correction) ? 5.55 : H - 0.7;
    const blocs = d.blocs || [];
    const hBloc = (bas - y) / Math.max(1, blocs.length);
    blocs.forEach(b => { dessinerBloc(sl, b, 0.6, y, W - 1.2, hBloc - 0.1, C, rtl); y += hBloc; });
    const anim = [];
    const wBox = (d.aide && d.correction) ? (W - 1.5) / 2 : W - 1.2;
    let xBox = 0.6;
    const ordre = rtl ? ["correction", "aide"] : ["aide", "correction"];
    const boites = [];
    if (d.aide) boites.push({ k: "aide", texte: "Aide : " + d.aide, fill: "FFF4D6", line: "D9A400", nom: "Aide" });
    if (d.correction) boites.push({ k: "correction", texte: (rtl ? "التصحيح: " : "Correction : ") + d.correction, fill: "E6F3E7", line: "2E7D32", nom: "Correction" });
    if (rtl) boites.forEach(bx => { if (bx.k === "aide") bx.texte = "مساعدة: " + d.aide; });
    boites.sort((a, b) => ordre.indexOf(a.k) - ordre.indexOf(b.k));
    boites.forEach(bx => {
      sl.addText(bx.texte, { shape: pres.ShapeType.roundRect, rectRadius: 0.12, x: xBox, y: 5.65, w: wBox, h: 1.25, fill: { color: bx.fill }, line: { color: bx.line, width: 2, dashType: bx.k === "aide" ? "dash" : "solid" }, fontSize: 20, color: C.text1, align: al, valign: "middle", rtlMode: rtl, objectName: bx.nom, margin: 0.12, fit: "shrink" });
      xBox += wBox + 0.3;
    });
    /* Ordre des clics : l'aide d'abord, puis la correction. */
    if (d.aide) anim.push("Aide");
    if (d.correction) anim.push("Correction");
    sl.addNotes([
      "Consigne à dire : " + (d.consigne || ""),
      d.aide ? "Clic 1 : faire apparaître l'aide seulement si nécessaire." : "",
      d.correction ? "Clic " + (d.aide ? 2 : 1) + " : afficher la correction après les essais des élèves." : ""
    ].filter(Boolean).join("\n"));
    animations.push(anim);
  });

  fs.mkdirSync(SORTIE, { recursive: true });
  const fichier = path.join(SORTIE, s.id + ".pptx");
  await pres.writeFile({ fileName: fichier });
  const { applyTheme } = require("./apply_theme.js");
  await applyTheme(fichier, THEME);
  await ajouterAnimations(fichier, animations);
  return fichier;
}

function dessinerBloc(sl, b, x, y, w, h, C, rtl) {
  const al = rtl ? "right" : "left";
  switch (b.t) {
    case "p":
      sl.addText(b.v, { x, y, w, h, fontSize: 24, color: C.text1, align: al, valign: "top", rtlMode: rtl, isTextBox: true, objectName: "Texte", fit: "shrink" });
      break;
    case "liste":
      const numerote = b.v.every(v => /^(\d+|[a-zأ-ي])[.)\-]\s/.test(v));
      sl.addText(b.v.map((v, i) => ({ text: v, options: { bullet: numerote ? false : true, breakLine: i < b.v.length - 1 } })), { x, y, w, h, fontSize: 24, color: C.text1, align: al, valign: "top", paraSpaceAfter: 10, rtlMode: rtl, isTextBox: true, objectName: "Liste", fit: "shrink" });
      break;
    case "texte":
      sl.addText(texteSansBarres(b.v), { x, y, w, h, fontSize: rtl ? 30 : 26, color: C.text1, align: rtl ? "right" : "left", valign: "top", lineSpacingMultiple: 1.35, rtlMode: rtl, isTextBox: true, objectName: "Texte de lecture", fit: "shrink" });
      break;
    case "cartes": {
      const n = b.v.length, parLigne = Math.min(n, 5), lignesN = Math.ceil(n / parLigne);
      const cw = Math.min(2.8, (w - (parLigne - 1) * 0.25) / parLigne), ch = Math.min(1.1, (h - (lignesN - 1) * 0.2) / lignesN);
      // taille de police réduite si un mot est trop long pour la carte (aucune coupure de mot)
      const motMax = Math.max.apply(null, b.v.map(m => Math.max.apply(null, String(m).split(/[\s-]+/).map(t => t.replace(/[\u064B-\u065F\u0670\u0640]/g, "").length))));
      const fsCarte = Math.max(16, Math.min(rtl ? 30 : 26, Math.floor((cw - 0.3) * 72 / (0.6 * motMax))));
      b.v.forEach((m, i) => {
        let col = i % parLigne; if (rtl) col = parLigne - 1 - col;
        const lig = Math.floor(i / parLigne);
        sl.addText(m, { shape: "roundRect", rectRadius: 0.15, x: x + col * (cw + 0.25), y: y + lig * (ch + 0.2), w: cw, h: ch, fill: { color: "FFFFFF" }, line: { color: C.accent1, width: 2.5 }, fontSize: fsCarte, bold: true, color: C.text1, align: "center", valign: "middle", rtlMode: rtl, objectName: "Carte " + (i + 1) });
      });
      break;
    }
    case "bandes": {
      const bh = Math.min(0.7, h / b.v.length - 0.25), bw = w - 1.6;
      b.v.forEach((bd, k) => {
        const yy = y + k * (bh + 0.25), pw = bw / bd.d;
        for (let i = 0; i < bd.d; i++) sl.addShape("rect", { x: x + i * pw, y: yy, w: pw, h: bh, fill: { color: i < bd.n ? (bd.couleur || "4F9FD6") : "FFFFFF" }, line: { color: "1D2733", width: 1.5 }, objectName: "Part " + (k + 1) + "-" + (i + 1) });
        sl.addText(bd.label || bd.n + "/" + bd.d, { x: x + bw + 0.2, y: yy, w: 1.4, h: bh, fontSize: 24, bold: true, color: C.text1, valign: "middle", isTextBox: true, objectName: "Fraction " + (k + 1) });
      });
      break;
    }
    case "droite": {
      const v = b.v, n = v.d * (v.max || 1), L = w - 0.6, yy = y + h / 2;
      sl.addShape("line", { x: x + 0.3, y: yy, w: L, h: 0, line: { color: "1D2733", width: 2.5 }, objectName: "Droite" });
      for (let i = 0; i <= n; i++) {
        const xx = x + 0.3 + (L * i) / n, gros = i % v.d === 0;
        sl.addShape("line", { x: xx, y: yy - (gros ? 0.18 : 0.1), w: 0, h: gros ? 0.36 : 0.2, line: { color: "1D2733", width: gros ? 2.5 : 1.5 } });
        if (gros) sl.addText(String(i / v.d), { x: xx - 0.4, y: yy + 0.22, w: 0.8, h: 0.4, fontSize: 20, align: "center", isTextBox: true });
      }
      (v.points || []).forEach(p => {
        const xx = x + 0.3 + (L * (p.n / p.d)) / (v.max || 1);
        sl.addShape("ellipse", { x: xx - 0.09, y: yy - 0.09, w: 0.18, h: 0.18, fill: { color: "C0392B" }, line: { color: "C0392B" } });
        sl.addText(p.label || p.n + "/" + p.d, { x: xx - 0.5, y: yy - 0.7, w: 1, h: 0.4, fontSize: 20, bold: true, color: "C0392B", align: "center", isTextBox: true });
      });
      break;
    }
    case "grille": {
      const c = Math.min(h, 3.4) / 10, x0 = x + (w - c * 10) / 2;
      for (let i = 0; i < 100; i++) sl.addShape("rect", { x: x0 + (i % 10) * c, y: y + Math.floor(i / 10) * c, w: c, h: c, fill: { color: i < b.v.cases ? "E67E22" : "FFFFFF" }, line: { color: "1D2733", width: 0.75 } });
      break;
    }
    case "tableau": {
      const rows = [b.v.entetes.map(e => ({ text: e, options: { bold: true, fill: { color: "EEF2F5" }, align: "center" } }))].concat(b.v.lignes.map(l => l.map(c => ({ text: c, options: { align: "center" } }))));
      if (rtl) rows.forEach(r => r.reverse());
      sl.addTable(rows, { x, y, w, colW: Array(b.v.entetes.length).fill(w / b.v.entetes.length), color: "1D2733", border: { type: "solid", pt: 1, color: "8896A5" }, rowH: Math.min(0.6, h / rows.length), fontSize: rows.length > 5 ? 18 : 22 });
      break;
    }
  }
}

/* Ajoute des animations « Apparaître » au clic sur les formes nommées Aide / Correction. */
async function ajouterAnimations(fichier, animations) {
  const zip = await JSZip.loadAsync(fs.readFileSync(fichier));
  for (let i = 0; i < animations.length; i++) {
    const noms = animations[i];
    if (!noms.length) continue;
    const chemin = "ppt/slides/slide" + (i + 2) + ".xml";
    let xml = await zip.file(chemin).async("string");
    const ids = noms.map(nom => {
      const m = xml.match(new RegExp('<p:cNvPr id="(\\d+)" name="' + nom + '"'));
      return m ? m[1] : null;
    }).filter(Boolean);
    if (!ids.length) continue;
    let n = 3;
    const clics = ids.map(spid => {
      const a = n; n += 4;
      return '<p:par><p:cTn id="' + a + '" fill="hold"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst><p:childTnLst><p:par><p:cTn id="' + (a + 1) + '" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst><p:par><p:cTn id="' + (a + 2) + '" presetID="1" presetClass="entr" presetSubtype="0" fill="hold" grpId="0" nodeType="clickEffect"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst><p:set><p:cBhvr><p:cTn id="' + (a + 3) + '" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn><p:tgtEl><p:spTgt spid="' + spid + '"/></p:tgtEl><p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr><p:to><p:strVal val="visible"/></p:to></p:set></p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>';
    }).join("");
    const timing = '<p:timing><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst><p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>' + clics +
      '</p:childTnLst></p:cTn><p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst><p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq></p:childTnLst></p:cTn></p:par></p:tnLst><p:bldLst>' +
      ids.map(id => '<p:bldP spid="' + id + '" grpId="0" animBg="1"/>').join("") + "</p:bldLst></p:timing>";
    /* Ordre imposé par le schéma : cSld, clrMapOvr, transition, timing, extLst. */
    if (xml.indexOf("</p:clrMapOvr>") >= 0) xml = xml.replace("</p:clrMapOvr>", "</p:clrMapOvr>" + timing);
    else xml = xml.replace("</p:cSld>", "</p:cSld>" + timing);
    zip.file(chemin, xml);
  }
  /* Retire les entrées « dossier » du ZIP (refusées par certains services de co-édition). */
  const propre = new JSZip();
  for (const k of Object.keys(zip.files)) if (!zip.files[k].dir) propre.file(k, await zip.files[k].async("uint8array"), { createFolders: false });
  fs.writeFileSync(fichier, await propre.generateAsync({ type: "nodebuffer", compression: "DEFLATE" }));
}

(async () => {
  for (const s of SEANCES) {
    if (seul && s.id !== seul) continue;
    console.log("PPTX :", await genererSeance(s));
  }
})().catch(e => { console.error(e); process.exit(1); });
