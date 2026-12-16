/* Génère le cahier des charges Word (docx) du dispositif de soutien prolongé 5AEP-6AEP.
 * Sources : data/programme-annuel.js, data/seances-programme.js, notes de lecture du guide.
 * Usage : node outils/generer-cdc.js [fichier_sortie.docx]
 */
const path = require("path");
const fs = require("fs");
const D = require("docx");
const RACINE = path.join(__dirname, "..");
const P = require(path.join(RACINE, "data/programme-annuel.js"));
const S = require(path.join(RACINE, "data/seances-programme.js"));
const SORTIE = process.argv[2] || path.join(RACINE, "ressources/Cahier des charges - soutien prolongé 5AEP-6AEP.docx");

const W = 9638, VERT = "137A4B", BLEU = "1E4DB0", GRIS = "5D6B72";
const bord = { style: D.BorderStyle.SINGLE, size: 4, color: "9AA6B2" };
const BORDS = { top: bord, bottom: bord, left: bord, right: bord };
const ar = t => /[\u0621-\u064A]/.test(t) && (t.match(/[\u0621-\u064A]/g) || []).length > (t.match(/[A-Za-zÀ-ÿ]/g) || []).length;
const run = (t, o = {}) => new D.TextRun({ text: String(t), bold: o.bold, italics: o.italics, color: o.color, size: o.size, font: "Arial", rightToLeft: ar(String(t)) });
const p = (t, o = {}) => new D.Paragraph({ bidirectional: typeof t === "string" && ar(t), alignment: o.align, spacing: { after: o.after == null ? 100 : o.after }, children: Array.isArray(t) ? t : [run(t, o)] });
const h1 = t => new D.Paragraph({ heading: D.HeadingLevel.HEADING_1, children: [run(t)] });
const h2 = t => new D.Paragraph({ heading: D.HeadingLevel.HEADING_2, children: [run(t)] });
const puce = t => new D.Paragraph({ numbering: { reference: "puces", level: 0 }, bidirectional: ar(t), spacing: { after: 50 }, children: [run(t)] });
const lib = (l, t) => p([run(l + " : ", { bold: true }), run(t)]);
const cell = (c, w, fond, o = {}) => new D.TableCell({ width: { size: w, type: D.WidthType.DXA }, borders: BORDS, shading: fond ? { type: D.ShadingType.CLEAR, color: "auto", fill: fond } : undefined, margins: { top: 50, bottom: 50, left: 90, right: 90 }, children: (Array.isArray(c) ? c : [c]).map(x => typeof x === "string" ? p(x, Object.assign({ after: 0, size: o.size || 18 }, o)) : x) });
function table(entetes, lignes, ws) {
  ws = ws.slice(); ws[ws.length - 1] = W - ws.slice(0, -1).reduce((a, b) => a + b, 0);
  return new D.Table({ width: { size: W, type: D.WidthType.DXA }, columnWidths: ws, rows:
    [new D.TableRow({ tableHeader: true, children: entetes.map((e, i) => cell(e, ws[i], "DCEFE5", { bold: true })) })]
      .concat(lignes.map((l, k) => new D.TableRow({ cantSplit: true, children: l.map((c, i) => cell(c, ws[i], k % 2 ? "F6F8F8" : null)) }))) });
}

/* --------------------------------------------------------------- calendrier par défaut */
function dates() {
  const vac = new Set(P.calendrier.vacances), r = [];
  let d = new Date(P.calendrier.debut + "T12:00:00Z");
  for (let s = 1; s <= P.calendrier.semaines; s++) {
    while (vac.has(d.toISOString().slice(0, 10))) d = new Date(d.getTime() + 7 * 864e5);
    r.push(new Date(d)); d = new Date(d.getTime() + 7 * 864e5);
  }
  return r;
}
const fmt = d => d.toLocaleDateString("fr-FR", { day: "2-digit", month: "2-digit", year: "numeric", timeZone: "UTC" });
const CAL = dates();

