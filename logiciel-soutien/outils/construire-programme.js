/* Construit toutes les séances programmées (S1 à S24) à partir de :
 *   data/programme-annuel.js (programmation), data/contenus/*.js (textes), outils/fabrique/maths.js.
 * Écrit data/seances-programme.js (lu par le logiciel et par les générateurs PowerPoint / Word).
 * Chaque séance suit la démarche explicite (objectif, modelage, pratique guidée, pratique autonome,
 * vérification) dans le cadre de séance du guide (ouverture, prérequis et choix du scénario,
 * remédiation, travail individuel, projet, clôture). Les aides indiquent la difficulté traitée,
 * le moment où elles interviennent et quand elles sont retirées.
 * Usage : node outils/construire-programme.js
 */
"use strict";
const fs = require("fs");
const path = require("path");
const RACINE = path.join(__dirname, "..");
const P = require(path.join(RACINE, "data/programme-annuel.js"));
const FR = require(path.join(RACINE, "data/contenus/fr.js"));
const AR = { "5AEP": require(path.join(RACINE, "data/contenus/ar5.js")), "6AEP": require(path.join(RACINE, "data/contenus/ar6.js")) };
const M = require("./fabrique/maths.js");
const ANIM = require(path.join(RACINE, "data/animations.js"));

const pad = (n) => String(n).padStart(2, "0");
const phaseDe = (s) => P.phases.find(p => s >= p.semaines[0] && s <= p.semaines[1]).id;
const sansBarres = (t) => t.replace(/\s*\/\/\s*/g, " ").replace(/\s*\/\s*/g, " ").replace(/\s+/g, " ").trim();
const ALIGN = (src, note) => ({ statut: src === "guide" ? "guide" : "a_verifier", refs: ["dalil-riyada-2025"], note: (src === "guide" ? "Contenu repris de la programmation de la phase 1 du guide (" : "Choix d'adaptation : le guide annonce cette phase sans en détailler le contenu (") + note + "). À confronter au kit officiel de la semaine s'il est disponible." });
const aide = (difficulte, moment, texte) => ({ moment: moment + " — difficulté : " + difficulte, aide: texte });

/* Vocalisation partielle : on garde la chadda, le tanwîn et la voyelle finale de chaque mot. */
function vocalisationPartielle(t) {
  return t.split(/(\s+)/).map(m => {
    const lettres = m.match(/[\u0621-\u064A][\u064B-\u0652]*/g);
    if (!lettres || lettres.length < 2) return m;
    let res = "", vus = 0;
    for (let i = 0; i < m.length; i++) {
      const c = m[i];
      if (/[\u0621-\u064A]/.test(c)) vus++;
      const derniere = vus >= lettres.length;
      if (/[\u064E\u064F\u0650\u0652]/.test(c) && !derniere) continue;
      res += c;
    }
    return res;
  }).join("");
}
const EVAL = (s) => P.evaluations[s];

