/* Séances pilotes : français 5AEP, arabe 5AEP, arabe 6AEP, mathématiques 5AEP.
 * Textes, dialogues et exercices : créations originales pour ce logiciel.
 * Les leçons du livret de l'élève n'ayant pas encore été fournies pour ces disciplines,
 * l'alignement est marqué « à vérifier ». */
(function () {
  var A_VERIFIER = function (note) { return { statut: "a_verifier", refs: [], note: note }; };

  var liste = [
    /* ================================================================ FRANÇAIS 5AEP */
    {
      id: "fr5-s1", pilote: true, niveau: "5AEP", discipline: "fr", langue: "fr", dir: "ltr",
      titre: "Lire par groupes de sens et prouver sa réponse : « Le cartable de Yassine »",
      competenceId: "fr5-c3",
      competence: "Lire un texte court avec fluidité (groupes de sens, ponctuation) et repérer une information explicite en la justifiant par le texte.",
      objectif: "À la fin de la séance, l'élève lit le texte « Le cartable de Yassine » par groupes de sens (≥ 70 mots correctement lus par minute ou progrès de 10 mots entre la 1re et la 3e lecture) et répond à 3 questions sur 4 « Qui ? Où ? Quand ? Pourquoi ? » en montrant la phrase-preuve.",
      prerequis: ["Décoder les graphies ou, on, an, oi, ai.", "Reconnaître les mots fréquents (avec, dans, sous, toujours).", "Connaître le rôle du point et de la majuscule."],
      duree: 60,
      materiel: ["Diaporama projetable", "Texte imprimé en deux versions (avec barres de sens / sans barres)", "Grille de fluidité et chronomètre", "Fiche de questions et corrigé", "Surligneurs"],
      alignement: A_VERIFIER("Séance construite sur la progression de soutien (compétences fr5-c3 et fr5-c4). Le texte est original ; à rapprocher de l'unité en cours du livret 5AEP lorsque les titres des leçons seront fournis."),
      regles: [
        "Je lis par groupes de mots qui vont ensemble : je ne m'arrête pas après chaque mot.",
        "À la virgule (/), je fais une petite pause. Au point (//), je fais une grande pause.",
        "Pour répondre, je cherche dans le texte le mot qui répond à la question et je montre la phrase."
      ],
      texte: {
        titre: "Le cartable de Yassine",
        groupesSens: "Ce matin, / Yassine cherche son cartable partout. // Il regarde sous le lit, / derrière la porte / et dans la cuisine. // « Maman, / as-tu vu mon cartable ? » / demande-t-il. // Maman sourit : / « Hier soir, / tu as joué au ballon dans le jardin. » // Yassine court dans le jardin. // Son cartable est là, / sous l'olivier, / tout mouillé par la rosée. // Yassine range vite ses cahiers / et part à l'école. // Ce soir, / il posera toujours son cartable / près de son lit.",
        versionAutonome: "Ce matin, Yassine cherche son cartable partout. Il regarde sous le lit, derrière la porte et dans la cuisine. « Maman, as-tu vu mon cartable ? » demande-t-il. Maman sourit : « Hier soir, tu as joué au ballon dans le jardin. » Yassine court dans le jardin. Son cartable est là, sous l'olivier, tout mouillé par la rosée. Yassine range vite ses cahiers et part à l'école. Ce soir, il posera toujours son cartable près de son lit.",
        motsCles: ["le cartable", "partout", "derrière", "la cuisine", "sourit", "l'olivier", "mouillé", "la rosée", "toujours"],
        questions: [
          { type: "Repérer (Qui ?)", q: "Qui cherche son cartable ?", r: "Yassine.", preuve: "« Ce matin, Yassine cherche son cartable partout. »" },
          { type: "Repérer (Où ?)", q: "Où Yassine trouve-t-il son cartable ?", r: "Dans le jardin, sous l'olivier.", preuve: "« Son cartable est là, sous l'olivier… »" },
          { type: "Repérer (Quand ?)", q: "Quand Yassine a-t-il joué au ballon ?", r: "Hier soir.", preuve: "« Hier soir, tu as joué au ballon dans le jardin. »" },
          { type: "Relier deux phrases (Pourquoi ?)", q: "Pourquoi le cartable est-il dans le jardin ?", r: "Parce que Yassine a joué au ballon dans le jardin hier soir et l'a oublié là.", preuve: "Phrase de maman + « Son cartable est là »" },
          { type: "Reformuler", q: "Que va faire Yassine ce soir ?", r: "Il va poser son cartable près de son lit.", preuve: "Dernière phrase" }
        ]
      },
      etapes: [
        { phase: "Présentation de l'objectif et rappel", duree: 4,
          enseignant: ["Annoncer : « Aujourd'hui, vous allez lire un texte de mieux en mieux, en faisant des pauses au bon endroit, et vous allez prouver vos réponses avec le texte. »", "Lecture éclair de 6 mots fréquents (cartes) : avec, dans, sous, toujours, derrière, partout."],
          consignes: ["Lisez la carte que je montre, tous ensemble."],
          reponses: ["Lecture juste et rapide des 6 mots"],
          aides: [{ moment: "Mot hésité", aide: "Le reprendre en fin de série, puis le relire deux fois." }] },
        { phase: "Décodage des mots difficiles", duree: 6,
          enseignant: ["Présenter les mots syllabés : car-ta-ble, cui-si-ne, o-li-vier, mouil-lé, ro-sée.", "Verbaliser : « Dans mouillé, ill se lit [j] comme dans fille. »", "Lecture en écho, puis lecture individuelle rapide."],
          consignes: ["Lis le mot en tapant les syllabes, puis lis-le d'un trait."],
          reponses: ["Lecture correcte des 5 mots"],
          aides: [{ moment: "ill mal lu", aide: "Carte-son « ill = [j] » avec l'image d'une fille." }] },
        { phase: "Modelage de la lecture par groupes de sens", duree: 8,
          enseignant: ["Lire le texte découpé à voix haute en exagérant les pauses.", "Penser à voix haute : « Je vois une barre, je fais une petite pause. Là, deux barres : c'est un point, je m'arrête plus longtemps. Il y a un point d'interrogation : ma voix monte. »", "Lecture en écho groupe de sens par groupe de sens."],
          consignes: ["Suivez avec le doigt. Répétez après moi avec la même voix."],
          reponses: ["Pauses aux barres, voix qui monte à la question"],
          aides: [] },
        { phase: "Pratique guidée : lectures en binômes", duree: 12,
          enseignant: ["Binômes : A lit une phrase, B suit du doigt et signale une erreur ; on inverse à chaque phrase.", "Circuler ; noter les élèves qui lisent mot à mot.", "Lecture à plusieurs voix : narrateur, Yassine, maman."],
          consignes: ["Lis une phrase, ton binôme suit. Changez à chaque point.", "Lisez à trois : le narrateur, Yassine et maman."],
          reponses: ["Lecture fluide, changement de voix dans les guillemets"],
          aides: [{ moment: "Lecture mot à mot", aide: "Reprendre en duo avec l'enseignant sur la version avec barres." }] },
        { phase: "Pratique autonome : lectures répétées chronométrées", duree: 10,
          enseignant: ["Trois lectures d'une minute ; le binôme compte les mots bien lus et coche l'expressivité (1 à 4).", "Retirer les barres à la 3e lecture."],
          consignes: ["Lis pendant une minute. Ton binôme compte. Essaie de faire mieux à chaque lecture."],
          reponses: ["Progrès de la 1re à la 3e lecture"],
          aides: [{ moment: "Lecteur très lent", aide: "Lire seulement les 4 premières phrases." }],
          retrait: "Version avec barres → version sans barres à la 3e lecture." },
        { phase: "Compréhension : repérer et prouver", duree: 15,
          enseignant: ["Modeler la question 1 : « Je souligne le mot-question : Qui. Je cherche une personne dans le texte. Je montre la phrase. »", "Questions 2 et 3 en guidé (surligner la phrase-preuve).", "Questions 4 et 5 en autonomie sur la fiche."],
          consignes: ["Souligne le mot-question. Cherche la réponse dans le texte. Surligne la phrase qui le prouve."],
          reponses: ["Voir le tableau des questions et le corrigé"],
          aides: [{ moment: "Réponse sans preuve", aide: "« Montre-moi la phrase. Surligne-la. »" }, { moment: "Confond où / quand", aide: "Carte-aide : Où ? → un lieu (dans, sous…). Quand ? → un moment (hier, ce matin…)." }] },
        { phase: "Vérification rapide des acquis", duree: 5,
          enseignant: ["Ticket de sortie (2 questions) ; noter le MCLM de la 3e lecture dans le suivi."],
          consignes: ["Réponds seul et recopie la phrase-preuve."],
          reponses: ["Voir vérification"], aides: [] }
      ],
      exercices: [
        { id: "1", type: "guidé", consigne: "Qui cherche son cartable ? Recopie la phrase-preuve.", r: "Yassine : « Ce matin, Yassine cherche son cartable partout. »", explication: "« Qui » demande une personne ; la première phrase la donne." },
        { id: "2", type: "guidé", consigne: "Où Yassine cherche-t-il d'abord ? Cite trois lieux.", r: "Sous le lit, derrière la porte et dans la cuisine.", explication: "Les mots sous, derrière, dans annoncent des lieux." },
        { id: "3", type: "autonome", consigne: "Où Yassine trouve-t-il son cartable ?", r: "Dans le jardin, sous l'olivier.", explication: "Phrase « Son cartable est là, sous l'olivier »." },
        { id: "4", type: "autonome", consigne: "Quand Yassine a-t-il joué au ballon ?", r: "Hier soir.", explication: "« Hier soir » répond à « Quand ? »." },
        { id: "5", type: "autonome", consigne: "Pourquoi le cartable est-il mouillé ?", r: "Parce qu'il est resté toute la nuit dehors, sous l'olivier, avec la rosée.", explication: "On relie « hier soir… dans le jardin » et « mouillé par la rosée »." },
        { id: "6", type: "réinvestissement", consigne: "Mets les barres de sens (/ et //) dans cette phrase, puis lis-la : « Yassine range vite ses cahiers et part à l'école. Ce soir il posera son cartable près de son lit. »", r: "Yassine range vite ses cahiers / et part à l'école. // Ce soir, / il posera son cartable / près de son lit.", explication: "Une barre entre deux groupes de mots qui vont ensemble, deux barres au point." }
      ],
      erreurs: [
        { erreur: "Lecture mot à mot.", cause: "Décodage encore coûteux ; groupes de sens non perçus.", aide: "Lecture en écho avec barres ; lectures répétées ; retrait des barres à la 3e lecture." },
        { erreur: "Ignore la ponctuation (pas de pause, voix plate à la question).", cause: "La ponctuation n'est pas associée à la voix.", aide: "Geste de la main ; colorier les points et le point d'interrogation." },
        { erreur: "Répond « dans la cuisine » à la question 3.", cause: "Prend le premier lieu trouvé, sans relire la question.", aide: "Relire la question : « trouve » et non « cherche » ; surligner le verbe de la question." },
        { erreur: "Réponse juste sans preuve.", cause: "Répond de mémoire.", aide: "Exiger de surligner la phrase avant d'écrire." }
      ],
      differenciation: [
        { profil: "Élèves NA au diagnostic (< 45 MCLM)", propositions: "4 premières phrases, version avec barres, lecture en duo ; questions 1 à 3 à l'oral." },
        { profil: "Élèves EC", propositions: "Texte entier avec barres aux 2 premières lectures ; questions 1 à 4 avec carte-aide Où / Quand." },
        { profil: "Élèves A", propositions: "Lecture à 3 voix devant le groupe ; question 5 et exercice 6 ; inventer une question « Pourquoi ? » pour un camarade." }
      ],
      verification: {
        items: [
          { q: "Où Yassine trouve-t-il son cartable ? Recopie la phrase-preuve.", r: "Sous l'olivier, dans le jardin : « Son cartable est là, sous l'olivier… »" },
          { q: "Quand Yassine a-t-il joué au ballon ?", r: "Hier soir." },
          { q: "MCLM à la 3e lecture", r: "≥ 70 ou progrès de 10 mots" }
        ],
        critere: "A : 2 réponses justes et justifiées + critère de fluidité · EC : 1 réponse ou fluidité non atteinte · NA : 0"
      },
      diapos: [
        { titre: "Le cartable de Yassine", consigne: "Objectif : lire de mieux en mieux par groupes de sens et prouver mes réponses avec le texte.", blocs: [{ t: "cartes", v: ["Qui ?", "Où ?", "Quand ?", "Pourquoi ?"] }] },
        { titre: "Mots éclairs", consigne: "Lis la carte, tous ensemble.", blocs: [{ t: "cartes", v: ["avec", "dans", "sous", "toujours", "derrière", "partout"] }] },
        { titre: "Les mots difficiles", consigne: "Lis en tapant les syllabes, puis d'un trait.", blocs: [{ t: "cartes", v: ["car-ta-ble", "cui-si-ne", "o-li-vier", "mouil-lé", "ro-sée"] }], aide: "ill se lit [j] comme dans fille." },
        { titre: "Je lis par groupes de sens", consigne: "Suis avec le doigt et répète après moi.", blocs: [{ t: "texte", v: "Ce matin, / Yassine cherche son cartable partout. // Il regarde sous le lit, / derrière la porte / et dans la cuisine. // « Maman, / as-tu vu mon cartable ? » / demande-t-il. // Maman sourit : / « Hier soir, / tu as joué au ballon dans le jardin. »" }], aide: "/ : petite pause · // : grande pause · ? : la voix monte" },
        { titre: "Je lis par groupes de sens (suite)", consigne: "Suis avec le doigt et répète après moi.", blocs: [{ t: "texte", v: "Yassine court dans le jardin. // Son cartable est là, / sous l'olivier, / tout mouillé par la rosée. // Yassine range vite ses cahiers / et part à l'école. // Ce soir, / il posera toujours son cartable / près de son lit." }] },
        { titre: "Je lis seul", consigne: "Lis le texte sans les barres. Ton binôme compte les mots bien lus en une minute.", blocs: [{ t: "tableau", v: { entetes: ["Lecture", "Mots bien lus", "Erreurs", "Expression (1 à 4)"], lignes: [["1re", "", "", ""], ["2e", "", "", ""], ["3e", "", "", ""]] } }] },
        { titre: "Je prouve ma réponse", consigne: "Souligne le mot-question, puis surligne la phrase-preuve.", blocs: [{ t: "liste", v: ["1. Qui cherche son cartable ?", "2. Où Yassine trouve-t-il son cartable ?", "3. Quand Yassine a-t-il joué au ballon ?"] }], aide: "Où ? → un lieu (dans, sous…). Quand ? → un moment (hier, ce matin…).", correction: "1. Yassine · 2. Dans le jardin, sous l'olivier · 3. Hier soir" },
        { titre: "Je relie deux phrases", consigne: "Pourquoi le cartable est-il mouillé ?", blocs: [{ t: "tableau", v: { entetes: ["Phrase 1", "Phrase 2", "Je comprends"], lignes: [["Hier soir, il a joué dans le jardin.", "Le cartable est mouillé par la rosée.", "?"]] } }], aide: "La rosée tombe la nuit.", correction: "Le cartable est resté dehors toute la nuit." },
        { titre: "Ticket de sortie", consigne: "Réponds seul.", blocs: [{ t: "liste", v: ["1. Où Yassine trouve-t-il son cartable ? Recopie la phrase-preuve.", "2. Quand Yassine a-t-il joué au ballon ?"] }], correction: "1. Sous l'olivier : « Son cartable est là, sous l'olivier… » · 2. Hier soir." }
      ]
    },

    /* ================================================================ ARABE 5AEP */
    {
      id: "ar5-s1", pilote: true, niveau: "5AEP", discipline: "ar", langue: "ar", dir: "rtl",
      titre: "السُّوقُ الْأُسْبُوعِيُّ: قِرَاءَةٌ مُسْتَرْسِلَةٌ وَفَهْمٌ",
      titreFr: "Le souk hebdomadaire : chadda, tanwin, lecture fluide et compréhension",
      competenceId: "ar5-c3",
      competence: "Décoder les mots avec الشدة والتنوين وأل الشمسية والقمرية ; lire un texte entièrement vocalisé par groupes de sens ; repérer une information explicite et la justifier.",
      objectif: "À la fin de la séance, l'élève lit 8 mots sur 10 contenant la chadda, le tanwin ou l'article, lit le texte « السوق الأسبوعي » par groupes de sens (≥ 55 mots correctement lus par minute ou progrès de 10 mots) et répond à 3 questions sur 4 en montrant la phrase-preuve.",
      prerequis: ["Lire les voyelles brèves et longues (ـَ ـُ ـِ ، ا و ي).", "Reconnaître les lettres sous leurs différentes formes.", "Connaître les mots-questions مَنْ، مَتَى، مَاذَا."],
      duree: 75,
      materiel: ["Diaporama projetable", "Texte entièrement vocalisé, en deux versions (avec barres / sans barres)", "Cartes-mots (شدة، تنوين، أل)", "Grille de fluidité et chronomètre", "Fiche de questions et corrigé"],
      alignement: A_VERIFIER("Séance construite sur la progression de soutien (ar5-c2, ar5-c3, ar5-c4) et sur la démarche de lecture du guide « الدعم الممتد » (lecture modèle, lecture en écho, lectures répétées). Texte original entièrement vocalisé ; à rapprocher de l'unité en cours du livret 5AEP."),
      vocalisation: "تشكيل تام : texte et questions entièrement vocalisés.",
      regles: [
        "الشَّدَّةُ: أَنْطِقُ الْحَرْفَ مَرَّتَيْنِ: جَدّ = جَدْ + دَ.",
        "التَّنْوِينُ: أَسْمَعُ «نْ» فِي آخِرِ الْكَلِمَةِ: كِتَابٌ = كِتَابُنْ.",
        "أَلْ الشَّمْسِيَّةُ لَا تُنْطَقُ لَامُهَا: السُّوقُ. أَلْ الْقَمَرِيَّةُ تُنْطَقُ لَامُهَا: الْقَمَرُ.",
        "أَقِفُ قَلِيلًا عِنْدَ الْفَاصِلَةِ (/) وَطَوِيلًا عِنْدَ النُّقْطَةِ (//)."
      ],
      texte: {
        titre: "السُّوقُ الْأُسْبُوعِيُّ",
        groupesSens: "ذَهَبَ سَعِيدٌ مَعَ جَدِّهِ / إِلَى السُّوقِ الْأُسْبُوعِيِّ / يَوْمَ الْأَحَدِ. // كَانَ السُّوقُ مُزْدَحِمًا بِالنَّاسِ. // اِشْتَرَى الْجَدُّ خُضَرًا طَازَجَةً، / وَاشْتَرَى سَعِيدٌ كِتَابًا صَغِيرًا / عَنِ الْحَيَوَانَاتِ. // سَأَلَ سَعِيدٌ: / «لِمَاذَا نَأْتِي إِلَى السُّوقِ / يَا جَدِّي؟» // اِبْتَسَمَ الْجَدُّ وَقَالَ: / «هُنَا نَجِدُ مَا يَزْرَعُهُ الْفَلَّاحُونَ، / وَنَلْتَقِي بِالْأَصْدِقَاءِ.» // عِنْدَ الظُّهْرِ، / رَجَعَا إِلَى الْبَيْتِ فَرِحَيْنِ.",
        versionAutonome: "ذَهَبَ سَعِيدٌ مَعَ جَدِّهِ إِلَى السُّوقِ الْأُسْبُوعِيِّ يَوْمَ الْأَحَدِ. كَانَ السُّوقُ مُزْدَحِمًا بِالنَّاسِ. اِشْتَرَى الْجَدُّ خُضَرًا طَازَجَةً، وَاشْتَرَى سَعِيدٌ كِتَابًا صَغِيرًا عَنِ الْحَيَوَانَاتِ. سَأَلَ سَعِيدٌ: «لِمَاذَا نَأْتِي إِلَى السُّوقِ يَا جَدِّي؟» اِبْتَسَمَ الْجَدُّ وَقَالَ: «هُنَا نَجِدُ مَا يَزْرَعُهُ الْفَلَّاحُونَ، وَنَلْتَقِي بِالْأَصْدِقَاءِ.» عِنْدَ الظُّهْرِ، رَجَعَا إِلَى الْبَيْتِ فَرِحَيْنِ.",
        motsCles: ["جَدِّهِ", "السُّوقِ", "النَّاسِ", "الْفَلَّاحُونَ", "الظُّهْرِ", "سَعِيدٌ", "كِتَابًا", "مُزْدَحِمًا", "الْأَحَدِ", "الْبَيْتِ"],
        questions: [
          { type: "Repérer (مَنْ؟)", q: "مَعَ مَنْ ذَهَبَ سَعِيدٌ إِلَى السُّوقِ؟", r: "ذَهَبَ مَعَ جَدِّهِ.", preuve: "«ذَهَبَ سَعِيدٌ مَعَ جَدِّهِ إِلَى السُّوقِ الْأُسْبُوعِيِّ»" },
          { type: "Repérer (مَتَى؟)", q: "مَتَى ذَهَبَا إِلَى السُّوقِ؟", r: "يَوْمَ الْأَحَدِ.", preuve: "«… يَوْمَ الْأَحَدِ»" },
          { type: "Repérer (مَاذَا؟)", q: "مَاذَا اشْتَرَى سَعِيدٌ؟", r: "اِشْتَرَى كِتَابًا صَغِيرًا عَنِ الْحَيَوَانَاتِ.", preuve: "«وَاشْتَرَى سَعِيدٌ كِتَابًا صَغِيرًا عَنِ الْحَيَوَانَاتِ»" },
          { type: "Relier (لِمَاذَا؟)", q: "لِمَاذَا يَأْتِي الْجَدُّ إِلَى السُّوقِ؟", r: "لِيَجِدَ مَا يَزْرَعُهُ الْفَلَّاحُونَ، وَلِيَلْتَقِيَ بِالْأَصْدِقَاءِ.", preuve: "جَوَابُ الْجَدِّ" },
          { type: "Inférer (كَيْفَ؟)", q: "كَيْفَ كَانَ سَعِيدٌ وَجَدُّهُ عِنْدَ الرُّجُوعِ؟ مَا الْكَلِمَةُ الَّتِي تَدُلُّ عَلَى ذَلِكَ؟", r: "كَانَا فَرِحَيْنِ؛ الْكَلِمَةُ: «فَرِحَيْنِ».", preuve: "الْجُمْلَةُ الْأَخِيرَةُ" }
        ]
      },
      etapes: [
        { phase: "Présentation de l'objectif et rappel", duree: 5,
          enseignant: ["Annoncer en arabe et en geste : « الْيَوْمَ سَنَقْرَأُ نَصًّا عَنِ السُّوقِ، نَقْرَأُ كَلِمَاتٍ فِيهَا الشَّدَّةُ وَالتَّنْوِينُ، ثُمَّ نَقْرَأُ النَّصَّ قِرَاءَةً مُسْتَرْسِلَةً وَنُجِيبُ مَعَ الدَّلِيلِ. »", "Rappel éclair : lecture de 6 syllabes avec voyelles brèves et longues (بَ بَا، سُ سُو، دِ دِي)."],
          consignes: ["اِقْرَؤُوا الْمَقَاطِعَ مَعًا."],
          reponses: ["Lecture juste des 6 syllabes"],
          aides: [{ moment: "Confusion brève / longue", aide: "Allonger le geste du bras pour la voyelle longue." }] },
        { phase: "Décodage · Modelage : chadda, tanwin, article", duree: 12,
          enseignant: ["Montrer جَدّ : « Je vois la chadda : je dis la lettre deux fois : جَدْ - دِ. » Faire taper deux fois dans les mains.", "Montrer سَعِيدٌ / كِتَابًا : « Le tanwin : j'entends نْ à la fin. »", "Montrer السُّوقِ (لام non prononcée) et الْقَمَرِ (لام prononcée) ; classer au tableau en deux colonnes ☀ / ☾."],
          consignes: ["اُنْظُرُوا وَاسْتَمِعُوا، ثُمَّ أَعِيدُوا."],
          reponses: ["Répétition juste de chaque mot modèle"],
          aides: [] },
        { phase: "Décodage · Pratique guidée puis autonome", duree: 10,
          enseignant: ["Lecture des 10 cartes-mots du texte en chœur puis individuellement.", "Classement des mots avec أل en deux colonnes (شمسية / قمرية) en binômes.", "Retirer les symboles ☀ ☾ pour le dernier classement."],
          consignes: ["اِقْرَأِ الْكَلِمَةَ وَصَفِّقْ مَرَّتَيْنِ عِنْدَ الشَّدَّةِ.", "صَنِّفِ الْكَلِمَاتِ: أَلْ الشَّمْسِيَّةُ / أَلْ الْقَمَرِيَّةُ."],
          reponses: ["شَمْسِيَّة: السُّوق، النَّاس، الظُّهْر — قَمَرِيَّة: الْأَحَد، الْجَدّ، الْبَيْت، الْحَيَوَانَات"],
          aides: [{ moment: "Lit la lam solaire", aide: "Montrer la chadda sur la lettre après أل : « la chadda me dit que la lam disparaît »." }],
          retrait: "Les symboles ☀ ☾ disparaissent au dernier classement." },
        { phase: "Fluidité · Lecture modèle et lecture en écho", duree: 10,
          enseignant: ["Lecture modèle du texte découpé, en exagérant les pauses et l'intonation de la question (يَا جَدِّي؟).", "Lecture en écho par groupes de sens."],
          consignes: ["تَابِعُوا بِالْإِصْبَعِ، وَأَعِيدُوا بِنَفْسِ الصَّوْتِ."],
          reponses: ["Pauses aux barres, intonation montante à la question"],
          aides: [] },
        { phase: "Fluidité · Lectures en binômes et lectures répétées", duree: 15,
          enseignant: ["Binômes : A lit une phrase, B suit du doigt ; on inverse.", "Trois lectures d'une minute : nombre de mots correctement lus, erreurs, expressivité (1 à 4).", "Version sans barres à la 3e lecture."],
          consignes: ["اِقْرَأْ دَقِيقَةً وَاحِدَةً، وَزَمِيلُكَ يَعُدُّ الْكَلِمَاتِ الصَّحِيحَةَ.", "أَعِدِ الْقِرَاءَةَ وَحَاوِلْ أَنْ تَتَحَسَّنَ."],
          reponses: ["Progrès entre la 1re et la 3e lecture"],
          aides: [{ moment: "Lecteur très lent", aide: "Lire seulement les 3 premières phrases, en duo avec l'enseignant." }],
          retrait: "Version avec barres → version sans barres." },
        { phase: "Compréhension : repérer et justifier", duree: 15,
          enseignant: ["Modeler la question 1 : « Je souligne مَعَ مَنْ : on cherche une personne. Je trouve جَدِّهِ et je montre la phrase. »", "Questions 2 et 3 en guidé ; questions 4 et 5 sur la fiche en autonomie."],
          consignes: ["ضَعْ خَطًّا تَحْتَ أَدَاةِ الِاسْتِفْهَامِ، ثُمَّ ابْحَثْ عَنِ الْجَوَابِ فِي النَّصِّ وَلَوِّنِ الْجُمْلَةَ."],
          reponses: ["Voir le tableau des questions"],
          aides: [{ moment: "Réponse sans preuve", aide: "« أَيْنَ الْجُمْلَةُ؟ لَوِّنْهَا. »" }] },
        { phase: "Vérification rapide des acquis", duree: 8,
          enseignant: ["Lecture individuelle de 10 mots (شدة، تنوين، أل) pendant que les autres font le ticket de sortie.", "Noter le nombre de mots par minute de la 3e lecture dans le suivi."],
          consignes: ["أَجِبْ وَحْدَكَ."],
          reponses: ["Voir vérification"], aides: [] }
      ],
      exercices: [
        { id: "1", type: "guidé", consigne: "لَوِّنِ الْحَرْفَ الْمُشَدَّدَ: جَدِّهِ – السُّوقِ – الْفَلَّاحُونَ – الظُّهْرِ", r: "دّ – سُّ – لّ – ظُّ", explication: "La chadda se trouve sur la lettre doublée." },
        { id: "2", type: "guidé", consigne: "صَنِّفْ: الْأَحَدِ – النَّاسِ – الْبَيْتِ – الظُّهْرِ – الْجَدُّ – السُّوقِ", r: "شَمْسِيَّة: النَّاسِ، الظُّهْرِ، السُّوقِ — قَمَرِيَّة: الْأَحَدِ، الْبَيْتِ، الْجَدُّ", explication: "Lam non prononcée + chadda → solaire ; lam prononcée → lunaire." },
        { id: "3", type: "autonome", consigne: "مَعَ مَنْ ذَهَبَ سَعِيدٌ إِلَى السُّوقِ؟", r: "ذَهَبَ مَعَ جَدِّهِ.", explication: "مَعَ مَنْ → une personne : جَدِّهِ." },
        { id: "4", type: "autonome", consigne: "مَتَى ذَهَبَا إِلَى السُّوقِ؟", r: "يَوْمَ الْأَحَدِ.", explication: "مَتَى → un moment." },
        { id: "5", type: "autonome", consigne: "مَاذَا اشْتَرَى سَعِيدٌ؟", r: "كِتَابًا صَغِيرًا عَنِ الْحَيَوَانَاتِ.", explication: "Attention : ne pas confondre avec ce qu'achète le grand-père (خُضَرًا)." },
        { id: "6", type: "réinvestissement", consigne: "لِمَاذَا يَأْتِي الْجَدُّ إِلَى السُّوقِ؟ اُكْتُبْ جُمْلَةً.", r: "يَأْتِي الْجَدُّ إِلَى السُّوقِ لِيَجِدَ مَا يَزْرَعُهُ الْفَلَّاحُونَ وَلِيَلْتَقِيَ بِالْأَصْدِقَاءِ.", explication: "Réponse dans les paroles du grand-père ; deux raisons." }
      ],
      erreurs: [
        { erreur: "Ne double pas la lettre à la chadda (جَدِهِ).", cause: "Signe non repéré.", aide: "Taper deux fois dans les mains ; colorier la chadda en rouge." },
        { erreur: "Prononce la lam solaire (اَلْسُّوق).", cause: "Règle non automatisée.", aide: "Tableau ☀ / ☾ ; relire en cachant la lam avec le doigt." },
        { erreur: "Oublie le tanwin en fin de mot.", cause: "Lecture qui s'arrête au dernier signe.", aide: "Lire kitâboun en exagérant le نْ, puis normaliser." },
        { erreur: "Répond « خُضَرًا » à la question 5.", cause: "Confusion entre les deux personnages.", aide: "Souligner le sujet de la question (سَعِيدٌ) et le retrouver dans le texte." }
      ],
      differenciation: [
        { profil: "Élèves NA au diagnostic (< 35 mots/min)", propositions: "Travail sur 6 mots-clés seulement, 3 premières phrases avec barres, questions 1 et 2 à l'oral." },
        { profil: "Élèves EC", propositions: "Texte entier avec barres ; questions 1 à 4 avec carte des mots-questions." },
        { profil: "Élèves A", propositions: "Lecture à deux voix (narrateur / سَعِيد / الْجَدّ) ; question 5 ; écrire une question pour un camarade." }
      ],
      verification: {
        items: [
          { q: "اِقْرَأْ: جَدِّهِ، النَّاسِ، كِتَابًا، الْأَحَدِ، الظُّهْرِ، سَعِيدٌ، الْبَيْتِ، مُزْدَحِمًا، الْفَلَّاحُونَ، السُّوقِ", r: "≥ 8/10" },
          { q: "مَاذَا اشْتَرَى سَعِيدٌ؟ لَوِّنِ الْجُمْلَةَ.", r: "كِتَابًا صَغِيرًا عَنِ الْحَيَوَانَاتِ" },
          { q: "Mots correctement lus par minute (3e lecture)", r: "≥ 55 ou progrès de 10 mots" }
        ],
        critere: "A : 3 critères · EC : 2 · NA : 0 ou 1"
      },
      diapos: [
        { titre: "السُّوقُ الْأُسْبُوعِيُّ", consigne: "الْهَدَفُ: أَقْرَأُ كَلِمَاتٍ فِيهَا الشَّدَّةُ وَالتَّنْوِينُ، ثُمَّ أَقْرَأُ النَّصَّ وَأُجِيبُ مَعَ الدَّلِيلِ.", blocs: [{ t: "cartes", v: ["مَنْ؟", "مَتَى؟", "مَاذَا؟", "لِمَاذَا؟"] }] },
        { titre: "الشَّدَّةُ", consigne: "أَنْطِقُ الْحَرْفَ مَرَّتَيْنِ وَأُصَفِّقُ.", blocs: [{ t: "cartes", v: ["جَدِّهِ", "الْفَلَّاحُونَ", "النَّاسِ", "الظُّهْرِ"] }], aide: "جَدّ = جَدْ + دِ" },
        { titre: "التَّنْوِينُ", consigne: "أَسْمَعُ «نْ» فِي آخِرِ الْكَلِمَةِ.", blocs: [{ t: "cartes", v: ["سَعِيدٌ", "كِتَابًا", "مُزْدَحِمًا", "خُضَرًا"] }], aide: "كِتَابًا = كِتَابَنْ" },
        { titre: "أَلْ الشَّمْسِيَّةُ وَالْقَمَرِيَّةُ", consigne: "صَنِّفِ الْكَلِمَاتِ.", blocs: [{ t: "tableau", v: { entetes: ["☀ شَمْسِيَّة", "☾ قَمَرِيَّة"], lignes: [["السُّوقِ", "الْأَحَدِ"], ["النَّاسِ", "الْبَيْتِ"], ["الظُّهْرِ", "الْجَدُّ"]] } }], aide: "بَعْدَ أَلْ الشَّمْسِيَّةِ شَدَّةٌ، وَاللَّامُ لَا تُنْطَقُ." },
        { titre: "أَقْرَأُ فِي مَجْمُوعَاتِ مَعْنًى", consigne: "تَابِعْ بِإِصْبَعِكَ وَأَعِدْ بَعْدِي.", blocs: [{ t: "texte", v: "ذَهَبَ سَعِيدٌ مَعَ جَدِّهِ / إِلَى السُّوقِ الْأُسْبُوعِيِّ / يَوْمَ الْأَحَدِ. // كَانَ السُّوقُ مُزْدَحِمًا بِالنَّاسِ. // اِشْتَرَى الْجَدُّ خُضَرًا طَازَجَةً، / وَاشْتَرَى سَعِيدٌ كِتَابًا صَغِيرًا / عَنِ الْحَيَوَانَاتِ." }], aide: "/ وَقْفَةٌ قَصِيرَةٌ · // وَقْفَةٌ طَوِيلَةٌ" },
        { titre: "أَقْرَأُ فِي مَجْمُوعَاتِ مَعْنًى (تَتِمَّةٌ)", consigne: "تَابِعْ بِإِصْبَعِكَ وَأَعِدْ بَعْدِي.", blocs: [{ t: "texte", v: "سَأَلَ سَعِيدٌ: / «لِمَاذَا نَأْتِي إِلَى السُّوقِ / يَا جَدِّي؟» // اِبْتَسَمَ الْجَدُّ وَقَالَ: / «هُنَا نَجِدُ مَا يَزْرَعُهُ الْفَلَّاحُونَ، / وَنَلْتَقِي بِالْأَصْدِقَاءِ.» // عِنْدَ الظُّهْرِ، / رَجَعَا إِلَى الْبَيْتِ فَرِحَيْنِ." }], aide: "؟ صَوْتِي يَرْتَفِعُ" },
        { titre: "أَقْرَأُ وَحْدِي", consigne: "اِقْرَأْ دَقِيقَةً، وَزَمِيلُكَ يَعُدُّ الْكَلِمَاتِ الصَّحِيحَةَ.", blocs: [{ t: "tableau", v: { entetes: ["الْقِرَاءَةُ", "كَلِمَاتٌ صَحِيحَةٌ", "أَخْطَاءٌ", "التَّعْبِيرُ (1-4)"], lignes: [["1", "", "", ""], ["2", "", "", ""], ["3", "", "", ""]] } }] },
        { titre: "أَفْهَمُ وَأُبَرِّرُ", consigne: "أَجِبْ ثُمَّ لَوِّنِ الْجُمْلَةَ الَّتِي فِيهَا الْجَوَابُ.", blocs: [{ t: "liste", v: ["1. مَعَ مَنْ ذَهَبَ سَعِيدٌ إِلَى السُّوقِ؟", "2. مَتَى ذَهَبَا إِلَى السُّوقِ؟", "3. مَاذَا اشْتَرَى سَعِيدٌ؟"] }], aide: "مَنْ ← شَخْصٌ · مَتَى ← وَقْتٌ · مَاذَا ← شَيْءٌ", correction: "1. مَعَ جَدِّهِ · 2. يَوْمَ الْأَحَدِ · 3. كِتَابًا صَغِيرًا عَنِ الْحَيَوَانَاتِ" },
        { titre: "بِطَاقَةُ الْخُرُوجِ", consigne: "أَجِبْ وَحْدَكَ.", blocs: [{ t: "liste", v: ["1. لِمَاذَا يَأْتِي الْجَدُّ إِلَى السُّوقِ؟", "2. كَيْفَ كَانَا عِنْدَ الرُّجُوعِ؟"] }], correction: "1. لِيَجِدَ مَا يَزْرَعُهُ الْفَلَّاحُونَ وَيَلْتَقِيَ بِالْأَصْدِقَاءِ · 2. فَرِحَيْنِ" }
      ]
    },

    /* ================================================================ ARABE 6AEP */
    {
      id: "ar6-s1", pilote: true, niveau: "6AEP", discipline: "ar", langue: "ar", dir: "rtl",
      titre: "فِي مَكْتَبَةِ الْحَيِّ: التَّنْغِيمُ وَالِاسْتِنْتَاجُ",
      titreFr: "À la bibliothèque du quartier : intonation et inférence",
      competenceId: "ar6-c3",
      competence: "Lire un texte partiellement vocalisé avec l'intonation adaptée (استفهام، تعجب، نداء، أمر، نهي) et inférer en reliant deux indices du texte.",
      objectif: "À la fin de la séance, l'élève lit le dialogue du texte « في مكتبة الحي » avec l'intonation juste pour 4 types de phrases sur 5, identifie le type de chaque phrase et répond à 2 questions d'inférence en citant les deux indices qui justifient sa réponse.",
      prerequis: ["Lire des mots courants peu vocalisés grâce au contexte (ar6-c1).", "Faire les pauses aux signes de ponctuation (ar6-c2)."],
      duree: 75,
      materiel: ["Diaporama projetable", "Texte partiellement vocalisé + version entièrement vocalisée (aide)", "Cartes « types de phrases » (؟ ! يا … افعل / لا تفعل)", "Tableau « قرينة + قرينة = أستنتج »", "Fiche de questions et corrigé"],
      alignement: A_VERIFIER("Séance construite sur la progression de soutien (ar6-c3, ar6-c4) ; démarche explicite (modelage, pratique guidée, autonome). Texte original. Vocalisation partielle pour le 6e niveau, version entièrement vocalisée fournie en aide puis retirée."),
      vocalisation: "تشكيل جزئي : mots ambigus et fins de mots utiles ; version entièrement vocalisée en aide, retirée à la 3e lecture.",
      regles: [
        "الِاسْتِفْهَامُ (؟): يَرْتَفِعُ صَوْتِي فِي آخِرِ الْجُمْلَةِ.",
        "التَّعَجُّبُ (!): أَقْرَأُ بِانْفِعَالٍ: مَا أَجْمَلَ…!",
        "النِّدَاءُ (يَا): أَرْفَعُ صَوْتِي عَلَى الِاسْمِ الْمُنَادَى.",
        "الْأَمْرُ وَالنَّهْيُ: أَقْرَأُ بِصَوْتٍ وَاضِحٍ وَحَازِمٍ، أَوْ لَطِيفٍ حَسَبَ الْمَعْنَى.",
        "الِاسْتِنْتَاجُ: النَّصُّ لَا يَقُولُ كُلَّ شَيْءٍ؛ أَرْبِطُ قَرِينَةً بِقَرِينَةٍ لِأَفْهَمَ."
      ],
      texte: {
        titre: "فِي مَكْتَبَةِ الْحَيِّ",
        groupesSens: "دخلت هندٌ مكتبة الحيّ / بعد المدرسة. // نادتها المكتبيّة بصوتٍ هادئ: / «يا هندُ، / وصلت قصصٌ جديدة!» // أسرعت هندٌ إلى الرّفّ / وقالت: / «ما أجملَ هذه الأغلفة!» // اختارت قصّةً عن البحر. // سألتها المكتبيّة: / «هل تُريدين استعارتها؟» // أجابت هند: / «نعم، / ولكن أين بطاقتي؟» // فتحت محفظتها / وبحثت طويلًا. // ابتسمت المكتبيّة وقالت: / «لا تقلقي، / اُكتبي اسمكِ في السّجلّ، / وأحضري البطاقة غدًا.»",
        versionAutonome: "دخلت هندٌ مكتبة الحيّ بعد المدرسة. نادتها المكتبيّة بصوتٍ هادئ: «يا هندُ، وصلت قصصٌ جديدة!» أسرعت هندٌ إلى الرّفّ وقالت: «ما أجملَ هذه الأغلفة!» اختارت قصّةً عن البحر. سألتها المكتبيّة: «هل تُريدين استعارتها؟» أجابت هند: «نعم، ولكن أين بطاقتي؟» فتحت محفظتها وبحثت طويلًا. ابتسمت المكتبيّة وقالت: «لا تقلقي، اُكتبي اسمكِ في السّجلّ، وأحضري البطاقة غدًا.»",
        versionVocalisee: "دَخَلَتْ هِنْدٌ مَكْتَبَةَ الْحَيِّ بَعْدَ الْمَدْرَسَةِ. نَادَتْهَا الْمُكْتَبِيَّةُ بِصَوْتٍ هَادِئٍ: «يَا هِنْدُ، وَصَلَتْ قِصَصٌ جَدِيدَةٌ!» أَسْرَعَتْ هِنْدٌ إِلَى الرَّفِّ وَقَالَتْ: «مَا أَجْمَلَ هَذِهِ الْأَغْلِفَةَ!» اِخْتَارَتْ قِصَّةً عَنِ الْبَحْرِ. سَأَلَتْهَا الْمُكْتَبِيَّةُ: «هَلْ تُرِيدِينَ اسْتِعَارَتَهَا؟» أَجَابَتْ هِنْدٌ: «نَعَمْ، وَلَكِنْ أَيْنَ بِطَاقَتِي؟» فَتَحَتْ مِحْفَظَتَهَا وَبَحَثَتْ طَوِيلًا. اِبْتَسَمَتِ الْمُكْتَبِيَّةُ وَقَالَتْ: «لَا تَقْلَقِي، اُكْتُبِي اسْمَكِ فِي السِّجِلِّ، وَأَحْضِرِي الْبِطَاقَةَ غَدًا.»",
        motsCles: ["المكتبيّة", "الرّفّ", "الأغلفة", "استعارتها", "بطاقتي", "محفظتها", "السّجلّ"],
        questions: [
          { type: "Repérer", q: "مَاذَا اخْتَارَتْ هِنْدٌ؟", r: "اِخْتَارَتْ قِصَّةً عَنِ الْبَحْرِ.", preuve: "«اختارت قصّةً عن البحر.»" },
          { type: "Type de phrase", q: "مَا نَوْعُ الْجُمْلَةِ: «مَا أَجْمَلَ هَذِهِ الْأَغْلِفَةَ!»؟", r: "جُمْلَةُ تَعَجُّبٍ.", preuve: "مَا أَفْعَلَ… + !" },
          { type: "Inférer (2 indices)", q: "هَلْ تُحِبُّ هِنْدٌ الْقِرَاءَةَ؟ اُذْكُرْ قَرِينَتَيْنِ.", r: "نَعَمْ، تُحِبُّهَا.", preuve: "«أسرعت هندٌ إلى الرّفّ» + «ما أجملَ هذه الأغلفة!»" },
          { type: "Inférer (2 indices)", q: "لِمَاذَا بَحَثَتْ هِنْدٌ طَوِيلًا فِي مِحْفَظَتِهَا؟", r: "لِأَنَّهَا لَمْ تَجِدْ بِطَاقَتَهَا، رُبَّمَا نَسِيَتْهَا فِي الْبَيْتِ.", preuve: "«أين بطاقتي؟» + «أحضري البطاقة غدًا»" },
          { type: "Inférer (sentiment)", q: "كَيْفَ كَانَتِ الْمُكْتَبِيَّةُ مَعَ هِنْدٍ؟ مَا الدَّلِيلُ؟", r: "لَطِيفَةً وَمُتَفَهِّمَةً.", preuve: "«بصوتٍ هادئ» + «ابتسمت» + «لا تقلقي»" }
        ]
      },
      etapes: [
        { phase: "Présentation de l'objectif et rappel", duree: 5,
          enseignant: ["Annoncer : « الْيَوْمَ نَقْرَأُ نَصًّا فِيهِ حِوَارٌ، نُغَيِّرُ صَوْتَنَا حَسَبَ نَوْعِ الْجُمْلَةِ، وَنَسْتَنْتِجُ مَا لَا يَقُولُهُ النَّصُّ مُبَاشَرَةً. »", "Rappel : lire 5 mots non vocalisés en s'aidant d'une phrase-contexte."],
          consignes: ["اِقْرَأِ الْكَلِمَةَ دَاخِلَ الْجُمْلَةِ."],
          reponses: ["Lecture correcte grâce au contexte"],
          aides: [{ moment: "Hésitation", aide: "Montrer la version vocalisée du mot, puis la cacher." }] },
        { phase: "Intonation · Modelage", duree: 10,
          enseignant: ["Lire chaque type de phrase en exagérant : « يا هندُ » (appel), « ما أجملَ…! » (exclamation), « هل…؟ / أين…؟ » (question), « اُكتبي / أحضري » (ordre), « لا تقلقي » (défense).", "Verbaliser : « Je vois ! : je lis avec émotion. Je vois ؟ : ma voix monte à la fin. »", "Associer un geste à chaque type (main qui monte, main ouverte…)."],
          consignes: ["اِسْتَمِعُوا إِلَى صَوْتِي، وَلَاحِظُوا الْحَرَكَةَ."],
          reponses: ["—"],
          aides: [] },
        { phase: "Intonation · Pratique guidée", duree: 12,
          enseignant: ["Lecture en écho de chaque réplique.", "Jeu des cartes : l'enseignant montre une carte-type, les élèves lisent la phrase du texte correspondante avec l'intonation.", "Lecture par rôles en trio (narrateur, هند, المكتبيّة) avec la version vocalisée."],
          consignes: ["أَعِيدُوا بَعْدِي بِنَفْسِ النَّغْمَةِ.", "اِقْرَؤُوا بِالْأَدْوَارِ: السَّارِدُ، هِنْدٌ، الْمُكْتَبِيَّةُ."],
          reponses: ["Intonation adaptée à chaque type"],
          aides: [{ moment: "Intonation plate", aide: "Geste de la main + relecture en exagérant." }] },
        { phase: "Fluidité · Lectures répétées (retrait de la vocalisation)", duree: 13,
          enseignant: ["1re lecture : version entièrement vocalisée ; 2e : version partielle avec barres ; 3e : version partielle sans barres.", "Le binôme note les mots correctement lus et l'expressivité (1 à 4)."],
          consignes: ["اِقْرَأِ النَّصَّ ثَلَاثَ مَرَّاتٍ، وَفِي كُلِّ مَرَّةٍ نُزِيلُ مُسَاعَدَةً."],
          reponses: ["Lecture correcte de la version partiellement vocalisée à la 3e lecture"],
          aides: [{ moment: "Bloque sur un mot non vocalisé", aide: "Relire la phrase entière pour deviner le mot, puis vérifier dans la version vocalisée." }],
          retrait: "Version vocalisée → version partielle avec barres → version partielle sans barres." },
        { phase: "Inférence · Modelage puis pratique guidée", duree: 15,
          enseignant: ["Modeler la question 3 avec le tableau « قرينة + قرينة = أستنتج » : « Le texte ne dit pas qu'Hind aime lire. Mais elle se dépêche vers le rayon ET elle s'exclame devant les couvertures : donc elle aime lire. »", "Question 4 ensemble : les élèves proposent les deux indices.", "Question 5 en binôme."],
          consignes: ["اِبْحَثْ عَنْ قَرِينَتَيْنِ فِي النَّصِّ، ثُمَّ اسْتَنْتِجْ."],
          reponses: ["Voir le tableau des questions"],
          aides: [{ moment: "Une seule preuve", aide: "« وَمَاذَا أَيْضًا؟ ابْحَثْ فِي جُمْلَةٍ أُخْرَى. »" }] },
        { phase: "Pratique autonome", duree: 12,
          enseignant: ["Fiche : exercices 3 à 6 en autonomie.", "Circuler ; relever les élèves qui répondent sans indices."],
          consignes: ["أَجِبْ وَحْدَكَ، وَاذْكُرِ الْقَرِينَتَيْنِ."],
          reponses: ["Voir le corrigé"], aides: [] },
        { phase: "Vérification rapide des acquis", duree: 8,
          enseignant: ["Lecture individuelle de 5 phrases (une par type) et ticket de sortie d'inférence."],
          consignes: ["اِقْرَأِ الْجُمَلَ الْخَمْسَ، ثُمَّ أَجِبْ."],
          reponses: ["Voir vérification"], aides: [] }
      ],
      exercices: [
        { id: "1", type: "guidé", consigne: "حَدِّدْ نَوْعَ الْجُمْلَةِ: «يَا هِنْدُ» – «مَا أَجْمَلَ هَذِهِ الْأَغْلِفَةَ!» – «هَلْ تُرِيدِينَ اسْتِعَارَتَهَا؟» – «اُكْتُبِي اسْمَكِ» – «لَا تَقْلَقِي»", r: "نِدَاءٌ – تَعَجُّبٌ – اِسْتِفْهَامٌ – أَمْرٌ – نَهْيٌ", explication: "Indices : يا ; ما أفعل + ! ; هل + ؟ ; verbe à l'impératif ; لا + verbe." },
        { id: "2", type: "guidé", consigne: "مَاذَا اخْتَارَتْ هِنْدٌ؟", r: "قِصَّةً عَنِ الْبَحْرِ.", explication: "Information écrite dans le texte." },
        { id: "3", type: "autonome", consigne: "هَلْ تُحِبُّ هِنْدٌ الْقِرَاءَةَ؟ اُذْكُرْ قَرِينَتَيْنِ.", r: "نَعَمْ: أَسْرَعَتْ إِلَى الرَّفِّ + قَالَتْ: مَا أَجْمَلَ هَذِهِ الْأَغْلِفَةَ!", explication: "Deux indices reliés → conclusion." },
        { id: "4", type: "autonome", consigne: "لِمَاذَا بَحَثَتْ هِنْدٌ طَوِيلًا فِي مِحْفَظَتِهَا؟", r: "لِأَنَّهَا لَمْ تَجِدْ بِطَاقَتَهَا (نَسِيَتْهَا فِي الْبَيْتِ).", explication: "Indices : «أين بطاقتي؟» + «أحضري البطاقة غدًا»." },
        { id: "5", type: "autonome", consigne: "كَيْفَ كَانَتِ الْمُكْتَبِيَّةُ؟ اُذْكُرْ دَلِيلَيْنِ.", r: "لَطِيفَةً: «بِصَوْتٍ هَادِئٍ»، «اِبْتَسَمَتْ»، «لَا تَقْلَقِي».", explication: "Deux preuves parmi les trois suffisent." },
        { id: "6", type: "réinvestissement", consigne: "اُكْتُبْ جُمْلَةَ نِدَاءٍ وَجُمْلَةَ تَعَجُّبٍ تَقُولُهُمَا هِنْدٌ عِنْدَمَا تَقْرَأُ الْقِصَّةَ.", r: "مِثَالٌ: «يَا أُمِّي، اُنْظُرِي!» – «مَا أَرْوَعَ هَذِهِ الْقِصَّةَ!»", explication: "Réemploi de يا et de ما أفعل…!" }
      ],
      erreurs: [
        { erreur: "Intonation identique pour toutes les phrases.", cause: "Ponctuation non associée à la voix.", aide: "Cartes-types et gestes ; lecture modèle exagérée puis imitation." },
        { erreur: "Lit mal les mots non vocalisés (استعارتها، محفظتها).", cause: "Dépendance à la vocalisation complète.", aide: "Lire la phrase entière, deviner, vérifier dans la version vocalisée ; retrait progressif." },
        { erreur: "Répond « oui » sans indices à la question 3.", cause: "Réponse d'opinion, pas de retour au texte.", aide: "Tableau « قرينة + قرينة = أستنتج » à compléter avant de répondre." },
        { erreur: "Confond أمر et نهي.", cause: "Ne repère pas لا devant le verbe.", aide: "Entourer لا ; « لا + فعل = نهي »." }
      ],
      differenciation: [
        { profil: "Élèves NA (lecture peu fluide)", propositions: "Garder la version vocalisée ; 3 phrases du dialogue seulement ; questions 1 et 2 à l'oral." },
        { profil: "Élèves EC", propositions: "Version partielle avec barres ; tableau d'indices prérempli à moitié." },
        { profil: "Élèves A", propositions: "Théâtre de lecteurs ; question 5 et exercice 6 ; inventer la suite du dialogue (le lendemain)." }
      ],
      verification: {
        items: [
          { q: "Lecture de 5 phrases (une par type) avec l'intonation juste", r: "≥ 4/5" },
          { q: "لِمَاذَا بَحَثَتْ هِنْدٌ طَوِيلًا؟ اُذْكُرْ قَرِينَتَيْنِ.", r: "لَمْ تَجِدْ بِطَاقَتَهَا: «أين بطاقتي؟» + «أحضري البطاقة غدًا»" }
        ],
        critere: "A : 4/5 + inférence avec 2 indices · EC : 3/5 ou 1 indice · NA : en dessous"
      },
      diapos: [
        { titre: "فِي مَكْتَبَةِ الْحَيِّ", consigne: "الْهَدَفُ: أَقْرَأُ بِالنَّغْمَةِ الْمُنَاسِبَةِ، وَأَسْتَنْتِجُ بِقَرِينَتَيْنِ.", blocs: [{ t: "cartes", v: ["؟", "!", "يَا", "اُكْتُبِي", "لَا تَقْلَقِي"] }] },
        { titre: "أَنْوَاعُ الْجُمَلِ", consigne: "اِسْتَمِعْ، ثُمَّ أَعِدْ بِنَفْسِ النَّغْمَةِ.", blocs: [{ t: "tableau", v: { entetes: ["الْجُمْلَةُ", "النَّوْعُ"], lignes: [["يَا هِنْدُ", "نِدَاءٌ"], ["مَا أَجْمَلَ هَذِهِ الْأَغْلِفَةَ!", "تَعَجُّبٌ"], ["هَلْ تُرِيدِينَ اسْتِعَارَتَهَا؟", "اِسْتِفْهَامٌ"], ["اُكْتُبِي اسْمَكِ", "أَمْرٌ"], ["لَا تَقْلَقِي", "نَهْيٌ"]] } }], aide: "؟ ← يَرْتَفِعُ الصَّوْتُ · ! ← انْفِعَالٌ" },
        { titre: "أَقْرَأُ النَّصَّ", consigne: "تَابِعْ وَأَعِدْ بَعْدِي.", blocs: [{ t: "texte", v: "دخلت هندٌ مكتبة الحيّ / بعد المدرسة. // نادتها المكتبيّة بصوتٍ هادئ: / «يا هندُ، / وصلت قصصٌ جديدة!» // أسرعت هندٌ إلى الرّفّ / وقالت: / «ما أجملَ هذه الأغلفة!» // اختارت قصّةً عن البحر." }], aide: "دَخَلَتْ هِنْدٌ مَكْتَبَةَ الْحَيِّ بَعْدَ الْمَدْرَسَةِ. نَادَتْهَا الْمُكْتَبِيَّةُ بِصَوْتٍ هَادِئٍ…" },
        { titre: "أَقْرَأُ النَّصَّ (تَتِمَّةٌ)", consigne: "تَابِعْ وَأَعِدْ بَعْدِي.", blocs: [{ t: "texte", v: "سألتها المكتبيّة: / «هل تُريدين استعارتها؟» // أجابت هند: / «نعم، / ولكن أين بطاقتي؟» // فتحت محفظتها / وبحثت طويلًا. // ابتسمت المكتبيّة وقالت: / «لا تقلقي، / اُكتبي اسمكِ في السّجلّ، / وأحضري البطاقة غدًا.»" }], aide: "سَأَلَتْهَا الْمُكْتَبِيَّةُ: «هَلْ تُرِيدِينَ اسْتِعَارَتَهَا؟» … مِحْفَظَتَهَا … السِّجِلِّ" },
        { titre: "أَقْرَأُ بِالْأَدْوَارِ", consigne: "السَّارِدُ – هِنْدٌ – الْمُكْتَبِيَّةُ", blocs: [{ t: "tableau", v: { entetes: ["الْقِرَاءَةُ", "النَّصُّ", "كَلِمَاتٌ صَحِيحَةٌ", "التَّعْبِيرُ (1-4)"], lignes: [["1", "مَشْكُولٌ كُلِّيًّا", "", ""], ["2", "مَشْكُولٌ جُزْئِيًّا مَعَ الْخُطُوطِ", "", ""], ["3", "مَشْكُولٌ جُزْئِيًّا", "", ""]] } }] },
        { titre: "قَرِينَةٌ + قَرِينَةٌ = أَسْتَنْتِجُ", consigne: "هَلْ تُحِبُّ هِنْدٌ الْقِرَاءَةَ؟", blocs: [{ t: "tableau", v: { entetes: ["الْقَرِينَةُ 1", "الْقَرِينَةُ 2", "أَسْتَنْتِجُ"], lignes: [["أَسْرَعَتْ إِلَى الرَّفِّ", "مَا أَجْمَلَ هَذِهِ الْأَغْلِفَةَ!", "؟"]] } }], aide: "النَّصُّ لَا يَقُولُ ذَلِكَ مُبَاشَرَةً.", correction: "نَعَمْ، هِنْدٌ تُحِبُّ الْقِرَاءَةَ." },
        { titre: "أَسْتَنْتِجُ وَحْدِي", consigne: "لِمَاذَا بَحَثَتْ هِنْدٌ طَوِيلًا فِي مِحْفَظَتِهَا؟", blocs: [{ t: "tableau", v: { entetes: ["الْقَرِينَةُ 1", "الْقَرِينَةُ 2", "أَسْتَنْتِجُ"], lignes: [["…", "…", "…"]] } }], aide: "اِقْرَأْ سُؤَالَ هِنْدٍ وَجَوَابَ الْمُكْتَبِيَّةِ.", correction: "«أين بطاقتي؟» + «أحضري البطاقة غدًا» ← لَمْ تَجِدْ بِطَاقَتَهَا، نَسِيَتْهَا فِي الْبَيْتِ." },
        { titre: "بِطَاقَةُ الْخُرُوجِ", consigne: "أَجِبْ وَحْدَكَ.", blocs: [{ t: "liste", v: ["1. مَا نَوْعُ الْجُمْلَةِ: «لَا تَقْلَقِي»؟", "2. كَيْفَ كَانَتِ الْمُكْتَبِيَّةُ؟ اُذْكُرْ قَرِينَتَيْنِ."] }], correction: "1. نَهْيٌ · 2. لَطِيفَةً: «بِصَوْتٍ هَادِئٍ»، «اِبْتَسَمَتْ»" }
      ]
    },

    /* ================================================================ MATHS 5AEP */
    {
      id: "ma5-s1", pilote: true, niveau: "5AEP", discipline: "ma", langue: "fr", dir: "ltr",
      titre: "Représenter et comparer des fractions",
      competenceId: "ma5-c5",
      competence: "Représenter des fractions simples et comparer des fractions de même dénominateur ; situer une fraction par rapport à 1.",
      objectif: "À la fin de la séance, l'élève représente une fraction sur une bande, compare seul 4 paires de fractions de même dénominateur et dit si une fraction est plus petite, égale ou plus grande que 1 en justifiant (au moins 7 réponses justes sur 8).",
      prerequis: ["Partager une unité en parts égales (moitié, quart).", "Lire et écrire une fraction simple (numérateur, dénominateur).", "Comparer des nombres entiers."],
      duree: 60,
      materiel: ["Bandes de papier de même longueur (4 par élève)", "Crayons de couleur, règle", "Diaporama projeté (bandes, droite graduée)", "Fiche d'exercices et corrigé", "Ardoises"],
      alignement: A_VERIFIER("Contenu conforme à la compétence de soutien ma5-c5 (fractions). Le programme officiel de 5e année n'a pas pu être consulté (sites inaccessibles depuis l'outil de travail) : ordre des notions et vocabulaire à confronter au manuel en usage."),
      notion: {
        definition: "Une fraction indique un nombre de parts égales prises dans une unité partagée : dans 3/8, l'unité est partagée en 8 parts égales (dénominateur) et on en prend 3 (numérateur).",
        vocabulaire: [
          { fr: "fraction", ar: "الْكَسْرُ" },
          { fr: "numérateur", ar: "الْبَسْطُ" },
          { fr: "dénominateur", ar: "الْمَقَامُ" },
          { fr: "parts égales", ar: "أَجْزَاءٌ مُتَسَاوِيَةٌ" },
          { fr: "l'unité", ar: "الْوَحْدَةُ" },
          { fr: "plus petit que / plus grand que", ar: "أَصْغَرُ مِنْ / أَكْبَرُ مِنْ" }
        ],
        representations: ["Bande partagée en parts égales, parts coloriées.", "Droite graduée de 0 à 2, chaque unité partagée en parts égales.", "Écriture fractionnaire a/b."],
        procedure: [
          "Je regarde le dénominateur : en combien de parts égales l'unité est partagée.",
          "Si les dénominateurs sont les mêmes, les parts ont la même taille : je compare les numérateurs.",
          "Pour comparer à 1 : si numérateur = dénominateur, la fraction vaut 1 ; s'il est plus petit, la fraction est plus petite que 1 ; s'il est plus grand, elle est plus grande que 1.",
          "Je vérifie avec une bande ou la droite graduée."
        ],
        conditions: ["Les parts doivent être égales.", "Les bandes comparées doivent avoir la même longueur (même unité).", "La règle « je compare les numérateurs » ne marche que si les dénominateurs sont les mêmes."]
      },
      regles: [
        "Le dénominateur dit en combien de parts égales je partage. Le numérateur dit combien de parts je prends.",
        "Même dénominateur : la plus grande fraction est celle qui a le plus grand numérateur.",
        "8/8 = 1. Si le numérateur est plus petit que le dénominateur, la fraction est plus petite que 1."
      ],
      exempleResolu: {
        enonce: "Amine a mangé 3/8 d'une galette, Salma 5/8 de la même galette. Qui a mangé le plus ? Ont-ils mangé toute la galette ?",
        etapes: [
          "Je dessine la galette en bande et je la partage en 8 parts égales (dénominateur 8).",
          "Je colorie 3 parts pour Amine, 5 parts pour Salma.",
          "Les parts ont la même taille, je compare les numérateurs : 5 > 3, donc 5/8 > 3/8. Salma a mangé le plus.",
          "Ensemble : 3 + 5 = 8 parts sur 8, c'est 8/8 = 1 : ils ont mangé toute la galette.",
          "Phrase-réponse : Salma a mangé le plus ; à eux deux, ils ont mangé toute la galette."
        ],
        commentaire: "Je dis à voix haute : « Je ne compare pas 3 et 8 : je compare les parts prises, car les parts ont la même taille. »"
      },
      etapes: [
        { phase: "Présentation de l'objectif et rappel", duree: 5,
          enseignant: ["Annoncer : « Aujourd'hui, vous allez représenter des fractions avec des bandes et apprendre à dire laquelle est la plus grande. »", "Ardoise : « Une pizza partagée en 4 parts égales ; je mange 1 part : quelle fraction ? »"],
          consignes: ["Écris la fraction sur l'ardoise."],
          reponses: ["1/4"],
          aides: [{ moment: "Écrit 4/1", aide: "« En bas : en combien de parts je partage. En haut : combien j'en prends. »" }] },
        { phase: "Manipulation : bandes pliées", duree: 12,
          enseignant: ["Distribuer les bandes. Modeler : plier en 2, puis en 4, puis en 8 en verbalisant (« les parts doivent être égales »).", "Faire colorier 3/8 puis 5/8 sur deux bandes ; poser les bandes l'une sous l'autre."],
          consignes: ["Plie ta bande en 8 parts égales. Colorie 3 parts. Écris la fraction.", "Sur une autre bande, colorie 5/8. Pose les deux bandes l'une sous l'autre : laquelle est la plus coloriée ?"],
          reponses: ["3/8 et 5/8 ; 5/8 est plus coloriée"],
          aides: [{ moment: "Plis inégaux", aide: "Bande déjà tracée en 8 parts." }] },
        { phase: "Modelage : exemple résolu (représentation → écriture)", duree: 8,
          enseignant: ["Résoudre l'exemple de la galette en verbalisant chaque étape au tableau.", "Afficher les trois règles."],
          consignes: ["Regardez et écoutez : je vous montre comment je pense."],
          reponses: ["5/8 > 3/8 ; 3/8 + 5/8 = 8/8 = 1"],
          aides: [] },
        { phase: "Pratique guidée : droite graduée et comparaison à 1", duree: 13,
          enseignant: ["Projeter la droite de 0 à 2 partagée en quarts. Placer 1/4, 3/4, 4/4, 5/4 avec les élèves.", "Questionner : « 4/4 est sur quel nombre ? 5/4 est avant ou après 1 ? »", "Exercices guidés 1 à 3."],
          consignes: ["Place la fraction sur la droite. Dis si elle est plus petite, égale ou plus grande que 1."],
          reponses: ["4/4 = 1 ; 3/4 < 1 ; 5/4 > 1"],
          aides: [{ moment: "Pense que 5/4 < 1", aide: "Compter les parts sur la droite : après 4 parts, on arrive à 1." }] },
        { phase: "Pratique autonome", duree: 15,
          enseignant: ["Exercices 4 à 7 seul ; circuler et noter les erreurs.", "Correction expliquée : un élève justifie avec la règle, un autre avec un dessin."],
          consignes: ["Compare avec <, > ou =. Écris pourquoi."],
          reponses: ["Voir le corrigé"],
          aides: [{ moment: "Compare les dénominateurs", aide: "Carte-aide avec deux bandes de 5 parts : « les parts ont la même taille »." }],
          retrait: "Les bandes sont retirées pour les exercices 6 et 7 ; seule la règle reste affichée." },
        { phase: "Vérification rapide des acquis", duree: 7,
          enseignant: ["Ticket de sortie : 3 items ; reporter le résultat dans le suivi."],
          consignes: ["Réponds seul."],
          reponses: ["Voir vérification"], aides: [] }
      ],
      exercices: [
        { id: "1", type: "guidé", consigne: "Colorie 3/4 de la bande. Combien de parts restent blanches ?", r: "3 parts coloriées sur 4 ; 1 part blanche (1/4).", explication: "Bande partagée en 4 parts égales, on en prend 3." },
        { id: "2", type: "guidé", consigne: "Compare 2/5 et 4/5.", r: "2/5 < 4/5", explication: "Même dénominateur : 2 < 4." },
        { id: "3", type: "guidé", consigne: "Place 1/4, 3/4, 4/4 et 6/4 sur la droite graduée de 0 à 2.", r: "1/4 et 3/4 entre 0 et 1 ; 4/4 sur 1 ; 6/4 au milieu entre 1 et 2.", explication: "Chaque unité est partagée en 4 ; on compte les parts depuis 0." },
        { id: "4", type: "autonome", consigne: "Compare : 7/10 … 3/10 ; 5/6 … 6/6 ; 9/8 … 7/8.", r: "7/10 > 3/10 ; 5/6 < 6/6 ; 9/8 > 7/8", explication: "Dénominateurs identiques : on compare les numérateurs." },
        { id: "5", type: "autonome", consigne: "Entoure les fractions plus grandes que 1 : 3/2 ; 4/5 ; 6/6 ; 7/3 ; 2/9.", r: "3/2 et 7/3", explication: "Numérateur plus grand que le dénominateur ; 6/6 = 1 n'est pas plus grand que 1." },
        { id: "6", type: "autonome", consigne: "Range du plus petit au plus grand : 5/7 ; 2/7 ; 7/7 ; 4/7.", r: "2/7 < 4/7 < 5/7 < 7/7", explication: "Même dénominateur : on range les numérateurs." },
        { id: "7", type: "réinvestissement", consigne: "Nadia a lu 3/6 de son livre, Karim 5/6 du même livre. Qui a lu le plus ? Quelle fraction reste-t-il à Karim ?", r: "Karim a lu le plus (5/6 > 3/6). Il lui reste 1/6.", explication: "6/6 − 5/6 = 1/6 : il manque une part pour finir le livre." }
      ],
      erreurs: [
        { erreur: "Pense que 3/8 > 3/4 ou compare les dénominateurs (« 8 > 4 donc… »).", cause: "Le dénominateur est vu comme un nombre de parts prises.", aide: "Revenir aux bandes : plus on partage, plus les parts sont petites." },
        { erreur: "Écrit 8/3 au lieu de 3/8.", cause: "Rôles du numérateur et du dénominateur confondus.", aide: "Phrase-repère : « en bas, je partage ; en haut, je prends »." },
        { erreur: "Dit que 6/6 est plus grand que 1.", cause: "Associe « grand numérateur » à « plus grand que 1 ».", aide: "Colorier 6/6 : toute la bande est coloriée, c'est exactement 1." },
        { erreur: "Parts inégales dans le dessin.", cause: "Partage à main levée.", aide: "Utiliser des bandes pré-graduées ou la règle." }
      ],
      differenciation: [
        { profil: "Élèves NA au diagnostic", propositions: "Rester sur les bandes (dénominateurs 2, 4, 8) ; exercices 1, 2 et 4 avec bandes." },
        { profil: "Élèves EC", propositions: "Droite graduée en aide ; exercices 1 à 6." },
        { profil: "Élèves A", propositions: "Exercice 7 et défi : trouve 3 fractions de dénominateur 5 comprises entre 1 et 2." }
      ],
      verification: {
        items: [
          { q: "Compare 3/7 et 5/7.", r: "3/7 < 5/7" },
          { q: "9/9 est-il plus petit, égal ou plus grand que 1 ?", r: "égal à 1" },
          { q: "Entoure la fraction plus grande que 1 : 4/5 ; 5/4.", r: "5/4" }
        ],
        critere: "A : 3/3 · EC : 2/3 · NA : 0 ou 1/3"
      },
      diapos: [
        { titre: "Comparer des fractions", consigne: "Objectif : représenter des fractions avec des bandes et dire laquelle est la plus grande.", blocs: [{ t: "bandes", v: [{ n: 3, d: 8 }, { n: 5, d: 8, couleur: "E67E22" }] }] },
        { titre: "Je me prépare", consigne: "Une pizza en 4 parts égales. Je mange 1 part. Quelle fraction ?", blocs: [{ t: "bandes", v: [{ n: 1, d: 4, label: "?" }] }], aide: "En bas : en combien de parts je partage. En haut : combien j'en prends.", correction: "1/4" },
        { titre: "Les mots de la fraction", consigne: "Retiens ces mots.", blocs: [{ t: "tableau", v: { entetes: ["3/8", "Ce que cela veut dire"], lignes: [["8 : le dénominateur", "l'unité est partagée en 8 parts égales"], ["3 : le numérateur", "je prends 3 parts"]] } }] },
        { titre: "Exemple résolu", consigne: "Amine a mangé 3/8 d'une galette, Salma 5/8. Qui a mangé le plus ? Ont-ils tout mangé ?", blocs: [{ t: "bandes", v: [{ n: 3, d: 8, label: "Amine" }, { n: 5, d: 8, label: "Salma", couleur: "E67E22" }] }], aide: "Les parts ont la même taille : je compare les numérateurs.", correction: "5/8 > 3/8 : Salma a mangé le plus. 3/8 + 5/8 = 8/8 = 1 : toute la galette." },
        { titre: "La droite graduée", consigne: "Place 1/4, 3/4, 4/4 et 5/4.", blocs: [{ t: "droite", v: { d: 4, max: 2, points: [{ n: 1, d: 4 }, { n: 3, d: 4 }, { n: 4, d: 4 }, { n: 5, d: 4 }] } }], aide: "Chaque unité est partagée en 4. Je compte les parts depuis 0.", correction: "4/4 = 1 · 3/4 < 1 · 5/4 > 1" },
        { titre: "À nous ! (pratique guidée)", consigne: "Compare avec <, > ou =.", blocs: [{ t: "liste", v: ["1. 2/5 … 4/5", "2. 6/6 … 1", "3. 7/4 … 1"] }], aide: "Même dénominateur → je compare les numérateurs.", correction: "1. 2/5 < 4/5 · 2. 6/6 = 1 · 3. 7/4 > 1" },
        { titre: "À toi ! (pratique autonome)", consigne: "Compare, puis range.", blocs: [{ t: "liste", v: ["4. 7/10 … 3/10 · 5/6 … 6/6 · 9/8 … 7/8", "5. Plus grandes que 1 : 3/2 ; 4/5 ; 6/6 ; 7/3 ; 2/9", "6. Range : 5/7 ; 2/7 ; 7/7 ; 4/7"] }], aide: "6/6 = 1 : ce n'est pas plus grand que 1.", correction: "4. > · < · > · 5. 3/2 et 7/3 · 6. 2/7 < 4/7 < 5/7 < 7/7" },
        { titre: "Problème", consigne: "Nadia a lu 3/6 de son livre, Karim 5/6. Qui a lu le plus ? Que reste-t-il à Karim ?", blocs: [{ t: "bandes", v: [{ n: 3, d: 6, label: "Nadia" }, { n: 5, d: 6, label: "Karim", couleur: "E67E22" }] }], correction: "Karim (5/6 > 3/6). Il lui reste 1/6." },
        { titre: "Ticket de sortie", consigne: "Réponds seul.", blocs: [{ t: "liste", v: ["a. 3/7 … 5/7", "b. 9/9 : plus petit, égal ou plus grand que 1 ?", "c. Entoure la fraction plus grande que 1 : 4/5 ; 5/4"] }], correction: "a. < · b. égal à 1 · c. 5/4" }
      ]
    }
  ];

  if (typeof module !== "undefined") module.exports = liste;
  else SOUTIEN_SEANCES.push.apply(SOUTIEN_SEANCES, liste);
})();