/* --------------------------------------------------------------- prescriptions du guide */
const CORRESP = [
  ["Public visé", "Élèves repérés par les tests passés à l'issue du soutien intensif (TaRL) ; seuils de l'annexe (niveaux Débutant / Lettre / Mot simple / Mot avancé ; مبتدئ / حرف / كلمة ; maths : nombre à un chiffre, deux chiffres, addition, soustraction).", "p. 3, 5, 16-18, annexe p. 28", "Fiche élève : niveau de départ par discipline ; semaine 1 = évaluation diagnostique dans les 3 disciplines.", "Conforme ; seuils chiffrés de l'annexe illisibles dans la version consultée : à vérifier."],
  ["Priorité d'inscription", "Élèves en difficulté dans les 3 disciplines, puis en maths et français, puis en français.", "p. 5", "Liste triée par nombre de disciplines en difficulté (écran Élèves).", "Conforme."],
  ["Formation des groupes", "20 élèves au plus par groupe, de préférence de même niveau ; groupe mixte 5e-6e : kit du niveau inférieur ; inscription sur Massar.", "p. 6", "Deux groupes séparés (5AEP, 6AEP) ; alerte au-delà de 20 élèves. L'inscription Massar reste hors logiciel.", "Conforme ; listes réelles attendues."],
  ["Volume horaire", "Au moins 3 h par semaine par élève, au moins 1 h par discipline ; blocs de 30 min possibles ; maths en 60 min ou 2 × 30 min.", "p. 6, 17", "Chaque groupe reçoit 3 × 75 min d'arabe, 60 + 45 min de français, 2 × 60 min de maths = 7 h 30 / semaine ; chaque enseignant assure 7 h 30 (2 groupes).", "Conforme (au-dessus du minimum)."],
  ["Phases", "Phase 1 de 12 semaines liée aux phases 1-2 du curriculum ; phase 2 avec les phases 3-4 ; phase 3 avec la phase 5.", "p. 4", "Semaines 1-12 = phase 1 ; 13-20 = phase 2 ; 21-24 = phase 3 et bilan (fin juin).", "Conforme pour la phase 1 ; contenus des phases 2-3 non détaillés : adaptation locale."],
  ["Programmation hebdomadaire", "Tableaux de la phase 1 : arabe (thèmes et structures), français (un tableau commun 5e-6e), maths.", "p. 20-21 (arabe), p. 24 (français), p. 26 (maths)", "Titres des semaines 1-12 repris tels quels dans data/programme-annuel.js et dans chaque séance.", "Conforme."],
  ["Principes pédagogiques", "Environnement sécurisant, rétroaction positive, état d'esprit de développement (« pas encore »), projets.", "p. 7, 11-13", "Ouverture « climat sécurisant » dans chaque séance, messages d'encouragement sur les diapositives, projet en fin de séance A.", "Conforme ; un projet différent de ceux du guide demande l'accord de l'inspecteur (p. 13)."],
  ["Ouverture et clôture", "Ouverture 3 à 5 min ; clôture 1 à 3 min.", "p. 8, 10", "Ouverture 5 min ; clôture/vérification 5 à 10 min (inclut le ticket de sortie).", "Clôture allongée pour la vérification finale demandée : adaptation."],
  ["Test de prérequis et scénarios", "Test court (≈ 5 min) puis choix du scénario selon le taux de réussite.", "p. 15, 18-19", "Étape « Évaluation des prérequis et choix du scénario » (5-10 min) ; le logiciel propose le scénario 1 ou 2.", "Seuils de réussite non lisibles : à vérifier."],
  ["Séance d'arabe", "Déroulement type 5 + 5 + 40 + 10 min (lecture de mots, de phrases, de paragraphe, écriture).", "p. 16", "Créneaux de 75 min : même ordre (ouverture, test, lecture, exercices, dictée, projet) avec 15 min de plus pour la lecture répétée.", "Adaptation des durées à 75 min."],
  ["Séance de français", "Durées 5, 10, 15, 10, 15 min avec photo-fiches.", "p. 15", "Séance A (60 min) : 5, 10, 15, 10, 15, 5 ; séance B (45 min) de lecture guidée et compréhension.", "Conforme pour A ; B ajoutée pour atteindre le volume."],
  ["Séance de maths", "Prérequis, activités de soutien (manipulation, représentation), entraînement, projet ; deux scénarios.", "p. 17-19", "Séance A conforme ; séance B de consolidation avec exemple résolu animé (Manim), exercices gradués et ticket de sortie.", "Conforme ; B = adaptation."],
  ["Tests de vérification", "Tests en semaines 6 et 12 (maths, français).", "p. 24, 26", "S1 diagnostic ; S6 et S12 tests du guide ; S18 test de phase 2 ; S24 bilan final (3 disciplines).", "S18 et S24 = adaptation."],
  ["Kit de l'enseignant", "Guide, fiche de séance, photo-fiches, présentation PowerPoint.", "p. 14", "Pour chaque séance : fiche Word (fiche enseignant, fiche élève, corrigé) et PowerPoint modifiable ; ouverture directe dans le logiciel.", "Conforme ; les photo-fiches officielles restent à utiliser si disponibles."],
  ["Suivi", "Cahier d'activités, registre de présence, grille de suivi des acquis.", "p. 6, 11-13", "Présences, grille de suivi par élève et cahier-journal imprimable (modèle TARL de l'école).", "Conforme."]
];