/* ======================================================================= FRANÇAIS */
function seanceFR(niv, w, slot) {
  const C = FR[w.s], n = niv === "5AEP" ? "5" : "6", fmt = P.formats.fr.find(f => f.slot === slot);
  const ev = EVAL(w.s), g = w.graphemes.join(", "), id = "p-fr" + n + "-s" + pad(w.s) + "-" + slot;
  const prec = FR[w.s - 1] || null;
  const q6 = niv === "6AEP";
  const questions = C.questions.map((q, i) => ({ type: ["Repérer une information", "Repérer une information", "Relier des informations", "Interpréter / donner son avis"][i], q: q.q, r: q.r, preuve: q.indice }));
  const base = {
    id, programme: true, semaine: w.s, slot, phase: phaseDe(w.s), niveau: niv, discipline: "fr", langue: "fr", dir: "ltr", enseignantRole: "frma",
    duree: fmt.duree, typeSeance: fmt.type, evaluation: (slot === "A" && ev === "diagnostic") || (slot === "B" && ev && ev !== "diagnostic") ? ev : null,
    unite: "Semaine " + w.s, alignement: ALIGN(w.source, "guide p. 24 et p. 15"),
    texte: { titre: w.titre, groupesSens: C.texte, versionAutonome: sansBarres(C.texte), motsCles: C.mots, questions: q6 ? questions : questions.slice(0, 4) },
    regles: [
      "Je regarde bien les lettres : « " + w.graphemes[0] + " » se lit comme on l'a appris, je ne devine pas.",
      "Je lis par groupes de mots ; à « / » petite pause, à « // » grande pause.",
      "Pour répondre, je retrouve la phrase du texte qui donne la réponse (l'indice)."
    ],
    materiel: ["Diaporama projeté", "Fiche élève (photo-fiche) et corrigé", "Ardoises", "Chronomètre pour la lecture répétée", "Thermomètre des émotions (affiche)"]
  };
  if (slot === "A") {
    const diag = ev === "diagnostic";
    return Object.assign(base, {
      titre: (diag ? "Diagnostic et " : "") + w.titre + " — graphèmes " + g,
      competence: "Lire des mots et des phrases contenant " + g + " ; réaliser l'acte de parole « " + w.acte.toLowerCase() + " ».",
      objectif: "À la fin de la séance, l'élève lit sans erreur au moins 6 mots sur 8 et 3 phrases sur 4 contenant " + g + ", et joue le dialogue « " + w.acte.toLowerCase() + " » avec un camarade.",
      prerequis: prec ? ["Lire les mots de la semaine " + (w.s - 1) + " : " + prec.mots.slice(0, 4).join(", ") + "."] : ["Connaître le nom et le son des lettres simples."],
      notion: { definition: "Graphèmes travaillés : " + g + ". " + w.difficulte + ".", procedure: ["Je repère le graphème dans le mot (je l'entoure).", "Je dis le son, puis je lis la syllabe.", "Je lis le mot entier, puis je le relis plus vite.", "Je lis la phrase par groupes de mots."] },
      exempleResolu: { enonce: "Lire le mot « " + C.mots[0] + " ».", etapes: ["J'entoure le graphème connu.", "Je découpe en syllabes et je lis chaque syllabe.", "Je lis le mot entier d'un seul trait."], commentaire: "Je pense à voix haute : « Je ne devine pas, je regarde toutes les lettres. »" },
      etapes: [
        { phase: "Ouverture : climat sécurisant (guide p. 8)", duree: 5, enseignant: ["Accueillir chaque élève par son prénom ; thermomètre des émotions : chacun place son étiquette.", "Annoncer l'objectif : « Aujourd'hui, vous allez lire des mots avec " + g + " et apprendre à " + w.acte.toLowerCase() + ". »"], consignes: ["Montre comment tu te sens aujourd'hui."], reponses: [], aides: [] },
        { phase: diag ? "Test de positionnement (diagnostic initial)" : "Activation des prérequis et choix du scénario", duree: 10, enseignant: diag ? ["Faire lire individuellement : 6 lettres, 6 syllabes, 6 mots simples, 4 mots complexes et une phrase (fiche diagnostic).", "Noter le niveau atteint : débutant, lettre, syllabe, mot simple, mot complexe, phrase (annexe du guide p. 28)."] : ["Lecture rapide sur ardoise des 4 mots de la semaine précédente.", "Si au moins 80 % des élèves réussissent : scénario 2 (phrases et texte). Sinon : scénario 1 (syllabes et mots), reprise des mots de la semaine précédente."], consignes: [diag ? "Lis ce que je te montre, à ton rythme." : "Lis ces mots à voix basse, puis à voix haute quand je te montre."], reponses: prec ? prec.mots.slice(0, 4) : [], aides: [aide("l'élève bloque sur un mot", "pendant le test", "Cacher une partie du mot avec une carte et faire lire syllabe par syllabe.")] },
        { phase: "Remédiation : modelage puis pratique guidée", duree: 15, enseignant: ["Présenter le graphème « " + w.graphemes[0] + " » : le montrer, le dire, le faire répéter ; montrer qu'on l'entend dans « " + C.mots[0] + " ».", "Lire les 8 mots en pensant à voix haute (je repère, je découpe, je lis), puis lecture en écho.", "Pratique guidée : chaque élève lit 2 mots ; la classe valide ; correction immédiate."], consignes: ["Écoute et regarde comment je lis.", "Lis le mot que je montre."], reponses: C.mots, aides: [aide("confusion entre deux graphèmes proches", "dès la première erreur", "Montrer les deux graphèmes côte à côte et lire un mot pour chacun ; le faire relire."), aide("lecture lettre à lettre", "pendant la lecture des mots", "Pointer sous chaque syllabe avec le doigt pour faire glisser la lecture.")], retrait: "Le pointage au doigt est retiré dès que l'élève lit 3 mots d'affilée sans erreur." },
        { phase: "Travail individuel sur photo-fiche", duree: 10, enseignant: ["Distribuer la photo-fiche : entourer le graphème, lire les phrases, remettre une phrase en ordre (puzzle).", "Circuler et écouter chaque élève lire une phrase."], consignes: ["Entoure " + w.graphemes[0] + " dans chaque mot.", "Lis les phrases à ton voisin.", "Remets les mots dans l'ordre pour faire une phrase."], reponses: C.phrases, aides: [aide("phrase trop longue", "pendant la lecture des phrases", "Cacher la fin de la phrase et faire lire groupe par groupe.")], retrait: "Aide retirée pour la dernière phrase, lue seul." },
        { phase: "Projet de séance : jeu de rôle « " + w.acte + " »", duree: 15, enseignant: ["Lire le dialogue modèle en changeant de voix pour chaque personnage.", "Les élèves le jouent par deux, puis changent un mot (lieu, objet, personne).", "Deux binômes le présentent à la classe (préparation du projet théâtre de l'unité)."], consignes: ["Joue le dialogue avec ton camarade.", "Change un mot et rejoue."], reponses: C.dialogue, aides: [aide("élève timide ou bloqué à l'oral", "au moment de jouer", "L'élève lit le dialogue en écho avec l'enseignant avant de le jouer.")] },
        { phase: "Clôture et vérification des acquis", duree: 5, enseignant: ["Ticket de sortie individuel : lire 3 mots et 1 phrase sans aide.", "Noter A / EC / NA dans le suivi ; féliciter les progrès avec des mots précis (« tu as bien lu " + w.graphemes[0] + " »)."], consignes: ["Lis seul ces mots et cette phrase."], reponses: C.dictee.mots.concat([C.phrases[0]]), aides: [] }
      ],
      exercices: C.mots.slice(0, 4).map((m, i) => ({ id: "g" + (i + 1), type: "guidé", consigne: "Lis le mot : " + m, r: m, explication: "Repérer le graphème, découper en syllabes, lire le mot." }))
        .concat(C.phrases.map((p, i) => ({ id: "a" + (i + 1), type: "autonome", consigne: "Lis la phrase : " + p, r: p, explication: "Lire par groupes de mots et respecter la ponctuation." })))
        .concat([{ id: "r1", type: "réinvestissement", consigne: "Complète le dialogue : " + C.dialogue[0], r: C.dialogue[1], explication: "Réponse attendue en lien avec l'acte de parole : " + w.acte.toLowerCase() + "." }]),
      erreurs: [{ erreur: "Lire le graphème lettre par lettre (" + w.graphemes[0] + ").", cause: "Le groupe de lettres n'est pas encore reconnu comme un seul son.", aide: "Carte-son du graphème avec un mot-référence illustré, affichée au tableau." }, { erreur: "Deviner le mot à partir de la première syllabe.", cause: "Lecture trop rapide ou appui sur l'image.", aide: "Cacher l'image ; faire lire toutes les syllabes avec le doigt." }],
      differenciation: [{ profil: "Scénario 1 (moins de 80 % de réussite au test)", propositions: "Syllabes puis mots courts ; 4 mots au lieu de 8 ; lecture en écho." }, { profil: "Scénario 2", propositions: "Phrases et texte de la semaine ; lecture à deux voix." }, { profil: "Élèves rapides", propositions: "Inventer une phrase avec deux mots de la séance et la lire à la classe." }],
      verification: { items: C.dictee.mots.map(m => ({ q: "Lis : " + m, r: m })).concat([{ q: "Lis : " + C.phrases[0], r: C.phrases[0] }]), critere: "A : 4/4 · EC : 3/4 · NA : 2/4 ou moins" },
      diapos: [
        { titre: w.titre, consigne: "Objectif : lire des mots avec " + g + " et " + w.acte.toLowerCase() + ".", blocs: [{ t: "cartes", v: w.graphemes.slice(0, 5) }] },
        { titre: diag ? "Je lis ce que je peux" : "Je me souviens", consigne: diag ? "Lis les lettres, les syllabes puis les mots." : "Lis les mots de la semaine dernière.", blocs: [{ t: "cartes", v: diag ? ["a", "m", "ri", "la", "le lit", "la tomate"] : (prec ? prec.mots.slice(0, 4) : C.mots.slice(0, 4)) }], aide: "Découpe le mot en syllabes avec ton doigt." },
        { titre: "Le son du jour", consigne: "Écoute, regarde, répète : « " + w.graphemes[0] + " ».", blocs: [{ t: "cartes", v: C.mots.slice(0, 4) }], aide: "J'entoure « " + w.graphemes[0] + " » avant de lire." },
        { titre: "Je lis des mots", consigne: "Lis chaque mot. D'abord avec moi, puis seul.", blocs: [{ t: "cartes", v: C.mots }], aide: "Je découpe : syllabe par syllabe, puis le mot entier." },
        { titre: "Je lis des phrases", consigne: "Lis la phrase par groupes de mots.", blocs: [{ t: "liste", v: C.phrases }], aide: "Je fais une pause à la virgule et au point." },
        { titre: "Jouons la scène", consigne: w.acte + " : joue le dialogue avec ton camarade.", blocs: [{ t: "liste", v: C.dialogue }], aide: "Change un mot (le lieu, l'objet) et rejoue." },
        { titre: "Ticket de sortie", consigne: "Lis seul.", blocs: [{ t: "cartes", v: C.dictee.mots }, { t: "p", v: C.phrases[0] }], correction: "Je lis sans erreur : bravo ! Une erreur : on la reprend ensemble." }
      ]
    });
  }
  /* séance B : lecture guidée puis autonome et compréhension */
  const test = base.evaluation;
  return Object.assign(base, {
    titre: (test === "controle" ? "Test de lecture — " : test === "bilan" ? "Bilan final — " : "Lecture et compréhension — ") + w.titre,
    competence: "Lire un texte avec précision, par groupes de sens, en respectant la ponctuation et l'intonation, et répondre à des questions en s'appuyant sur les indices du texte.",
    objectif: "À la fin de la séance, l'élève lit le texte avec au plus 3 erreurs, en marquant les pauses et l'intonation, et répond juste à 3 questions sur 4 en montrant la phrase-indice" + (test ? " (résultats notés pour le " + (test === "bilan" ? "bilan final" : "test de contrôle") + ")" : "") + ".",
    prerequis: ["Lire les mots de la séance A : " + C.mots.slice(0, 4).join(", ") + "."],
    notion: { definition: "Lire, c'est déchiffrer avec précision et comprendre. Les groupes de sens et la ponctuation guident la voix ; les indices du texte prouvent la réponse.", procedure: ["J'écoute la lecture modèle.", "Je lis avec le maître, puis à deux voix.", "Je relis seul : à chaque lecture, je lis plus juste et plus fluide.", "Pour répondre : je souligne le mot-question, je retrouve la phrase-indice, je réponds par une phrase."] },
    exempleResolu: { enonce: C.questions[0].q, etapes: ["Je souligne le mot-question.", "Je cherche dans le texte : « " + C.questions[0].indice + " »", "Je réponds par une phrase : " + C.questions[0].r], commentaire: "Je montre toujours où j'ai trouvé la réponse." },
    etapes: [
      { phase: "Ouverture et rappel", duree: 5, enseignant: ["Rituel d'accueil. Relire ensemble les cartes-mots de la séance A.", "Annoncer : « Aujourd'hui, vous allez lire un texte de mieux en mieux et prouver vos réponses avec le texte. »"], consignes: ["Lis les mots que je montre."], reponses: C.mots.slice(0, 4), aides: [] },
      { phase: "Modèle oral : lecture magistrale commentée", duree: 5, enseignant: ["Lire le texte projeté en exagérant les pauses (/ et //) et l'intonation des ? et !.", "Penser à voix haute : « Là il y a deux barres : c'est la fin d'une phrase, je m'arrête. Un point d'interrogation : ma voix monte. »"], consignes: ["Suis avec ton doigt et écoute ma voix."], reponses: [], aides: [] },
      { phase: "Lectures guidées et répétées", duree: 12, enseignant: ["Lecture en écho (groupe de sens par groupe de sens), puis lecture chorale.", "Lecture à deux voix : un élève lit une phrase, son binôme la suivante ; on échange.", "Troisième lecture individuelle à voix basse ; l'enseignant écoute deux élèves ciblés."], consignes: ["Répète après moi.", "Lis avec ton binôme, une phrase chacun."], reponses: [], aides: [aide("lecture hachée, mot à mot", "pendant la lecture en écho", "Lire le groupe de sens avec l'élève (lecture simultanée), puis le laisser le relire seul."), aide("erreur de déchiffrage sur un mot difficile", "à la première lecture", "Écrire le mot au tableau, le découper en syllabes, le faire relire puis replacer dans la phrase.")], retrait: "Les barres de groupes de sens disparaissent pour la lecture autonome (version sans barres)." },
      { phase: "Compréhension : questions graduées et indices", duree: 13, enseignant: ["Modeler la question 1 : souligner le mot-question, retrouver la phrase-indice, répondre par une phrase.", "Questions 2 et 3 en guidé : les élèves surlignent l'indice avant de répondre.", "Question 4 en autonomie sur la fiche."], consignes: C.questions.map(q => q.q), reponses: C.questions.map(q => q.r), aides: [aide("l'élève répond sans s'appuyer sur le texte", "pendant les questions guidées", "Demander : « Montre-moi la phrase qui le dit. » ; donner le numéro de la ligne si besoin."), aide("question d'interprétation (4)", "en autonomie", "Carte-aide : relier deux phrases du texte avec « parce que ».")], retrait: "Le numéro de ligne n'est plus donné pour la dernière question." },
      { phase: test ? "Lecture autonome évaluée (test)" : "Lecture autonome et vérification", duree: 10, enseignant: ["Chaque élève lit la version sans barres pendant 1 minute ; noter le nombre de mots correctement lus et les erreurs.", "Ticket de sortie : 2 questions sans aide.", "Noter A / EC / NA et les reprises à programmer."], consignes: ["Lis seul le texte pendant une minute.", "Réponds seul aux deux questions."], reponses: [C.questions[1].r, C.questions[2].r], aides: [] }
    ],
    exercices: C.questions.map((q, i) => ({ id: (i < 2 ? "g" : "a") + (i + 1), type: i < 2 ? "guidé" : "autonome", consigne: q.q, r: q.r, explication: "Indice : " + q.indice })).concat([{ id: "r1", type: "réinvestissement", consigne: "Dictée : " + C.dictee.mots.join(", ") + " — " + C.dictee.phrase, r: C.dictee.phrase, explication: "Mots de la semaine ; vérifier les graphèmes " + g + "." }]),
    erreurs: [{ erreur: "Ignorer la ponctuation (lecture sans pause ni intonation).", cause: "L'élève centre son attention sur le déchiffrage.", aide: "Lire d'abord la version avec barres, puis la version sans barres." }, { erreur: "Répondre de mémoire ou au hasard.", cause: "Pas de retour au texte.", aide: "Phrase-clé affichée : « Je cherche la phrase qui le prouve. »" }],
    differenciation: [{ profil: "Lecteurs fragiles", propositions: "Lire les deux premières phrases seulement, avec la version à barres ; questions 1 et 2." }, { profil: "Lecteurs en cours", propositions: "Texte entier avec barres, questions 1 à 3." }, { profil: "Lecteurs fluides", propositions: "Version sans barres, question 4 et une question inventée pour un camarade." }],
    verification: { items: [{ q: "Lecture d'une minute (version sans barres)", r: "Nombre de mots correctement lus ; au plus 3 erreurs" }, { q: C.questions[1].q, r: C.questions[1].r }, { q: C.questions[2].q, r: C.questions[2].r }], critere: "A : lecture fluide et 2/2 · EC : lecture hésitante ou 1/2 · NA : lecture mot à mot et 0/2" },
    diapos: [
      { titre: w.titre, consigne: "Objectif : lire le texte de mieux en mieux et prouver mes réponses.", blocs: [{ t: "cartes", v: ["Je lis juste", "Je fais les pauses", "Je comprends"] }] },
      { titre: "Mots du texte", consigne: "Lis les mots avant de lire le texte.", blocs: [{ t: "cartes", v: C.mots }] },
      { titre: "J'écoute puis je lis", consigne: "Suis avec ton doigt. À « / » petite pause, à « // » grande pause.", blocs: [{ t: "texte", v: C.texte }], aide: "Lis avec moi, groupe par groupe." },
      { titre: "Je lis seul", consigne: "Lis le texte sans les barres.", blocs: [{ t: "p", v: sansBarres(C.texte) }] },
      { titre: "Je comprends", consigne: "Réponds et montre la phrase qui le prouve.", blocs: [{ t: "liste", v: C.questions.slice(0, 2).map(q => q.q) }], aide: C.questions[0].indice + " · " + C.questions[1].indice, correction: C.questions[0].r + " · " + C.questions[1].r },
      { titre: "Je réfléchis", consigne: "Relie les informations du texte.", blocs: [{ t: "liste", v: C.questions.slice(2).map(q => q.q) }], aide: C.questions[2].indice + " · " + C.questions[3].indice, correction: C.questions[2].r + " · " + C.questions[3].r },
      { titre: test ? "Test : lecture d'une minute" : "Ticket de sortie", consigne: "Réponds seul.", blocs: [{ t: "liste", v: [C.questions[1].q, C.questions[2].q] }], correction: C.questions[1].r + " · " + C.questions[2].r }
    ]
  });
}

