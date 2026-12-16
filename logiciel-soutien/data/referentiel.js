/* Référentiel du programme de soutien 5AEP / 6AEP
 * Progression de 12 semaines par niveau et par discipline :
 *   S1 : diagnostic initial · S2 à S11 : remédiation par compétence (+ évaluation courte)
 *   S12 : bilan (repassage du diagnostic) et décision des reprises.
 * Chaque compétence porte : item de diagnostic, activités de remédiation graduées
 * (niveau d'aide 1 = aide forte, 2 = aide partielle, 3 = autonome), évaluation courte et seuil.
 */
var SOUTIEN_REFERENTIEL = {
  disciplines: {
    fr: { nom: "Français", langue: "fr", dir: "ltr", couleur: "#1f6f8b" },
    ar: { nom: "Arabe", nomAr: "اللغة العربية", langue: "ar", dir: "rtl", couleur: "#8a4f1d" },
    ma: { nom: "Mathématiques", langue: "fr", dir: "ltr", couleur: "#2e7d32" }
  },
  niveaux: ["5AEP", "6AEP"],
  echelle: [
    { code: "A", nom: "Acquis" },
    { code: "EC", nom: "En cours" },
    { code: "NA", nom: "Non acquis" }
  ],
  references: [
    {
      id: "cnee2022",
      titre: "الإطار المرجعي للامتحان الموحد الإقليمي لنيل شهادة الدروس الابتدائية – الرياضيات (2022)",
      emetteur: "Centre national de l'évaluation et des examens (CNEE), ministère de l'Éducation nationale",
      note: "Consulté (texte du PDF). Fondé sur le curriculum de 6e année dans sa version de juillet 2021. Domaines : nombres et calcul (dont pourcentages, proportionnalité, vitesse moyenne, échelle), géométrie, mesure, organisation et traitement des données.",
      url: "https://www.tawjihnet.net/actualites/wp-content/uploads/2022/06/PRIMAIRE-PROVINCIAL-Math_2022.pdf"
    },
    {
      id: "dalil-riyada-2025",
      titre: "دليل الأستاذ(ة) الخاص ببرنامج الدعم الممتد بمؤسسات الريادة 2025-2026",
      emetteur: "Programme des écoles pionnières (مؤسسات الريادة), ministère de l'Éducation nationale",
      note: "Consulté (texte du PDF, tableaux partiellement illisibles). Organisation du soutien en arabe, français et maths, groupes de même niveau, test de prérequis en début de séance ; contenus 5e : entiers, fractions, décimaux ; 6e : multiplication/division des décimaux et fractions, proportionnalité.",
      url: "https://www.e-tice.com/wp-content/uploads/2025/11/Guide_soutien_etale_EP.pdf"
    },
    {
      id: "gauthier2026",
      titre: "Proposition d'une feuille de route pour une réforme scolaire fondée sur les données probantes (Gauthier & Bissonnette, 2026)",
      emetteur: "Extrait de « Effets des pédagogies structurées déployées dans la réforme scolaire du Maroc », 2e éd.",
      note: "Consulté. Enseignement explicite (objectif, modelage, pratique guidée, vérification de la compréhension, pratique autonome) en prévention ; TaRL (enseignement au bon niveau) en remédiation.",
      url: "https://r-libre.teluq.ca/4141/1/feuille_de_routeVF_ministre.pdf"
    },
    {
      id: "programme2021",
      titre: "Curriculum révisé de l'enseignement primaire (المنهاج الدراسي المنقح، 2021) et manuels officiels de 5e et 6e AEP",
      emetteur: "Direction des curricula, ministère de l'Éducation nationale",
      note: "NON consulté directement : les sites qui l'hébergent étaient inaccessibles. Alignement à vérifier avec le manuel en usage dans l'école.",
      url: ""
    }
  ],
  progressions: {
    /* ============================ FRANÇAIS 5AEP ============================ */
    "5AEP-fr": {
      titre: "Lecture-compréhension en français – 5AEP",
      competences: [
        { id: "fr5-c1", titre: "Décoder les graphies complexes (ai/ei, eu, ill, gn, oi, an/en, in/ain)", semaines: "S2",
          diag: { consigne: "Lis ces 10 mots : maîtresse, graines, feuille, montagne, poisson, enfant, pain, peinture, nœud, soleil.", attendu: "8 mots sur 10 lus sans erreur", critere: "A ≥ 8 · EC 5-7 · NA ≤ 4" },
          activites: [
            { titre: "Cartes de sons et syllabes", niveau: 1, description: "L'enseignant montre la carte du son, lit, l'élève répète puis lit 5 syllabes et 5 mots contenant le son ; doigt sous la syllabe." },
            { titre: "Tri de mots par son", niveau: 2, description: "Classer 12 cartes-mots dans des colonnes « ai / ei / è », lire chaque colonne à voix haute." },
            { titre: "Phrases à lire en autonomie", niveau: 3, description: "Lire 4 phrases contenant les graphies travaillées, se relire en binôme et cocher les mots réussis." }
          ],
          eval: { items: ["Lire 10 nouveaux mots contenant les graphies", "Lire 2 phrases sans erreur de décodage"], seuil: "8/10 mots et 2 phrases" } },
        { id: "fr5-c2", titre: "Reconnaître rapidement les mots fréquents et lire les mots longs par syllabes", semaines: "S3",
          diag: { consigne: "Lis en 1 minute la liste de 30 mots fréquents (avec, pendant, toujours, beaucoup…).", attendu: "25 mots corrects en 1 minute", critere: "A ≥ 25 · EC 15-24 · NA < 15" },
          activites: [
            { titre: "Mots éclairs", niveau: 1, description: "Cartes-mots montrées 2 secondes, lecture chorale puis individuelle ; reprendre les mots ratés." },
            { titre: "Découpage des mots longs", niveau: 2, description: "Tracer des arcs sous les syllabes (re/gar/dez), lire syllabe par syllabe puis d'un trait." },
            { titre: "Course aux mots en binôme", niveau: 3, description: "Un élève lit la liste, l'autre chronomètre et coche ; on inverse ; 2 essais." }
          ],
          eval: { items: ["Lire 20 mots fréquents en 40 secondes", "Lire 5 mots de 3-4 syllabes"], seuil: "18/20 et 4/5" } },
        { id: "fr5-c3", titre: "Lire par groupes de sens en respectant la ponctuation", semaines: "S4-S5", seance: "fr5-s1",
          diag: { consigne: "Lis ce texte de 80 mots à voix haute (1 minute).", attendu: "Lecture par groupes de sens, pauses aux points et virgules, ≥ 70 mots correctement lus par minute (MCLM)", critere: "A : ≥ 70 MCLM et expressivité ≥ 3/4 · EC : 45-69 · NA < 45" },
          activites: [
            { titre: "Lecture en écho par groupes de sens", niveau: 1, description: "L'enseignant lit un groupe de sens (marqué /), les élèves le relisent immédiatement avec la même intonation." },
            { titre: "Lecture en binômes", niveau: 2, description: "A lit une phrase, B suit du doigt et signale une erreur ; on inverse à chaque phrase." },
            { titre: "Lectures répétées chronométrées", niveau: 3, description: "Trois lectures du même texte, noter MCLM, erreurs et expressivité ; comparer les trois essais." }
          ],
          eval: { items: ["Lecture d'un texte inconnu de 80 mots : MCLM", "Grille d'expressivité (groupes de sens, ponctuation, intonation)"], seuil: "≥ 70 MCLM et expressivité ≥ 3/4" } },
        { id: "fr5-c4", titre: "Repérer une information explicite et la justifier par le texte", semaines: "S5", seance: "fr5-s1",
          diag: { consigne: "Après lecture d'un court texte : 3 questions « Qui ? Quoi ? Où ? ». Montre la phrase qui donne la réponse.", attendu: "3 réponses justes avec la phrase montrée", critere: "A 3/3 · EC 2/3 · NA ≤ 1" },
          activites: [
            { titre: "Le mot-question", niveau: 1, description: "Souligner le mot-question (qui, où, quand), chercher dans le texte le mot qui y répond, le surligner." },
            { titre: "Chasse à la preuve", niveau: 2, description: "Réponse + numéro de la ligne qui la prouve." },
            { titre: "Questions écrites autonomes", niveau: 3, description: "4 questions écrites, réponse en phrase complète + citation." }
          ],
          eval: { items: ["3 questions explicites sur un texte nouveau", "Citer la phrase-preuve"], seuil: "3/3 avec preuve" } },
        { id: "fr5-c5", titre: "Relier des indices : qui est désigné par « il, elle, ils », pourquoi un fait arrive", semaines: "S6-S7",
          diag: { consigne: "« Nora a apporté des graines. Elle les a semées. » Qui est « elle » ? Que désigne « les » ?", attendu: "elle = Nora ; les = les graines", critere: "A 2/2 · EC 1/2 · NA 0" },
          activites: [
            { titre: "Flèches de reprises", niveau: 1, description: "Relier par une flèche chaque pronom au nom qu'il remplace sur le texte projeté." },
            { titre: "Parce que…", niveau: 2, description: "Compléter « … parce que … » à l'aide de deux phrases éloignées du texte." },
            { titre: "Enquêteur du texte", niveau: 3, description: "Répondre à 2 questions de type « pourquoi » en citant deux indices." }
          ],
          eval: { items: ["Identifier 3 reprises pronominales", "Répondre à 1 question « pourquoi » avec 2 indices"], seuil: "3/3 et réponse justifiée" } },
        { id: "fr5-c6", titre: "Identifier l'idée principale et reformuler un court texte", semaines: "S8-S9",
          diag: { consigne: "Choisis le meilleur titre parmi 3 propositions, puis raconte le texte en 2 phrases.", attendu: "Titre juste + reformulation qui garde le début et la fin", critere: "A 2/2 · EC 1/2 · NA 0" },
          activites: [
            { titre: "Titre en choix multiple", niveau: 1, description: "Trois titres : trop petit (un détail), trop grand, juste ; expliquer pourquoi." },
            { titre: "Résumé « D'abord… Ensuite… Enfin… »", niveau: 2, description: "Compléter un résumé à trous avec les mots-liens." },
            { titre: "Raconte à ton binôme", niveau: 3, description: "Reformuler oralement sans regarder, le binôme vérifie avec le texte." }
          ],
          eval: { items: ["Idée principale (choix et justification)", "Reformulation en 2-3 phrases"], seuil: "2/2" } },
        { id: "fr5-c7", titre: "Lire de façon expressive un court dialogue", semaines: "S10-S11",
          diag: { consigne: "Lis ce dialogue de 4 répliques.", attendu: "Changement de voix entre personnages, intonation de ? et !", critere: "Grille d'expressivité : A ≥ 3/4 · EC 2 · NA ≤ 1" },
          activites: [
            { titre: "Lecture modèle et écho des répliques", niveau: 1, description: "L'enseignant exagère l'intonation, les élèves imitent réplique par réplique." },
            { titre: "Lecture à deux voix", niveau: 2, description: "Chaque élève du binôme prend un personnage, un troisième lit le narrateur." },
            { titre: "Théâtre de lecteurs", niveau: 3, description: "Préparer et présenter la lecture d'un dialogue devant le groupe." }
          ],
          eval: { items: ["Lecture expressive d'un dialogue inconnu"], seuil: "Expressivité ≥ 3/4" } }
      ]
    },
    /* ============================ FRANÇAIS 6AEP ============================ */
    "6AEP-fr": {
      titre: "Lecture-compréhension en français – 6AEP",
      unites: [
        { titre: "Semaine 1 · Mon quartier (plans de séance fournis par l'enseignant)", seances: ["fr6-s1", "fr6-s2", "fr6-s3", "fr6-s4", "fr6-s5", "fr6-s6"] },
        { titre: "Semaines 2 à 4 · contenus à fournir par l'enseignant", plan: ["Même organisation en 6 séances : vocabulaire ; acte de parole 1, point de langue 1, lecture de mots ; acte de parole 2, point de langue 2, lecture de phrases ; dialogue et lecture de texte (fluidité et compréhension) ; prise de parole et écriture ; révision et lecture offerte."] },
        { titre: "Semaine 5 · Révision et évaluation", plan: ["Séance 1 : activités de vocabulaire · évaluation CO", "Séance 2 : activités orales · évaluation CO/PO", "Séance 3 : activités de lecture · évaluation CO/PO/LF", "Séance 4 : activités d'écriture · évaluation CO/PO/LF"] }
      ],
      competences: [
        { id: "fr6-c1", titre: "Décoder les mots longs et irréguliers (lettres muettes, c/ç, g/ge, s/ss)", semaines: "S2",
          diag: { consigne: "Lis : extraordinaire, ils regardent, garçon, pigeon, poisson/poison, sculpteur, automne, monsieur.", attendu: "7 mots sur 8 corrects", critere: "A ≥ 7 · EC 4-6 · NA ≤ 3" },
          activites: [
            { titre: "Repérer la lettre piège", niveau: 1, description: "Entourer la lettre muette ou la lettre qui change de son avant de lire." },
            { titre: "Paires minimales", niveau: 2, description: "Lire et distinguer poisson/poison, cousin/coussin, et les employer dans une phrase." },
            { titre: "Liste chronométrée", niveau: 3, description: "Lire 20 mots irréguliers, se chronométrer deux fois." }
          ],
          eval: { items: ["Lire 10 mots irréguliers", "Lire 2 phrases avec « -ent » muet"], seuil: "9/10 et 2/2" } },
        { id: "fr6-c2", titre: "Lire par groupes de sens (ponctuation forte et faible)", semaines: "S3",
          diag: { consigne: "Lis ce texte de 120 mots (1 minute).", attendu: "≥ 90 MCLM, pauses adaptées", critere: "A ≥ 90 MCLM · EC 60-89 · NA < 60" },
          activites: [
            { titre: "Barres de sens", niveau: 1, description: "Le texte est découpé par l'enseignant (/), lecture en écho." },
            { titre: "Je découpe moi-même", niveau: 2, description: "L'élève place les barres de sens au crayon, puis lit ; comparaison en binôme." },
            { titre: "Lectures répétées", niveau: 3, description: "3 lectures chronométrées et grille d'autoévaluation." }
          ],
          eval: { items: ["MCLM sur texte inconnu", "Grille d'expressivité"], seuil: "≥ 90 MCLM et ≥ 3/4" } },
        { id: "fr6-c3", titre: "Lire un dialogue de façon expressive (intonation de ? ! …)", semaines: "S4-S5", seance: "fr6-s4",
          diag: { consigne: "Lis ce dialogue de 6 répliques.", attendu: "Voix distinctes, intonation montante à la question, exclamation, hésitation aux points de suspension", critere: "Grille : A ≥ 3/4 · EC 2 · NA ≤ 1" },
          activites: [
            { titre: "Écho exagéré", niveau: 1, description: "Imiter l'intonation de l'enseignant sur chaque type de phrase (question, exclamation, hésitation)." },
            { titre: "Lecture à trois voix", niveau: 2, description: "Narrateur / personnage 1 / personnage 2 en trio, rotation des rôles." },
            { titre: "Théâtre de lecteurs", niveau: 3, description: "Préparer en autonomie et présenter au groupe." }
          ],
          eval: { items: ["Lecture expressive d'un dialogue inconnu", "Expliquer le rôle de « … » et « ! »"], seuil: "≥ 3/4 et explication juste" } },
        { id: "fr6-c4", titre: "Faire des inférences en reliant des indices", semaines: "S5-S6", seance: "fr6-s4",
          diag: { consigne: "« Grand-père fronce les sourcils. Rien ne se passe. » Que ressent-il ? Quels mots te le disent ?", attendu: "Il est inquiet / ne comprend pas ; indices : fronce les sourcils, rien ne se passe", critere: "A sentiment + 2 indices · EC 1 indice · NA aucun" },
          activites: [
            { titre: "Indice + indice = je comprends", niveau: 1, description: "Tableau à trois colonnes : indice 1, indice 2, ce que je comprends ; complété ensemble." },
            { titre: "Questions « Pourquoi… ? Comment le sais-tu ? »", niveau: 2, description: "Réponse orale puis écrite avec citation." },
            { titre: "Inférences autonomes", niveau: 3, description: "3 questions d'inférence sur un texte nouveau." }
          ],
          eval: { items: ["2 questions d'inférence avec indices cités"], seuil: "2/2 justifiées" } },
        { id: "fr6-c5", titre: "Identifier l'idée principale d'un paragraphe et d'un texte", semaines: "S7-S8",
          diag: { consigne: "Choisis l'idée principale de chaque paragraphe (3 paragraphes).", attendu: "3 idées justes", critere: "A 3/3 · EC 2 · NA ≤ 1" },
          activites: [
            { titre: "Détail ou idée principale ?", niveau: 1, description: "Trier des phrases : détail / idée principale." },
            { titre: "Un titre par paragraphe", niveau: 2, description: "Donner un sous-titre à chaque paragraphe." },
            { titre: "Carte du texte", niveau: 3, description: "Construire seul la carte : idée principale au centre, 3 informations autour." }
          ],
          eval: { items: ["Idée principale de 2 paragraphes et du texte"], seuil: "3/3" } },
        { id: "fr6-c6", titre: "Reformuler et résumer un texte narratif ou documentaire", semaines: "S9-S10",
          diag: { consigne: "Résume le texte en 3 phrases.", attendu: "Situation de départ, problème, fin", critere: "A 3 éléments · EC 2 · NA ≤ 1" },
          activites: [
            { titre: "Schéma début-problème-fin", niveau: 1, description: "Compléter le schéma avec des étiquettes-phrases proposées." },
            { titre: "Résumé guidé", niveau: 2, description: "Écrire 3 phrases à partir des mots-clés soulignés." },
            { titre: "Résumé autonome", niveau: 3, description: "Résumer seul, puis comparer avec le texte." }
          ],
          eval: { items: ["Résumé en 3 phrases d'un texte nouveau"], seuil: "3 éléments présents" } },
        { id: "fr6-c7", titre: "Comprendre un mot inconnu grâce au contexte", semaines: "S11",
          diag: { consigne: "« Il fronce les sourcils, mécontent. » Que veut dire « mécontent » ? Comment l'as-tu trouvé ?", attendu: "pas content ; préfixe mé- + indice du contexte", critere: "A sens + stratégie · EC sens seul · NA" },
          activites: [
            { titre: "Stratégies affichées", niveau: 1, description: "Affiche : je relis la phrase, je cherche un mot de la même famille, je remplace par un synonyme." },
            { titre: "Mot mystère", niveau: 2, description: "Deviner le sens de 3 mots inconnus en binôme, vérifier au dictionnaire." },
            { titre: "Lecture autonome", niveau: 3, description: "Expliquer 3 mots d'un texte nouveau en indiquant la stratégie." }
          ],
          eval: { items: ["Sens de 3 mots en contexte + stratégie"], seuil: "3/3" } }
      ]
    },
    /* ============================ ARABE 5AEP ============================ */
    "5AEP-ar": {
      titre: "القراءة والفهم باللغة العربية – المستوى الخامس",
      vocalisation: "Textes entièrement vocalisés (تشكيل تام) ; réduction progressive aux fins de mots dans les lectures répétées.",
      competences: [
        { id: "ar5-c1", titre: "فك الترميز: الحركات القصيرة والمدود", titreFr: "Décoder : voyelles brèves et longues", semaines: "S2",
          diag: { consigne: "اقرأ الكلمات العشر: كَتَبَ، كاتِب، سُور، سَعِيد، نَامَ، فِيل، بَحْر، قَمَر، سُوق، بِلَاد.", attendu: "قراءة 8 كلمات من 10 بلا خطأ", critere: "A ≥ 8 · EC 5-7 · NA ≤ 4" },
          activites: [
            { titre: "بطاقات المقاطع: بَ – بَا – بُ – بُو – بِ – بِي", niveau: 1, description: "Lecture modèle, écho, puis lecture individuelle des syllabes et de mots construits." },
            { titre: "تصنيف الكلمات حسب المد", niveau: 2, description: "Classer des cartes-mots selon المد بالألف / بالواو / بالياء." },
            { titre: "جمل قصيرة مشكولة", niveau: 3, description: "Lire 4 phrases vocalisées, autocorrection avec le binôme." }
          ],
          eval: { items: ["قراءة 10 كلمات جديدة", "قراءة جملتين"], seuil: "8/10 و2/2" } },
        { id: "ar5-c2", titre: "الشدة والتنوين وأل الشمسية والقمرية", titreFr: "Chadda, tanwin, article solaire/lunaire", semaines: "S3", seance: "ar5-s1",
          diag: { consigne: "اقرأ: السُّوق، الْقَمَر، الدَّقِيق، كِتَابٌ، خُضَرًا، تَوَقَّفَ، الشَّمْس، فَرِحًا.", attendu: "7 كلمات من 8", critere: "A ≥ 7 · EC 4-6 · NA ≤ 3" },
          activites: [
            { titre: "أصفق مع الشدة", niveau: 1, description: "Taper deux fois dans les mains sur la lettre مشددة pendant la lecture modèle." },
            { titre: "عائلات الكلمات بالتنوين", niveau: 2, description: "Lire كِتَابٌ / كِتَابًا / كِتَابٍ et entendre le son « نْ »." },
            { titre: "أل الشمسية والقمرية", niveau: 3, description: "Classer 10 mots dans deux colonnes puis les lire seul." }
          ],
          eval: { items: ["قراءة 10 كلمات فيها شدة أو تنوين أو أل", "تصنيف 6 كلمات"], seuil: "9/10 و5/6" } },
        { id: "ar5-c3", titre: "القراءة المسترسلة في مجموعات معنى مع احترام علامات الترقيم", titreFr: "Lire par groupes de sens (fluidité)", semaines: "S4-S5", seance: "ar5-s1",
          diag: { consigne: "اقرأ النص (حوالي 70 كلمة) لمدة دقيقة.", attendu: "≥ 55 كلمة صحيحة في الدقيقة، وقف عند النقطة والفاصلة", critere: "A ≥ 55 · EC 35-54 · NA < 35" },
          activites: [
            { titre: "القراءة بالصدى", niveau: 1, description: "L'enseignant lit un groupe de sens (/), le groupe répète." },
            { titre: "القراءة الثنائية", niveau: 2, description: "Lecture alternée en binôme, l'un lit, l'autre suit du doigt." },
            { titre: "القراءة المتكررة مع التوقيت", niveau: 3, description: "Trois lectures chronométrées, noter الكلمات الصحيحة والأخطاء." }
          ],
          eval: { items: ["قراءة نص جديد: عدد الكلمات الصحيحة في الدقيقة", "شبكة القراءة المعبرة"], seuil: "≥ 55 و ≥ 3/4" } },
        { id: "ar5-c4", titre: "تحديد معلومة صريحة وتبريرها بالعودة إلى النص", titreFr: "Repérer une information explicite et la justifier", semaines: "S5-S6", seance: "ar5-s1",
          diag: { consigne: "بعد قراءة نص قصير: 3 أسئلة (من؟ متى؟ أين؟) مع الإشارة إلى الجملة.", attendu: "3 أجوبة صحيحة مبررة", critere: "A 3/3 · EC 2 · NA ≤ 1" },
          activites: [
            { titre: "كلمة السؤال", niveau: 1, description: "Souligner أداة الاستفهام, chercher le mot-réponse dans le texte." },
            { titre: "البحث عن الدليل", niveau: 2, description: "Réponse + numéro de la ligne." },
            { titre: "أسئلة كتابية", niveau: 3, description: "4 questions écrites, réponse en phrase complète." }
          ],
          eval: { items: ["3 أسئلة صريحة على نص جديد مع التبرير"], seuil: "3/3" } },
        { id: "ar5-c5", titre: "ربط القرائن: الضمائر والسبب والنتيجة", titreFr: "Relier des indices (pronoms, cause)", semaines: "S7-S8",
          diag: { consigne: "«اِشْتَرَى الْأَبُ كِيسًا، وَحَمَلَهُ سَعِيدٌ.» على من يعود الضمير في «حَمَلَهُ»؟", attendu: "على الكيس", critere: "A 2/2 · EC 1 · NA 0" },
          activites: [
            { titre: "أسهم الضمائر", niveau: 1, description: "Relier chaque ضمير à son référent sur le texte projeté." },
            { titre: "لماذا…؟ لأن…", niveau: 2, description: "Compléter des phrases de cause avec deux indices du texte." },
            { titre: "محقق النص", niveau: 3, description: "Deux questions « لماذا » en autonomie, avec citation." }
          ],
          eval: { items: ["3 ضمائر وسؤال سببي"], seuil: "3/3 وجواب مبرر" } },
        { id: "ar5-c6", titre: "تحديد الفكرة الرئيسية وإعادة الصياغة", titreFr: "Idée principale et reformulation", semaines: "S9-S10",
          diag: { consigne: "اختر أنسب عنوان من ثلاثة، ثم احكِ النص بجملتين.", attendu: "عنوان صحيح وإعادة صياغة سليمة", critere: "A 2/2 · EC 1 · NA 0" },
          activites: [
            { titre: "اختيار العنوان", niveau: 1, description: "Trois titres (détail / trop large / juste), expliquer le choix." },
            { titre: "أولًا… ثم… وأخيرًا…", niveau: 2, description: "Résumé à trous avec les connecteurs." },
            { titre: "أحكي لزميلي", niveau: 3, description: "Reformulation orale, le binôme vérifie avec le texte." }
          ],
          eval: { items: ["الفكرة الرئيسية", "إعادة الصياغة بجملتين أو ثلاث"], seuil: "2/2" } },
        { id: "ar5-c7", titre: "القراءة المعبرة: التعجب والاستفهام", titreFr: "Lecture expressive : exclamation et question", semaines: "S11",
          diag: { consigne: "اقرأ: «مَا أَجْمَلَ هَذِهِ الْأَوَانِيَ!» «هَلْ ذَهَبْتَ إِلَى السُّوقِ؟»", attendu: "تنغيم مناسب لكل جملة", critere: "A 2/2 · EC 1 · NA 0" },
          activites: [
            { titre: "التنغيم بالصدى", niveau: 1, description: "Imiter l'intonation de l'enseignant." },
            { titre: "حوار ثنائي", niveau: 2, description: "Lire un court dialogue à deux voix." },
            { titre: "مسرح القراء", niveau: 3, description: "Présenter un dialogue au groupe." }
          ],
          eval: { items: ["قراءة معبرة لحوار قصير"], seuil: "≥ 3/4" } }
      ]
    },
    /* ============================ ARABE 6AEP ============================ */
    "6AEP-ar": {
      titre: "القراءة والفهم باللغة العربية – المستوى السادس",
      vocalisation: "Textes partiellement vocalisés (تشكيل جزئي : mots ambigus et fins de mots utiles), avec une version entièrement vocalisée en aide, retirée au fil des lectures.",
      competences: [
        { id: "ar6-c1", titre: "قراءة كلمات غير مشكولة كليًا بالاعتماد على السياق", titreFr: "Lire des mots peu vocalisés grâce au contexte", semaines: "S2",
          diag: { consigne: "اقرأ الجمل الثلاث غير المشكولة.", attendu: "قراءة سليمة لـ 90 % من الكلمات", critere: "A ≥ 90 % · EC 70-89 % · NA < 70 %" },
          activites: [
            { titre: "من المشكول إلى غير المشكول", niveau: 1, description: "Lire la phrase vocalisée, puis la même sans voyelles." },
            { titre: "السياق يساعدني", niveau: 2, description: "Choisir la bonne lecture d'un mot (عَلِمَ / عَلَّمَ / عِلْم) selon la phrase." },
            { titre: "قراءة مستقلة", niveau: 3, description: "Lire un paragraphe peu vocalisé, vérifier avec la version vocalisée." }
          ],
          eval: { items: ["قراءة فقرة جزئية التشكيل"], seuil: "≥ 90 %" } },
        { id: "ar6-c2", titre: "الوقف ومجموعات المعنى وعلامات الترقيم", titreFr: "Pauses, groupes de sens, ponctuation", semaines: "S3",
          diag: { consigne: "اقرأ النص (حوالي 100 كلمة) لمدة دقيقة.", attendu: "≥ 75 كلمة صحيحة في الدقيقة", critere: "A ≥ 75 · EC 50-74 · NA < 50" },
          activites: [
            { titre: "علامات الوقف", niveau: 1, description: "Lecture en écho avec / (pause courte) et // (pause longue)." },
            { titre: "أقطّع النص بنفسي", niveau: 2, description: "Placer les barres de sens au crayon, comparer en binôme." },
            { titre: "القراءة المتكررة", niveau: 3, description: "Trois lectures chronométrées et autoévaluation." }
          ],
          eval: { items: ["عدد الكلمات الصحيحة في الدقيقة", "شبكة القراءة المعبرة"], seuil: "≥ 75 و ≥ 3/4" } },
        { id: "ar6-c3", titre: "التنغيم: الاستفهام والتعجب والنداء والأمر", titreFr: "Intonation : question, exclamation, appel, ordre", semaines: "S4-S5", seance: "ar6-s1",
          diag: { consigne: "اقرأ حوارًا من أربع جمل (استفهام، تعجب، أمر، نداء).", attendu: "تنغيم مناسب لكل نوع", critere: "A 4/4 · EC 2-3 · NA ≤ 1" },
          activites: [
            { titre: "التنغيم بالصدى", niveau: 1, description: "Imiter l'enseignant sur chaque type de phrase, geste de la main (montant / descendant)." },
            { titre: "القراءة بالأدوار", niveau: 2, description: "Narrateur et personnages en trio." },
            { titre: "مسرح القراء", niveau: 3, description: "Préparer et présenter un dialogue." }
          ],
          eval: { items: ["قراءة معبرة لحوار جديد", "تحديد نوع 4 جمل"], seuil: "≥ 3/4" } },
        { id: "ar6-c4", titre: "الاستنتاج بربط القرائن", titreFr: "Inférer en reliant des indices", semaines: "S5-S6", seance: "ar6-s1",
          diag: { consigne: "«أَجَابَتْ بِخَجَلٍ: لَا أَعْرِفُ مِنْ أَيْنَ أَبْدَأُ.» كيف تشعر الشخصية؟ ما القرينة؟", attendu: "مترددة/خجولة، القرينة: بخجل، لا أعرف من أين أبدأ", critere: "A شعور + قرينتان · EC قرينة · NA" },
          activites: [
            { titre: "قرينة + قرينة = أفهم", niveau: 1, description: "Tableau à trois colonnes rempli ensemble." },
            { titre: "لماذا؟ كيف عرفت؟", niveau: 2, description: "Réponse orale puis écrite avec citation." },
            { titre: "استنتاجات مستقلة", niveau: 3, description: "3 questions d'inférence sur un texte nouveau." }
          ],
          eval: { items: ["سؤالا استنتاج مع القرائن"], seuil: "2/2" } },
        { id: "ar6-c5", titre: "الفكرة الرئيسية لفقرة ولنص", titreFr: "Idée principale d'un paragraphe et d'un texte", semaines: "S7-S8",
          diag: { consigne: "حدد الفكرة الرئيسية لكل فقرة من ثلاث فقرات.", attendu: "3 أفكار صحيحة", critere: "A 3/3 · EC 2 · NA ≤ 1" },
          activites: [
            { titre: "تفصيل أم فكرة رئيسية؟", niveau: 1, description: "Trier des phrases." },
            { titre: "عنوان لكل فقرة", niveau: 2, description: "Donner un sous-titre à chaque paragraphe." },
            { titre: "خريطة النص", niveau: 3, description: "Carte mentale du texte en autonomie." }
          ],
          eval: { items: ["الفكرة الرئيسية لفقرتين وللنص"], seuil: "3/3" } },
        { id: "ar6-c6", titre: "التلخيص وإعادة الصياغة", titreFr: "Résumer et reformuler", semaines: "S9-S10",
          diag: { consigne: "لخّص النص في ثلاث جمل.", attendu: "البداية، المشكلة أو الحدث، النهاية", critere: "A 3 · EC 2 · NA ≤ 1" },
          activites: [
            { titre: "خطاطة البداية – الحدث – النهاية", niveau: 1, description: "Compléter avec des étiquettes-phrases." },
            { titre: "تلخيص موجه", niveau: 2, description: "Écrire 3 phrases à partir des mots-clés." },
            { titre: "تلخيص مستقل", niveau: 3, description: "Résumer seul puis comparer avec le texte." }
          ],
          eval: { items: ["تلخيص نص جديد في ثلاث جمل"], seuil: "3 عناصر" } },
        { id: "ar6-c7", titre: "فهم معنى كلمة من السياق", titreFr: "Sens d'un mot en contexte", semaines: "S11",
          diag: { consigne: "«وَيُمْكِنُكِ أَنْ تَسْتَعِيرِيهِ أُسْبُوعًا» ما معنى «تستعيريه»؟ كيف عرفت؟", attendu: "تأخذينه مؤقتًا ثم ترجعينه + قرينة «أسبوعًا»", critere: "A معنى + استراتيجية · EC معنى · NA" },
          activites: [
            { titre: "استراتيجيات معلقة", niveau: 1, description: "أعيد قراءة الجملة، أبحث عن كلمة من العائلة نفسها، أعوض بمرادف." },
            { titre: "الكلمة اللغز", niveau: 2, description: "Deviner en binôme, vérifier au dictionnaire." },
            { titre: "شرح مستقل", niveau: 3, description: "Expliquer 3 mots d'un texte nouveau." }
          ],
          eval: { items: ["معنى 3 كلمات مع الاستراتيجية"], seuil: "3/3" } }
      ]
    },
    /* ============================ MATHS 5AEP ============================ */
    "5AEP-ma": {
      titre: "Mathématiques – 5AEP",
      competences: [
        { id: "ma5-c1", titre: "Lire, écrire et décomposer les grands nombres (tableau de numération)", semaines: "S2",
          diag: { consigne: "Écris en chiffres : trois millions deux cent mille quarante. Donne le chiffre des dizaines de mille de 4 625 310.", attendu: "3 200 040 ; 2", critere: "A 2/2 · EC 1 · NA 0" },
          activites: [
            { titre: "Tableau de numération et étiquettes", niveau: 1, description: "Placer les chiffres dans le tableau (classes des millions, mille, unités), lire classe par classe." },
            { titre: "Dictée de nombres avec zéros", niveau: 2, description: "Écrire des nombres comportant des zéros intercalés, vérifier au tableau." },
            { titre: "Décompositions", niveau: 3, description: "Décomposer en (a × 1 000 000) + (b × 1 000) + c." }
          ],
          eval: { items: ["Écrire 3 nombres dictés", "Valeur d'un chiffre dans 2 nombres"], seuil: "4/5" } },
        { id: "ma5-c2", titre: "Additionner et soustraire en colonnes (avec retenues)", semaines: "S3",
          diag: { consigne: "Calcule : 45 307 + 8 958 ; 60 004 − 2 517.", attendu: "54 265 ; 57 487", critere: "A 2/2 · EC 1 · NA 0" },
          activites: [
            { titre: "Matériel de numération (barres, plaques)", niveau: 1, description: "Échanger 10 unités contre 1 dizaine pour comprendre la retenue." },
            { titre: "Calcul posé guidé", niveau: 2, description: "Grille avec colonnes colorées et case de retenue." },
            { titre: "Calcul autonome et vérification", niveau: 3, description: "Vérifier la soustraction par une addition." }
          ],
          eval: { items: ["2 additions et 2 soustractions posées"], seuil: "3/4" } },
        { id: "ma5-c3", titre: "Multiplier par un nombre à deux chiffres", semaines: "S4",
          diag: { consigne: "Calcule : 326 × 24.", attendu: "7 824", critere: "A juste · EC erreur de table · NA procédure absente" },
          activites: [
            { titre: "Multiplication en grille", niveau: 1, description: "Décomposer 24 = 20 + 4 dans une grille rectangulaire." },
            { titre: "Calcul posé guidé", niveau: 2, description: "Ligne des unités, ligne des dizaines (décalage marqué par un 0)." },
            { titre: "Problèmes de multiplication", niveau: 3, description: "2 problèmes à résoudre seul." }
          ],
          eval: { items: ["2 multiplications posées", "1 problème"], seuil: "2/3" } },
        { id: "ma5-c4", titre: "Comprendre et effectuer une division (partage, groupement)", semaines: "S5",
          diag: { consigne: "On partage 156 billes entre 6 enfants. Combien chacun ? Calcule 947 ÷ 4 (quotient et reste).", attendu: "26 ; q = 236, r = 3", critere: "A 2/2 · EC 1 · NA 0" },
          activites: [
            { titre: "Partage avec matériel", niveau: 1, description: "Partager réellement des jetons, noter quotient et reste." },
            { titre: "Division posée guidée", niveau: 2, description: "Combien de fois ? Je multiplie, je soustrais, j'abaisse." },
            { titre: "Vérification a = b × q + r", niveau: 3, description: "Calculer puis vérifier seul." }
          ],
          eval: { items: ["2 divisions", "1 problème de partage"], seuil: "2/3" } },
        { id: "ma5-c5", titre: "Représenter et comparer des fractions (même dénominateur, par rapport à 1)", semaines: "S6-S7", seance: "ma5-s1",
          diag: { consigne: "Colorie 3/8 d'une bande. Compare 2/5 et 4/5. 5/4 est-il plus petit ou plus grand que 1 ?", attendu: "3 parts sur 8 coloriées ; 2/5 < 4/5 ; 5/4 > 1", critere: "A 3/3 · EC 2 · NA ≤ 1" },
          activites: [
            { titre: "Bandes de fractions pliées", niveau: 1, description: "Plier une bande en 4 puis 8 parts égales, colorier, nommer la fraction." },
            { titre: "Comparer avec la droite graduée", niveau: 2, description: "Placer des fractions de même dénominateur sur une droite 0-2." },
            { titre: "Comparer par l'écriture", niveau: 3, description: "Comparer et ranger sans dessin, en énonçant la règle." }
          ],
          eval: { items: ["Comparer 4 paires", "Situer 3 fractions par rapport à 1", "1 problème"], seuil: "7/8" } },
        { id: "ma5-c6", titre: "Lire, écrire et comparer des nombres décimaux", semaines: "S8-S9",
          diag: { consigne: "Compare 3,5 et 3,45. Écris 27/10 sous forme décimale.", attendu: "3,5 > 3,45 ; 2,7", critere: "A 2/2 · EC 1 · NA 0" },
          activites: [
            { titre: "Tableau unités-dixièmes-centièmes", niveau: 1, description: "Placer les nombres, compléter par des 0 pour comparer chiffre à chiffre." },
            { titre: "Droite graduée en dixièmes", niveau: 2, description: "Placer et encadrer des décimaux." },
            { titre: "Ranger seul", niveau: 3, description: "Ranger 5 décimaux, justifier." }
          ],
          eval: { items: ["Comparer 4 paires", "Fraction décimale → écriture à virgule"], seuil: "5/6" } },
        { id: "ma5-c7", titre: "Résoudre des problèmes en choisissant l'opération", semaines: "S10",
          diag: { consigne: "Problème à 2 étapes (achat et monnaie rendue).", attendu: "Bonne démarche et bon résultat", critere: "A démarche + résultat · EC démarche · NA" },
          activites: [
            { titre: "Schéma en barres", niveau: 1, description: "Représenter le tout et les parties avant de calculer." },
            { titre: "Questions intermédiaires", niveau: 2, description: "Découper le problème en 2 questions." },
            { titre: "Problèmes autonomes", niveau: 3, description: "3 problèmes avec phrase-réponse." }
          ],
          eval: { items: ["2 problèmes à étapes"], seuil: "2/2" } },
        { id: "ma5-c8", titre: "Mesurer des longueurs, convertir et calculer un périmètre", semaines: "S11",
          diag: { consigne: "Convertis 3 km 250 m en m. Périmètre d'un rectangle de 12 m sur 7 m ?", attendu: "3 250 m ; 38 m", critere: "A 2/2 · EC 1 · NA 0" },
          activites: [
            { titre: "Tableau de conversion", niveau: 1, description: "km hm dam m dm cm mm avec un chiffre par colonne." },
            { titre: "Tour de la figure", niveau: 2, description: "Mesurer et additionner les côtés de figures réelles." },
            { titre: "Formule du périmètre", niveau: 3, description: "P = (L + l) × 2, problèmes." }
          ],
          eval: { items: ["3 conversions", "1 périmètre"], seuil: "3/4" } }
      ]
    },
    /* ============================ MATHS 6AEP ============================ */
    "6AEP-ma": {
      titre: "Mathématiques – 6AEP",
      competences: [
        { id: "ma6-c1", titre: "Comparer, ranger, additionner et soustraire des nombres décimaux", semaines: "S2",
          diag: { consigne: "Range : 2,08 ; 2,8 ; 2,075. Calcule 12,5 − 3,78.", attendu: "2,075 < 2,08 < 2,8 ; 8,72", critere: "A 2/2 · EC 1 · NA 0" },
          activites: [
            { titre: "Tableau de numération décimale", niveau: 1, description: "Aligner les virgules, compléter avec des zéros." },
            { titre: "Calcul posé guidé", niveau: 2, description: "Virgules alignées, zéros ajoutés." },
            { titre: "Problèmes de monnaie", niveau: 3, description: "Calculs de prix en DH et centimes." }
          ],
          eval: { items: ["Ranger 4 décimaux", "2 calculs posés"], seuil: "3/3" } },
        { id: "ma6-c2", titre: "Multiplier et diviser un décimal par 10, 100, 1 000 et par un entier", semaines: "S3-S4",
          diag: { consigne: "Calcule : 3,25 × 100 ; 47 ÷ 10 ; 4,6 × 3.", attendu: "325 ; 4,7 ; 13,8", critere: "A 3/3 · EC 2 · NA ≤ 1" },
          activites: [
            { titre: "Glissement des chiffres dans le tableau", niveau: 1, description: "Les chiffres glissent de 1, 2, 3 colonnes (la virgule ne « saute » pas)." },
            { titre: "Calcul posé guidé", niveau: 2, description: "Multiplier comme des entiers puis placer la virgule." },
            { titre: "Problèmes", niveau: 3, description: "Prix de 3 objets à 4,60 DH, etc." }
          ],
          eval: { items: ["4 calculs", "1 problème"], seuil: "4/5" } },
        { id: "ma6-c3", titre: "Fractions équivalentes, simplification et opérations simples", semaines: "S5",
          diag: { consigne: "Simplifie 12/18. Calcule 2/5 + 1/5 et 3/4 de 20.", attendu: "2/3 ; 3/5 ; 15", critere: "A 3/3 · EC 2 · NA ≤ 1" },
          activites: [
            { titre: "Bandes superposées", niveau: 1, description: "Montrer que 1/2 = 2/4 = 4/8 par superposition." },
            { titre: "Diviser numérateur et dénominateur", niveau: 2, description: "Simplifier avec les tables." },
            { titre: "Fraction d'une quantité", niveau: 3, description: "Problèmes : 3/4 de 20 = (20 ÷ 4) × 3." }
          ],
          eval: { items: ["2 simplifications", "2 calculs"], seuil: "3/4" } },
        { id: "ma6-c4", titre: "Reconnaître et utiliser une situation de proportionnalité", semaines: "S6-S7",
          diag: { consigne: "3 cahiers coûtent 18 DH. Combien coûtent 7 cahiers ?", attendu: "42 DH (6 DH le cahier)", critere: "A juste + démarche · EC démarche · NA" },
          activites: [
            { titre: "Tableau de proportionnalité", niveau: 1, description: "Compléter avec le coefficient (×6) et les flèches." },
            { titre: "Passage à l'unité", niveau: 2, description: "Combien pour 1 ? puis pour n." },
            { titre: "Proportionnel ou pas ?", niveau: 3, description: "Trier des situations et justifier." }
          ],
          eval: { items: ["2 problèmes", "1 tableau à compléter"], seuil: "3/3" } },
        { id: "ma6-c5", titre: "Calculer un pourcentage d'une quantité", semaines: "S8-S9", seance: "ma6-s1",
          diag: { consigne: "Calcule 10 % de 350, 50 % de 84, 25 % de 120.", attendu: "35 ; 42 ; 30", critere: "A 3/3 · EC 2 · NA ≤ 1" },
          activites: [
            { titre: "Grille de 100 cases", niveau: 1, description: "Colorier p cases sur 100 ; relier p % à p/100." },
            { titre: "Pourcentages repères", niveau: 2, description: "50 % = moitié, 25 % = quart, 10 % = ÷ 10, puis composer (30 % = 3 × 10 %)." },
            { titre: "Problèmes de réduction et de répartition", niveau: 3, description: "Calculer la réduction puis le nouveau prix." }
          ],
          eval: { items: ["4 calculs de pourcentage", "1 problème de réduction"], seuil: "4/5" } },
        { id: "ma6-c6", titre: "Calculer des aires et convertir les unités d'aire", semaines: "S10",
          diag: { consigne: "Aire d'un rectangle de 8 m sur 5 m ? Convertis 3 m² en dm².", attendu: "40 m² ; 300 dm²", critere: "A 2/2 · EC 1 · NA 0" },
          activites: [
            { titre: "Pavage en carreaux", niveau: 1, description: "Compter les carrés-unités puis passer à L × l." },
            { titre: "Tableau de conversion à 2 chiffres par colonne", niveau: 2, description: "m² | dm² | cm²." },
            { titre: "Périmètre ou aire ?", niveau: 3, description: "Choisir la bonne grandeur dans des problèmes." }
          ],
          eval: { items: ["2 aires", "2 conversions"], seuil: "3/4" } },
        { id: "ma6-c7", titre: "Résoudre des problèmes à étapes (vitesse moyenne, échelle)", semaines: "S11",
          diag: { consigne: "Un car parcourt 180 km en 3 h. Vitesse moyenne ? Sur une carte au 1/100 000, 4 cm représentent combien de km ?", attendu: "60 km/h ; 4 km", critere: "A 2/2 · EC 1 · NA 0" },
          activites: [
            { titre: "Tableau distance-durée", niveau: 1, description: "Proportionnalité : 180 km → 3 h ; ? → 1 h." },
            { titre: "Échelle par tableau", niveau: 2, description: "1 cm → 100 000 cm = 1 km." },
            { titre: "Problèmes autonomes", niveau: 3, description: "2 problèmes à étapes." }
          ],
          eval: { items: ["1 problème de vitesse", "1 problème d'échelle"], seuil: "2/2" } }
      ]
    }
  }
};
if (typeof module !== "undefined") module.exports = SOUTIEN_REFERENTIEL;