const A_VERIFIER = [
  "Seuils chiffrés de l'annexe (p. 28) et taux de réussite déclenchant les scénarios (p. 15, 18-19) : le texte n'est pas lisible dans la version consultée.",
  "Durées exactes de la séance de français p. 15 (lecture partielle de la mise en page).",
  "Contenus officiels des phases 2 et 3 : le guide ne les détaille pas ; les semaines 13 à 24 sont une adaptation alignée sur les leçons de la période.",
  "Édition 2026-2027 : la version consultée est celle de 2025-2026 ; vérifier auprès de la direction ou de l'inspection qu'aucune nouvelle édition ne la remplace.",
  "Dates réelles : première semaine d'intervention, semaines de vacances et emploi du temps de l'école (les dates de ce document sont des valeurs par défaut)."
];

/* --------------------------------------------------------------- document */
function contenu() {
  const c = [];
  c.push(p("École ELHOUAOUES · Direction provinciale d'Ouezzane · AREF Tanger-Tétouan-Al Hoceïma", { color: GRIS, size: 18 }));
  c.push(new D.Paragraph({ heading: D.HeadingLevel.TITLE, children: [run("Cahier des charges")] }));
  c.push(p("Dispositif de soutien prolongé 5AEP et 6AEP : arabe, français, mathématiques — de la première semaine d'intervention à la dernière semaine de juin", { bold: true, size: 26, color: VERT }));
  c.push(p("Version du " + fmt(new Date()) + " · document modifiable", { italics: true, color: GRIS }));

  c.push(h1("1. Source officielle"));
  c.push(lib("Titre (couverture)", "دليل الأستاذ(ة) خاص ببرنامج الدعم الممتد بمؤسسات الريادة خلال السنة الدراسية 2026-2025"));
  c.push(lib("Mention", "نسخة موجهة لأستاذات و أساتذة المؤسسات التعليمية الرائدة — l'émetteur n'est pas nommé sur la couverture ; le guide renvoie à la note ministérielle du 24 octobre 2025."));
  c.push(lib("Adresse", P.guide.url));
  c.push(lib("Consulté le", "16/12/2026"));
  c.push(lib("Copie locale", "Logiciel de soutien/Guide - soutien prolongé 2025-2026.pdf (dossier Téléchargements), à côté de l'installateur."));
  c.push(p("Chaque décision pédagogique ci-dessous cite la page du guide qui la fonde. Ce qui n'est pas prescrit par le guide est signalé comme « adaptation locale ».", { italics: true }));

  c.push(h1("2. Public et objectifs"));
  c.push(puce("Élèves de 5AEP et de 6AEP de l'école repérés à l'issue du soutien intensif (guide p. 3, 5)."));
  c.push(puce("Objectif général : consolider la lecture (arabe, français) et le calcul jusqu'au niveau attendu, en parallèle des phases du curriculum (p. 4)."));
  c.push(puce("Objectifs observables : chaque séance fixe un objectif mesurable vérifié en fin de séance (ticket de sortie, lecture chronométrée, items corrigés)."));

  c.push(h1("3. Groupes et enseignants"));
  c.push(table(["Groupe", "Niveau", "Arabe", "Français + maths", "Effectif"], [
    ["Groupe 5AEP", "5e année", "Mohamed", "Mounaim", "≤ 20 (liste à fournir)"],
    ["Groupe 6AEP", "6e année", "Mohamed", "Mounaim", "≤ 20 (liste à fournir)"]
  ], [1800, 1400, 1800, 2200, 2400]));
  c.push(p("Groupes de même niveau, comme le recommande le guide (p. 6).", { italics: true }));

  c.push(h1("4. Volume horaire"));
  c.push(table(["Discipline", "Format par groupe et par semaine", "Minutes", "Enseignant"], [
    ["Arabe", "3 séances de 75 min (A mots et phrases, B phrases et paragraphe, C lecture répétée, compréhension, langue)", "225", "Mohamed"],
    ["Français", "Séance A 60 min (guide) + séance B 45 min (lecture guidée et compréhension)", "105", "Mounaim"],
    ["Mathématiques", "Séance A 60 min (guide) + séance B 60 min (consolidation animée)", "120", "Mounaim"]
  ], [1600, 5000, 1000, 2038]));
  c.push(p("Calcul : Mohamed 225 min × 2 groupes = 450 min = 7 h 30 ; Mounaim (105 + 120) min × 2 groupes = 450 min = 7 h 30. Chaque élève reçoit 7 h 30 par semaine, au-dessus du minimum de 3 h et d'1 h par discipline (p. 6). Vérifié automatiquement sur les 24 semaines.", { bold: true }));

  c.push(h1("5. Progression jusqu'à juin"));
  P.phases.forEach(ph => c.push(lib(ph.titre + " (semaines " + ph.semaines[0] + "-" + ph.semaines[1] + ")", ph.guide)));
  c.push(p("Calendrier par défaut : début le " + fmt(CAL[0]) + ", vacances sautées (" + P.calendrier.vacances.map(v => fmt(new Date(v + "T12:00:00Z"))).join(", ") + "), dernière semaine le " + fmt(CAL[CAL.length - 1]) + ". Ces dates se changent dans le logiciel (Paramètres) et dans la grille Excel.", { italics: true }));
  const ev = { diagnostic: "Diagnostic", controle: "Test de vérification", bilan: "Bilan final" };
  c.push(table(["Sem.", "Lundi", "Français (5e et 6e)", "Arabe 5e", "Arabe 6e", "Maths 5e", "Maths 6e", "Éval."], P.fr.map((f, i) => [
    String(i + 1), fmt(CAL[i]).slice(0, 5), f.titre, P.ar5[i].titre, P.ar6[i].titre, P.ma5[i].titre, P.ma6[i].titre, ev[P.evaluations[i + 1]] || ""
  ]), [500, 700, 1700, 1500, 1500, 1350, 1350, 1038]));

  c.push(h1("6. Diagnostic et suivi"));
  c.push(puce("Semaine 1 : évaluation diagnostique dans les 3 disciplines ; le niveau de départ de chaque élève est saisi dans le logiciel (p. 5, 16-18)."));
  c.push(puce("Chaque séance commence par un test de prérequis (5-10 min) qui oriente vers le scénario 1 ou 2 (p. 15, 18-19)."));
  c.push(puce("Semaines 6 et 12 : tests de vérification du guide ; semaine 18 : test de phase 2 ; semaine 24 : bilan final (adaptation)."));
  c.push(puce("Après chaque test : reprise ciblée la semaine suivante pour les élèves non encore réussis (le cahier-journal enregistre la reprise)."));
  c.push(puce("Grille de suivi : résultat par séance (réussi / pas encore), présence, observations."));

  c.push(h1("7. Scénario type d'une séance (enseignement explicite)"));
  c.push(table(["Moment", "Contenu", "Référence"], [
    ["Ouverture (5 min)", "Climat sécurisant, rappel, objectif dit aux élèves", "p. 8"],
    ["Test de prérequis (5-10 min)", "3 items rapides ; choix du scénario", "p. 15, 18"],
    ["Modelage", "Démonstration commentée (« je fais, je dis ce que je pense »)", "p. 15-17"],
    ["Pratique guidée", "Exercices faits ensemble ; aides datées : difficulté traitée + moment d'utilisation", "p. 15-17"],
    ["Pratique autonome", "Exercices gradués, aides retirées progressivement", "p. 15-17"],
    ["Vérification finale", "Ticket de sortie corrigé, critère de réussite chiffré", "p. 10-11"],
    ["Clôture / projet", "Projet de l'unité, félicitations, « pas encore »", "p. 10-13"]
  ], [2500, 5000, 2138]));
  c.push(h2("Lecture (arabe et français)"));
  c.push(p("Précision du déchiffrage, groupes de sens marqués par « / » (pause courte) et « // » (pause longue), ponctuation et intonation, compréhension par questions graduées (littérale, inférentielle, critique) avec l'indice qui montre où chercher. Démarche : modèle oral de l'enseignant, lectures guidées puis répétées, lecture autonome. En 6AEP, l'arabe est vocalisé partiellement (chadda, tanwin, voyelle finale) avec la version entièrement vocalisée comme aide ; en 5AEP, vocalisation complète."));
  c.push(h2("Mathématiques"));
  c.push(p("Manipulation → représentation (bandes, droites, tableaux, schémas) → écriture → application. Exemples résolus, exercices gradués, aides ciblées. Chaque séance B projette une animation Manim (27 animations) associée à une consigne d'observation et à une question dont la réponse est révélée au clic."));

  c.push(h1("8. Ressources produites"));
  c.push(puce("336 séances programmées (arabe 144, français 96, maths 96) : fiche enseignant, fiche élève et corrigé (Word), diaporama PowerPoint modifiable."));
  c.push(puce("27 animations de mathématiques (MP4), intégrées aux PowerPoint des séances B et à la projection du logiciel."));
  c.push(puce("Grille de programmation Excel modifiable (une ligne par séance)."));
  c.push(puce("Textes de lecture originaux en contexte marocain ; corrigés avec indices."));

  c.push(h1("9. Cahier-journal"));
  c.push(p("Repris du modèle « Cahier journal-TARL » de l'école (établissement ELHOUAOUES). Chaque entrée affiche séparément : date, jour, période, séance ; puis enseignant, groupe, niveau, discipline, créneau, durée, objectif, étapes, ressources. Pré-rempli depuis l'emploi du temps et la fiche ; après la séance : réalisé, difficultés, reprises. Export A4 imprimable avec observations, signature de l'enseignant, visa du directeur et cachet de l'inspecteur."));

  c.push(h1("10. Fonctions du logiciel"));
  ["Deux espaces : Mounaim (français, maths) et Mohamed (arabe), protégés par un code à 4 chiffres choisi à la première connexion ; chacun voit les deux groupes, ses créneaux, ses séances, ses diaporamas et son cahier-journal.",
    "Programme par semaine (1 à 24) avec dates calculées depuis la date de début et les vacances (modifiables).",
    "Séance : fiche détaillée, projection plein écran (aide et corrigé révélés au clic, animation chargée seulement à l'affichage), ouverture directe du PowerPoint et du Word.",
    "Élèves, présences, suivi des acquis, cahier-journal imprimable.",
    "Fonctionne hors ligne sur Mac et Windows ; données enregistrées sur l'ordinateur, sauvegarde par fichier."].forEach(t => c.push(puce(t)));

  c.push(h1("11. Critères de validation"));
  ["Chaque séance programmée jusqu'en juin a sa fiche Word et son PowerPoint, qui s'ouvrent sans réparation.",
    "Volume : 7 h 30 par enseignant et par semaine, sur les 24 semaines.",
    "Cohérence programme ↔ séances ↔ emploi du temps ↔ cahier-journal (mêmes titres, mêmes durées).",
    "L'arabe s'affiche de droite à gauche, vocalisé, dans le logiciel, les PowerPoint et les Word.",
    "Les animations se lisent en projection ; le cahier-journal s'imprime sur une page A4.",
    "Les deux comptes ne voient que leurs disciplines."].forEach(t => c.push(puce(t)));

  c.push(h1("12. Adaptations locales"));
  ["Créneaux : 75 min en arabe, 60 + 45 min en français, 2 × 60 min en maths (volume du dispositif : 7 h 30 par enseignant).",
    "Exemples et textes : vie quotidienne marocaine (souk, coopérative, école, fêtes, patrimoine).",
    "Aides : chaque aide nomme la difficulté traitée et le moment où l'utiliser, puis s'efface en pratique autonome.",
    "Semaines 13 à 24 : progression alignée sur les leçons de la période (le guide ne détaille pas ces phases)."].forEach(t => c.push(puce(t)));

  c.push(h1("13. Correspondance prescriptions du guide ↔ mise en œuvre"));
  c.push(table(["Domaine", "Prescription du guide", "Page", "Mise en œuvre", "Statut"], CORRESP, [1300, 2900, 1100, 2700, 1638]));

  c.push(h1("14. Points à vérifier"));
  A_VERIFIER.forEach(t => c.push(puce(t)));
  return c;
}