/* ======================================================================= ARABE */
function seanceAR(niv, w, slot) {
  const C = AR[niv][w.s], n = niv === "5AEP" ? "5" : "6", fmt = P.formats.ar.find(f => f.slot === slot);
  const ev = EVAL(w.s), id = "p-ar" + n + "-s" + pad(w.s) + "-" + slot, partiel = niv === "6AEP";
  const voc = (t) => (partiel ? vocalisationPartielle(t) : t);
  const prec = AR[niv][w.s - 1] || null;
  const questions = C.questions.map((q, i) => ({ type: ["استخراج معلومة", "استخراج معلومة", "ربط المعلومات", "التأويل / الظاهرة اللغوية"][i], q: q.q, r: q.r, preuve: q.indice }));
  const base = {
    id, programme: true, semaine: w.s, slot, phase: phaseDe(w.s), niveau: niv, discipline: "ar", langue: "ar", dir: "rtl", enseignantRole: "ar",
    duree: fmt.duree, typeSeance: fmt.type, unite: "الأسبوع " + w.s,
    evaluation: (slot === "A" && ev === "diagnostic") || (slot === "C" && ev && ev !== "diagnostic") ? ev : null,
    titre: w.titre, titreFr: "Arabe " + niv + " · semaine " + w.s + " · séance " + slot + " : " + ["lecture de mots et de phrases", "phrases et paragraphe", "lecture répétée, compréhension et langue"]["ABC".indexOf(slot)],
    alignement: ALIGN(w.source, "guide p. 21 et p. 16"),
    texte: { titre: w.theme, groupesSens: voc(C.texte), versionVocalisee: partiel ? sansBarres(C.texte) : undefined, versionAutonome: voc(sansBarres(C.texte)), motsCles: C.mots, questions },
    regles: ["أَقْرَأُ الْكَلِمَةَ بِدِقَّةٍ: أَنْتَبِهُ لِكُلِّ حَرْفٍ وَكُلِّ حَرَكَةٍ.", "أَقْرَأُ بِمَجْمُوعَاتِ الْمَعْنَى: أَقِفُ قَلِيلًا عِنْدَ « / » وَطَوِيلًا عِنْدَ « // ».", C.langue.regle],
    materiel: ["Diaporama projeté (sens de lecture de droite à gauche)", "Fiche élève et corrigé", "Ardoises", "Chronomètre", "Cartes-mots vocalisées"]
  };
  const etapeOuverture = { phase: "افتتاح: مناخ آمن (Ouverture, guide p. 8)", duree: 5, enseignant: ["Accueil et thermomètre des émotions ; rappel des règles de la séance.", "Annoncer l'objectif en arabe et le faire reformuler par un élève."], consignes: ["كَيْفَ تَشْعُرُ الْيَوْمَ؟"], reponses: [], aides: [] };
  if (slot === "A") {
    const diag = ev === "diagnostic";
    return Object.assign(base, {
      competence: "قراءة كلمات وجمل بدقة وسرعة ونبر مناسب (معجم: " + w.theme + ")",
      objectif: "À la fin de la séance, l'élève lit correctement (lettres et voyelles) au moins 6 mots sur 8 et 3 phrases sur 4 du lexique « " + w.theme + " », et écrit sous dictée 2 mots sur 3.",
      prerequis: prec ? ["قراءة كلمات الأسبوع السابق: " + prec.mots.slice(0, 4).join("، ")] : ["معرفة الحروف وحركاتها القصيرة."],
      notion: { definition: "Lecture précise de mots puis de phrases : correspondance lettre-son, voyelles brèves et longues, chadda, tanwîn. Lexique thématique : " + w.theme + ".", procedure: ["أُلَاحِظُ الْكَلِمَةَ وَأُقَطِّعُهَا إِلَى مَقَاطِعَ.", "أَقْرَأُ كُلَّ مَقْطَعٍ بِحَرَكَتِهِ.", "أَقْرَأُ الْكَلِمَةَ كَامِلَةً ثُمَّ أُعِيدُ بِسُرْعَةٍ.", "أَقْرَأُ الْجُمْلَةَ بِمَجْمُوعَاتِ الْمَعْنَى."] },
      exempleResolu: { enonce: "قِرَاءَةُ: " + C.mots[0], etapes: C.langue.exemples.slice(0, 1).concat(["أَقْرَأُ الْمَقَاطِعَ ثُمَّ الْكَلِمَةَ كَامِلَةً."]), commentaire: "L'enseignant verbalise en arabe : « أُلَاحِظُ الْحَرَكَةَ فَوْقَ الْحَرْفِ قَبْلَ أَنْ أَقْرَأَ »." },
      etapes: [
        etapeOuverture,
        { phase: diag ? "روائز التشخيص (diagnostic initial)" : "تقويم المكتسبات القبلية واختيار السيناريو", duree: 5, enseignant: diag ? ["Test individuel rapide : lettres, syllabes, mots, phrase (niveaux de l'annexe du guide : مبتدئ، حرف، كلمة، جملة، فقرة).", "Noter le niveau de chaque élève dans le suivi."] : ["Lecture de 4 mots de la semaine précédente sur ardoise.", "Taux de réussite ≥ 80 % : scénario 2 (phrases et paragraphe). Sinon : scénario 1 (mots et syllabes) ; guide p. 16."], consignes: ["اقْرَأْ مَا أُشِيرُ إِلَيْهِ."], reponses: prec ? prec.mots.slice(0, 4) : [], aides: [aide("l'élève confond deux lettres proches (ح/خ/ج, د/ذ)", "pendant le test", "Montrer les deux lettres côte à côte avec un mot-repère pour chacune.")] },
        { phase: "قراءة الكلمات: نمذجة ثم قراءة موجهة", duree: 20, enseignant: ["Modelage : lire chaque mot en le découpant en syllabes et en verbalisant les voyelles (fatha, damma, kasra, soukoun, chadda, tanwîn).", "Lecture en écho puis lecture chorale ; chaque élève lit 2 mots ; correction immédiate de la voyelle.", partiel ? "6AEP : présenter d'abord les mots entièrement vocalisés, puis partiellement vocalisés." : "5AEP : mots entièrement vocalisés."], consignes: ["اسْتَمِعْ ثُمَّ رَدِّدْ.", "اقْرَأِ الْكَلِمَةَ الَّتِي أُشِيرُ إِلَيْهَا."], reponses: C.mots, aides: [aide("oubli ou erreur de voyelle brève", "dès l'erreur", "Pointer la voyelle, la faire nommer (« فَتْحَةٌ »), relire la syllabe puis le mot."), aide("lecture syllabe par syllabe trop lente", "après 2 lectures", "Lecture simultanée avec l'enseignant, puis relecture seul.")], retrait: "Le découpage en syllabes n'est plus montré pour les 3 derniers mots." },
        { phase: "تمارين على الكلمات والمقاطع (" + C.langue.regle.split("؛")[0].slice(0, 40) + "…)", duree: 10, enseignant: ["Exercices sur ardoise : entourer la syllabe/la lettre étudiée, compléter un mot, classer des mots.", "Rappel de la règle de lecture : " + C.langue.regle], consignes: ["اقْرَأْ وَصَنِّفْ.", "أَكْمِلِ الْكَلِمَةَ بِالْحَرَكَةِ الْمُنَاسِبَةِ."], reponses: C.langue.exemples, aides: [aide("règle de lecture non appliquée", "pendant l'exercice", "Afficher l'exemple modèle et le relire avant chaque item.")] },
        { phase: "قراءة الجمل", duree: 15, enseignant: ["Lire chaque phrase en modèle, puis lecture en écho, puis lecture individuelle.", "Faire repérer les mots du lexique dans les phrases."], consignes: ["اقْرَأِ الْجُمْلَةَ بِمَجْمُوعَاتِ الْمَعْنَى."], reponses: C.phrases, aides: [aide("phrase lue mot à mot", "lecture individuelle", "Découper la phrase en 2 groupes de sens avec une barre, puis la relire d'un trait.")], retrait: "Les barres sont retirées à la deuxième lecture." },
        { phase: "إملاء لرفع صعوبات القراءة", duree: 10, enseignant: ["Dictée de 3 mots et d'une phrase ; correction immédiate en relisant syllabe par syllabe."], consignes: ["اكْتُبْ مَا أُمْلِيهِ عَلَيْكَ."], reponses: C.dictee.mots.concat([C.dictee.phrase]), aides: [aide("lettre ou voyelle oubliée à l'écrit", "correction", "Épeler le mot syllabe par syllabe ; l'élève corrige seul.")] },
        { phase: "مشروع موازٍ (projet) et clôture", duree: 10, enseignant: ["Projet de l'unité : mémoriser une comptine/un court poème lié au thème « " + w.theme + " » ou préparer une saynète (guide p. 13).", "Clôture : chaque élève lit un mot appris aujourd'hui ; encouragements précis."], consignes: ["رَدِّدْ مَعَ زُمَلَائِكَ."], reponses: [], aides: [] }
      ],
      exercices: C.mots.slice(0, 4).map((m, i) => ({ id: "g" + (i + 1), type: "guidé", consigne: "اقْرَأْ: " + m, r: m, explication: "Découper en syllabes, lire chaque voyelle, puis le mot entier." }))
        .concat(C.phrases.map((p, i) => ({ id: "a" + (i + 1), type: "autonome", consigne: "اقْرَأِ الْجُمْلَةَ: " + p, r: p, explication: "Lire par groupes de sens." })))
        .concat([{ id: "r1", type: "réinvestissement", consigne: "إِمْلَاءٌ: " + C.dictee.phrase, r: C.dictee.phrase, explication: "Vérifier lettres et voyelles." }]),
      erreurs: [{ erreur: "Lire sans tenir compte des voyelles (lecture devinée).", cause: "Appui sur la forme globale du mot.", aide: "Cacher la fin du mot ; lire syllabe par syllabe en nommant la voyelle." }, { erreur: "Ignorer la chadda ou le tanwîn.", cause: "Signes non encore automatisés.", aide: "Carte-repère : chadda = lettre doublée ; tanwîn = « n » final entendu." }],
      differenciation: [{ profil: "Scénario 1", propositions: "Syllabes puis 4 mots ; dictée de 2 mots." }, { profil: "Scénario 2", propositions: "8 mots, phrases, début du texte de la séance B." }, { profil: "Lecteurs avancés", propositions: "Lire les phrases en version partiellement vocalisée." }],
      verification: { items: C.dictee.mots.map(m => ({ q: "اقْرَأْ: " + m, r: m })).concat([{ q: "اقْرَأْ: " + C.phrases[0], r: C.phrases[0] }]), critere: "A : 4/4 · EC : 3/4 · NA : 2/4 ou moins" },
      diapos: [
        { titre: w.titre, consigne: "الْهَدَفُ: أَقْرَأُ كَلِمَاتٍ وَجُمَلًا بِدِقَّةٍ وَسُرْعَةٍ.", blocs: [{ t: "cartes", v: C.mots.slice(0, 4) }] },
        { titre: diag ? "أَقْرَأُ مَا أَسْتَطِيعُ" : "أَتَذَكَّرُ", consigne: diag ? "اقْرَأِ الْحُرُوفَ ثُمَّ الْمَقَاطِعَ ثُمَّ الْكَلِمَاتِ." : "اقْرَأْ كَلِمَاتِ الْأُسْبُوعِ الْمَاضِي.", blocs: [{ t: "cartes", v: diag ? ["ب", "سَ", "مُو", "دَارٌ", "مَدْرَسَةٌ", "سَاحَةٌ"] : (prec ? prec.mots.slice(0, 4) : C.mots.slice(0, 4)) }], aide: "قَطِّعِ الْكَلِمَةَ إِلَى مَقَاطِعَ." },
        { titre: "أَقْرَأُ الْكَلِمَاتِ", consigne: "اسْتَمِعْ ثُمَّ رَدِّدْ ثُمَّ اقْرَأْ وَحْدَكَ.", blocs: [{ t: "cartes", v: partiel ? C.mots.map(vocalisationPartielle) : C.mots }], aide: partiel ? C.mots.join(" · ") : "أَنْتَبِهُ لِلشَّدَّةِ وَالتَّنْوِينِ." },
        { titre: "أُلَاحِظُ وَأَقْرَأُ", consigne: C.langue.regle, blocs: [{ t: "liste", v: C.langue.exemples }] },
        { titre: "أَقْرَأُ الْجُمَلَ", consigne: "اقْرَأْ بِمَجْمُوعَاتِ الْمَعْنَى.", blocs: [{ t: "liste", v: C.phrases.map(voc) }], aide: partiel ? C.phrases.join(" · ") : "أَقِفُ عِنْدَ النُّقْطَةِ." },
        { titre: "إِمْلَاءٌ", consigne: "اكْتُبْ عَلَى اللَّوْحَةِ.", blocs: [{ t: "p", v: "١ · ٢ · ٣ · جُمْلَةٌ" }], correction: C.dictee.mots.join(" · ") + " — " + C.dictee.phrase },
        { titre: "وَرَقَةُ الْخُرُوجِ", consigne: "اقْرَأْ وَحْدَكَ.", blocs: [{ t: "cartes", v: C.dictee.mots }, { t: "p", v: C.phrases[0] }] }
      ]
    });
  }
  if (slot === "B") {
    return Object.assign(base, {
      competence: "قراءة جمل وفقرة بدقة وطلاقة، واحترام علامات الترقيم (معجم: " + w.theme + ")",
      objectif: "À la fin de la séance, l'élève lit le paragraphe en partage puis seul, avec au plus 3 erreurs, en marquant les pauses de la ponctuation, et identifie la structure de langue de la semaine dans 2 phrases sur 3.",
      prerequis: ["قراءة كلمات الحصة A: " + C.mots.slice(0, 4).join("، ")],
      notion: { definition: "Lecture fluide d'un paragraphe (précision, vitesse, intonation) et structure de langue : " + w.langue + ".", procedure: ["أَسْتَمِعُ لِلْقِرَاءَةِ النَّمُوذَجِيَّةِ.", "أَقْرَأُ مَعَ الْمُعَلِّمِ ثُمَّ مَعَ زَمِيلِي.", "أَقْرَأُ وَحْدِي وَأَحْتَرِمُ عَلَامَاتِ التَّرْقِيمِ.", C.langue.regle] },
      exempleResolu: { enonce: C.langue.exemples[0], etapes: [C.langue.regle, "أُطَبِّقُ عَلَى: " + C.langue.exemples[1]], commentaire: "Modelage : l'enseignant montre la structure sur la phrase et l'explique en arabe simple." },
      etapes: [
        etapeOuverture,
        { phase: "اختبار قصير للمكتسبات", duree: 5, enseignant: ["Lecture de 2 phrases de la séance A ; choix du scénario (≥ 80 % : paragraphe complet ; sinon : phrases puis paragraphe partagé)."], consignes: ["اقْرَأِ الْجُمْلَتَيْنِ."], reponses: C.phrases.slice(0, 2), aides: [] },
        { phase: "قراءة الجمل وتمارين عليها", duree: 15, enseignant: ["Relire les phrases ; exercice : remettre une phrase en ordre, compléter avec un mot du lexique.", "Montrer l'effet de la ponctuation sur la voix (. ؟ !)."], consignes: ["رَتِّبِ الْكَلِمَاتِ لِتَكُونَ جُمْلَةً.", "أَكْمِلِ الْجُمْلَةَ بِكَلِمَةٍ مُنَاسِبَةٍ."], reponses: C.phrases, aides: [aide("ordre des mots", "exercice de mise en ordre", "Donner le premier mot de la phrase.")] },
        { phase: "قراءة الفقرة: نموذج، قراءة مشتركة، قراءة فردية", duree: 25, enseignant: ["Lecture modèle du paragraphe projeté (groupes de sens marqués).", "Lecture partagée : l'enseignant commence chaque groupe de sens, les élèves le terminent ; puis lecture en binômes.", "Lecture individuelle : chaque élève lit 2 phrases à voix haute ; les autres suivent du doigt.", partiel ? "6AEP : texte partiellement vocalisé ; la version entièrement vocalisée est montrée seulement à l'élève qui bloque (aide)." : "5AEP : texte entièrement vocalisé."], consignes: ["تَابِعْ بِأُصْبُعِكَ.", "اقْرَأْ مَعَ زَمِيلِكَ.", "اقْرَأْ وَحْدَكَ."], reponses: [], aides: [aide("mot inconnu ou long", "lecture partagée", "Écrire le mot au tableau, le découper en syllabes, le relire puis le replacer."), aide(partiel ? "voyelles absentes (6AEP)" : "lecture hachée", "lecture individuelle", partiel ? "Montrer la version entièrement vocalisée de la phrase, puis la relire en version partielle." : "Lecture simultanée avec l'enseignant puis relecture seul.")], retrait: "À la dernière lecture, plus de barres de groupes de sens ni de version vocalisée." },
        { phase: "الظاهرة اللغوية: " + w.langue, duree: 15, enseignant: ["Modelage sur les exemples : " + C.langue.exemples.join(" | "), "Pratique guidée : repérer la structure dans 2 phrases du texte.", "Pratique autonome : 3 items sur la fiche."], consignes: ["لَاحِظِ الْأَمْثِلَةَ.", "اسْتَخْرِجْ مِنَ النَّصِّ مِثَالًا."], reponses: [C.langue.regle, C.questions[3].r], aides: [aide("structure non repérée", "pratique guidée", "Souligner en couleur l'élément visé dans l'exemple modèle et poser la question-clé.")], retrait: "Le code couleur est retiré pour les 3 items autonomes." },
        { phase: "مشروع موازٍ وختام", duree: 10, enseignant: ["Avancer le projet (poème, saynète, affiche sur le thème « " + w.theme + " »).", "Clôture : un élève résume la règle de langue avec ses mots."], consignes: ["قَدِّمْ مَا حَضَّرْتَ مَعَ فَرِيقِكَ."], reponses: [], aides: [] }
      ],
      exercices: C.phrases.slice(0, 2).map((p, i) => ({ id: "g" + (i + 1), type: "guidé", consigne: "اقْرَأْ: " + p, r: p, explication: "Groupes de sens et ponctuation." }))
        .concat(C.langue.exemples.map((e, i) => ({ id: "a" + (i + 1), type: "autonome", consigne: "لَاحِظْ وَاشْرَحْ: " + e, r: C.langue.regle, explication: "Application de la règle : " + w.langue })))
        .concat([{ id: "r1", type: "réinvestissement", consigne: C.questions[3].q, r: C.questions[3].r, explication: C.questions[3].indice }]),
      erreurs: [{ erreur: "Lecture monotone, sans pause à la ponctuation.", cause: "Attention centrée sur le déchiffrage.", aide: "Relire le passage avec les barres, puis sans." }, { erreur: "Confusion dans la structure de langue (" + w.langue + ").", cause: "Règle non encore stabilisée.", aide: "Revenir à l'exemple modèle et à la question-clé." }],
      differenciation: [{ profil: "Lecteurs fragiles", propositions: "Lecture partagée des 2 premières phrases seulement." }, { profil: "Lecteurs en cours", propositions: "Paragraphe complet en binôme." }, { profil: "Lecteurs fluides", propositions: partiel ? "Lecture sans aucune vocalisation des mots connus." : "Lecture expressive devant le groupe." }],
      verification: { items: [{ q: "اقْرَأِ الْفِقْرَةَ وَحْدَكَ", r: "au plus 3 erreurs, pauses respectées" }, { q: C.questions[3].q, r: C.questions[3].r }], critere: "A : lecture fluide et structure juste · EC : l'un des deux · NA : aucun" },
      diapos: [
        { titre: w.theme, consigne: "الْهَدَفُ: أَقْرَأُ فِقْرَةً بِطَلَاقَةٍ وَأَحْتَرِمُ عَلَامَاتِ التَّرْقِيمِ.", blocs: [{ t: "cartes", v: C.mots.slice(4, 8) }] },
        { titre: "أَقْرَأُ الْجُمَلَ", consigne: "اقْرَأْ ثُمَّ رَتِّبْ.", blocs: [{ t: "liste", v: C.phrases.map(voc) }] },
        { titre: "أَسْتَمِعُ ثُمَّ أَقْرَأُ", consigne: "تَابِعْ بِأُصْبُعِكَ. « / » وَقْفَةٌ قَصِيرَةٌ، « // » وَقْفَةٌ طَوِيلَةٌ.", blocs: [{ t: "texte", v: voc(C.texte) }], aide: partiel ? sansBarres(C.texte).slice(0, 220) + "…" : "نَقْرَأُ مَعًا، مَجْمُوعَةً بَعْدَ مَجْمُوعَةٍ." },
        { titre: "أَقْرَأُ وَحْدِي", consigne: "اقْرَأِ الْفِقْرَةَ دُونَ عَلَامَاتِ الْوَقْفِ.", blocs: [{ t: "p", v: voc(sansBarres(C.texte)) }] },
        { titre: w.langue, consigne: "لَاحِظِ الْأَمْثِلَةَ.", blocs: [{ t: "liste", v: C.langue.exemples }], correction: C.langue.regle },
        { titre: "أُطَبِّقُ", consigne: C.questions[3].q, blocs: [{ t: "p", v: C.questions[3].indice }], correction: C.questions[3].r }
      ]
    });
  }
  /* séance C : lecture répétée, compréhension, structure, vérification */
  const test = base.evaluation;
  return Object.assign(base, {
    competence: "قراءة نص بطلاقة (قراءة متكررة) وفهمه، وتوظيف الظاهرة اللغوية (" + w.langue + ")",
    objectif: "À la fin de la séance, l'élève améliore son nombre de mots correctement lus par minute entre la 1re et la 3e lecture, répond juste à 3 questions sur 4 en citant l'indice du texte" + (test ? " ; résultats consignés pour le " + (test === "bilan" ? "bilan final" : "test de contrôle (رائز التحقق)") : "") + ".",
    prerequis: ["Lecture partagée du paragraphe (séance B)."],
    notion: { definition: "La lecture répétée (3 lectures chronométrées) installe la fluidité ; les questions graduées vont de l'information explicite à l'interprétation.", procedure: ["أَقْرَأُ النَّصَّ ثَلَاثَ مَرَّاتٍ وَأَحْسُبُ الْكَلِمَاتِ.", "أَقْرَأُ السُّؤَالَ وَأُحَدِّدُ الْكَلِمَةَ الْمِفْتَاحَ.", "أَبْحَثُ عَنِ الْقَرِينَةِ فِي النَّصِّ.", "أُجِيبُ بِجُمْلَةٍ تَامَّةٍ."] },
    exempleResolu: { enonce: C.questions[0].q, etapes: ["أُحَدِّدُ أَدَاةَ السُّؤَالِ.", "الْقَرِينَةُ: " + C.questions[0].indice], commentaire: "Modelage de la recherche d'indice : l'enseignant montre la ligne du texte." },
    etapes: [
      etapeOuverture,
      { phase: "القراءة المتكررة الموقوتة (fluence)", duree: 15, enseignant: ["Binômes : chaque élève lit le texte 1 minute, le binôme compte les mots lus correctement ; trois lectures successives.", "Reporter les scores sur la courbe de progrès de l'élève."], consignes: ["اقْرَأْ دَقِيقَةً وَاحِدَةً، وَزَمِيلُكَ يَحْسُبُ.", "أَعِدِ الْقِرَاءَةَ وَحَاوِلْ أَنْ تَتَقَدَّمَ."], reponses: [], aides: [aide("score qui ne progresse pas", "entre la 1re et la 2e lecture", "Lecture modèle du passage difficile, puis l'élève le relit deux fois avant la 3e lecture.")], retrait: "Pour la 3e lecture, aucune aide : lecture autonome." },
      { phase: "الفهم: أسئلة متدرجة مع القرائن", duree: 20, enseignant: ["Question 1 en modelage (recherche de l'indice), questions 2 et 3 en guidé, question 4 en autonomie.", "Exiger une réponse en phrase complète et la citation de l'indice."], consignes: C.questions.map(q => q.q), reponses: C.questions.map(q => q.r), aides: [aide("réponse sans retour au texte", "questions guidées", "« أَيْنَ وَجَدْتَ ذَلِكَ؟ » ; indiquer le paragraphe puis la ligne."), aide("question d'interprétation", "question 4", "Proposer deux réponses possibles et faire choisir celle qui s'appuie sur le texte.")], retrait: "Pour la question 4, pas d'indication de ligne." },
      { phase: "توظيف الظاهرة اللغوية", duree: 15, enseignant: ["Rappel de la règle : " + C.langue.regle, "Exercice d'application : transformer ou compléter 3 phrases ; correction collective commentée."], consignes: ["طَبِّقِ الْقَاعِدَةَ عَلَى الْجُمَلِ."], reponses: C.langue.exemples, aides: [aide("règle mal appliquée", "exercice d'application", "Revenir à l'exemple modèle affiché et le relire.")] },
      { phase: "تعبير قصير أو إملاء", duree: 10, enseignant: ["Écrire une phrase sur le thème « " + w.theme + " » en utilisant 2 mots du lexique (ou dictée de contrôle)."], consignes: ["اكْتُبْ جُمْلَةً تَسْتَعْمِلُ فِيهَا كَلِمَتَيْنِ مِنَ النَّصِّ."], reponses: [C.dictee.phrase], aides: [] },
      { phase: test ? "رائز التحقق (test de contrôle)" : "التحقق من المكتسبات وختام", duree: 10, enseignant: ["Ticket de sortie : lecture d'une phrase non vue + 2 questions sans aide.", "Noter A / EC / NA ; décider des reprises (élèves NA repris en séance A de la semaine suivante)."], consignes: ["أَجِبْ وَحْدَكَ."], reponses: [C.questions[1].r, C.questions[2].r], aides: [] }
    ],
    exercices: C.questions.map((q, i) => ({ id: (i < 2 ? "g" : "a") + (i + 1), type: i < 2 ? "guidé" : "autonome", consigne: q.q, r: q.r, explication: "القرينة: " + q.indice }))
      .concat([{ id: "r1", type: "réinvestissement", consigne: "اكْتُبْ جُمْلَةً عَنْ: " + w.theme, r: C.dictee.phrase, explication: "Exemple de réponse attendue ; accepter toute phrase correcte utilisant le lexique." }]),
    erreurs: [{ erreur: "Vitesse au détriment de la précision.", cause: "L'élève cherche seulement à lire vite.", aide: "Rappeler : on ne compte que les mots lus correctement." }, { erreur: "Réponse recopiée sans lien avec la question.", cause: "Mot-clé de la question non identifié.", aide: "Souligner l'outil interrogatif (مَنْ، أَيْنَ، مَتَى، لِمَاذَا) avant de chercher." }],
    differenciation: [{ profil: "Lecteurs fragiles", propositions: "Lecture répétée d'un seul paragraphe ; questions 1 et 2." }, { profil: "Lecteurs en cours", propositions: "Texte entier ; questions 1 à 3." }, { profil: "Lecteurs fluides", propositions: "Question 4 et une question inventée." }],
    verification: { items: [{ q: "اقْرَأْ دَقِيقَةً", r: "progrès entre la 1re et la 3e lecture" }, { q: C.questions[1].q, r: C.questions[1].r }, { q: C.questions[2].q, r: C.questions[2].r }], critere: "A : progrès et 2/2 · EC : 1/2 · NA : 0/2" },
    diapos: [
      { titre: w.theme, consigne: "الْهَدَفُ: أَقْرَأُ بِطَلَاقَةٍ وَأَفْهَمُ النَّصَّ.", blocs: [{ t: "cartes", v: ["أَقْرَأُ بِدِقَّةٍ", "أَقْرَأُ بِسُرْعَةٍ", "أَفْهَمُ"] }] },
      { titre: "الْقِرَاءَةُ الْمُتَكَرِّرَةُ", consigne: "اقْرَأْ دَقِيقَةً، ثُمَّ أَعِدْ.", blocs: [{ t: "p", v: voc(sansBarres(C.texte)) }], aide: partiel ? sansBarres(C.texte).slice(0, 220) + "…" : "نَقْرَأُ الْجُمْلَةَ الصَّعْبَةَ مَعًا." },
      { titre: "أَفْهَمُ", consigne: "أَجِبْ وَحَدِّدِ الْقَرِينَةَ.", blocs: [{ t: "liste", v: C.questions.slice(0, 2).map(q => q.q) }], aide: C.questions[0].indice + " · " + C.questions[1].indice, correction: C.questions[0].r + " · " + C.questions[1].r },
      { titre: "أُفَكِّرُ", consigne: "اربطْ بَيْنَ الْمَعْلُومَاتِ.", blocs: [{ t: "liste", v: C.questions.slice(2).map(q => q.q) }], aide: C.questions[2].indice + " · " + C.questions[3].indice, correction: C.questions[2].r + " · " + C.questions[3].r },
      { titre: "أُطَبِّقُ: " + w.langue, consigne: C.langue.regle, blocs: [{ t: "liste", v: C.langue.exemples }] },
      { titre: test ? "رَائِزُ التَّحَقُّقِ" : "وَرَقَةُ الْخُرُوجِ", consigne: "أَجِبْ وَحْدَكَ.", blocs: [{ t: "liste", v: [C.questions[1].q, C.questions[2].q] }], correction: C.questions[1].r + " · " + C.questions[2].r }
    ]
  });
}

