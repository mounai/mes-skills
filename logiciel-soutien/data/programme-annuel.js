/* Programmation annuelle du soutien étendu (الدعم الممتد) — 5AEP et 6AEP, arabe, français, maths.
 *
 * Source principale : دليل الأستاذ(ة) الخاص ببرنامج الدعم الممتد بمؤسسات الريادة 2025-2026
 *   https://www.e-tice.com/wp-content/uploads/2025/11/Guide_soutien_etale_EP.pdf (consulté le 16/12/2026)
 * Phase 1 (S1-S12) : contenus repris des tableaux du guide (p. 21 arabe, p. 24 français, p. 26 maths).
 * Phases 2 et 3 (S13-S24) : le guide les annonce (p. 4) sans en donner le contenu → choix d'adaptation,
 *   marqués « adaptation » et à confronter au curriculum et aux kits officiels quand ils seront publiés.
 *
 * Les semaines sont numérotées. Les dates sont calculées à partir de `calendrier.debut` en sautant les
 * semaines de vacances : tout est modifiable dans Paramètres.
 */
var SOUTIEN_PROGRAMME = {
  guide: {
    titre: "دليل الأستاذ(ة) الخاص ببرنامج الدعم الممتد بمؤسسات الريادة 2025-2026",
    url: "https://www.e-tice.com/wp-content/uploads/2025/11/Guide_soutien_etale_EP.pdf",
    consulte: "2026-12-16"
  },
  calendrier: {
    debut: "2027-01-04",
    semaines: 24,
    vacances: ["2027-01-25", "2027-03-22"],
    note: "Dates par défaut à ajuster : première semaine d'intervention et semaines de vacances selon le calendrier officiel 2026-2027 et l'emploi du temps de l'école. Dernière semaine prévue : fin juin."
  },
  phases: [
    { id: 1, semaines: [1, 12], titre: "Phase 1 : remédiation des apprentissages fondamentaux", guide: "p. 4, programmation p. 20-26" },
    { id: 2, semaines: [13, 20], titre: "Phase 2 : soutien parallèle aux phases 3 et 4 du curriculum", guide: "p. 4 (contenu non détaillé : adaptation)" },
    { id: 3, semaines: [21, 24], titre: "Phase 3 : soutien parallèle à la phase 5 et bilan final", guide: "p. 4 (contenu non détaillé : adaptation)" }
  ],
  /* Format hebdomadaire par groupe. 2 groupes → 7 h 30 par enseignant. */
  formats: {
    ar: [
      { slot: "A", duree: 75, type: "Lecture de mots et de phrases (scénario 1 du guide)" },
      { slot: "B", duree: 75, type: "Lecture de phrases et de paragraphe (scénario 2 du guide)" },
      { slot: "C", duree: 75, type: "Lecture répétée, compréhension, structure de langue et projet" }
    ],
    fr: [
      { slot: "A", duree: 60, type: "Séance du guide : graphème, acte de parole, photo-fiches, projet" },
      { slot: "B", duree: 45, type: "Lecture guidée puis autonome et compréhension" }
    ],
    ma: [
      { slot: "A", duree: 60, type: "Séance du guide : prérequis, construction, entraînement, projet" },
      { slot: "B", duree: 60, type: "Consolidation : exemple résolu animé, exercices gradués, vérification" }
    ]
  },
  /* Évaluations prévues : diagnostic S1, tests de contrôle S6 et S12 (guide p. 24 et 26), S18, bilan S24. */
  evaluations: {
    1: "diagnostic", 6: "controle", 12: "controle", 18: "controle", 24: "bilan"
  },

  /* ---------------------------------------------------------------- FRANÇAIS (5-6 AP, guide p. 24) */
  fr: [
    { s: 1, titre: "Où se trouve l'épicerie ?", acte: "Demander et indiquer un lieu", graphemes: ["a", "i", "o", "u", "l", "m", "r", "p", "t"], difficulte: "Déchiffrer les lettres et syllabes simples", source: "guide" },
    { s: 2, titre: "Que veux-tu acheter pour ta recette ?", acte: "Exprimer un besoin, demander un prix", graphemes: ["ou", "ch", "c / ç"], difficulte: "Confusion ou / o, ch / c", source: "guide (graphèmes : adaptation)" },
    { s: 3, titre: "Comment est le voisin ?", acte: "Décrire une personne", graphemes: ["s / ss / z", "g / ge / gu"], difficulte: "Valeur de s et de g selon la lettre qui suit", source: "guide (graphèmes : adaptation)" },
    { s: 4, titre: "Pourquoi tu vas voir ton voisin ?", acte: "Donner une raison (parce que)", graphemes: ["au", "eau", "eu"], difficulte: "Lire les graphèmes au, eau, eu dans des mots et des phrases", source: "guide" },
    { s: 5, titre: "Rebrassage des actes de parole", acte: "Réinvestir : lieu, besoin, description, raison", graphemes: ["oi", "oy", "ui", "gn"], difficulte: "Lire oi, oy, ui, gn", source: "guide" },
    { s: 6, titre: "Test de lecture", acte: "Lire une courte histoire à voix haute", graphemes: ["è", "ê", "ai", "ei"], difficulte: "Lire les différentes écritures du son [ɛ]", source: "guide" },
    { s: 7, titre: "Pourquoi tu n'aimes pas les jeux vidéo ?", acte: "Exprimer et justifier une préférence", graphemes: ["é", "et", "ez", "er", "ier"], difficulte: "Lire les écritures du son [e]", source: "guide" },
    { s: 8, titre: "Quel est ton dessin animé préféré ?", acte: "Présenter ce que l'on aime", graphemes: ["on", "om", "ion", "ph"], difficulte: "Lire on / om, ion, ph", source: "guide" },
    { s: 9, titre: "Quelle est la meilleure matière à l'école ?", acte: "Comparer et donner son avis", graphemes: ["an", "am", "en", "em", "ian"], difficulte: "Lire les écritures du son [ɑ̃]", source: "guide" },
    { s: 10, titre: "Qu'est-ce qui te rend heureux ?", acte: "Exprimer un sentiment", graphemes: ["in", "im", "ain", "ein", "oin"], difficulte: "Lire les écritures du son [ɛ̃] et oin", source: "guide" },
    { s: 11, titre: "Rebrassage du vocabulaire des semaines 1 à 4", acte: "Réinvestir le vocabulaire du quartier et du voisinage", graphemes: ["ill", "eil", "ail", "euil"], difficulte: "Lire ill, eil, ail, euil", source: "guide" },
    { s: 12, titre: "Rebrassage général et test de lecture", acte: "Lire et comprendre un texte court", graphemes: ["révision"], difficulte: "Lire avec fluidité un texte contenant tous les graphèmes étudiés", source: "guide" },
    { s: 13, titre: "La ponctuation me guide", acte: "Questionner, s'exclamer, affirmer", graphemes: [". ? ! ,"], difficulte: "Respecter les pauses et l'intonation de la ponctuation", source: "adaptation" },
    { s: 14, titre: "Je lis par groupes de mots", acte: "Raconter un événement", graphemes: ["groupes de sens"], difficulte: "Lire par groupes de sens et non mot à mot", source: "adaptation" },
    { s: 15, titre: "Les lettres muettes et les liaisons", acte: "Inviter un ami", graphemes: ["lettres finales muettes", "liaisons"], difficulte: "Ne pas prononcer les lettres muettes ; faire les liaisons obligatoires", source: "adaptation" },
    { s: 16, titre: "Qui ? Où ? Quand ?", acte: "Situer une histoire", graphemes: ["mots de temps et de lieu"], difficulte: "Repérer personnages, lieu et moment d'un récit", source: "adaptation" },
    { s: 17, titre: "Je comprends ce qui n'est pas écrit", acte: "Expliquer un comportement", graphemes: ["indices du texte"], difficulte: "Faire une inférence simple à partir d'indices", source: "adaptation" },
    { s: 18, titre: "Test de lecture 2", acte: "Lire un texte et répondre", graphemes: ["révision"], difficulte: "Fluence (mots lus par minute) et compréhension", source: "adaptation" },
    { s: 19, titre: "Je lis un texte documentaire", acte: "Donner une information", graphemes: ["titres, intertitres"], difficulte: "Trouver une information explicite dans un texte documentaire", source: "adaptation" },
    { s: 20, titre: "Je lis et j'exécute une consigne", acte: "Expliquer ce qu'il faut faire", graphemes: ["verbes de consigne"], difficulte: "Comprendre les verbes de consigne (entoure, relie, complète…)", source: "adaptation" },
    { s: 21, titre: "Je lis une recette", acte: "Donner des instructions", graphemes: ["impératif"], difficulte: "Suivre l'ordre des étapes d'un texte injonctif", source: "adaptation" },
    { s: 22, titre: "Je résume une histoire", acte: "Raconter en peu de mots", graphemes: ["connecteurs : d'abord, ensuite, enfin"], difficulte: "Retrouver les moments essentiels d'un récit", source: "adaptation" },
    { s: 23, titre: "Je lis et j'écris une invitation", acte: "Inviter, accepter, refuser", graphemes: ["date, lieu, heure"], difficulte: "Repérer les informations d'une invitation et en écrire une", source: "adaptation" },
    { s: 24, titre: "Bilan final de lecture", acte: "Lire, comprendre, réinvestir", graphemes: ["révision"], difficulte: "Mesurer les progrès et décider des reprises en classe", source: "adaptation" }
  ],

  /* ---------------------------------------------------------------- ARABE (guide p. 21) */
  ar5: [
    { s: 1, titre: "قِرَاءَةُ كَلِمَاتٍ وَجُمَلٍ بِدِقَّةٍ وَسُرْعَةٍ وَنَبْرٍ", theme: "الْمَدْرَسَةُ وَالْحَيُّ", langue: "تشخيص القراءة", source: "guide" },
    { s: 2, titre: "قِرَاءَةُ كَلِمَاتٍ وَجُمَلٍ بِدِقَّةٍ وَسُرْعَةٍ وَنَبْرٍ", theme: "الْأُسْرَةُ", langue: "الْمَدُّ بِالْأَلِفِ وَالْوَاوِ وَالْيَاءِ", source: "guide" },
    { s: 3, titre: "مُعْجَمٌ مَجَالِيٌّ: التَّكَامُلُ بَيْنَ الْأَجْيَالِ", theme: "التَّكَامُلُ بَيْنَ الْأَجْيَالِ", langue: "التَّنْوِينُ", source: "guide" },
    { s: 4, titre: "التَّكَامُلُ بَيْنَ الْأَجْيَالِ: جُمَلٌ وَفِقْرَةٌ", theme: "التَّكَامُلُ بَيْنَ الْأَجْيَالِ", langue: "الشَّدَّةُ", source: "guide" },
    { s: 5, titre: "مُعْجَمٌ مَجَالِيٌّ: الرِّحْلَاتُ وَالِاسْتِكْشَافَاتُ", theme: "الرِّحْلَاتُ وَالِاسْتِكْشَافَاتُ", langue: "اللَّامُ الشَّمْسِيَّةُ وَالْقَمَرِيَّةُ", source: "guide" },
    { s: 6, titre: "الرِّحْلَاتُ وَالِاسْتِكْشَافَاتُ + رَائِزُ التَّحَقُّقِ", theme: "الرِّحْلَاتُ وَالِاسْتِكْشَافَاتُ", langue: "التَّاءُ الْمَرْبُوطَةُ وَالْمَبْسُوطَةُ", source: "guide" },
    { s: 7, titre: "قِرَاءَةُ جُمَلٍ وَفِقْرَاتٍ بِدِقَّةٍ وَسُرْعَةٍ وَنَبْرٍ", theme: "الرِّحْلَاتُ وَالِاسْتِكْشَافَاتُ", langue: "عَلَامَاتُ التَّرْقِيمِ", source: "guide" },
    { s: 8, titre: "مُعْجَمٌ مَجَالِيٌّ: الْهِجْرَةُ — الْجُمْلَةُ الِاسْمِيَّةُ (الْخَبَرُ مُفْرَدٌ)", theme: "الْهِجْرَةُ", langue: "الْجُمْلَةُ الِاسْمِيَّةُ: الْخَبَرُ مُفْرَدٌ", source: "guide" },
    { s: 9, titre: "مُعْجَمٌ مَجَالِيٌّ: ثَقَافَةُ الْمَغْرِبِ وَتُرَاثُهُ", theme: "ثَقَافَةُ الْمَغْرِبِ وَتُرَاثُهُ", langue: "الْمُبْتَدَأُ وَالْخَبَرُ", source: "guide" },
    { s: 10, titre: "الْجُمْلَةُ الِاسْمِيَّةُ (الْخَبَرُ شِبْهُ جُمْلَةٍ)", theme: "ثَقَافَةُ الْمَغْرِبِ وَتُرَاثُهُ", langue: "الْخَبَرُ شِبْهُ جُمْلَةٍ", source: "guide" },
    { s: 11, titre: "مُعْجَمٌ مَجَالِيٌّ: الْفُنُونُ وَالْأَشْكَالُ وَالتَّعْبِيرُ", theme: "الْفُنُونُ وَالتَّعْبِيرُ", langue: "الْجُمْلَةُ الْفِعْلِيَّةُ (تَمْهِيدٌ)", source: "guide" },
    { s: 12, titre: "الْجُمْلَةُ الِاسْمِيَّةُ (الْخَبَرُ جُمْلَةٌ فِعْلِيَّةٌ) + رَائِزُ التَّحَقُّقِ", theme: "الْفُنُونُ وَالتَّعْبِيرُ", langue: "الْخَبَرُ جُمْلَةٌ فِعْلِيَّةٌ", source: "guide" },
    { s: 13, titre: "الْجُمْلَةُ الْفِعْلِيَّةُ: الْفِعْلُ وَالْفَاعِلُ", theme: "الصِّحَّةُ وَالرِّيَاضَةُ", langue: "الْفِعْلُ وَالْفَاعِلُ", source: "adaptation" },
    { s: 14, titre: "الْمَفْعُولُ بِهِ", theme: "الصِّحَّةُ وَالرِّيَاضَةُ", langue: "الْمَفْعُولُ بِهِ", source: "adaptation" },
    { s: 15, titre: "النَّعْتُ", theme: "الْبِيئَةُ", langue: "النَّعْتُ", source: "adaptation" },
    { s: 16, titre: "حُرُوفُ الْجَرِّ", theme: "الْبِيئَةُ", langue: "حُرُوفُ الْجَرِّ", source: "adaptation" },
    { s: 17, titre: "الضَّمَائِرُ الْمُنْفَصِلَةُ", theme: "التُّكْنُولُوجْيَا فِي حَيَاتِنَا", langue: "الضَّمَائِرُ الْمُنْفَصِلَةُ", source: "adaptation" },
    { s: 18, titre: "رَائِزُ الْقِرَاءَةِ 2: الطَّلَاقَةُ وَالْفَهْمُ", theme: "التُّكْنُولُوجْيَا فِي حَيَاتِنَا", langue: "مُرَاجَعَةٌ", source: "adaptation" },
    { s: 19, titre: "أَسْمَاءُ الْإِشَارَةِ", theme: "الْمِهَنُ", langue: "أَسْمَاءُ الْإِشَارَةِ", source: "adaptation" },
    { s: 20, titre: "الْفَهْمُ الصَّرِيحُ وَالضِّمْنِيُّ", theme: "الْمِهَنُ", langue: "الْأَسْمَاءُ الْمَوْصُولَةُ", source: "adaptation" },
    { s: 21, titre: "النَّصُّ السَّرْدِيُّ", theme: "حِكَايَاتٌ مِنْ تُرَاثِنَا", langue: "أَدَوَاتُ الرَّبْطِ", source: "adaptation" },
    { s: 22, titre: "النَّصُّ الْوَصْفِيُّ", theme: "مُدُنٌ مَغْرِبِيَّةٌ", langue: "النَّعْتُ (مُرَاجَعَةٌ)", source: "adaptation" },
    { s: 23, titre: "النَّصُّ الْحِوَارِيُّ", theme: "الْعُطْلَةُ الصَّيْفِيَّةُ", langue: "الِاسْتِفْهَامُ", source: "adaptation" },
    { s: 24, titre: "الْحَصِيلَةُ النِّهَائِيَّةُ", theme: "مُرَاجَعَةٌ عَامَّةٌ", langue: "مُرَاجَعَةٌ", source: "adaptation" }
  ],
  ar6: [
    { s: 1, titre: "قِرَاءَةُ كَلِمَاتٍ وَجُمَلٍ بِدِقَّةٍ وَسُرْعَةٍ وَنَبْرٍ", theme: "الْمَدْرَسَةُ وَالْحَيُّ", langue: "تشخيص القراءة", source: "guide" },
    { s: 2, titre: "قِرَاءَةُ كَلِمَاتٍ وَجُمَلٍ بِدِقَّةٍ وَسُرْعَةٍ وَنَبْرٍ", theme: "الْمُوَاطَنَةُ", langue: "الْمَدُّ وَالتَّنْوِينُ", source: "guide" },
    { s: 3, titre: "مُعْجَمٌ مَجَالِيٌّ: الْهُوِيَّةُ الْمَغْرِبِيَّةُ وَالِاعْتِزَازُ بِالْوَطَنِ", theme: "الْهُوِيَّةُ الْمَغْرِبِيَّةُ", langue: "الشَّدَّةُ وَاللَّامُ الشَّمْسِيَّةُ", source: "guide" },
    { s: 4, titre: "الْهُوِيَّةُ الْمَغْرِبِيَّةُ: جُمَلٌ وَفِقْرَةٌ", theme: "الْهُوِيَّةُ الْمَغْرِبِيَّةُ", langue: "الْهَمْزَةُ", source: "guide" },
    { s: 5, titre: "مُعْجَمٌ مَجَالِيٌّ: تَعَايُشُ الْحَضَارَاتِ الْإِنْسَانِيَّةِ", theme: "تَعَايُشُ الْحَضَارَاتِ", langue: "التَّاءُ الْمَرْبُوطَةُ وَالْمَبْسُوطَةُ", source: "guide" },
    { s: 6, titre: "تَعَايُشُ الْحَضَارَاتِ + رَائِزُ التَّحَقُّقِ", theme: "تَعَايُشُ الْحَضَارَاتِ", langue: "عَلَامَاتُ التَّرْقِيمِ", source: "guide" },
    { s: 7, titre: "قِرَاءَةُ جُمَلٍ وَفِقْرَاتٍ: الْقِيَمُ الْإِنْسَانِيَّةُ الْمُشْتَرَكَةُ", theme: "الْقِيَمُ الْإِنْسَانِيَّةُ الْمُشْتَرَكَةُ", langue: "النَّبْرُ وَالتَّنْغِيمُ", source: "guide" },
    { s: 8, titre: "الْجُمْلَةُ الِاسْمِيَّةُ (الْخَبَرُ مُفْرَدٌ)", theme: "الْقِيَمُ الْإِنْسَانِيَّةُ الْمُشْتَرَكَةُ", langue: "الْخَبَرُ مُفْرَدٌ", source: "guide" },
    { s: 9, titre: "مُعْجَمٌ مَجَالِيٌّ: الْفُنُونُ وَالتَّعْبِيرُ", theme: "الْفُنُونُ وَالتَّعْبِيرُ", langue: "الْمُبْتَدَأُ وَالْخَبَرُ", source: "guide" },
    { s: 10, titre: "الْجُمْلَةُ الِاسْمِيَّةُ (الْخَبَرُ شِبْهُ جُمْلَةٍ)", theme: "الْفُنُونُ وَالتَّعْبِيرُ", langue: "الْخَبَرُ شِبْهُ جُمْلَةٍ", source: "guide" },
    { s: 11, titre: "مُعْجَمٌ مَجَالِيٌّ: التُّرَاثُ الْفَنِّيُّ الْمَغْرِبِيُّ", theme: "التُّرَاثُ الْفَنِّيُّ الْمَغْرِبِيُّ", langue: "الْجُمْلَةُ الْفِعْلِيَّةُ (تَمْهِيدٌ)", source: "guide" },
    { s: 12, titre: "الْجُمْلَةُ الِاسْمِيَّةُ (الْخَبَرُ جُمْلَةٌ فِعْلِيَّةٌ) + رَائِزُ التَّحَقُّقِ", theme: "التُّرَاثُ الْفَنِّيُّ الْمَغْرِبِيُّ", langue: "الْخَبَرُ جُمْلَةٌ فِعْلِيَّةٌ", source: "guide" },
    { s: 13, titre: "الْجُمْلَةُ الْفِعْلِيَّةُ: الْفِعْلُ وَالْفَاعِلُ وَالْمَفْعُولُ بِهِ", theme: "الْعِلْمُ وَالِاخْتِرَاعُ", langue: "الْفِعْلُ وَالْفَاعِلُ وَالْمَفْعُولُ بِهِ", source: "adaptation" },
    { s: 14, titre: "كَانَ وَأَخَوَاتُهَا", theme: "الْعِلْمُ وَالِاخْتِرَاعُ", langue: "كَانَ وَأَخَوَاتُهَا", source: "adaptation" },
    { s: 15, titre: "إِنَّ وَأَخَوَاتُهَا", theme: "الطَّاقَةُ وَالْبِيئَةُ", langue: "إِنَّ وَأَخَوَاتُهَا", source: "adaptation" },
    { s: 16, titre: "النَّعْتُ وَالْعَطْفُ", theme: "الطَّاقَةُ وَالْبِيئَةُ", langue: "النَّعْتُ وَالْعَطْفُ", source: "adaptation" },
    { s: 17, titre: "الْأَسْمَاءُ الْمَوْصُولَةُ", theme: "تَحَدِّيَاتُ الْحَيَاةِ الْمُعَاصِرَةِ", langue: "الْأَسْمَاءُ الْمَوْصُولَةُ", source: "adaptation" },
    { s: 18, titre: "رَائِزُ الْقِرَاءَةِ 2: الطَّلَاقَةُ وَالْفَهْمُ", theme: "تَحَدِّيَاتُ الْحَيَاةِ الْمُعَاصِرَةِ", langue: "مُرَاجَعَةٌ", source: "adaptation" },
    { s: 19, titre: "الْحَالُ", theme: "الْفَنُّ وَالْإِبْدَاعُ", langue: "الْحَالُ", source: "adaptation" },
    { s: 20, titre: "الْفَهْمُ الصَّرِيحُ وَالضِّمْنِيُّ", theme: "الْفَنُّ وَالْإِبْدَاعُ", langue: "الظَّرْفُ (الزَّمَانُ وَالْمَكَانُ)", source: "adaptation" },
    { s: 21, titre: "النَّصُّ السَّرْدِيُّ", theme: "حِكَايَاتٌ مِنْ تُرَاثِنَا", langue: "أَدَوَاتُ الرَّبْطِ", source: "adaptation" },
    { s: 22, titre: "النَّصُّ الْحِجَاجِيُّ الْبَسِيطُ", theme: "قَضَايَا مِنْ مُحِيطِنَا", langue: "أَدَوَاتُ التَّعْلِيلِ", source: "adaptation" },
    { s: 23, titre: "النَّصُّ الْإِخْبَارِيُّ", theme: "أَخْبَارُ مَدْرَسَتِنَا", langue: "الْمَبْنِيُّ لِلْمَجْهُولِ (تَعَرُّفٌ)", source: "adaptation" },
    { s: 24, titre: "الْحَصِيلَةُ النِّهَائِيَّةُ", theme: "مُرَاجَعَةٌ عَامَّةٌ", langue: "مُرَاجَعَةٌ", source: "adaptation" }
  ],

  /* ---------------------------------------------------------------- MATHS (guide p. 26) */
  ma5: [
    { s: 1, titre: "Nombres entiers : lire, écrire et additionner", type: "entiers-add", source: "guide" },
    { s: 2, titre: "Nombres entiers : soustraire", type: "entiers-sous", source: "guide" },
    { s: 3, titre: "Fractions : lire, écrire, représenter", type: "fractions-lire", source: "guide" },
    { s: 4, titre: "Fractions égales ; additionner et soustraire", type: "fractions-egales", source: "guide" },
    { s: 5, titre: "Nombres décimaux : lire et écrire", type: "decimaux-lire", source: "guide" },
    { s: 6, titre: "Nombres décimaux : additionner et soustraire + test de contrôle", type: "decimaux-addsous", source: "guide" },
    { s: 7, titre: "Multiplication des nombres entiers (par un nombre à un chiffre)", type: "mult-1", source: "guide" },
    { s: 8, titre: "Multiplication des nombres entiers (par un nombre à deux chiffres)", type: "mult-2", source: "guide" },
    { s: 9, titre: "Division : sens du partage et division par un nombre à un chiffre", type: "div-sens", source: "guide" },
    { s: 10, titre: "Division : technique posée (diviseur à un chiffre)", type: "div-1", source: "guide" },
    { s: 11, titre: "Division : diviseur à deux chiffres et problèmes", type: "div-2", source: "guide" },
    { s: 12, titre: "Proportionnalité + test de contrôle", type: "proportionnalite", source: "guide" },
    { s: 13, titre: "Comparer et ranger des nombres décimaux", type: "decimaux-comparer", source: "adaptation" },
    { s: 14, titre: "Multiplier un décimal par un entier", type: "decimaux-mult-entier", source: "adaptation" },
    { s: 15, titre: "Fraction d'une quantité", type: "fraction-quantite", source: "adaptation" },
    { s: 16, titre: "Mesures de longueur : convertir", type: "longueurs", source: "adaptation" },
    { s: 17, titre: "Masses et capacités : convertir", type: "masses", source: "adaptation" },
    { s: 18, titre: "Durées + test de contrôle", type: "durees", source: "adaptation" },
    { s: 19, titre: "Périmètre du carré et du rectangle", type: "perimetre", source: "adaptation" },
    { s: 20, titre: "Aire du carré et du rectangle", type: "aire-rect", source: "adaptation" },
    { s: 21, titre: "Droites parallèles et perpendiculaires, angles", type: "angles", source: "adaptation" },
    { s: 22, titre: "Problèmes à plusieurs étapes", type: "problemes", source: "adaptation" },
    { s: 23, titre: "Lire et organiser des données (tableaux, diagrammes)", type: "donnees", source: "adaptation" },
    { s: 24, titre: "Bilan final", type: "bilan", source: "adaptation" }
  ],
  ma6: [
    { s: 1, titre: "Nombres entiers : lire, écrire, additionner et soustraire", type: "entiers-addsous", source: "guide" },
    { s: 2, titre: "Multiplication et division des nombres entiers", type: "entiers-multdiv", source: "guide" },
    { s: 3, titre: "Fractions : lire, écrire, représenter, simplifier", type: "fractions-simplifier", source: "guide" },
    { s: 4, titre: "Multiplier des fractions", type: "fractions-mult", source: "guide" },
    { s: 5, titre: "Diviser par une fraction (fraction par un entier)", type: "fractions-div", source: "guide" },
    { s: 6, titre: "Fractions : problèmes + test de contrôle", type: "fractions-problemes", source: "guide" },
    { s: 7, titre: "Nombres décimaux : lire, écrire, additionner et soustraire", type: "decimaux-addsous", source: "guide" },
    { s: 8, titre: "Multiplier un décimal par un entier", type: "decimaux-mult-entier", source: "guide" },
    { s: 9, titre: "Multiplier deux décimaux", type: "decimaux-mult", source: "guide" },
    { s: 10, titre: "Diviser un décimal par 10, 100, 1 000 et par un entier", type: "decimaux-div-entier", source: "guide" },
    { s: 11, titre: "Quotient décimal de deux entiers", type: "decimaux-quotient", source: "guide" },
    { s: 12, titre: "Division des décimaux : problèmes + test de contrôle", type: "decimaux-div-problemes", source: "guide" },
    { s: 13, titre: "Proportionnalité : tableaux et règle de trois", type: "proportionnalite", source: "adaptation" },
    { s: 14, titre: "Calculer un pourcentage d'une quantité", type: "pourcentages", source: "adaptation (CNEE 2022)" },
    { s: 15, titre: "Échelle d'un plan ou d'une carte", type: "echelle", source: "adaptation (CNEE 2022)" },
    { s: 16, titre: "Vitesse moyenne, distance et durée", type: "vitesse", source: "adaptation (CNEE 2022)" },
    { s: 17, titre: "Mesures : convertir longueurs, masses, capacités", type: "conversions", source: "adaptation" },
    { s: 18, titre: "Aire du triangle + test de contrôle", type: "aire-triangle", source: "adaptation" },
    { s: 19, titre: "Aires du parallélogramme et du trapèze", type: "aire-trapeze", source: "adaptation" },
    { s: 20, titre: "Le cercle : périmètre et aire du disque", type: "cercle", source: "adaptation" },
    { s: 21, titre: "Volume du cube et du pavé droit", type: "volumes", source: "adaptation" },
    { s: 22, titre: "Problèmes à plusieurs étapes", type: "problemes", source: "adaptation" },
    { s: 23, titre: "Organiser des données : moyenne et diagrammes", type: "moyenne", source: "adaptation (CNEE 2022)" },
    { s: 24, titre: "Bilan final", type: "bilan", source: "adaptation" }
  ]
};
if (typeof module !== "undefined") module.exports = SOUTIEN_PROGRAMME;
