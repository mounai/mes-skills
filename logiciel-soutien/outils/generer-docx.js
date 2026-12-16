/* Génère, pour chaque séance pilote, un document Word modifiable :
 *   1. fiche enseignant complète, 2. fiche d'exercices élève, 3. corrigé expliqué.
 * Les séances en arabe sont mises en page de droite à gauche.
 * Usage : node outils/generer-docx.js [dossier_sortie]
 */
const path = require("path");
const fs = require("fs");
const D = require("docx");
const RACINE = path.join(__dirname, "..");
const SEANCES = fs.readdirSync(path.join(RACINE, "data")).filter(f => /^seances.*\.js$/.test(f)).sort().reduce((t, f) => t.concat(require(path.join(RACINE, "data", f))), []);
const REF = require(path.join(RACINE, "data/referentiel.js"));
const SORTIE = process.argv[2] || path.join(RACINE, "ressources/fiches");
const W = 9638;
const bord = { style: D.BorderStyle.SINGLE, size: 6, color: "808080" };
const BORDS = { top: bord, bottom: bord, left: bord, right: bord };

/* Dans une fiche d'arabe, les consignes pour l'enseignant restent en français : le sens d'écriture
 * de chaque paragraphe suit la langue majoritaire de son texte. */
function majoritairementArabe(t) {
  const s = String(t == null ? "" : t);
  return (s.match(/[\u0621-\u064A]/g) || []).length >= (s.match(/[A-Za-zÀ-ÿ]/g) || []).length;
}
function fabrique(rtlDoc) {
  const sens = (t, o) => o.rtl || (rtlDoc && (Array.isArray(t) || majoritairementArabe(t)));
  const run = (t, o = {}) => new D.TextRun({ text: String(t == null ? "" : t), bold: o.bold, italics: o.italics, size: o.size, color: o.color, font: "Arial", rightToLeft: sens(t, o) });
  const p = (t, o = {}) => new D.Paragraph({ bidirectional: sens(t, o), alignment: o.align, spacing: { after: o.after == null ? 80 : o.after }, heading: o.heading, children: Array.isArray(t) ? t : [run(t, o)] });
  const h1 = t => p(t, { heading: D.HeadingLevel.HEADING_1 });
  const h2 = t => p(t, { heading: D.HeadingLevel.HEADING_2 });
  const puce = (t, o = {}) => new D.Paragraph({ bidirectional: sens(t, o), numbering: { reference: "puces", level: 0 }, spacing: { after: 40 }, children: [run(t, o)] });
  const num = (t, ref) => new D.Paragraph({ bidirectional: sens(t, {}), numbering: { reference: ref || "numeros", level: 0 }, spacing: { after: 40 }, children: [run(t)] });
  const cellule = (contenu, w, fond, o = {}) => new D.TableCell({ width: { size: w, type: D.WidthType.DXA }, borders: BORDS, shading: fond ? { type: D.ShadingType.CLEAR, color: "auto", fill: fond } : undefined, margins: { top: 60, bottom: 60, left: 100, right: 100 }, children: (Array.isArray(contenu) ? contenu : [contenu]).map(c => typeof c === "string" ? p(c, o) : c) });
  const tableau = (entetes, lignes, largeurs) => {
    const ws = largeurs || entetes.map(() => Math.floor(W / entetes.length));
    ws[ws.length - 1] = W - ws.slice(0, -1).reduce((a, b) => a + b, 0);
    return new D.Table({ width: { size: W, type: D.WidthType.DXA }, columnWidths: ws, visuallyRightToLeft: rtlDoc, rows: (entetes.some(Boolean) ? [new D.TableRow({ tableHeader: true, children: entetes.map((e, i) => cellule(e, ws[i], "E8EDF1", { bold: true })) })] : []).concat(lignes.map(l => new D.TableRow({ children: l.map((c, i) => cellule(c, ws[i])) }))) });
  };
  return { run, p, h1, h2, puce, num, tableau, cellule };
}