/* ======================================================================= MATHS */
function seanceMA(niv, w, slot) {
  const n = niv === "5AEP" ? "5" : "6", fmt = P.formats.ma.find(f => f.slot === slot), v = slot === "A" ? 1 : 2;
  const K = M.paquet(w.type, niv, v, w.s), ev = EVAL(w.s), id = "p-ma" + n + "-s" + pad(w.s) + "-" + slot;
  const anim = ANIM.scenes[K.anim] ? Object.assign({ cle: K.anim }, ANIM.scenes[K.anim]) : null;
  const evaluation = (slot === "A" && ev === "diagnostic") || (slot === "B" && ev && ev !== "diagnostic") ? ev : null;
  let items = K.tic;
  if (evaluation && evaluation !== "diagnostic") {
    const debut = evaluation === "bilan" ? 1 : Math.max(1, w.s - 5);
    const sem = P["ma" + n].filter(x => x.s >= debut && x.s <= w.s && x.type !== "bilan");
    items = sem.slice(-6).map(x => M.paquet(x.type, niv, 3, x.s).tic[0]);
  }
  if (evaluation === "diagnostic") items = K.pre.concat(K.tic.slice(0, 2));
  const ex = (l, t, pre) => l.map((e, i) => ({ id: pre + (i + 1), type: t, consigne: e.q, r: e.r, explication: e.e }));
  const s = {
    id, programme: true, semaine: w.s, slot, phase: phaseDe(w.s), niveau: niv, discipline: "ma", langue: "fr", dir: "ltr", enseignantRole: "frma",
    duree: fmt.duree, typeSeance: fmt.type, evaluation, unite: "Semaine " + w.s,
    titre: (evaluation === "diagnostic" ? "Diagnostic — " : evaluation === "controle" ? "Test de contrôle — " : evaluation === "bilan" ? "" : slot === "B" ? "Consolidation — " : "") + w.titre,
    competence: K.competence,
    objectif: "À la fin de la séance, l'élève " + K.competence.charAt(0).toLowerCase() + K.competence.slice(1).replace(/\.$/, "") + " seul, en écrivant sa démarche : au moins 2 réponses justes sur 3 au ticket de sortie" + (evaluation ? " (items du " + (evaluation === "diagnostic" ? "diagnostic" : evaluation === "bilan" ? "bilan final" : "test de contrôle") + ")" : "") + ".",
    prerequis: K.pre.map(p => p.q + " (" + p.r + ")"),
    materiel: ["Diaporama projeté" + (slot === "B" && anim ? " avec l'animation « " + anim.titre + " »" : ""), "Fiche d'exercices et corrigé", "Ardoises", "Matériel de manipulation : " + (anim && anim.materiel ? anim.materiel : "bandes, jetons, règle")],
    alignement: ALIGN(w.source, "guide p. 26 et p. 17-19"),
    animation: slot === "B" && anim ? { cle: anim.cle, fichier: "ressources/animations/" + anim.cle + ".mp4", titre: anim.titre, observer: anim.observer, question: anim.question, reponse: anim.reponse } : null,
    notion: { definition: K.definition, procedure: K.procedure, representations: [anim ? anim.representation : "Représentation visuelle au tableau"] },
    regles: K.regles,
    exempleResolu: { enonce: K.exemple.enonce, etapes: K.exemple.etapes.concat(["Réponse : " + K.exemple.reponse]), commentaire: "L'enseignant pense à voix haute à chaque étape et écrit la phrase-réponse." },
    etapes: slot === "A" ? [
      { phase: "Accueil et objectif (guide p. 17)", duree: 5, enseignant: ["Accueil ; thermomètre des émotions.", "Annoncer l'objectif : « Aujourd'hui, vous allez apprendre à " + K.competence.charAt(0).toLowerCase() + K.competence.slice(1).replace(/\.$/, "") + ". »"], consignes: [], reponses: [], aides: [] },
      { phase: evaluation === "diagnostic" ? "Test diagnostic (positionnement)" : "Évaluation des prérequis et choix du scénario", duree: 10, enseignant: ["Calcul sur ardoise : 3 questions de prérequis.", "Au moins 80 % de réussite : scénario 2 (activités collectives puis entraînement). Sinon : scénario 1 (soutien des prérequis avant la notion), guide p. 18-19."], consignes: K.pre.map(p => p.q), reponses: K.pre.map(p => p.r), aides: [aide("prérequis non maîtrisé", "pendant le test", "Reprise immédiate avec le matériel (bandes, tableau de numération) sur un exemple simple.")] },
      { phase: "Activités de soutien : manipulation, représentation, modelage", duree: 20, enseignant: ["Manipulation : faire réaliser la situation avec le matériel.", "Représentation : la dessiner (schéma, bande, tableau) au tableau.", "Écriture mathématique et modelage de l'exemple résolu en verbalisant chaque étape : " + K.exemple.enonce, "Pratique guidée : exercices 1 à 3 ensemble (un élève dit l'étape, la classe valide)."], consignes: K.gui.map(g => g.q), reponses: K.gui.map(g => g.r), aides: [aide(K.err[0].cause, "pratique guidée, dès l'erreur", K.err[0].aide), aide("l'élève ne sait pas par où commencer", "pratique guidée", "Afficher la procédure numérotée et demander : « Quelle est la première étape ? »")], retrait: "La procédure affichée est cachée pour le dernier exercice guidé." },
      { phase: "Entraînement individuel", duree: 15, enseignant: ["Exercices autonomes 4 à 7 sur la fiche ; circuler en commençant par les élèves du scénario 1.", "Correction individuelle immédiate : l'élève explique sa démarche."], consignes: K.aut.map(a => a.q), reponses: K.aut.map(a => a.r), aides: K.err.slice(1).map(e => aide(e.cause, "entraînement individuel", e.aide)), retrait: "Les cartes-aides sont reprises dès que l'élève réussit 2 exercices seul." },
      { phase: "Projet de l'unité et clôture", duree: 10, enseignant: ["Projet (guide p. 13) : " + K.projet, "Clôture : ticket de sortie (3 questions sans aide), puis un élève reformule la règle."], consignes: items.map(t => t.q), reponses: items.map(t => t.r), aides: [] }
    ] : [
      { phase: "Rappel de la règle", duree: 5, enseignant: ["Faire rappeler la procédure de la séance A ; afficher les règles « Je retiens »."], consignes: [K.pre[0].q], reponses: [K.pre[0].r], aides: [] },
      { phase: "Exemple résolu " + (anim ? "animé (Manim) : observation guidée" : "commenté"), duree: 10, enseignant: anim ? ["Projeter l'animation « " + anim.titre + " » une première fois sans parler.", "Consigne d'observation : " + anim.observer, "Rejouer en mettant en pause aux moments-clés ; poser la question : " + anim.question, "Relier l'animation à l'écriture mathématique de l'exemple : " + K.exemple.enonce] : ["Résoudre l'exemple en pensant à voix haute : " + K.exemple.enonce], consignes: anim ? [anim.observer, anim.question] : [K.exemple.enonce], reponses: anim ? [anim.reponse, K.exemple.reponse] : [K.exemple.reponse], aides: [] },
      { phase: "Pratique guidée", duree: 15, enseignant: ["Exercices 1 à 3 ensemble ; ardoises levées à chaque étape.", "Faire verbaliser l'erreur quand elle apparaît, sans juger (« pas encore »)."], consignes: K.gui.map(g => g.q), reponses: K.gui.map(g => g.r), aides: [aide(K.err[0].cause, "dès l'erreur", K.err[0].aide)], retrait: "Après l'exercice 2, l'animation et le schéma ne sont plus projetés." },
      { phase: "Pratique autonome et problème", duree: 20, enseignant: ["Exercices autonomes gradués puis problème de réinvestissement.", "Élèves rapides : défi ; élèves fragiles : 2 exercices + problème guidé par questions intermédiaires."], consignes: K.aut.map(a => a.q).concat([K.pb.q]), reponses: K.aut.map(a => a.r).concat([K.pb.r]), aides: K.err.slice(1).map(e => aide(e.cause, "pratique autonome", e.aide)).concat([aide("problème : opération mal choisie", "problème", "Schéma en barres de la situation et question intermédiaire écrite.")]), retrait: "Aucune aide pour le dernier exercice : il sert à vérifier ce que l'élève sait faire seul." },
      { phase: evaluation ? (evaluation === "bilan" ? "Bilan final" : "Test de contrôle (guide : semaines 6 et 12)") : "Vérification des acquis (ticket de sortie)", duree: 10, enseignant: [evaluation ? "Passation individuelle des items ; correction collective après ramassage." : "Ticket de sortie individuel sans aide ; correction projetée.", "Noter A / EC / NA ; programmer les reprises (élèves NA) et un réinvestissement en classe."], consignes: items.map(t => t.q), reponses: items.map(t => t.r), aides: [] }
    ],
    exercices: ex(K.gui, "guidé", "g").concat(ex(K.aut, "autonome", "a")).concat([{ id: "r1", type: "réinvestissement", consigne: K.pb.q, r: K.pb.r, explication: K.pb.e }]),
    erreurs: K.err,
    differenciation: [{ profil: "Scénario 1 (prérequis fragiles)", propositions: "Reprise des prérequis avec le matériel ; 2 exercices autonomes ; problème guidé." }, { profil: "Scénario 2", propositions: "Tous les exercices, problème en autonomie." }, { profil: "Élèves rapides", propositions: "Inventer un problème du même type pour un camarade et le corriger." }],
    verification: { items: items.map(t => ({ q: t.q, r: t.r })), critere: items.length > 3 ? "A : au moins " + Math.ceil(items.length * 0.8) + "/" + items.length + " · EC : la moitié · NA : moins de la moitié" : "A : 3/3 · EC : 2/3 · NA : 0 ou 1/3" },
    diapos: []
  };
  const D = s.diapos;
  D.push({ titre: w.titre, consigne: "Objectif : " + K.competence, blocs: [K.bloc] });
  D.push({ titre: "Je me prépare", consigne: "Réponds sur l'ardoise.", blocs: [{ t: "liste", v: K.pre.map(p => p.q) }], aide: "Utilise le matériel si tu en as besoin.", correction: K.pre.map(p => p.r).join(" · ") });
  if (slot === "B" && anim) D.push({ titre: anim.titre, consigne: "Observe : " + anim.observer, video: s.animation.fichier, blocs: [{ t: "p", v: anim.question }], correction: anim.reponse });
  D.push({ titre: "Je retiens la méthode", consigne: K.definition, blocs: [{ t: "liste", v: K.procedure.slice(0, 5) }] });
  D.push({ titre: "Exemple résolu", consigne: K.exemple.enonce, blocs: [{ t: "liste", v: K.exemple.etapes.slice(0, 4) }], correction: K.exemple.reponse });
  D.push({ titre: "À nous ! (pratique guidée)", consigne: "Calcule avec nous, étape par étape.", blocs: [{ t: "liste", v: K.gui.map((g, i) => (i + 1) + ". " + g.q) }], aide: K.err[0].aide, correction: K.gui.map((g, i) => (i + 1) + ". " + g.r).join(" · ") });
  D.push({ titre: "À toi ! (pratique autonome)", consigne: "Calcule seul et écris ta démarche.", blocs: [{ t: "liste", v: K.aut.map((a, i) => (i + 4) + ". " + a.q) }], aide: (K.err[1] || K.err[0]).aide, correction: K.aut.map((a, i) => (i + 4) + ". " + a.r).join(" · ") });
  D.push({ titre: "Problème", consigne: K.pb.q, blocs: [{ t: "p", v: "Souligne la question. Quelle est l'étape intermédiaire ?" }], aide: "Fais un schéma de la situation.", correction: K.pb.r + " — " + K.pb.e });
  D.push({ titre: evaluation === "controle" ? "Test de contrôle" : evaluation === "bilan" ? "Bilan final" : evaluation === "diagnostic" ? "Je fais le point" : "Ticket de sortie", consigne: "Réponds seul.", blocs: [{ t: "liste", v: items.map((t, i) => String.fromCharCode(97 + i) + ". " + t.q) }], correction: items.map((t, i) => String.fromCharCode(97 + i) + ". " + t.r).join(" · ") });
  return s;
}