const doc = new D.Document({
  creator: "Logiciel de soutien 5AEP-6AEP", title: "Cahier des charges — soutien prolongé 5AEP-6AEP",
  styles: { default: { document: { run: { font: "Arial", size: 21 } } }, paragraphStyles: [
    { id: "Title", name: "Title", basedOn: "Normal", run: { font: "Arial", size: 48, bold: true, color: "0B4D2F" }, paragraph: { spacing: { after: 120 } } },
    { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true, run: { font: "Arial", size: 30, bold: true, color: VERT }, paragraph: { spacing: { before: 300, after: 120 }, keepNext: true, outlineLevel: 0 } },
    { id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal", quickFormat: true, run: { font: "Arial", size: 24, bold: true, color: BLEU }, paragraph: { spacing: { before: 200, after: 80 }, keepNext: true, outlineLevel: 1 } }
  ] },
  numbering: { config: [{ reference: "puces", levels: [{ level: 0, format: D.LevelFormat.BULLET, text: "•", alignment: D.AlignmentType.LEFT, style: { paragraph: { indent: { left: 500, hanging: 260 } } } }] }] },
  sections: [{ properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 1134, bottom: 1134, left: 1134, right: 1134 } } },
    footers: { default: new D.Footer({ children: [new D.Paragraph({ alignment: D.AlignmentType.CENTER, children: [new D.TextRun({ text: "Cahier des charges · soutien prolongé 5AEP-6AEP · page ", size: 16, font: "Arial", color: "808080" }), new D.TextRun({ children: [D.PageNumber.CURRENT], size: 16, font: "Arial", color: "808080" })] })] }) },
    children: contenu() }]
});
D.Packer.toBuffer(doc).then(b => { fs.writeFileSync(SORTIE, b); console.log("CDC :", SORTIE, S.length + " séances"); });
