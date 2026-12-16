/* Français 6AEP — Semaine 1 « Mon quartier », d'après les plans de séance fournis par l'enseignant
 * (organisation de la semaine en 6 séances, durées reprises des plans).
 * Les textes, dialogues et exercices sont des créations originales pour ce logiciel. */
(function () {
  var COMMUN = { niveau: "6AEP", discipline: "fr", langue: "fr", dir: "ltr", unite: "Semaine 1 · Mon quartier" };
  var VOCAB = ["à gauche", "à droite", "l'épicerie", "la banque", "derrière", "la boulangerie", "en face de", "devant", "la poste", "loin de", "le quartier", "à côté de"];
  var ALIGN = {
    statut: "a_verifier",
    refs: [],
    note: "Séance construite d'après les plans de séance fournis par l'enseignant (photos des diapositives « Organisation de la semaine » et « Plan de la séance 1 à 6 »). Contenus à confronter au livret de l'élève en usage."
  };
  function base(o) { var r = {}; for (var k in COMMUN) r[k] = COMMUN[k]; r.alignement = ALIGN; for (var j in o) r[j] = o[j]; return r; }

  var liste = [
    /* ------------------------------------------------------------------ SÉANCE 1 */
    base({
      id: "fr6-s1", ordre: 1,
      titre: "Séance 1 · Le vocabulaire du quartier",
      competenceId: "fr6-c7",
      competence: "Comprendre et utiliser le vocabulaire pour nommer les lieux du quartier et situer un lieu.",
      objectif: "À la fin de la séance, l'élève nomme 6 lieux du quartier et emploie 4 mots de localisation (à gauche, à droite, devant, derrière, en face de, à côté de, loin de) pour décrire une scène, en phrases complètes.",
      prerequis: ["Connaître les articles le, la, l'.", "Construire une phrase simple : sujet + verbe + complément."],
      duree: 50,
      materiel: ["Diaporama (scène du quartier, cartes-mots)", "Cartes-mots imprimées", "Livret de l'élève (activités de vocabulaire)", "Ardoises"],
      regles: ["Pour dire où se trouve un lieu, je dis : « La poste est à côté de la banque. »", "Après « en face de », « à côté de », « loin de », j'écris « de la », « du » ou « de l' » : en face de la poste, à côté du marché, loin de l'école."],
      texte: { titre: "Cartes-mots", groupesSens: "à gauche / à droite / devant / derrière / en face de / à côté de / loin de", motsCles: VOCAB },
      etapes: [
        { phase: "Présentation de l'objectif et du vocabulaire", duree: 25,
          enseignant: ["Annoncer : « Aujourd'hui, vous allez apprendre les mots pour nommer les lieux du quartier et dire où ils se trouvent. »", "Présenter chaque carte-mot avec la scène du quartier : je montre, je dis, les élèves répètent (lecture en écho).", "Faire les gestes : bras gauche, bras droit, devant, derrière.", "Modeler une phrase : « Je regarde la scène. La boulangerie est à côté de la banque. »"],
          consignes: ["Écoutez et répétez après moi.", "Montrez votre main gauche. Montrez votre main droite.", "Lisez la carte que je montre."],
          reponses: ["Répétition correcte des 12 mots", "Gestes justes pour à gauche / à droite / devant / derrière"],
          aides: [{ moment: "Confusion gauche / droite", aide: "Bracelet ou pastille de couleur sur la main gauche ; la main gauche forme un « L » avec le pouce et l'index." }] },
        { phase: "Exploitation du vocabulaire : description de la scène (pratique guidée)", duree: 15,
          enseignant: ["Poser des questions sur la scène projetée, faire répondre en phrase complète.", "Écrire au tableau la structure : « Le/La … est + mot de lieu + le/la … »", "Retirer la structure écrite après 4 réponses réussies."],
          consignes: ["Où se trouve la poste ?", "Qu'est-ce qu'il y a en face de la boulangerie ?", "Décris la scène avec ton voisin : chacun dit deux phrases."],
          reponses: ["La poste est à côté de la banque.", "En face de la boulangerie, il y a l'épicerie.", "Phrases complètes avec un mot de localisation"],
          aides: [{ moment: "Réponse en un mot (« banque »)", aide: "Montrer la structure au tableau et commencer la phrase : « La poste est… »" }],
          retrait: "La structure est effacée après 4 réponses réussies ; les élèves la reformulent seuls." },
        { phase: "Activités de vocabulaire sur livret (pratique autonome et vérification)", duree: 10,
          enseignant: ["Faire réaliser les exercices 1 à 3 de la fiche.", "Circuler, vérifier ; noter les élèves qui confondent les mots de lieu."],
          consignes: ["Relie chaque mot à son dessin.", "Complète avec : à gauche, à droite, devant, derrière.", "Écris deux phrases pour dire où se trouve un lieu de ton quartier."],
          reponses: ["Voir corrigé"], aides: [] }
      ],
      exercices: [
        { id: "1", type: "guidé", consigne: "Complète : La poste est … la banque (à côté de / à gauche).", r: "à côté de", explication: "On dit « à côté de la banque » : la préposition de lieu est suivie d'un nom." },
        { id: "2", type: "autonome", consigne: "Écris le contraire : devant ≠ … ; à gauche ≠ … ; près de ≠ …", r: "derrière ; à droite ; loin de", explication: "Ces mots vont par paires de contraires." },
        { id: "3", type: "autonome", consigne: "Complète : En face … poste, il y a une épicerie.", r: "de la", explication: "en face de + la poste → en face de la poste." },
        { id: "4", type: "réinvestissement", consigne: "Écris deux phrases pour dire où se trouvent deux lieux de ton quartier.", r: "Exemple : La boulangerie est en face de l'école. La banque est loin de ma maison.", explication: "Chaque phrase contient un lieu, un mot de localisation et un autre lieu." }
      ],
      erreurs: [
        { erreur: "« La poste est à côté la banque. »", cause: "Oubli de « de » après la locution.", aide: "Carte-mémoire : à côté DE, en face DE, loin DE." },
        { erreur: "Confusion à gauche / à droite.", cause: "Latéralité fragile.", aide: "Repère physique (pastille) et geste systématique." },
        { erreur: "« À côté de le marché. »", cause: "Contraction non connue.", aide: "Tableau : de + le = du ; de + les = des." }
      ],
      differenciation: [
        { profil: "Élèves en difficulté de lecture", propositions: "Cartes-mots illustrées ; lecture en écho ; réponses orales avant l'écrit." },
        { profil: "Élèves à l'aise", propositions: "Décrire la scène en 4 phrases avec des contraires." }
      ],
      verification: { items: [{ q: "Où est la boulangerie sur la scène ?", r: "Phrase complète avec un mot de lieu" }, { q: "Contraire de « derrière » ?", r: "devant" }], critere: "A : 2/2 · EC : 1/2 · NA : 0" },
      diapos: [
        { titre: "Mon quartier", consigne: "Objectif : nommer les lieux du quartier et dire où ils se trouvent.", blocs: [{ t: "cartes", v: ["la poste", "la banque", "l'épicerie", "la boulangerie", "le quartier"] }] },
        { titre: "Les mots pour situer", consigne: "Écoute et répète.", blocs: [{ t: "cartes", v: ["à gauche", "à droite", "devant", "derrière", "en face de", "à côté de", "loin de"] }] },
        { titre: "Je décris la scène", consigne: "Où se trouve la poste ?", blocs: [{ t: "tableau", v: { entetes: ["à gauche", "au milieu", "à droite"], lignes: [["la banque", "la poste", "la boulangerie"], ["", "la rue", ""], ["", "l'épicerie (en face de la poste)", ""]] } }], aide: "Commence ta phrase par : « La poste est… »", correction: "La poste est entre la banque et la boulangerie. Elle est en face de l'épicerie." },
        { titre: "À toi !", consigne: "Écris le contraire.", blocs: [{ t: "liste", v: ["devant ≠ …", "à gauche ≠ …", "près de ≠ …"] }], correction: "derrière · à droite · loin de" }
      ]
    }),

    /* ------------------------------------------------------------------ SÉANCE 2 */
    base({
      id: "fr6-s2", ordre: 2,
      titre: "Séance 2 · Parler d'un déplacement futur · aller au futur · mots en « ier »",
      competenceId: "fr6-c1",
      competence: "Oral : parler d'un déplacement futur. Écrit : conjuguer « aller » au futur simple. Lecture : lire des mots contenant « ier ».",
      objectif: "À la fin de la séance, l'élève dit une phrase sur un déplacement futur (« Demain, j'irai à la poste »), conjugue « aller » au futur à toutes les personnes et lit 8 mots en « ier » sans erreur sur 10.",
      prerequis: ["Connaître les pronoms personnels sujets.", "Lire les sons « i » et « é »."],
      duree: 55,
      materiel: ["Diaporama", "Tableau de conjugaison", "Cartes-mots « ier »", "Fiche d'exercices"],
      regles: ["Au futur, « aller » change complètement : j'irai, tu iras, il/elle ira, nous irons, vous irez, ils/elles iront.", "Pour parler de demain, j'utilise le futur : « Demain, nous irons à la banque. »", "« ier » se lit en un seul souffle [je] : quar-tier, é-pi-cier, pa-pier."],
      texte: { titre: "Mots en « ier »", groupesSens: "le quartier / l'épicier / le papier / hier / le cahier / l'escalier / premier / le pommier / l'écolier / le panier", motsCles: ["quartier", "épicier", "papier", "hier", "cahier", "escalier", "premier", "pommier", "écolier", "panier"] },
      etapes: [
        { phase: "Oral · Acte de parole 1 : parler d'un déplacement futur", duree: 15,
          enseignant: ["Présenter la situation : « Demain, c'est samedi. Où iras-tu ? »", "Modeler en verbalisant : « Je dis quand (demain), puis où je vais (à la poste) : Demain, j'irai à la poste. »", "Faire répéter puis questionner chaque élève."],
          consignes: ["Où iras-tu demain ?", "Pose la question à ton voisin : « Où iras-tu samedi ? »"],
          reponses: ["Demain, j'irai à l'épicerie.", "Samedi, j'irai à la boulangerie avec ma mère."],
          aides: [{ moment: "L'élève répond au présent (« je vais »)", aide: "Montrer la carte « Demain → j'irai »." }] },
        { phase: "Écrit · Point de langue 1 : « aller » au futur simple", duree: 20,
          enseignant: ["Afficher le tableau de conjugaison ; lire avec les élèves en entourant le radical « ir- ».", "Modeler : « Je repère la personne, je prends ir-, j'ajoute la terminaison : nous → ir + ons = irons. »", "Exercices guidés 1 et 2 ensemble, exercice 3 seul."],
          consignes: ["Complète avec « aller » au futur : Demain, nous … à la banque.", "Conjugue « aller » au futur avec : tu, elle, vous."],
          reponses: ["irons", "tu iras, elle ira, vous irez"],
          aides: [{ moment: "Erreur « nous allerons »", aide: "Carte-aide : au futur, « aller » devient « ir- » à toutes les personnes." }],
          retrait: "Le tableau de conjugaison est caché pour l'exercice 3, puis remontré pour l'autocorrection." },
        { phase: "Lecture · Mots avec difficultés : « ier »", duree: 20,
          enseignant: ["Lire les cartes en découpant les syllabes : quar-tier ; insister sur « ier » lu d'un seul souffle.", "Lecture en écho, puis en binômes (l'un lit, l'autre vérifie), puis liste chronométrée."],
          consignes: ["Lis les mots en tapant les syllabes.", "Lis la liste à ton binôme ; il coche les mots bien lus."],
          reponses: ["Lecture correcte de 8 mots sur 10 au moins"],
          aides: [{ moment: "L'élève lit « i-er » en deux sons", aide: "Arc sous « ier » et lecture modèle lente puis rapide." }] }
      ],
      exercices: [
        { id: "1", type: "guidé", consigne: "Complète : Demain, nous … (aller) à la banque.", r: "irons", explication: "nous → ir + ons." },
        { id: "2", type: "guidé", consigne: "Complète : Samedi, tu … (aller) à l'épicerie.", r: "iras", explication: "tu → ir + as." },
        { id: "3", type: "autonome", consigne: "Conjugue « aller » au futur : je …, elle …, vous …, ils …", r: "j'irai, elle ira, vous irez, ils iront", explication: "Radical ir- et terminaisons -ai, -a, -ez, -ont." },
        { id: "4", type: "autonome", consigne: "Lis puis écris 3 mots en « ier » de la liste.", r: "Exemples : quartier, épicier, cahier", explication: "« ier » se lit [je]." },
        { id: "5", type: "réinvestissement", consigne: "Écris une phrase : où iras-tu demain ?", r: "Demain, j'irai à la boulangerie.", explication: "Marqueur de temps + sujet + futur de « aller » + lieu." }
      ],
      erreurs: [
        { erreur: "« nous allerons »", cause: "Application de la règle régulière infinitif + terminaison.", aide: "Rappel : « aller » est irrégulier ; radical « ir- »." },
        { erreur: "« j'irais » (avec s)", cause: "Confusion futur / conditionnel.", aide: "Je → -ai au futur, comme « j'ai »." },
        { erreur: "Lecture « quar-ti-er »", cause: "Décodage lettre à lettre.", aide: "Arc sous « ier » et lecture modèle." }
      ],
      differenciation: [
        { profil: "Décodage fragile", propositions: "Cartes « ier » avec syllabes colorées ; 6 mots au lieu de 10." },
        { profil: "Élèves à l'aise", propositions: "Écrire un petit programme du week-end au futur (3 phrases)." }
      ],
      verification: { items: [{ q: "Conjugue « aller » au futur avec « nous ».", r: "nous irons" }, { q: "Lis : escalier, papier, premier.", r: "Lecture correcte" }], critere: "A : 2/2 · EC : 1/2 · NA : 0" },
      diapos: [
        { titre: "Où iras-tu demain ?", consigne: "Je dis quand, puis où je vais.", blocs: [{ t: "p", v: "Demain, j'irai à la poste." }, { t: "cartes", v: ["la poste", "la banque", "l'épicerie", "la boulangerie"] }] },
        { titre: "Aller au futur", consigne: "Lis et retiens.", blocs: [{ t: "tableau", v: { entetes: ["Personne", "Futur de « aller »"], lignes: [["je", "j'irai"], ["tu", "iras"], ["il / elle", "ira"], ["nous", "irons"], ["vous", "irez"], ["ils / elles", "iront"]] } }] },
        { titre: "À toi !", consigne: "Complète avec « aller » au futur.", blocs: [{ t: "liste", v: ["1. Demain, nous … à la banque.", "2. Samedi, tu … à l'épicerie.", "3. Vous … à la poste."] }], aide: "Le radical est toujours « ir- ».", correction: "1. irons · 2. iras · 3. irez" },
        { titre: "Je lis les mots en « ier »", consigne: "Lis en tapant les syllabes.", blocs: [{ t: "cartes", v: ["quar-tier", "é-pi-cier", "pa-pier", "hier", "ca-hier", "es-ca-lier", "pre-mier", "pa-nier"] }], aide: "« ier » se lit d'un seul souffle." }
      ]
    }),

    /* ------------------------------------------------------------------ SÉANCE 3 */
    base({
      id: "fr6-s3", ordre: 3,
      titre: "Séance 3 · Situer un lieu · indicateurs de lieu et contraires · lire des phrases",
      competenceId: "fr6-c2",
      competence: "Oral : situer un lieu. Écrit : utiliser les indicateurs de lieu et leurs contraires. Lecture : lire et comprendre des phrases.",
      objectif: "À la fin de la séance, l'élève indique oralement où se trouve un lieu, associe 5 indicateurs de lieu à leur contraire et lit 4 phrases en montrant le lieu décrit sur un plan.",
      prerequis: ["Vocabulaire de la séance 1."],
      duree: 55,
      materiel: ["Plan du quartier projeté", "Étiquettes des contraires", "Fiche d'exercices"],
      regles: ["Pour situer un lieu, je dis : « Le/La … se trouve + indicateur de lieu + lieu repère. »", "Les indicateurs vont par paires : devant/derrière, à gauche/à droite, près de/loin de, sur/sous, à l'intérieur/à l'extérieur."],
      etapes: [
        { phase: "Oral · Acte de parole 2 : situer un lieu", duree: 20,
          enseignant: ["Modeler sur le plan : « Je cherche la banque. Je regarde ce qu'il y a autour. Je dis : la banque se trouve à côté de la poste. »", "Jeu « Où se trouve… ? » : un élève demande, un autre répond."],
          consignes: ["Où se trouve la banque ?", "Pose la question à ton camarade avec « Où se trouve… ? »"],
          reponses: ["La banque se trouve à côté de la poste."],
          aides: [{ moment: "Réponse sans lieu repère", aide: "Question relance : « À côté de quoi ? »" }] },
        { phase: "Écrit · Point de langue 2 : indicateurs de lieu et contraires", duree: 15,
          enseignant: ["Présenter les paires de contraires avec des gestes et des objets (cartable, table).", "Exercice guidé puis autonome."],
          consignes: ["Relie chaque indicateur à son contraire.", "Remplace le mot souligné par son contraire."],
          reponses: ["devant/derrière ; près de/loin de ; à gauche/à droite ; sur/sous", "La poste est loin de l'école → près de l'école"],
          aides: [{ moment: "Hésitation", aide: "Faire le geste avec un objet réel." }] },
        { phase: "Lecture · Lire et comprendre des phrases", duree: 20,
          enseignant: ["Lecture modèle de 4 phrases ; lecture en écho par groupes de sens.", "Chaque élève lit une phrase puis pointe le lieu sur le plan (preuve)."],
          consignes: ["Lis la phrase, puis montre le lieu sur le plan."],
          reponses: ["Lieu correctement montré pour chaque phrase"],
          aides: [{ moment: "Lecture hachée", aide: "Barres de sens placées sur la phrase." }] }
      ],
      texte: { titre: "Phrases à lire", groupesSens: "La boulangerie se trouve / en face de l'école. // La banque est à droite / de la poste. // L'épicerie de monsieur Karim / est derrière la mosquée. // Le jardin public est loin de la gare.", motsCles: ["se trouve", "en face de", "à droite de", "derrière", "loin de"] },
      exercices: [
        { id: "1", type: "guidé", consigne: "Écris le contraire : devant ≠ … ; sur ≠ … ; à l'intérieur ≠ …", r: "derrière ; sous ; à l'extérieur", explication: "Paires de contraires." },
        { id: "2", type: "autonome", consigne: "Remplace par le contraire : Le chat est sous la table.", r: "Le chat est sur la table.", explication: "sous ≠ sur." },
        { id: "3", type: "autonome", consigne: "Remplace par le contraire : La poste est loin de l'école.", r: "La poste est près de l'école.", explication: "loin de ≠ près de." },
        { id: "4", type: "réinvestissement", consigne: "Écris où se trouve ton école dans ton quartier (une phrase).", r: "Exemple : Mon école se trouve en face du jardin public.", explication: "Lieu + se trouve + indicateur + lieu repère." }
      ],
      erreurs: [
        { erreur: "Contraire de « à côté de » = « loin »", cause: "Confusion proximité / opposition.", aide: "À côté de ≈ près de ; le contraire de près de est loin de." },
        { erreur: "« se trouve à côté la poste »", cause: "Oubli de « de ».", aide: "Carte-mémoire des locutions avec « de »." }
      ],
      differenciation: [{ profil: "Lecteurs fragiles", propositions: "Phrases courtes avec barres de sens ; lecture en binôme avec un lecteur plus sûr." }, { profil: "Élèves à l'aise", propositions: "Rédiger 3 phrases pour guider un camarade sur le plan." }],
      verification: { items: [{ q: "Contraire de « près de » ?", r: "loin de" }, { q: "Lis : « La banque est à droite de la poste » et montre la banque.", r: "Lecture et localisation justes" }], critere: "A : 2/2 · EC : 1/2 · NA : 0" },
      diapos: [
        { titre: "Où se trouve… ?", consigne: "Je regarde autour du lieu, puis je le situe.", blocs: [{ t: "p", v: "La banque se trouve à côté de la poste." }] },
        { titre: "Les contraires", consigne: "Associe chaque mot à son contraire.", blocs: [{ t: "tableau", v: { entetes: ["Mot", "Contraire"], lignes: [["devant", "…"], ["à gauche", "…"], ["près de", "…"], ["sur", "…"]] } }], correction: "derrière · à droite · loin de · sous" },
        { titre: "Je lis des phrases", consigne: "Lis la phrase, puis montre le lieu.", blocs: [{ t: "texte", v: "La boulangerie se trouve / en face de l'école. // La banque est à droite / de la poste." }] }
      ]
    }),

    /* ------------------------------------------------------------------ SÉANCE 4 (pilote) */
    base({
      id: "fr6-s4", ordre: 4, pilote: true,
      titre: "Séance 4 · Dialogue et lecture : « Demain, nous irons à la poste »",
      competenceId: "fr6-c3",
      competence: "Jouer un dialogue reprenant les actes de parole (déplacement futur, situer un lieu) ; lire un texte avec fluidité et le comprendre.",
      objectif: "À la fin de la séance, l'élève joue un dialogue de 4 répliques avec l'intonation juste, lit le texte « Demain, nous irons à la poste » par groupes de sens (≥ 90 mots correctement lus par minute ou progrès de 10 mots entre la 1re et la 3e lecture) et répond à 4 questions sur 5 en montrant la phrase qui justifie sa réponse.",
      prerequis: ["Futur de « aller » (séance 2).", "Indicateurs de lieu (séances 1 et 3).", "Lecture des mots en « ier » (séance 2)."],
      duree: 55,
      materiel: ["Diaporama projetable (dialogue, texte découpé, questions)", "Texte imprimé en deux versions : avec barres de sens / sans barres", "Grille de fluidité (MCLM, erreurs, expressivité) et chronomètre", "Cartes-rôles pour le dialogue", "Fiche de questions et corrigé"],
      alignement: {
        statut: "a_verifier", refs: [],
        note: "Séance construite à partir du plan de la séance 4 fourni par l'enseignant (Dialogue 25 min : « Est-ce que tu iras demain à l'épicerie ? » « Où se trouve l'épicerie ? » ; Lecture 30 min : texte, fluidité et compréhension). Le texte et le dialogue sont des créations originales, à confronter au livret de l'élève."
      },
      regles: [
        "Quand je lis, je m'arrête un peu à la virgule (/) et plus longtemps au point (//).",
        "À un point d'interrogation, ma voix monte à la fin. À un point d'exclamation, je lis avec émotion.",
        "Les guillemets « » montrent qu'un personnage parle : je change ma voix.",
        "Pour répondre à une question, je retrouve la phrase du texte qui donne la réponse et je la montre."
      ],
      texte: {
        titre: "Demain, nous irons à la poste",
        groupesSens: "Samedi matin, / maman donne une lettre à Rania. // « Demain, / tu iras à la poste / avec ton petit frère Adam. » // Rania demande : / « Où se trouve la poste, maman ? » // « Vous sortirez de la maison, / vous tournerez à gauche, / puis vous marcherez tout droit. // La poste est en face de la boulangerie, / à côté de la banque. » // Adam demande : / « Est-ce que c'est loin ? » // « Non, / c'est près d'ici, / juste après l'épicerie de monsieur Karim. » // Le lendemain, / les deux enfants suivent le chemin. // Devant la boulangerie, / Adam sent l'odeur du pain chaud. // « Après la poste, / nous irons acheter un croissant ! » / dit-il. // Rania sourit : / « D'abord la lettre, / ensuite le croissant ! »",
        versionAutonome: "Samedi matin, maman donne une lettre à Rania. « Demain, tu iras à la poste avec ton petit frère Adam. » Rania demande : « Où se trouve la poste, maman ? » « Vous sortirez de la maison, vous tournerez à gauche, puis vous marcherez tout droit. La poste est en face de la boulangerie, à côté de la banque. » Adam demande : « Est-ce que c'est loin ? » « Non, c'est près d'ici, juste après l'épicerie de monsieur Karim. » Le lendemain, les deux enfants suivent le chemin. Devant la boulangerie, Adam sent l'odeur du pain chaud. « Après la poste, nous irons acheter un croissant ! » dit-il. Rania sourit : « D'abord la lettre, ensuite le croissant ! »",
        motsCles: ["la poste", "la boulangerie", "l'épicerie", "tu iras", "nous irons", "en face de", "à côté de", "le lendemain", "l'odeur", "un croissant"],
        questions: [
          { type: "Repérer une information", q: "Avec qui Rania ira-t-elle à la poste ?", r: "Avec son petit frère Adam.", preuve: "« Demain, tu iras à la poste avec ton petit frère Adam. »" },
          { type: "Repérer une information", q: "Où se trouve la poste ?", r: "En face de la boulangerie, à côté de la banque.", preuve: "« La poste est en face de la boulangerie, à côté de la banque. »" },
          { type: "Relier des indices", q: "Pourquoi Adam veut-il acheter un croissant ?", r: "Parce qu'il sent l'odeur du pain chaud devant la boulangerie.", preuve: "« Devant la boulangerie, Adam sent l'odeur du pain chaud. »" },
          { type: "Relier des indices (inférence)", q: "Pourquoi les enfants vont-ils à la poste ?", r: "Pour envoyer (déposer) la lettre que maman a donnée à Rania.", preuve: "« maman donne une lettre à Rania » + « D'abord la lettre »" },
          { type: "Idée principale", q: "Choisis la phrase qui résume le texte : a) Adam aime les croissants. b) Deux enfants suivent les indications de leur maman pour aller à la poste. c) La boulangerie est à côté de la banque.", r: "b", preuve: "a et c sont des détails ; b dit ce qui se passe dans tout le texte." },
          { type: "Reformuler", q: "Explique le chemin de la maison à la poste avec tes mots.", r: "On sort de la maison, on tourne à gauche, on marche tout droit ; la poste est après l'épicerie, en face de la boulangerie.", preuve: "Paroles de maman, 2e paragraphe" },
          { type: "Justifier", q: "Montre la phrase qui prouve que la poste n'est pas loin.", r: "« Non, c'est près d'ici. »", preuve: "Réponse de maman à Adam" }
        ]
      },
      etapes: [
        { phase: "Présentation de l'objectif et rappel", duree: 3,
          enseignant: ["Annoncer : « Aujourd'hui, vous allez jouer un dialogue pour demander où l'on ira et où se trouve un lieu. Puis vous lirez un texte de mieux en mieux, et vous montrerez dans le texte la preuve de vos réponses. »", "Rappel éclair sur ardoise : futur de « aller » avec tu et nous."],
          consignes: ["Écris sur l'ardoise : tu (aller) au futur ; nous (aller) au futur."],
          reponses: ["tu iras ; nous irons"],
          aides: [{ moment: "Erreur de conjugaison", aide: "Montrer l'affiche du futur de « aller » (séance 2)." }] },
        { phase: "Oral · Dialogue : modelage", duree: 7,
          enseignant: ["Projeter le dialogue. Le jouer avec un élève en exagérant l'intonation de la question.", "Verbaliser : « Ma voix monte à la fin de la question. Pour répondre, je situe le lieu avec un repère : en face de, à côté de. »"],
          consignes: ["Écoutez comment je pose la question et comment je réponds."],
          reponses: ["—"],
          aides: [] },
        { phase: "Oral · Dialogue : pratique guidée puis autonome", duree: 15,
          enseignant: ["Lecture en écho de chaque réplique.", "Binômes : jouer le dialogue, puis changer de rôle.", "Variante : remplacer « l'épicerie » par un autre lieu de la scène (cartes-lieux). Faire passer 2 ou 3 binômes devant le groupe."],
          consignes: ["Jouez le dialogue à deux, puis changez de rôle.", "Choisis une carte-lieu et refais le dialogue avec ce lieu."],
          reponses: ["— Est-ce que tu iras demain à l'épicerie ? — Oui, j'irai à l'épicerie avec mon père. — Où se trouve l'épicerie ? — Elle se trouve en face de la boulangerie, à côté de la banque."],
          aides: [{ moment: "L'élève ne sait plus la structure", aide: "Bande-phrase : « Elle se trouve … de … »" }, { moment: "Intonation plate", aide: "Geste de la main qui monte sur la fin de la question." }],
          retrait: "Le dialogue projeté est masqué pour la variante avec les cartes-lieux ; seule la bande-phrase reste." },
        { phase: "Lecture · Modelage et lecture en écho (fluidité)", duree: 8,
          enseignant: ["Lecture modèle du texte découpé en groupes de sens ; verbaliser : « Ici, il y a des guillemets : c'est maman qui parle, je change de voix. »", "Lecture en écho, groupe de sens par groupe de sens.", "Décoder les mots difficiles avant : le lendemain, l'odeur, l'épicerie, croissant."],
          consignes: ["Suivez avec le doigt. Répétez après moi avec la même voix."],
          reponses: ["Lecture en écho fidèle (pauses, intonation)"],
          aides: [{ moment: "Mot mal décodé", aide: "Carte-mot syllabée : le len-de-main, é-pi-ce-rie." }] },
        { phase: "Lecture · Lectures en binômes et lectures répétées chronométrées", duree: 10,
          enseignant: ["Binômes : l'élève A lit, l'élève B suit et coche les erreurs ; on inverse.", "Lectures répétées : 3 lectures d'une minute ; noter le nombre de mots lus correctement (MCLM) et l'expressivité (grille 1 à 4).", "Passer de la version avec barres de sens à la version sans barres à la 3e lecture."],
          consignes: ["Lis pendant une minute. Ton binôme compte les mots bien lus.", "Relis en essayant de faire mieux : même précision, plus d'expression."],
          reponses: ["Progrès entre la 1re et la 3e lecture (mots lus, erreurs, expressivité)"],
          aides: [{ moment: "Lecteur très lent", aide: "Lire seulement les 4 premières phrases ; lecture en duo avec l'enseignant." }],
          retrait: "Version avec barres de sens → version sans barres à la 3e lecture." },
        { phase: "Lecture · Compréhension : questionner et justifier", duree: 9,
          enseignant: ["Questions 1 à 3 à l'oral : exiger la phrase-preuve (« Montre-moi où c'est écrit »).", "Questions 4 à 7 sur la fiche, en autonomie.", "Modeler pour la question d'inférence : « Le texte ne le dit pas directement. Je relie deux indices : maman donne une lettre + d'abord la lettre. »"],
          consignes: ["Réponds à la question, puis montre la phrase qui prouve ta réponse."],
          reponses: ["Voir le tableau des questions et le corrigé"],
          aides: [{ moment: "Réponse sans preuve", aide: "Relance : « Quelle phrase te le dit ? Souligne-la. »" }] },
        { phase: "Vérification rapide des acquis", duree: 3,
          enseignant: ["Ticket de sortie : 2 questions écrites + noter le MCLM de la 3e lecture dans le suivi."],
          consignes: ["Réponds seul aux deux questions."],
          reponses: ["Voir vérification"], aides: [] }
      ],
      exercices: [
        { id: "1", type: "guidé", consigne: "Avec qui Rania ira-t-elle à la poste ? Recopie la phrase qui le prouve.", r: "Avec son petit frère Adam : « Demain, tu iras à la poste avec ton petit frère Adam. »", explication: "La réponse est écrite dans les paroles de maman." },
        { id: "2", type: "guidé", consigne: "Où se trouve la poste ?", r: "En face de la boulangerie, à côté de la banque.", explication: "Phrase de maman, avec deux indicateurs de lieu." },
        { id: "3", type: "autonome", consigne: "Pourquoi Adam veut-il acheter un croissant ?", r: "Parce qu'il sent l'odeur du pain chaud devant la boulangerie.", explication: "On relie : devant la boulangerie + odeur du pain chaud → il a envie d'un croissant." },
        { id: "4", type: "autonome", consigne: "Pourquoi les enfants vont-ils à la poste ?", r: "Pour déposer (envoyer) la lettre de maman.", explication: "Inférence : maman donne une lettre ; Rania dit « D'abord la lettre »." },
        { id: "5", type: "autonome", consigne: "Choisis le résumé : a) Adam aime les croissants. b) Deux enfants suivent les indications de leur maman pour aller à la poste. c) La boulangerie est à côté de la banque.", r: "b", explication: "a et c sont des détails ; b résume tout le texte." },
        { id: "6", type: "réinvestissement", consigne: "Explique le chemin de la maison à la poste avec tes mots (2 phrases).", r: "On sort de la maison et on tourne à gauche. On marche tout droit jusqu'à la poste, en face de la boulangerie.", explication: "Reformulation avec les indicateurs de lieu et l'ordre des étapes." },
        { id: "7", type: "réinvestissement", consigne: "Écris le dialogue avec un autre lieu : « Est-ce que tu iras demain à … ? » « Où se trouve … ? »", r: "Exemple : « Est-ce que tu iras demain à la banque ? — Oui, j'irai à la banque. — Où se trouve la banque ? — Elle se trouve à côté de la poste. »", explication: "Réemploi du futur de « aller » et d'un indicateur de lieu." }
      ],
      erreurs: [
        { erreur: "Lecture mot à mot, sans pause aux virgules.", cause: "Décodage encore coûteux ; ponctuation ignorée.", aide: "Version avec barres de sens ; lecture en écho groupe par groupe ; retrait des barres à la 3e lecture." },
        { erreur: "Intonation plate aux questions et aux exclamations.", cause: "La ponctuation n'est pas associée à la voix.", aide: "Geste de la main (voix qui monte), lecture modèle exagérée puis imitation." },
        { erreur: "Ne change pas de voix dans les paroles rapportées.", cause: "Guillemets non repérés.", aide: "Surligner les guillemets en couleur ; lecture à plusieurs voix (narrateur, maman, Adam, Rania)." },
        { erreur: "Répond « pour un croissant » à la question 4.", cause: "Confusion entre deux buts ; pas de relecture.", aide: "Relire la première phrase et la dernière ; tableau « indice 1 + indice 2 = je comprends »." },
        { erreur: "Réponse juste sans phrase-preuve.", cause: "Habitude de répondre de mémoire.", aide: "Exiger de souligner la phrase avant d'écrire la réponse." }
      ],
      differenciation: [
        { profil: "Élèves NA au diagnostic de fluidité (< 60 MCLM)", propositions: "Lire les 4 premières phrases seulement, avec barres de sens ; lecture en duo avec l'enseignant ; questions 1 à 3 à l'oral." },
        { profil: "Élèves EC", propositions: "Texte entier avec barres de sens aux 2 premières lectures ; questions 1 à 5 avec carte-aide « Quelle phrase te le dit ? »." },
        { profil: "Élèves A", propositions: "Théâtre de lecteurs à 4 voix ; questions 6 et 7 ; inventer une suite (au retour de la poste)." }
      ],
      verification: {
        items: [
          { q: "Où se trouve la poste ? Recopie la phrase-preuve.", r: "En face de la boulangerie, à côté de la banque." },
          { q: "Pourquoi les enfants vont-ils à la poste ?", r: "Pour déposer la lettre de maman." },
          { q: "MCLM à la 3e lecture (noté par l'enseignant)", r: "≥ 90 ou progrès de 10 mots" }
        ],
        critere: "A : 2 réponses justes et justifiées + critère de fluidité · EC : 1 réponse ou fluidité non atteinte · NA : 0"
      },
      diapos: [
        { titre: "Demain, nous irons à la poste", consigne: "Objectif : jouer un dialogue, puis lire un texte de mieux en mieux et prouver mes réponses.", blocs: [{ t: "cartes", v: ["la poste", "la boulangerie", "l'épicerie", "la banque"] }] },
        { titre: "Rappel", consigne: "Conjugue « aller » au futur.", blocs: [{ t: "liste", v: ["tu …", "nous …"] }], aide: "Le radical est « ir- ».", correction: "tu iras · nous irons" },
        { titre: "Le dialogue", consigne: "Écoute, puis joue le dialogue avec ton voisin.", blocs: [{ t: "liste", v: ["— Est-ce que tu iras demain à l'épicerie ?", "— Oui, j'irai à l'épicerie avec mon père.", "— Où se trouve l'épicerie ?", "— Elle se trouve en face de la boulangerie, à côté de la banque."] }], aide: "À la fin d'une question, ma voix monte." },
        { titre: "À vous ! Changez de lieu", consigne: "Choisis une carte-lieu et refais le dialogue.", blocs: [{ t: "cartes", v: ["la banque", "la poste", "la boulangerie", "le jardin"] }], aide: "Elle se trouve … de …" },
        { titre: "Les mots difficiles", consigne: "Lis les mots en tapant les syllabes.", blocs: [{ t: "cartes", v: ["le len-de-main", "l'o-deur", "l'é-pi-ce-rie", "un crois-sant", "la bou-lan-ge-rie"] }] },
        { titre: "Je lis par groupes de sens", consigne: "Suis avec le doigt et répète après moi.", blocs: [{ t: "texte", v: "Samedi matin, / maman donne une lettre à Rania. // « Demain, / tu iras à la poste / avec ton petit frère Adam. » // Rania demande : / « Où se trouve la poste, maman ? » // « Vous sortirez de la maison, / vous tournerez à gauche, / puis vous marcherez tout droit. // La poste est en face de la boulangerie, / à côté de la banque. »" }], aide: "/ : petite pause · // : grande pause · ? : la voix monte" },
        { titre: "Je lis par groupes de sens (suite)", consigne: "Suis avec le doigt et répète après moi.", blocs: [{ t: "texte", v: "Adam demande : / « Est-ce que c'est loin ? » // « Non, / c'est près d'ici, / juste après l'épicerie de monsieur Karim. » // Le lendemain, / les deux enfants suivent le chemin. // Devant la boulangerie, / Adam sent l'odeur du pain chaud. // « Après la poste, / nous irons acheter un croissant ! » / dit-il. // Rania sourit : / « D'abord la lettre, / ensuite le croissant ! »" }], aide: "! : je lis avec émotion" },
        { titre: "Je lis seul", consigne: "Lis le texte sans les barres. Ton binôme compte les mots bien lus en une minute.", blocs: [{ t: "p", v: "1re lecture → 2e lecture → 3e lecture : je lis plus juste et avec plus d'expression." }, { t: "tableau", v: { entetes: ["Lecture", "Mots bien lus", "Erreurs", "Expression (1 à 4)"], lignes: [["1re", "", "", ""], ["2e", "", "", ""], ["3e", "", "", ""]] } }] },
        { titre: "Je comprends", consigne: "Réponds, puis montre la phrase qui le prouve.", blocs: [{ t: "liste", v: ["1. Avec qui Rania ira-t-elle à la poste ?", "2. Où se trouve la poste ?", "3. Pourquoi Adam veut-il acheter un croissant ?"] }], aide: "Cherche les mots de la question dans le texte.", correction: "1. Avec son petit frère Adam. · 2. En face de la boulangerie, à côté de la banque. · 3. Il sent l'odeur du pain chaud." },
        { titre: "Je relie les indices", consigne: "Pourquoi les enfants vont-ils à la poste ?", blocs: [{ t: "tableau", v: { entetes: ["Indice 1", "Indice 2", "Je comprends"], lignes: [["maman donne une lettre", "« D'abord la lettre »", "?"]] } }], aide: "Le texte ne le dit pas directement : relie les deux indices.", correction: "Ils vont déposer la lettre de maman." },
        { titre: "L'idée principale", consigne: "Quelle phrase résume le texte ?", blocs: [{ t: "liste", v: ["a) Adam aime les croissants.", "b) Deux enfants suivent les indications de leur maman pour aller à la poste.", "c) La boulangerie est à côté de la banque."] }], aide: "Un détail ne raconte pas tout le texte.", correction: "b) — a et c sont des détails." },
        { titre: "Ticket de sortie", consigne: "Réponds seul.", blocs: [{ t: "liste", v: ["1. Où se trouve la poste ? Recopie la phrase-preuve.", "2. Pourquoi les enfants vont-ils à la poste ?"] }], correction: "1. « La poste est en face de la boulangerie, à côté de la banque. » · 2. Pour déposer la lettre de maman." }
      ]
    }),

    /* ------------------------------------------------------------------ SÉANCE 5 */
    base({
      id: "fr6-s5", ordre: 5,
      titre: "Séance 5 · Prise de parole et écriture : mon trajet de demain",
      competenceId: "fr6-c6",
      competence: "Prendre la parole pour parler d'un déplacement futur et situer un lieu ; écrire un court texte.",
      objectif: "À la fin de la séance, l'élève présente oralement son trajet de demain (4 phrases) et écrit un texte de 4 à 5 phrases contenant au moins 2 verbes au futur et 3 indicateurs de lieu.",
      prerequis: ["Futur de « aller » ; indicateurs de lieu ; vocabulaire du quartier."],
      duree: 55,
      materiel: ["Plan du quartier", "Banque de mots", "Grille d'autoévaluation de l'écrit", "Cahier d'écriture"],
      regles: ["Pour raconter un trajet, j'utilise des mots d'ordre : d'abord, ensuite, puis, enfin.", "Je relis mon texte avec la grille : futur, indicateurs de lieu, majuscule et point."],
      exempleResolu: { enonce: "Texte modèle écrit devant les élèves", etapes: ["Demain, j'irai à la boulangerie avec ma sœur.", "D'abord, nous sortirons de la maison et nous tournerons à droite.", "Ensuite, nous passerons devant la banque.", "La boulangerie se trouve en face de la poste.", "Enfin, nous rentrerons avec du pain chaud."], commentaire: "Je pense à voix haute : « Je commence par dire où j'irai. Puis je donne le chemin dans l'ordre avec d'abord, ensuite, enfin. Je situe le lieu avec un repère. »" },
      etapes: [
        { phase: "Oral · Prise de parole", duree: 25,
          enseignant: ["Modeler une présentation de trajet sur le plan en verbalisant les étapes.", "Préparation en binôme (2 min) avec la banque de mots, puis passage de chaque élève (4 phrases).", "Rétroaction ciblée : un point réussi, un point à améliorer."],
          consignes: ["Présente ton trajet de demain : où iras-tu ? Par où passeras-tu ? Où se trouve ce lieu ?"],
          reponses: ["Demain, j'irai à la poste. Je tournerai à gauche… La poste se trouve à côté de la banque."],
          aides: [{ moment: "Blocage", aide: "Carte-étapes : Où ? → Le chemin → Où se trouve le lieu ?" }] },
        { phase: "Écriture · Écrire un texte", duree: 30,
          enseignant: ["Écrire le texte modèle devant les élèves en verbalisant (exemple résolu).", "Écriture individuelle avec la banque de mots.", "Relecture avec la grille d'autoévaluation, puis correction en binôme."],
          consignes: ["Écris ton trajet de demain en 4 ou 5 phrases. Utilise le futur et 3 mots pour situer.", "Relis ton texte avec la grille et coche."],
          reponses: ["Texte de 4 à 5 phrases, 2 verbes au futur, 3 indicateurs de lieu"],
          aides: [{ moment: "Texte trop court", aide: "Questions-guides : Avec qui ? Par où ? Que verras-tu devant / à côté ?" }],
          retrait: "Le texte modèle est masqué avant l'écriture ; seule la banque de mots reste affichée." }
      ],
      exercices: [
        { id: "1", type: "guidé", consigne: "Remets dans l'ordre : Ensuite, je passerai devant la banque. / Demain, j'irai à la poste. / Enfin, j'arriverai à la poste.", r: "Demain, j'irai à la poste. Ensuite, je passerai devant la banque. Enfin, j'arriverai à la poste.", explication: "Les mots d'ordre guident la suite des phrases." },
        { id: "2", type: "réinvestissement", consigne: "Écris ton trajet de demain (4 à 5 phrases).", r: "Voir le texte modèle et la grille.", explication: "Grille : futur (2), indicateurs de lieu (3), mots d'ordre, majuscules et points." }
      ],
      erreurs: [
        { erreur: "Verbes au présent dans le texte.", cause: "Le futur n'est pas automatisé.", aide: "Surligner « Demain » et vérifier chaque verbe avec la grille." },
        { erreur: "Phrases sans indicateur de lieu.", cause: "Le texte raconte sans situer.", aide: "Question-guide : « Où se trouve ce lieu ? À côté de quoi ? »" }
      ],
      differenciation: [{ profil: "Scripteurs fragiles", propositions: "Texte à trous à compléter avec la banque de mots (3 phrases)." }, { profil: "Élèves à l'aise", propositions: "Ajouter ce que l'on verra en chemin et une phrase de dialogue." }],
      verification: { items: [{ q: "Le texte contient-il 2 verbes au futur ?", r: "Oui / non" }, { q: "Le texte contient-il 3 indicateurs de lieu ?", r: "Oui / non" }], critere: "A : 2 critères · EC : 1 · NA : 0" },
      diapos: [
        { titre: "Mon trajet de demain", consigne: "Où iras-tu ? Par où passeras-tu ? Où se trouve ce lieu ?", blocs: [{ t: "cartes", v: ["Demain, j'irai…", "D'abord…", "Ensuite…", "Enfin…", "… se trouve à côté de…"] }] },
        { titre: "Texte modèle", consigne: "Lis le texte modèle.", blocs: [{ t: "liste", v: ["Demain, j'irai à la boulangerie avec ma sœur.", "D'abord, nous sortirons de la maison et nous tournerons à droite.", "Ensuite, nous passerons devant la banque.", "La boulangerie se trouve en face de la poste.", "Enfin, nous rentrerons avec du pain chaud."] }] },
        { titre: "J'écris", consigne: "Écris ton trajet en 4 ou 5 phrases.", blocs: [{ t: "tableau", v: { entetes: ["Je vérifie", "✔"], lignes: [["2 verbes au futur", ""], ["3 mots pour situer", ""], ["d'abord, ensuite, enfin", ""], ["majuscules et points", ""]] } }] }
      ]
    }),

    /* ------------------------------------------------------------------ SÉANCE 6 */
    base({
      id: "fr6-s6", ordre: 6,
      titre: "Séance 6 · Révision et lecture offerte « Le secret de mon quartier »",
      competenceId: "fr6-c5",
      competence: "Réinvestir le vocabulaire, la lecture et l'écriture de la semaine ; écouter une histoire et en dégager l'idée principale.",
      objectif: "À la fin de la séance, l'élève réussit au moins 4 questions en rafale sur 6, lit un court texte sans erreur sur les mots de la semaine, écrit un paragraphe de 3 phrases et dit en une phrase l'idée principale de l'histoire entendue.",
      prerequis: ["Séances 1 à 5 de la semaine."],
      duree: 55,
      materiel: ["Diaporama de révision", "Fiche de révision", "Texte de l'histoire (lecture offerte)"],
      regles: ["Pour trouver l'idée principale, je me demande : de qui parle l'histoire et que se passe-t-il d'important ?"],
      texte: {
        titre: "Le secret de mon quartier (lecture offerte)",
        groupesSens: "Dans mon quartier, / il y a une vieille porte bleue / entre la boulangerie et la banque. // Personne ne sait ce qu'il y a derrière. // Chaque matin, / je passe devant elle / en allant à l'école. // Un jour, / la porte est ouverte. // Je m'approche doucement… / Derrière la porte, / il y a un petit jardin plein de fleurs, / et un vieil homme qui arrose ses plantes. // « Entre, / n'aie pas peur ! / me dit-il en souriant. / Ce jardin est mon secret. / Tu pourras venir quand tu voudras. » // Depuis ce jour, / j'ai un ami dans mon quartier, / et le secret de la porte bleue / est aussi un peu le mien.",
        questions: [
          { type: "Repérer", q: "Où se trouve la porte bleue ?", r: "Entre la boulangerie et la banque.", preuve: "1re phrase" },
          { type: "Relier des indices", q: "Pourquoi l'enfant dit-il « le secret est aussi un peu le mien » ?", r: "Parce que le vieil homme l'a invité à revenir dans son jardin secret.", preuve: "« Tu pourras venir quand tu voudras. »" },
          { type: "Idée principale", q: "Dis en une phrase de quoi parle l'histoire.", r: "Un enfant découvre le jardin secret derrière une porte de son quartier et se fait un ami.", preuve: "—" }
        ]
      },
      etapes: [
        { phase: "Révision : vocabulaire, lecture, écriture, questions en rafale", duree: 35,
          enseignant: ["Questions en rafale (6 questions rapides à l'ardoise) sur le vocabulaire, les contraires et le futur de « aller ».", "Lecture d'un court texte de révision en binômes.", "Écriture d'un paragraphe de 3 phrases sur un lieu du quartier.", "Correction immédiate, reprise ciblée des erreurs fréquentes."],
          consignes: ["Écris la réponse sur l'ardoise, lève-la à mon signal.", "Écris 3 phrases pour présenter un lieu de ton quartier et dire où il se trouve."],
          reponses: ["Questions en rafale : voir corrigé", "Paragraphe de 3 phrases avec vocabulaire de la semaine"],
          aides: [{ moment: "Erreurs sur le futur", aide: "Affiche du futur de « aller »." }] },
        { phase: "Lecture offerte : « Le secret de mon quartier »", duree: 20,
          enseignant: ["Lire l'histoire avec expression (modèle de lecture fluide).", "Questions de compréhension à l'oral ; faire justifier par le passage entendu (relire le passage).", "Faire dire l'idée principale en une phrase."],
          consignes: ["Écoute l'histoire. Ensuite, dis en une phrase de quoi elle parle."],
          reponses: ["Voir les questions sur le texte"],
          aides: [{ moment: "Idée principale trop détaillée", aide: "« De qui parle l'histoire ? Que se passe-t-il d'important ? »" }] }
      ],
      exercices: [
        { id: "1", type: "guidé", consigne: "Questions en rafale : contraire de « devant » ; « nous » + aller au futur ; contraire de « loin de » ; « ils » + aller au futur ; lis « quartier » ; « tu » + aller au futur.", r: "derrière ; nous irons ; près de ; ils iront ; [kaʁtje] ; tu iras", explication: "Révision des points de langue de la semaine." },
        { id: "2", type: "réinvestissement", consigne: "Écris 3 phrases pour présenter un lieu de ton quartier et dire où il se trouve.", r: "Exemple : Dans mon quartier, il y a une épicerie. Elle se trouve en face de la mosquée. Demain, j'irai acheter du lait.", explication: "Lieu + localisation + phrase au futur." }
      ],
      erreurs: [{ erreur: "Paragraphe sans localisation.", cause: "Consigne partiellement lue.", aide: "Souligner « dire où il se trouve » dans la consigne." }],
      differenciation: [{ profil: "Élèves en difficulté", propositions: "Questions en rafale à l'oral ; paragraphe à compléter." }, { profil: "Élèves à l'aise", propositions: "Imaginer la suite de l'histoire en 3 phrases." }],
      verification: { items: [{ q: "Questions en rafale", r: "≥ 4/6" }, { q: "Idée principale de l'histoire", r: "Phrase juste" }], critere: "A : 2 critères · EC : 1 · NA : 0" },
      diapos: [
        { titre: "Questions en rafale", consigne: "Écris la réponse sur l'ardoise.", blocs: [{ t: "liste", v: ["1. Contraire de « devant » ?", "2. nous + aller au futur ?", "3. Contraire de « loin de » ?", "4. ils + aller au futur ?", "5. Lis : quartier", "6. tu + aller au futur ?"] }], correction: "1. derrière · 2. nous irons · 3. près de · 4. ils iront · 5. quartier · 6. tu iras" },
        { titre: "J'écris", consigne: "Présente un lieu de ton quartier en 3 phrases et dis où il se trouve.", blocs: [{ t: "cartes", v: ["Dans mon quartier, il y a…", "Il/Elle se trouve…", "Demain, j'irai…"] }] },
        { titre: "Lecture offerte", consigne: "Écoute l'histoire : « Le secret de mon quartier ».", blocs: [{ t: "p", v: "Ensuite, dis en une phrase de quoi parle l'histoire." }], correction: "Un enfant découvre le jardin secret derrière une porte de son quartier et se fait un ami." }
      ]
    })
  ];

  if (typeof module !== "undefined") module.exports = liste;
  else SOUTIEN_SEANCES.push.apply(SOUTIEN_SEANCES, liste);
})();