function document(s) {
  const rtl = s.dir === "rtl";
  const F = fabrique(rtl), Ffr = fabrique(false);
  const disc = REF.disciplines[s.discipline].nom;
  const enf = [];
  /* ---------- 1. Fiche enseignant (en français, contenus élèves dans leur langue) ---------- */
  enf.push(Ffr.p(s.niveau + " · " + disc + " · " + s.duree + " min", { color: "5B6675" }));
  enf.push(Ffr.h1("Fiche enseignant"));
  enf.push(F.p(s.titre, { bold: true, size: 30 }));
  enf.push(Ffr.tableau(["Rubrique", "Contenu"], [
    ["Compétence ciblée", [F.p(s.competence)]],
    ["Objectif observable", s.objectif],
    ["Prérequis", s.prerequis.map(x => Ffr.puce(x))],
    ["Matériel", s.materiel.map(x => Ffr.puce(x))],
    ["Durée", s.duree + " minutes"]
  ].concat(s.programme ? [
    ["Semaine / créneau", "Semaine " + s.semaine + " · créneau " + s.slot + " · phase " + s.phase + (s.evaluation ? " · " + ({ diagnostic: "évaluation diagnostique", controle: "test de vérification", bilan: "bilan de fin d'année" })[s.evaluation] : "")],
    ["Enseignant", s.enseignantRole === "ar" ? "Mohamed (arabe)" : "Mounaim (français et mathématiques)"],
    ["Type de séance", s.typeSeance || ""],
    ["Difficulté ciblée", s.difficulte || ""]
  ] : []).concat(s.animation ? [["Animation projetée", [Ffr.p(s.animation.titre + " (" + s.animation.fichier + ")", { bold: true }), Ffr.p("À observer : " + s.animation.observer), Ffr.p("Question : " + s.animation.question), Ffr.p("Réponse attendue : " + s.animation.reponse)]]] : []), [2600, W - 2600]));
  if (s.alignement) {
    enf.push(Ffr.h2("Alignement sur les documents officiels"));
    enf.push(Ffr.p((s.alignement.statut === "verifie" ? "Alignement vérifié avec les références consultées. " : "ALIGNEMENT À VÉRIFIER. ") + s.alignement.note));
    (s.alignement.refs || []).forEach(id => { const r = REF.references.find(x => x.id === id); if (r) enf.push(Ffr.puce(r.titre + " — " + r.emetteur + (r.url ? " (" + r.url + ")" : ""))); });
  }
  if (s.notion) {
    const n = s.notion;
    enf.push(Ffr.h2("La notion"));
    enf.push(Ffr.p(n.definition));
    if (n.vocabulaire && n.vocabulaire.length) enf.push(Ffr.tableau(["Vocabulaire (français)", "المصطلح (العربية)"], n.vocabulaire.map(v => [v.fr, [Ffr.p(v.ar, { rtl: true, align: D.AlignmentType.RIGHT })]])));
    if (n.representations) enf.push(Ffr.p("Représentations", { bold: true })); (n.representations || []).forEach(x => enf.push(Ffr.puce(x)));
    if (n.procedure) enf.push(Ffr.p("Procédure", { bold: true })); (n.procedure || []).forEach(x => enf.push(Ffr.num(x, "proc")));
    if (n.conditions) enf.push(Ffr.p("Conditions d'application", { bold: true })); (n.conditions || []).forEach(x => enf.push(Ffr.puce(x)));
  }
  if (s.texte) {
    enf.push(Ffr.h2("Texte de lecture (groupes de sens marqués par /)"));
    enf.push(F.p(s.texte.titre, { bold: true }));
    enf.push(F.p(s.texte.groupesSens, { size: 26 }));
    if (s.texte.versionVocalisee) { enf.push(Ffr.p("Version entièrement vocalisée (aide)", { bold: true })); enf.push(F.p(s.texte.versionVocalisee, { size: 26 })); }
    if (s.texte.versionAutonome) { enf.push(Ffr.p("Version à lire en autonomie", { bold: true })); enf.push(F.p(s.texte.versionAutonome, { size: 26 })); }
    if (s.texte.motsCles) { enf.push(Ffr.p("Cartes de mots", { bold: true })); enf.push(F.p(s.texte.motsCles.join("   ·   "), { size: 28, bold: true })); }
    if (s.texte.questions) enf.push(Ffr.tableau(["Type", "Question", "Réponse attendue", "Preuve dans le texte"], s.texte.questions.map(q => [q.type, [F.p(q.q)], [F.p(q.r)], [F.p(q.preuve || "")]]), [1700, 2900, 2600, 2438]));
  }
  if (s.regles) { enf.push(Ffr.h2("Règles et stratégies (langage élève)")); s.regles.forEach(x => enf.push(F.puce(x))); }
  if (s.exempleResolu) {
    enf.push(Ffr.h2("Exemple résolu et commenté"));
    enf.push(F.p(s.exempleResolu.enonce, { bold: true }));
    s.exempleResolu.etapes.forEach(x => enf.push(F.num(x, "ex")));
    if (s.exempleResolu.commentaire) enf.push(F.p(s.exempleResolu.commentaire, { italics: true }));
  }
  enf.push(Ffr.h2("Déroulement (démarche explicite)"));
  s.etapes.forEach((e, i) => {
    enf.push(Ffr.p((i + 1) + ". " + e.phase + " — " + e.duree + " min", { bold: true, size: 24, color: "1F5F7A" }));
    const lignes = [
      ["Ce que fait l'enseignant", e.enseignant.map(x => Ffr.puce(x))],
      ["Consignes exactes", e.consignes.map(x => F.puce(x))],
      ["Réponses attendues", e.reponses.map(x => F.puce(x))]
    ];
    if (e.aides && e.aides.length) lignes.push(["Aides prévues", e.aides.map(a => Ffr.p([Ffr.run(a.moment + " : ", { bold: true }), new D.TextRun({ text: a.aide, font: "Arial", rightToLeft: rtl && majoritairementArabe(a.aide) })]))]);
    if (e.retrait) lignes.push(["Retrait de l'aide", e.retrait]);
    enf.push(Ffr.tableau(["", ""], lignes, [2600, W - 2600]));
  });
  enf.push(Ffr.h2("Erreurs fréquentes et aides ciblées"));
  enf.push(Ffr.tableau(["Erreur", "Cause probable", "Aide"], s.erreurs.map(x => [[F.p(x.erreur)], x.cause, [F.p(x.aide)]]), [3200, 2600, W - 5800]));
  enf.push(Ffr.h2("Différenciation"));
  enf.push(Ffr.tableau(["Profil", "Propositions"], s.differenciation.map(x => [x.profil, x.propositions]), [3000, W - 3000]));
  enf.push(Ffr.h2("Vérification rapide des acquis"));
  enf.push(Ffr.tableau(["Question", "Réponse"], s.verification.items.map(x => [[F.p(x.q)], [F.p(x.r)]])));
  enf.push(Ffr.p(s.verification.critere, { italics: true }));

  /* ---------- 2. Fiche d'exercices élève ---------- */
  const eleve = [];
  eleve.push(F.p(rtl ? "الاسم: ____________________   التاريخ: ____________" : "Nom : ____________________   Date : ____________", { after: 200 }));
  eleve.push(F.h1(rtl ? "أنشطة التلميذ(ة)" : "Fiche d'exercices"));
  eleve.push(F.p(s.titre, { bold: true, size: 28 }));
  if (s.texte) eleve.push(F.p(s.texte.versionAutonome || s.texte.groupesSens.replace(/\s*\/+\s*/g, " "), { size: 28, after: 240 }));
  s.exercices.forEach((x, i) => {
    eleve.push(F.p((i + 1) + ". " + x.consigne, { bold: true, after: 60 }));
    eleve.push(F.p(rtl ? "........................................................................................................" : "........................................................................................................", { color: "9AA6B2" }));
    eleve.push(F.p(rtl ? "........................................................................................................" : "........................................................................................................", { color: "9AA6B2", after: 160 }));
  });
  /* ---------- 3. Corrigé ---------- */
  const corr = [F.h1(rtl ? "التصحيح المفسَّر" : "Corrigé expliqué"), F.p(s.titre, { bold: true })];
  s.exercices.forEach((x, i) => {
    corr.push(F.p((i + 1) + ". " + x.consigne, { bold: true, after: 40 }));
    corr.push(F.p([F.run(rtl ? "الجواب: " : "Réponse : ", { bold: true }), F.run(x.r, { color: "2E7D32", bold: true })], {}));
    corr.push(F.p(x.explication, { after: 160 }));
  });

  const page = { size: { width: 11906, height: 16838 }, margin: { top: 1134, bottom: 1134, left: 1134, right: 1134 } };
  const piedDePage = new D.Footer({ children: [new D.Paragraph({ alignment: D.AlignmentType.CENTER, children: [new D.TextRun({ text: s.niveau + " · " + disc + " · page ", size: 16, font: "Arial", color: "808080" }), new D.TextRun({ children: [D.PageNumber.CURRENT], size: 16, font: "Arial", color: "808080" })] })] });
  return new D.Document({
    creator: "Logiciel de soutien 5AEP-6AEP",
    title: s.titre,
    styles: {
      default: { document: { run: { font: "Arial", size: 22 } } },
      paragraphStyles: [
        { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true, run: { font: "Arial", size: 32, bold: true, color: "1F5F7A" }, paragraph: { spacing: { before: 240, after: 120 }, keepNext: true, outlineLevel: 0 } },
        { id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal", quickFormat: true, run: { font: "Arial", size: 26, bold: true, color: "1F5F7A" }, paragraph: { spacing: { before: 200, after: 100 }, keepNext: true, outlineLevel: 1 } }
      ]
    },
    numbering: { config: [
      { reference: "puces", levels: [{ level: 0, format: D.LevelFormat.BULLET, text: "•", alignment: D.AlignmentType.LEFT, style: { paragraph: { indent: { left: 500, hanging: 260 } } } }] },
      { reference: "numeros", levels: [{ level: 0, format: D.LevelFormat.DECIMAL, text: "%1.", alignment: D.AlignmentType.LEFT, style: { paragraph: { indent: { left: 500, hanging: 300 } } } }] },
      { reference: "proc", levels: [{ level: 0, format: D.LevelFormat.DECIMAL, text: "%1.", alignment: D.AlignmentType.LEFT, style: { paragraph: { indent: { left: 500, hanging: 300 } } } }] },
      { reference: "ex", levels: [{ level: 0, format: D.LevelFormat.DECIMAL, text: "%1.", alignment: D.AlignmentType.LEFT, style: { paragraph: { indent: { left: 500, hanging: 300 } } } }] }
    ] },
    sections: [
      { properties: { page }, footers: { default: piedDePage }, children: enf },
      { properties: { page }, footers: { default: piedDePage }, children: eleve },
      { properties: { page }, footers: { default: piedDePage }, children: corr }
    ]
  });
}

(async () => {
  fs.mkdirSync(SORTIE, { recursive: true });
  for (const s of SEANCES) {
    if (process.argv[3] && !s.id.startsWith(process.argv[3])) continue;
    const f = path.join(SORTIE, s.id + ".docx");
    fs.writeFileSync(f, await D.Packer.toBuffer(document(s)));
    console.log("DOCX :", f);
  }
})().catch(e => { console.error(e); process.exit(1); });