/* ======================================================================= assemblage */
const SEANCES = [];
for (const niv of ["5AEP", "6AEP"]) {
  const n = niv[0];
  for (let s = 1; s <= 24; s++) {
    ["A", "B", "C"].forEach(sl => SEANCES.push(seanceAR(niv, P["ar" + n][s - 1], sl)));
    ["A", "B"].forEach(sl => SEANCES.push(seanceFR(niv, P.fr[s - 1], sl)));
    ["A", "B"].forEach(sl => SEANCES.push(seanceMA(niv, P["ma" + n][s - 1], sl)));
  }
}
/* difficulté ciblée = celle que traitent les aides de la pratique guidée (sinon la première erreur fréquente) */
SEANCES.forEach(s => {
  const d = [].concat.apply([], s.etapes.map(e => (e.aides || []).map(a => (a.moment.split("difficulté : ")[1] || "").trim()))).filter(Boolean);
  s.difficulte = d[0] || (s.erreurs[0] && s.erreurs[0].erreur) || "";
});
const sortie = "/* FICHIER GÉNÉRÉ par outils/construire-programme.js — ne pas modifier à la main :\n * modifier data/programme-annuel.js, data/contenus/*.js ou outils/fabrique/maths.js puis relancer. */\n" +
  "var SOUTIEN_SEANCES_PROGRAMME = " + JSON.stringify(SEANCES) + ";\nif (typeof module !== \"undefined\") module.exports = SOUTIEN_SEANCES_PROGRAMME;\n";
fs.writeFileSync(path.join(RACINE, "data/seances-programme.js"), sortie);
const parDisc = SEANCES.reduce((t, s) => { t[s.discipline + s.niveau] = (t[s.discipline + s.niveau] || 0) + 1; return t; }, {});
console.log(SEANCES.length + " séances écrites", parDisc, Math.round(sortie.length / 1024) + " Ko");
if (require.main !== module) module.exports = SEANCES;
