/* Séances pilotes (fiches enseignant + supports de projection + exercices corrigés).
 * Une même source sert à l'application (fiche, projection, impression)
 * et aux générateurs PowerPoint / Word (outils/).
 *
 * Blocs de diapositive (champ "blocs") :
 *   {t:"p", v:"texte"}                     paragraphe
 *   {t:"liste", v:["…","…"]}               liste
 *   {t:"cartes", v:["mot","mot"]}          cartes de mots
 *   {t:"texte", v:"… / … //"}              texte de lecture découpé en groupes de sens (/)
 *   {t:"bandes", v:[{n:3,d:8}]}            bandes de fractions
 *   {t:"droite", v:{d:8, max:2, points:[{n:3,d:8}]}}  droite graduée en fractions
 *   {t:"grille", v:{cases:25}}             grille de 100 cases dont "cases" coloriées
 *   {t:"tableau", v:{entetes:[…], lignes:[[…]]}}
 * Chaque diapositive peut avoir "aide" et "correction", révélées à la demande.
 */
var SOUTIEN_SEANCES = [
  /* =========================================================================
   * MATHS 6AEP — Calculer un pourcentage d'une quantité
   * ========================================================================= */
  {
    id: "ma6-s1", pilote: true,
    niveau: "6AEP",
    discipline: "ma",
    langue: "fr",
    dir: "ltr",
    titre: "Calculer un pourcentage d'une quantité",
    competenceId: "ma6-c5",
    competence: "Résoudre des problèmes de proportionnalité : calculer un pourcentage d'une quantité.",
    objectif: "À la fin de la séance, l'élève calcule seul 10 %, 25 %, 50 % et un pourcentage quelconque d'une quantité, et répond à un problème de réduction en écrivant la démarche (au moins 4 calculs justes sur 5).",
    prerequis: [
      "Diviser un nombre entier par 10, 100, 2 et 4.",
      "Multiplier un nombre entier par un nombre à un chiffre.",
      "Compléter un tableau de proportionnalité simple."
    ],
    duree: 60,
    materiel: [
      "Grilles de 100 cases (1 par élève) et crayons de couleur",
      "Diaporama projeté (ou tableau noir)",
      "Fiche d'exercices et corrigé",
      "Ardoises"
    ],
    alignement: {
      statut: "verifie",
      refs: ["cnee2022", "dalil-riyada-2025"],
      note: "Le cadre de référence CNEE 2022 (6e année) place le pourcentage dans les problèmes de proportionnalité (domaine « nombres et calcul »). Formulation et ordre des étapes à confronter au manuel en usage dans l'école."
    },
    notion: {
      definition: "Un pourcentage est une proportion exprimée sur 100 : p % d'une quantité, c'est p parts quand la quantité est partagée en 100 parts égales.",
      vocabulaire: [
        { fr: "pourcentage", ar: "النسبة المئوية" },
        { fr: "pour cent (%)", ar: "في المئة (%)" },
        { fr: "quantité de départ (le tout = 100 %)", ar: "الكمية الأصلية (الكل = 100 %)" },
        { fr: "réduction / remise", ar: "تخفيض" },
        { fr: "proportionnalité", ar: "التناسبية" }
      ],
      representations: [
        "Grille de 100 cases : 25 % = 25 cases coloriées sur 100.",
        "Tableau de proportionnalité : 100 → quantité ; p → ?",
        "Bande de 0 % à 100 % placée sous une bande de 0 à la quantité."
      ],
      procedure: [
        "Je repère la quantité de départ : c'est le tout, 100 %.",
        "Je calcule 1 % (÷ 100) ou un pourcentage repère : 10 % (÷ 10), 50 % (÷ 2), 25 % (÷ 4).",
        "Je compose si besoin : 30 % = 3 × 10 % ; 15 % = 10 % + 5 %.",
        "Ou bien : p % de Q = Q × p ÷ 100.",
        "J'écris la phrase-réponse avec l'unité."
      ],
      conditions: [
        "La quantité de départ (le tout) doit être clairement identifiée : le pourcentage se calcule toujours « de » quelque chose.",
        "La situation est proportionnelle : si la quantité double, la part double aussi.",
        "Le résultat a la même unité que la quantité de départ (DH, élèves, kg…), pas l'unité « % »."
      ]
    },
    regles: [
      "Pourcentage veut dire « sur 100 ». 25 % c'est 25 sur 100.",
      "50 %, c'est la moitié. 25 %, c'est le quart. 10 %, c'est diviser par 10.",
      "Pour un pourcentage difficile, je le fabrique avec des pourcentages faciles."
    ],
    exempleResolu: {
      enonce: "Un pantalon coûte 240 DH. Le magasin fait une réduction de 25 %. Quel est le montant de la réduction ? Quel est le nouveau prix ?",
      etapes: [
        "Je cherche le tout : le prix de départ, 240 DH, c'est 100 %.",
        "25 %, c'est le quart (car 100 ÷ 4 = 25). Je divise par 4 : 240 ÷ 4 = 60. La réduction est de 60 DH.",
        "Je vérifie avec la règle : 240 × 25 ÷ 100 = 6 000 ÷ 100 = 60. ✔",
        "La question demande aussi le nouveau prix : 240 − 60 = 180.",
        "Phrase-réponse : la réduction est de 60 DH ; le nouveau prix est 180 DH."
      ],
      commentaire: "Je dis à voix haute : « Je ne retire pas 25 DH : 25 % n'est pas un montant en dirhams, c'est 25 parts sur 100. »"
    },
    etapes: [
      {
        phase: "Présentation de l'objectif et rappel des prérequis",
        duree: 5,
        enseignant: [
          "Annoncer : « Aujourd'hui, vous allez apprendre à calculer un pourcentage d'une quantité, comme une réduction dans un magasin. »",
          "Calcul mental sur ardoise (prérequis) : 350 ÷ 10 ; 84 ÷ 2 ; 120 ÷ 4."
        ],
        consignes: ["Écrivez le résultat sur l'ardoise. Levez l'ardoise à mon signal."],
        reponses: ["35 ; 42 ; 30"],
        aides: [{ moment: "Si un élève échoue sur ÷ 4", aide: "Diviser par 4, c'est diviser par 2 puis encore par 2 : 120 → 60 → 30." }]
      },
      {
        phase: "Modelage (l'enseignant montre et verbalise)",
        duree: 12,
        enseignant: [
          "Projeter la grille de 100 cases. Colorier 25 cases en pensant à voix haute : « La grille, c'est le tout : 100 cases, 100 %. J'en colorie 25 : c'est 25 sur 100, 25 %. Je vois que c'est un quart de la grille. »",
          "Montrer 50 % (la moitié) et 10 % (une colonne).",
          "Résoudre l'exemple du pantalon (240 DH, −25 %) en verbalisant chaque étape et en écrivant la phrase-réponse.",
          "Afficher les trois règles (affiche « Pourcentages repères »)."
        ],
        consignes: ["Regardez et écoutez : je vous montre comment je pense. Vous n'écrivez pas encore."],
        reponses: ["Réduction : 60 DH ; nouveau prix : 180 DH."],
        aides: []
      },
      {
        phase: "Pratique guidée",
        duree: 15,
        enseignant: [
          "Faire les exercices guidés 1 à 3 ensemble : un élève dit l'étape, la classe valide, puis tous écrivent.",
          "Questionner : « Quel est le tout ? Quel pourcentage repère utiliser ? »",
          "Vérifier les ardoises à chaque calcul ; reprendre immédiatement les erreurs."
        ],
        consignes: [
          "Calcule 10 % de 350 DH.",
          "Calcule 50 % de 84 élèves.",
          "Calcule 20 % de 150 kg. Aide-toi de 10 %."
        ],
        reponses: ["35 DH", "42 élèves", "10 % = 15 kg donc 20 % = 30 kg"],
        aides: [
          { moment: "L'élève ne sait pas par où commencer", aide: "Grille de 100 cases + question « Quel est le tout ? »" },
          { moment: "L'élève a trouvé 10 % mais bloque sur 20 %", aide: "« 20 %, c'est combien de fois 10 % ? »" }
        ],
        retrait: "Après l'exercice 2, la grille n'est plus projetée ; seule l'affiche des repères reste visible."
      },
      {
        phase: "Pratique autonome",
        duree: 18,
        enseignant: [
          "Distribuer la fiche : exercices autonomes 4 à 7 puis problème de réinvestissement.",
          "Circuler ; aider d'abord les élèves repérés au diagnostic (NA) avec l'aide ciblée correspondant à leur erreur.",
          "Les élèves rapides font le défi (15 % de 80)."
        ],
        consignes: [
          "Fais les calculs 4 à 7 seul. Écris la démarche.",
          "Lis le problème de l'école, souligne la quantité de départ, réponds par une phrase."
        ],
        reponses: ["25 % de 120 = 30", "30 % de 200 = 60", "75 % de 40 = 30", "15 % de 80 = 12", "162 filles ; 198 garçons"],
        aides: [
          { moment: "Erreur « 120 − 25 »", aide: "Carte-aide 1 : « 25 % n'est pas 25 DH. Colorie 25 cases sur 100 : quelle part de la grille ? »" },
          { moment: "Erreur « 120 ÷ 25 »", aide: "Carte-aide 2 : tableau 100 → 120 ; 25 → ? (÷ 4 des deux côtés)." }
        ],
        retrait: "Les cartes-aides sont données à la demande et reprises dès que l'élève réussit deux calculs seul."
      },
      {
        phase: "Vérification rapide des acquis (ticket de sortie)",
        duree: 10,
        enseignant: [
          "Ticket de sortie individuel, sans aide : 3 questions.",
          "Corriger collectivement en projetant la correction, puis noter chaque élève dans le suivi (A / EC / NA).",
          "Annoncer la suite : reprise en petit groupe pour les élèves en NA."
        ],
        consignes: ["Réponds seul aux 3 questions du ticket. Tu as 6 minutes."],
        reponses: ["10 % de 90 = 9", "50 % de 64 = 32", "Un jeu à 160 DH avec 25 % de réduction coûte 120 DH"],
        aides: []
      }
    ],
    exercices: [
      { id: "g1", type: "guidé", consigne: "Calcule 10 % de 350 DH.", r: "35 DH", explication: "10 %, c'est diviser par 10 : 350 ÷ 10 = 35." },
      { id: "g2", type: "guidé", consigne: "Calcule 50 % de 84 élèves.", r: "42 élèves", explication: "50 %, c'est la moitié : 84 ÷ 2 = 42." },
      { id: "g3", type: "guidé", consigne: "Calcule 20 % de 150 kg.", r: "30 kg", explication: "10 % de 150 = 15 ; 20 % = 2 × 10 % = 2 × 15 = 30." },
      { id: "a4", type: "autonome", consigne: "Calcule 25 % de 120 DH.", r: "30 DH", explication: "25 %, c'est le quart : 120 ÷ 4 = 30." },
      { id: "a5", type: "autonome", consigne: "Calcule 30 % de 200 m.", r: "60 m", explication: "10 % = 20 ; 30 % = 3 × 20 = 60. Ou 200 × 30 ÷ 100 = 60." },
      { id: "a6", type: "autonome", consigne: "Calcule 75 % de 40 billes.", r: "30 billes", explication: "25 % = 40 ÷ 4 = 10 ; 75 % = 3 × 10 = 30." },
      { id: "a7", type: "autonome", consigne: "Défi : calcule 15 % de 80 DH.", r: "12 DH", explication: "10 % = 8 ; 5 % = la moitié de 10 % = 4 ; 15 % = 8 + 4 = 12." },
      { id: "r1", type: "réinvestissement", consigne: "Une école compte 360 élèves. 45 % sont des filles. Combien y a-t-il de filles ? Combien de garçons ?", r: "162 filles et 198 garçons", explication: "Le tout = 360 élèves. 10 % = 36 ; 40 % = 4 × 36 = 144 ; 5 % = 18 ; 45 % = 144 + 18 = 162 filles. Garçons : 360 − 162 = 198 (ou 55 % de 360)." }
    ],
    erreurs: [
      { erreur: "Soustraire le pourcentage : 240 − 25 = 215 DH.", cause: "L'élève prend 25 % pour 25 DH.", aide: "Grille de 100 cases : 25 % = 25 cases sur 100 = un quart de la grille, donc un quart du prix." },
      { erreur: "Diviser par le pourcentage : 120 ÷ 25.", cause: "Confusion entre « 25 sur 100 » et « diviser par 25 ».", aide: "Tableau de proportionnalité 100 → 120 ; 25 → ? et flèche « ÷ 4 »." },
      { erreur: "Donner la réduction alors que la question demande le nouveau prix.", cause: "Lecture incomplète de la question.", aide: "Souligner la question en rouge ; se demander « réduction ou prix à payer ? »." },
      { erreur: "Écrire le résultat avec % (« 30 % » au lieu de « 30 DH »).", cause: "Confusion entre la proportion et la quantité.", aide: "Règle affichée : le résultat a l'unité de la quantité de départ." }
    ],
    differenciation: [
      { profil: "Élèves NA au diagnostic (division par 10 ou 4 fragile)", propositions: "Rester sur 10 % et 50 % avec la grille et la calculatrice pour la division ; 2 exercices au lieu de 4." },
      { profil: "Élèves EC", propositions: "Pourcentages repères sans grille, carte-aide disponible ; problème de réinvestissement guidé par des questions intermédiaires." },
      { profil: "Élèves A", propositions: "Défi 15 % et 45 %, puis inventer un problème de réduction pour un camarade." }
    ],
    verification: {
      items: [
        { q: "Calcule 10 % de 90.", r: "9" },
        { q: "Calcule 50 % de 64.", r: "32" },
        { q: "Un jeu coûte 160 DH. Réduction de 25 %. Nouveau prix ?", r: "160 ÷ 4 = 40 ; 160 − 40 = 120 DH" }
      ],
      critere: "A : 3/3 · EC : 2/3 · NA : 0 ou 1/3"
    },
    diapos: [
      { titre: "Calculer un pourcentage", consigne: "Objectif : calculer un pourcentage d'une quantité, comme une réduction dans un magasin.", blocs: [{ t: "grille", v: { cases: 25 } }] },
      { titre: "Je me prépare", consigne: "Calcule sur l'ardoise.", blocs: [{ t: "liste", v: ["350 ÷ 10 = ?", "84 ÷ 2 = ?", "120 ÷ 4 = ?"] }], aide: "Diviser par 4, c'est diviser par 2, puis encore par 2.", correction: "35 · 42 · 30" },
      { titre: "Pourcentage = sur 100", consigne: "La grille est le tout : 100 cases = 100 %.", blocs: [{ t: "grille", v: { cases: 25 } }, { t: "p", v: "25 cases coloriées sur 100 : 25 %. C'est le quart de la grille." }] },
      { titre: "Les pourcentages repères", consigne: "Retiens ces repères.", blocs: [{ t: "tableau", v: { entetes: ["Pourcentage", "Ce que je fais"], lignes: [["50 %", "la moitié : ÷ 2"], ["25 %", "le quart : ÷ 4"], ["10 %", "÷ 10"], ["30 %", "3 × 10 %"]] } }] },
      { titre: "Exemple résolu", consigne: "Un pantalon coûte 240 DH. Réduction de 25 %. Réduction ? Nouveau prix ?", blocs: [{ t: "liste", v: ["Le tout : 240 DH = 100 %", "25 % = le quart : 240 ÷ 4 = 60 DH", "Nouveau prix : 240 − 60 = 180 DH"] }], aide: "Je ne retire pas 25 DH : 25 % c'est 25 sur 100.", correction: "Réduction : 60 DH. Nouveau prix : 180 DH." },
      { titre: "À nous ! (pratique guidée)", consigne: "Calcule ensemble.", blocs: [{ t: "liste", v: ["1. 10 % de 350 DH", "2. 50 % de 84 élèves", "3. 20 % de 150 kg"] }], aide: "20 %, c'est 2 fois 10 %.", correction: "1. 35 DH · 2. 42 élèves · 3. 15 × 2 = 30 kg" },
      { titre: "À toi ! (pratique autonome)", consigne: "Calcule seul et écris ta démarche.", blocs: [{ t: "liste", v: ["4. 25 % de 120 DH", "5. 30 % de 200 m", "6. 75 % de 40 billes", "7. Défi : 15 % de 80 DH"] }], aide: "75 % = 3 × 25 %. 15 % = 10 % + 5 %.", correction: "4. 30 DH · 5. 60 m · 6. 30 billes · 7. 8 + 4 = 12 DH" },
      { titre: "Problème", consigne: "Une école compte 360 élèves. 45 % sont des filles. Combien de filles ? Combien de garçons ?", blocs: [{ t: "tableau", v: { entetes: ["%", "100 %", "10 %", "40 %", "5 %", "45 %"], lignes: [["Élèves", "360", "?", "?", "?", "?"]] } }], aide: "Commence par 10 % de 360.", correction: "10 % = 36 ; 40 % = 144 ; 5 % = 18 ; 45 % = 162 filles. Garçons : 360 − 162 = 198." },
      { titre: "Ticket de sortie", consigne: "Réponds seul.", blocs: [{ t: "liste", v: ["a. 10 % de 90", "b. 50 % de 64", "c. Un jeu coûte 160 DH, réduction de 25 %. Nouveau prix ?"] }], correction: "a. 9 · b. 32 · c. 160 − 40 = 120 DH" }
    ]
  }
];
if (typeof module !== "undefined") module.exports = SOUTIEN_SEANCES;
