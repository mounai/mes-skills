/* Contenus de lecture en français, une entrée par semaine (S1 à S24).
 * Textes originaux, écrits pour le soutien (contexte : un quartier marocain). Chaque semaine :
 * mots (graphèmes ciblés), phrases, dialogue (acte de parole), texte, questions graduées avec
 * l'indice du texte qui permet de répondre, dictée. Les barres « / » marquent les groupes de sens
 * pour la lecture guidée (affichées en couleur à la projection).
 */
var CONTENUS_FR = {
  1: {
    mots: ["la rue", "le lit", "la tomate", "un ami", "la pile", "le mur", "la mairie", "le tapis"],
    phrases: ["Rami a un ami.", "La tomate est sur le tapis.", "Le mur de la rue est lisse.", "Lili lit le menu."],
    dialogue: ["— Pardon, où se trouve l'épicerie ?", "— Elle est à côté de la mosquée, en face du parc.", "— Merci beaucoup !"],
    texte: "Rami habite / rue des Palmiers. // Ce matin, / sa maman lui dit : / « Va à l'épicerie, / s'il te plaît. » // Rami sort. / Il marche / tout droit. // L'épicerie / est à côté / de la pharmacie. // Rami achète / du pain / et une tomate.",
    questions: [
      { q: "Où habite Rami ?", r: "Rue des Palmiers.", indice: "Première phrase : « Rami habite rue des Palmiers »." },
      { q: "Où est l'épicerie ?", r: "À côté de la pharmacie.", indice: "« L'épicerie est à côté de la pharmacie »." },
      { q: "Qu'est-ce que Rami achète ?", r: "Du pain et une tomate.", indice: "Dernière phrase." },
      { q: "Pourquoi Rami va-t-il à l'épicerie ?", r: "Parce que sa maman le lui demande.", indice: "La maman dit : « Va à l'épicerie »." }
    ],
    dictee: { mots: ["la rue", "un ami", "le pain"], phrase: "Rami va à l'épicerie." }
  },
  2: {
    mots: ["la soupe", "le chou", "la poule", "le chat", "la cuisine", "le citron", "le garçon", "une louche"],
    phrases: ["Je veux du chou pour la soupe.", "Le garçon coupe un citron.", "Le chat dort dans la cuisine.", "Combien coûte la poule ?"],
    dialogue: ["— Bonjour, je voudrais un kilo de courgettes.", "— Voilà. C'est tout ?", "— Je veux aussi du citron. Combien ça coûte ?", "— Douze dirhams, s'il te plaît."],
    texte: "Samedi, / Nora prépare / une soupe / avec son père. // Il manque / des courgettes / et un citron. // Nora court / au souk. // Elle demande : / « Combien coûtent / les courgettes ? » // Le marchand / répond : / « Huit dirhams / le kilo. » // Nora paie / et rentre vite / à la maison.",
    questions: [
      { q: "Avec qui Nora prépare-t-elle la soupe ?", r: "Avec son père.", indice: "« Nora prépare une soupe avec son père »." },
      { q: "Que manque-t-il ?", r: "Des courgettes et un citron.", indice: "« Il manque des courgettes et un citron »." },
      { q: "Combien coûte un kilo de courgettes ?", r: "Huit dirhams.", indice: "Réponse du marchand." },
      { q: "Pourquoi Nora rentre-t-elle vite ?", r: "Pour finir la soupe avec son père (réponse libre justifiée).", indice: "Elle a acheté ce qui manquait pour la soupe." }
    ],
    dictee: { mots: ["la soupe", "le chou", "le citron"], phrase: "Nora court au souk." }
  },
  3: {
    mots: ["la maison", "la rose", "le zèbre", "la tasse", "la girafe", "le garage", "la guitare", "le visage"],
    phrases: ["Le voisin a une guitare.", "Sa maison est rose.", "Il a un visage souriant.", "La tasse est sur la table du garage."],
    dialogue: ["— Comment est ton voisin ?", "— Il est grand et il a une moustache grise.", "— Il est gentil ?", "— Oui, il est très gentil et un peu timide."],
    texte: "Notre voisin / s'appelle / monsieur Idrissi. // Il est grand / et mince. // Il a / une moustache grise / et des lunettes rondes. // Le soir, / il joue / de la guitare / sur sa terrasse. // Il est gentil : / il aide / les enfants / à réparer / leurs vélos.",
    questions: [
      { q: "Comment s'appelle le voisin ?", r: "Monsieur Idrissi.", indice: "Première phrase." },
      { q: "Comment est-il ? Donne deux détails.", r: "Grand, mince, moustache grise, lunettes rondes.", indice: "Deuxième et troisième phrases." },
      { q: "Que fait-il le soir ?", r: "Il joue de la guitare sur sa terrasse.", indice: "« Le soir, il joue de la guitare »." },
      { q: "Pourquoi dit-on qu'il est gentil ?", r: "Parce qu'il aide les enfants à réparer leurs vélos.", indice: "Le mot « gentil » est suivi de deux points : l'explication vient après." }
    ],
    dictee: { mots: ["la maison", "la guitare", "le visage"], phrase: "Le voisin est gentil." }
  },
  4: {
    mots: ["le chapeau", "l'eau", "le bateau", "jaune", "le feu", "deux", "le jeu", "un cadeau"],
    phrases: ["Je vais voir mon voisin parce qu'il est malade.", "Il porte un chapeau jaune.", "Nous jouons à un jeu.", "Je lui apporte de l'eau et un gâteau."],
    dialogue: ["— Pourquoi tu vas chez le voisin ?", "— Parce que je lui apporte un gâteau.", "— C'est pour une fête ?", "— Non, c'est parce qu'il est malade."],
    texte: "Aujourd'hui, / Salma va voir / madame Alaoui, / la voisine. // Pourquoi ? / Parce que / la vieille dame / est malade. // Salma lui apporte / un bol de soupe / chaude / et un beau gâteau. // Madame Alaoui / sourit : / « Merci, / ma petite ! / Tu es / un vrai cadeau. »",
    questions: [
      { q: "Qui Salma va-t-elle voir ?", r: "Madame Alaoui, la voisine.", indice: "Première phrase." },
      { q: "Pourquoi va-t-elle la voir ?", r: "Parce qu'elle est malade.", indice: "La réponse suit « Parce que »." },
      { q: "Qu'apporte Salma ?", r: "Un bol de soupe chaude et un gâteau.", indice: "Troisième phrase." },
      { q: "Que veut dire « Tu es un vrai cadeau » ?", r: "Que Salma lui fait très plaisir.", indice: "La voisine sourit et dit merci." }
    ],
    dictee: { mots: ["l'eau", "le gâteau", "le jeu"], phrase: "Je vais voir la voisine parce qu'elle est malade." }
  },
  5: {
    mots: ["le roi", "la voiture", "noyer", "la nuit", "la cuillère", "la montagne", "une poire", "gagner"],
    phrases: ["La voiture roule dans la nuit.", "Le chien aboie dans la montagne.", "Je mange une poire avec une cuillère.", "Mon équipe va gagner."],
    dialogue: ["— Où se trouve la boulangerie ?", "— Au coin de la rue. Tu veux quoi ?", "— Du pain, parce que nous avons des invités.", "— Comment sont-ils ?", "— Ils sont drôles et gentils !"],
    texte: "Ce soir, / il fait nuit / dans le quartier. // Les voisins / se retrouvent / devant la boulangerie. // Le boulanger / offre / des croissants / tout chauds. // Les enfants / jouent / avec un ballon. // Une voiture / passe / doucement. // « Attention ! » / crie / le gardien. // Tout le monde / rit / et salue / le chauffeur.",
    questions: [
      { q: "Où se retrouvent les voisins ?", r: "Devant la boulangerie.", indice: "Deuxième phrase." },
      { q: "Que fait le boulanger ?", r: "Il offre des croissants chauds.", indice: "Troisième phrase." },
      { q: "Qui crie « Attention ! » ?", r: "Le gardien.", indice: "Le nom qui suit « crie »." },
      { q: "Pourquoi le gardien crie-t-il ?", r: "Parce qu'une voiture passe près des enfants qui jouent.", indice: "Les deux phrases avant le cri." }
    ],
    dictee: { mots: ["la nuit", "la voiture", "gagner"], phrase: "Les voisins se retrouvent le soir." }
  },
  6: {
    mots: ["la mère", "la tête", "le lait", "la neige", "la forêt", "la fenêtre", "une baleine", "la chaise"],
    phrases: ["Ma mère ouvre la fenêtre.", "Il neige sur la forêt.", "La chaise est près de la fenêtre.", "Je bois du lait frais."],
    dialogue: ["— Tu peux lire cette histoire à voix haute ?", "— Oui, je respire et je commence.", "— Lis doucement et regarde les points."],
    texte: "Il fait froid / à Ifrane. // De la fenêtre, / Aya regarde / la neige / qui tombe / sur la forêt. // Sa mère / prépare / du lait chaud / avec du miel. // Aya met / son bonnet / sur la tête / et sort / avec son frère. // Ils fabriquent / un bonhomme de neige / avec deux pierres / pour les yeux.",
    questions: [
      { q: "Dans quelle ville se passe l'histoire ?", r: "À Ifrane.", indice: "Première phrase." },
      { q: "Que regarde Aya ?", r: "La neige qui tombe sur la forêt.", indice: "Deuxième phrase." },
      { q: "Que prépare la mère ?", r: "Du lait chaud avec du miel.", indice: "Troisième phrase." },
      { q: "Avec quoi font-ils les yeux du bonhomme ?", r: "Avec deux pierres.", indice: "Dernière phrase." }
    ],
    dictee: { mots: ["la mère", "le lait", "la fenêtre"], phrase: "Aya regarde la neige." }
  },
  7: {
    mots: ["l'écran", "jouer", "le nez", "un panier", "et", "le cahier", "regarder", "le métier"],
    phrases: ["Je n'aime pas les jeux vidéo parce que mes yeux fatiguent.", "Vous jouez dehors avec vos amis.", "Le cahier est dans le panier.", "J'aime regarder le ciel et les étoiles."],
    dialogue: ["— Tu aimes les jeux vidéo ?", "— Non, je préfère jouer au football.", "— Pourquoi ?", "— Parce que j'aime courir avec mes amis."],
    texte: "Youssef / passe / trop de temps / devant l'écran. // Le soir, / il a mal / aux yeux / et il dort mal. // Un jour, / son cousin Karim / l'invite / au terrain / du quartier. // Ils jouent / au football / et rient / beaucoup. // Depuis, / Youssef préfère / jouer dehors : / « C'est meilleur / pour la santé, / et on parle / avec les amis ! »",
    questions: [
      { q: "Que fait trop Youssef ?", r: "Il passe trop de temps devant l'écran.", indice: "Première phrase." },
      { q: "Quels problèmes a-t-il le soir ?", r: "Il a mal aux yeux et il dort mal.", indice: "Deuxième phrase." },
      { q: "Qui l'invite au terrain ?", r: "Son cousin Karim.", indice: "Troisième phrase." },
      { q: "Donne deux raisons pour lesquelles Youssef préfère jouer dehors.", r: "C'est meilleur pour la santé ; on parle avec les amis.", indice: "Ce que dit Youssef à la fin." }
    ],
    dictee: { mots: ["l'écran", "le cahier", "jouer"], phrase: "Je préfère jouer dehors avec mes amis." }
  },
  8: {
    mots: ["le dessin", "la maison", "le lion", "le téléphone", "le nombre", "la question", "un dauphin", "la télévision"],
    phrases: ["Mon dessin animé préféré parle d'un dauphin.", "Le lion est le roi de la savane.", "La télévision est dans le salon.", "Je pose une question à mon père."],
    dialogue: ["— Quel est ton dessin animé préféré ?", "— C'est l'histoire d'un petit dauphin courageux.", "— Pourquoi tu l'aimes ?", "— Parce qu'il aide toujours ses amis."],
    texte: "Le dessin animé / préféré / de Lina / s'appelle / « Le dauphin / de Mogador ». // C'est l'histoire / d'un petit dauphin / qui protège / la mer / et les poissons. // Avec son ami / le phoque, / il ramasse / les sacs / en plastique. // Lina dit : / « Je l'aime / parce qu'il est / courageux / et qu'il prend soin / de la nature. »",
    questions: [
      { q: "Comment s'appelle le dessin animé préféré de Lina ?", r: "« Le dauphin de Mogador ».", indice: "Les guillemets entourent le titre." },
      { q: "Que protège le petit dauphin ?", r: "La mer et les poissons.", indice: "Deuxième phrase." },
      { q: "Que ramassent le dauphin et le phoque ?", r: "Les sacs en plastique.", indice: "Troisième phrase." },
      { q: "Pourquoi Lina aime-t-elle ce dessin animé ?", r: "Parce que le dauphin est courageux et prend soin de la nature.", indice: "Après « parce que »." }
    ],
    dictee: { mots: ["le lion", "le dauphin", "la question"], phrase: "Mon dessin animé préféré parle d'un dauphin." }
  },
  9: {
    mots: ["la maman", "la lampe", "les enfants", "le temps", "la viande", "le champ", "la science", "souvent"],
    phrases: ["Ma matière préférée est la science.", "Les enfants lisent sous la lampe.", "La maman range la chambre.", "Le temps passe vite en classe."],
    dialogue: ["— Quelle est la meilleure matière, pour toi ?", "— Pour moi, ce sont les mathématiques.", "— Moi, je préfère le français parce que j'aime les histoires.", "— Les deux sont importantes !"],
    texte: "En classe, / la maîtresse / demande : / « Quelle est / votre matière / préférée ? » // Adam répond : / « Les sciences, / parce que / j'aime / faire / des expériences. » // Sanaa / préfère / le dessin : / elle invente / des personnages. // Hamza / aime / les mathématiques : / il calcule / plus vite / que tout le monde. // La maîtresse / sourit : / « Chaque matière / nous apprend / quelque chose. »",
    questions: [
      { q: "Quelle question pose la maîtresse ?", r: "Quelle est votre matière préférée ?", indice: "Entre guillemets, après « demande »." },
      { q: "Pourquoi Adam aime-t-il les sciences ?", r: "Parce qu'il aime faire des expériences.", indice: "Après « parce que »." },
      { q: "Qui préfère le dessin ?", r: "Sanaa.", indice: "Troisième phrase." },
      { q: "Que pense la maîtresse ? Es-tu d'accord ? Pourquoi ?", r: "Chaque matière apprend quelque chose (avis justifié).", indice: "Dernière phrase." }
    ],
    dictee: { mots: ["la lampe", "les enfants", "le temps"], phrase: "Ma matière préférée est la science." }
  },
  10: {
    mots: ["le lapin", "simple", "le pain", "la peinture", "le coin", "le jardin", "le matin", "loin"],
    phrases: ["Le matin, je mange du pain chaud.", "Le lapin est au coin du jardin.", "La peinture du mur est simple.", "Mon cousin habite loin."],
    dialogue: ["— Qu'est-ce qui te rend heureux ?", "— Je suis heureux quand je joue avec mon cousin.", "— Et toi ?", "— Moi, je suis contente quand ma grand-mère raconte des histoires."],
    texte: "Qu'est-ce qui / rend Imane / heureuse ? // Le matin, / l'odeur / du pain chaud / de sa grand-mère. // L'après-midi, / les jeux / dans le jardin / avec son lapin blanc. // Le soir, / un câlin / de sa maman / avant de dormir. // « Le bonheur, / dit Imane, / ce sont / les petites choses / de chaque jour. »",
    questions: [
      { q: "Qu'est-ce qui rend Imane heureuse le matin ?", r: "L'odeur du pain chaud de sa grand-mère.", indice: "Deuxième phrase." },
      { q: "Avec quel animal joue-t-elle ?", r: "Avec son lapin blanc.", indice: "Troisième phrase." },
      { q: "Que se passe-t-il le soir ?", r: "Sa maman lui fait un câlin.", indice: "Quatrième phrase." },
      { q: "Explique avec tes mots la dernière phrase.", r: "Le bonheur se trouve dans des moments simples de tous les jours.", indice: "Les trois moments cités sont des « petites choses »." }
    ],
    dictee: { mots: ["le pain", "le jardin", "le matin"], phrase: "Je suis heureux le matin." }
  },
  11: {
    mots: ["la fille", "le soleil", "le travail", "le fauteuil", "la famille", "l'abeille", "le portail", "la feuille"],
    phrases: ["La famille se réveille avec le soleil.", "L'abeille se pose sur la feuille.", "Le voisin répare le portail.", "Grand-père lit dans son fauteuil."],
    dialogue: ["— Où se trouve la maison de ta famille ?", "— Près du parc, à côté du portail vert.", "— Comment est ton quartier ?", "— Il est calme et les voisins sont gentils."],
    texte: "Dans notre quartier, / chaque famille / a son travail. // Le boulanger / se réveille / avant le soleil. // La couturière / coud / dans son atelier. // Le gardien / ouvre / le portail / de l'école. // Le dimanche, / les voisins / se retrouvent / sous le grand arbre / et partagent / le thé / à la menthe.",
    questions: [
      { q: "Quand se réveille le boulanger ?", r: "Avant le soleil.", indice: "Deuxième phrase." },
      { q: "Où travaille la couturière ?", r: "Dans son atelier.", indice: "Troisième phrase." },
      { q: "Que fait le gardien ?", r: "Il ouvre le portail de l'école.", indice: "Quatrième phrase." },
      { q: "Que montre le dimanche sur la vie du quartier ?", r: "Les voisins sont proches et partagent des moments ensemble.", indice: "Dernière phrase : ils se retrouvent et partagent." }
    ],
    dictee: { mots: ["la famille", "le soleil", "le travail"], phrase: "Les voisins partagent le thé." }
  },
  12: {
    mots: ["la boulangerie", "heureux", "le bateau", "la poire", "le champion", "le chemin", "la bouteille", "pourquoi"],
    phrases: ["Pourquoi le chemin est-il fermé ?", "Le champion gagne la course.", "La bouteille d'eau est dans le panier.", "Nous sommes heureux de partir en voyage."],
    dialogue: ["— Pourquoi vous partez si tôt ?", "— Parce que le bateau part à huit heures.", "— Bon voyage !"],
    texte: "Pendant les vacances, / la famille Benani / part à Tanger. // Le matin, / ils achètent / du pain / à la boulangerie / et remplissent / une bouteille d'eau. // Sur le chemin, / Mehdi / pose / mille questions : / « Pourquoi / la mer / est bleue ? / Où vont / les bateaux ? » // Son père / répond / en souriant. // Le soir, / Mehdi / est fatigué / mais heureux : / il a vu / le détroit / et l'Espagne / au loin.",
    questions: [
      { q: "Où part la famille Benani ?", r: "À Tanger.", indice: "Première phrase." },
      { q: "Qu'achètent-ils le matin ?", r: "Du pain.", indice: "Deuxième phrase." },
      { q: "Recopie une question de Mehdi.", r: "Pourquoi la mer est bleue ? / Où vont les bateaux ?", indice: "Phrases avec un point d'interrogation." },
      { q: "Pourquoi Mehdi est-il heureux ?", r: "Parce qu'il a vu le détroit et l'Espagne au loin.", indice: "Après les deux points de la dernière phrase." }
    ],
    dictee: { mots: ["la boulangerie", "le chemin", "heureux"], phrase: "Pourquoi la mer est-elle bleue ?" }
  },
  13: {
    mots: ["Attention !", "Qui est là ?", "Bonjour.", "Quelle chance !", "Viens vite !", "Où es-tu ?", "Merci.", "Bravo !"],
    phrases: ["Le marché est ouvert.", "Le marché est ouvert ?", "Le marché est ouvert !", "Au marché, il y a des fruits, des légumes et des épices."],
    dialogue: ["— Tu viens au marché ?", "— Oui ! Quelle bonne idée !", "— Prends le panier, s'il te plaît."],
    texte: "Toc, toc ! // « Qui est là ? » / demande Hiba. // « C'est moi, / Ayoub ! / Tu viens jouer ? » // Hiba / regarde / sa mère. // « Tu as fini / tes devoirs ? » / demande la maman. // « Oui, / maman ! / Tout est fini ! » // « Alors, / va jouer, / mais reviens / avant le dîner. » // Hiba / court / vers la porte : / « J'arrive, / Ayoub ! »",
    questions: [
      { q: "Qui frappe à la porte ?", r: "Ayoub.", indice: "« C'est moi, Ayoub ! »" },
      { q: "Quelle question pose la maman ?", r: "Tu as fini tes devoirs ?", indice: "Phrase avec un point d'interrogation dite par la maman." },
      { q: "Comment Hiba répond-elle : calmement ou avec joie ? Quel signe le montre ?", r: "Avec joie : les points d'exclamation.", indice: "« Oui, maman ! Tout est fini ! »" },
      { q: "Que doit faire Hiba avant le dîner ?", r: "Revenir à la maison.", indice: "Dernière parole de la maman." }
    ],
    dictee: { mots: ["Qui est là ?", "Bravo !", "Merci."], phrase: "Tu viens jouer avec moi ?" }
  },
  14: {
    mots: ["le match", "l'équipe", "le gardien", "le but", "le terrain", "le sifflet", "l'arbitre", "la victoire"],
    phrases: ["Samedi matin / l'équipe de l'école / joue un match.", "Le gardien / arrête / le ballon.", "À la dernière minute / Sara / marque un but.", "Les supporters / applaudissent / très fort."],
    dialogue: ["— Raconte-moi le match !", "— D'abord, nous avons perdu un but. Ensuite, Sara a égalisé. Enfin, nous avons gagné !"],
    texte: "Samedi matin, / l'équipe / de notre école / joue / contre / l'école / Al Amal. // Au début, / les joueurs / ont peur / et perdent / un but. // À la mi-temps, / l'entraîneur / leur dit : / « Passez-vous / le ballon / et croyez / en vous ! » // En deuxième / mi-temps, / Sara / marque / deux buts. // Au coup de sifflet / final, / toute l'école / chante / la victoire.",
    questions: [
      { q: "Contre quelle école joue l'équipe ?", r: "L'école Al Amal.", indice: "Première phrase." },
      { q: "Que se passe-t-il au début du match ?", r: "Les joueurs ont peur et perdent un but.", indice: "Deuxième phrase, « Au début »." },
      { q: "Quel conseil donne l'entraîneur ?", r: "Se passer le ballon et croire en eux.", indice: "Paroles entre guillemets." },
      { q: "Raconte le match en trois moments (début, milieu, fin).", r: "Ils perdent un but ; l'entraîneur les encourage ; Sara marque deux buts et ils gagnent.", indice: "Mots de temps : au début, à la mi-temps, en deuxième mi-temps, final." }
    ],
    dictee: { mots: ["l'équipe", "le terrain", "la victoire"], phrase: "Sara marque deux buts." }
  },
  15: {
    mots: ["les amis", "petit", "le riz", "beaucoup", "un enfant", "trois heures", "le dos", "les oiseaux"],
    phrases: ["Les enfants invitent leurs amis.", "Nous avons un grand arbre.", "Ils arrivent à trois heures.", "Mes amis aiment les oranges."],
    dialogue: ["— Je t'invite à mon anniversaire, samedi à trois heures.", "— Merci ! Je viens avec plaisir.", "— Apporte ton jeu de cartes !"],
    texte: "Les enfants / du quartier / organisent / un goûter / pour la fête / des mères. // Ils écrivent / une invitation / sur un grand / carton : / « Chères mamans, / nous vous invitons / samedi, / à trois heures, / dans le jardin / de l'école. » // Les petits / préparent / des gâteaux. // Les grands / décorent / les arbres / avec des ballons. // Les oiseaux / chantent / et les mamans / arrivent / en souriant.",
    questions: [
      { q: "Pour quelle fête les enfants organisent-ils un goûter ?", r: "La fête des mères.", indice: "Première phrase." },
      { q: "Quel jour et à quelle heure ?", r: "Samedi à trois heures.", indice: "Dans l'invitation." },
      { q: "Que font les petits ? Et les grands ?", r: "Les petits préparent des gâteaux ; les grands décorent les arbres.", indice: "Deux phrases qui commencent par « Les petits » et « Les grands »." },
      { q: "Les mamans sont-elles contentes ? Justifie.", r: "Oui, elles arrivent en souriant.", indice: "Dernière phrase." }
    ],
    dictee: { mots: ["les amis", "beaucoup", "un enfant"], phrase: "Nous vous invitons samedi." }
  },
  16: {
    mots: ["hier", "le soir", "dans la cour", "pendant la nuit", "près du puits", "un jour", "à la campagne", "ensuite"],
    phrases: ["Hier soir, dans la cour, Ali a vu une étoile filante.", "Un jour, à la campagne, une chèvre s'est perdue.", "Pendant la nuit, le vent souffle fort.", "Ensuite, le berger cherche près du puits."],
    dialogue: ["— Où se passe ton histoire ?", "— À la campagne, près du puits.", "— Et quand ?", "— Pendant une nuit d'hiver."],
    texte: "Un soir d'hiver, / à la campagne, / près de Chefchaouen, / le petit berger / Omar / compte / ses chèvres. // Il en manque une : / Blanchette ! // Avec sa lampe, / il cherche / près du puits, / puis / derrière / la colline. // Soudain, / il entend / un petit bêlement / sous un olivier. // Blanchette / est là, / avec / un chevreau / tout neuf !",
    questions: [
      { q: "Qui est le personnage principal ?", r: "Le petit berger Omar.", indice: "Première phrase." },
      { q: "Où se passe l'histoire ?", r: "À la campagne, près de Chefchaouen.", indice: "Mots de lieu de la première phrase." },
      { q: "Quand se passe l'histoire ?", r: "Un soir d'hiver.", indice: "Début du texte." },
      { q: "Pourquoi Blanchette avait-elle disparu ?", r: "Elle était partie mettre au monde son petit chevreau.", indice: "La fin : elle est avec un chevreau tout neuf." }
    ],
    dictee: { mots: ["hier", "le soir", "pendant la nuit"], phrase: "Un soir d'hiver, Omar compte ses chèvres." }
  },
  17: {
    mots: ["le parapluie", "mouillé", "trembler", "le sourire", "rougir", "bâiller", "les larmes", "pressé"],
    phrases: ["Ilyas bâille : il est fatigué.", "Ses habits sont mouillés : il a plu.", "Elle rougit quand on la félicite.", "Il court vers l'arrêt : il est pressé."],
    dialogue: ["— Pourquoi Salim a les yeux rouges ?", "— Le texte ne le dit pas, mais il a perdu son chat.", "— Alors il est triste."],
    texte: "Ce matin, / Rayan arrive / en classe / avec / ses chaussures / pleines de boue / et ses cheveux / mouillés. // Il tremble / un peu. // La maîtresse / lui donne / une serviette / et le fait asseoir / près du radiateur. // À la récréation, / Rayan / ne joue pas : / il bâille / et pose / sa tête / sur ses bras. // Le soir, / sa mère / lui dit : / « Ce soir, / tu te couches / tôt, / sans télévision ! »",
    questions: [
      { q: "Comment Rayan arrive-t-il en classe ?", r: "Avec des chaussures pleines de boue et les cheveux mouillés.", indice: "Première phrase." },
      { q: "Quel temps fait-il ce matin ? Le texte le dit-il ?", r: "Il pleut ; le texte ne le dit pas, mais la boue et les cheveux mouillés le montrent.", indice: "Indices : boue, mouillés, serviette." },
      { q: "Pourquoi Rayan bâille-t-il à la récréation ?", r: "Il est fatigué ; il s'est sans doute couché tard.", indice: "Ce que dit la mère le soir." },
      { q: "Pourquoi la maman dit-elle « sans télévision » ?", r: "Parce qu'elle pense que la télévision l'empêche de dormir assez.", indice: "Relie la fatigue de Rayan et la phrase de la mère." }
    ],
    dictee: { mots: ["mouillé", "le sourire", "pressé"], phrase: "Rayan est fatigué ce matin." }
  },
  18: {
    mots: ["la bibliothèque", "emprunter", "le rayon", "un roman", "le bibliothécaire", "une carte", "rendre", "silencieux"],
    phrases: ["À la bibliothèque, on parle doucement.", "J'emprunte un roman pour une semaine.", "Le bibliothécaire range les livres sur les rayons.", "Je rends mon livre à temps."],
    dialogue: ["— Je voudrais emprunter ce livre, s'il vous plaît.", "— Bien sûr. Tu as ta carte ?", "— Oui, la voici."],
    texte: "Tous les mercredis, / Malak / va / à la bibliothèque / du quartier. // Elle montre / sa carte / au bibliothécaire, / monsieur Tazi, / et choisit / deux livres : / un roman / d'aventures / et un livre / sur les planètes. // Dans la salle / de lecture, / tout le monde / est silencieux. // Malak / s'installe / près de la fenêtre / et oublie / l'heure. // Quand monsieur Tazi / éteint / les lumières, / elle sursaute : / il est déjà / six heures !",
    questions: [
      { q: "Quel jour Malak va-t-elle à la bibliothèque ?", r: "Le mercredi.", indice: "Première phrase." },
      { q: "Quels livres choisit-elle ?", r: "Un roman d'aventures et un livre sur les planètes.", indice: "Deuxième phrase." },
      { q: "Comment est la salle de lecture ?", r: "Silencieuse.", indice: "Troisième phrase." },
      { q: "Pourquoi Malak sursaute-t-elle ?", r: "Parce qu'elle n'a pas vu le temps passer : il est déjà six heures.", indice: "Elle « oublie l'heure »." }
    ],
    dictee: { mots: ["la bibliothèque", "emprunter", "silencieux"], phrase: "Malak choisit deux livres." }
  },
  19: {
    mots: ["l'arganier", "la feuille", "le fruit", "l'huile", "la chèvre", "le sud", "protéger", "la coopérative"],
    phrases: ["L'arganier pousse dans le sud du Maroc.", "Les chèvres grimpent dans les arbres.", "On fabrique de l'huile avec le fruit.", "Les femmes travaillent dans une coopérative."],
    dialogue: ["— Où pousse l'arganier ?", "— Surtout dans le sud-ouest du Maroc.", "— À quoi sert-il ?", "— Ses fruits donnent une huile précieuse."],
    texte: "L'ARGANIER, / UN ARBRE / PRÉCIEUX // Où pousse-t-il ? // L'arganier / pousse / surtout / dans le sud-ouest / du Maroc, / entre / Essaouira / et Agadir. // Il résiste / à la chaleur / et au manque d'eau. // À quoi sert-il ? // Avec / l'amande / de son fruit, / on fabrique / l'huile d'argan. // Ses feuilles / nourrissent / les chèvres, / qui grimpent / dans les branches ! // Qui le protège ? // Des coopératives / de femmes / récoltent / les fruits / et plantent / de nouveaux arbres.",
    questions: [
      { q: "Combien de parties a ce texte ? Comment le sais-tu ?", r: "Trois parties : il y a trois intertitres (questions).", indice: "Les questions en gras qui coupent le texte." },
      { q: "Dans quelle région pousse l'arganier ?", r: "Dans le sud-ouest du Maroc, entre Essaouira et Agadir.", indice: "Partie « Où pousse-t-il ? »." },
      { q: "Avec quelle partie du fruit fait-on l'huile ?", r: "Avec l'amande.", indice: "Partie « À quoi sert-il ? »." },
      { q: "Que font les coopératives de femmes ?", r: "Elles récoltent les fruits et plantent de nouveaux arbres.", indice: "Partie « Qui le protège ? »." }
    ],
    dictee: { mots: ["l'arganier", "l'huile", "protéger"], phrase: "L'arganier pousse dans le sud du Maroc." }
  },
  20: {
    mots: ["entoure", "souligne", "relie", "complète", "recopie", "colorie", "coche", "range"],
    phrases: ["Entoure les noms d'animaux.", "Souligne le verbe en rouge.", "Relie chaque mot à son dessin.", "Range les nombres du plus petit au plus grand."],
    dialogue: ["— Qu'est-ce qu'il faut faire ?", "— Il faut souligner les verbes, puis recopier la phrase.", "— Deux actions, alors !", "— Oui : d'abord souligner, ensuite recopier."],
    texte: "Avant de commencer / un exercice, / je lis / la consigne / jusqu'au bout. // Je cherche / le verbe / d'action : / entoure, / souligne, / relie, / complète… // Je compte / combien / de choses / je dois faire. // Par exemple : / « Souligne / les adjectifs / puis / recopie / la phrase. » // Il y a / deux actions. // À la fin, / je relis / la consigne / pour vérifier / que j'ai / tout fait.",
    questions: [
      { q: "Que faut-il faire en premier avant un exercice ?", r: "Lire la consigne jusqu'au bout.", indice: "Première phrase." },
      { q: "Cite trois verbes de consigne du texte.", r: "Entoure, souligne, relie, complète.", indice: "Deuxième phrase." },
      { q: "Combien d'actions y a-t-il dans l'exemple ? Lesquelles ?", r: "Deux : souligner les adjectifs, recopier la phrase.", indice: "Le mot « puis » sépare les actions." },
      { q: "Pourquoi relire la consigne à la fin ?", r: "Pour vérifier qu'on a tout fait.", indice: "Dernière phrase." }
    ],
    dictee: { mots: ["entoure", "souligne", "complète"], phrase: "Je lis la consigne jusqu'au bout." }
  },
  21: {
    mots: ["la farine", "mélanger", "verser", "le four", "le sucre", "la pâte", "cuire", "la cuillère"],
    phrases: ["Verse la farine dans le saladier.", "Mélange doucement avec une cuillère.", "Laisse reposer la pâte.", "Fais cuire au four pendant vingt minutes."],
    dialogue: ["— Qu'est-ce que je fais maintenant ?", "— D'abord, casse les œufs. Ensuite, ajoute le sucre.", "— Et après ?", "— Mélange bien, puis verse la farine."],
    texte: "LES GHRIBA / AUX AMANDES // Ingrédients : / 250 g / d'amandes moulues, / 150 g / de sucre, / 2 œufs, / 1 cuillère / de levure, / du sucre glace. // Préparation : // 1. Mélange / les amandes, / le sucre / et la levure. // 2. Ajoute / les œufs / et pétris / la pâte. // 3. Forme / des petites boules / et roule-les / dans le sucre glace. // 4. Pose-les / sur une plaque / et fais cuire / 15 minutes / à four chaud. // 5. Laisse refroidir / avant de déguster !",
    questions: [
      { q: "Combien d'œufs faut-il ?", r: "Deux œufs.", indice: "Liste des ingrédients." },
      { q: "Que fait-on juste après avoir ajouté les œufs ?", r: "On pétrit la pâte.", indice: "Étape 2." },
      { q: "Combien de temps faut-il cuire les ghriba ?", r: "15 minutes.", indice: "Étape 4." },
      { q: "Pourquoi les étapes sont-elles numérotées ?", r: "Pour suivre l'ordre sans se tromper.", indice: "Les numéros 1 à 5." }
    ],
    dictee: { mots: ["la farine", "mélanger", "le four"], phrase: "Mélange les amandes et le sucre." }
  },
  22: {
    mots: ["d'abord", "ensuite", "puis", "soudain", "enfin", "le renard", "le corbeau", "le fromage"],
    phrases: ["D'abord, le renard voit le corbeau.", "Ensuite, il lui fait des compliments.", "Soudain, le fromage tombe.", "Enfin, le renard s'en va content."],
    dialogue: ["— Résume l'histoire en trois phrases.", "— D'abord, Hamid perd son chien. Ensuite, il le cherche partout. Enfin, il le retrouve chez le voisin."],
    texte: "Un jour, / la petite tortue / Sola / veut voir / la mer. // D'abord, / elle quitte / son jardin / et marche / pendant / trois jours. // Ensuite, / un lièvre / se moque d'elle : / « Tu es / trop lente, / tu n'arriveras / jamais ! » // Sola / ne répond pas / et continue. // Puis, / une mouette / lui montre / le chemin / de la plage. // Enfin, / un matin, / Sola / sent / le sable / chaud / et voit / les vagues. // Elle sourit : / « Lentement, / mais sûrement ! »",
    questions: [
      { q: "Que veut faire Sola au début ?", r: "Voir la mer.", indice: "Première phrase." },
      { q: "Qui se moque d'elle et pourquoi ?", r: "Un lièvre, parce qu'elle est trop lente.", indice: "Paroles du lièvre." },
      { q: "Qui l'aide ?", r: "Une mouette.", indice: "Phrase avec « Puis »." },
      { q: "Résume l'histoire en trois phrases avec « d'abord, ensuite, enfin ».", r: "D'abord, Sola part voir la mer. Ensuite, un lièvre se moque d'elle mais une mouette l'aide. Enfin, elle arrive à la plage.", indice: "Les mots de liaison du texte découpent l'histoire." }
    ],
    dictee: { mots: ["d'abord", "ensuite", "enfin"], phrase: "D'abord, la tortue quitte son jardin." }
  },
  23: {
    mots: ["l'invitation", "le lieu", "la date", "l'heure", "accepter", "refuser", "la kermesse", "répondre"],
    phrases: ["Je t'invite à la kermesse de l'école.", "J'accepte avec plaisir.", "Je suis désolé, je ne peux pas venir.", "Réponds avant vendredi."],
    dialogue: ["— Tu viens à la kermesse samedi ?", "— Oui, j'accepte avec plaisir ! À quelle heure ?", "— À dix heures, dans la cour.", "— Je serai là."],
    texte: "INVITATION // Chers parents, / chers élèves, // L'école / Elhouaoues / vous invite / à sa kermesse / de fin d'année. // Date : / samedi 19 juin // Heure : / de 10 h / à 13 h // Lieu : / la cour / de l'école // Au programme : / chants, / pièce de théâtre, / jeux / et exposition / des travaux / des élèves. // Merci / de répondre / avant / le mercredi 16 juin. // Le directeur",
    questions: [
      { q: "Qui envoie cette invitation ?", r: "Le directeur de l'école Elhouaoues.", indice: "La signature en bas." },
      { q: "Quel jour et à quelle heure a lieu la kermesse ?", r: "Samedi 19 juin, de 10 h à 13 h.", indice: "Lignes « Date » et « Heure »." },
      { q: "Cite deux activités du programme.", r: "Chants, théâtre, jeux, exposition.", indice: "Ligne « Au programme »." },
      { q: "Écris une phrase pour accepter l'invitation.", r: "Merci, je viendrai avec plaisir samedi.", indice: "Formule : « j'accepte avec plaisir »." }
    ],
    dictee: { mots: ["l'invitation", "la date", "accepter"], phrase: "Je t'invite à la kermesse." }
  },
  24: {
    mots: ["la réussite", "progresser", "l'effort", "fier", "le courage", "la lecture", "ensemble", "les vacances"],
    phrases: ["Je suis fier de mes progrès.", "Avec de l'effort, on réussit.", "Nous avons lu ensemble toute l'année.", "Bonnes vacances à tous !"],
    dialogue: ["— Qu'est-ce que tu as appris cette année ?", "— J'ai appris à lire plus vite et à comprendre les histoires.", "— Bravo ! Continue à lire pendant les vacances."],
    texte: "C'est / la dernière / séance / de l'année. // La maîtresse / montre / à Ziad / son premier / enregistrement : / en janvier, / il lisait / lentement / et s'arrêtait / à chaque mot. // Aujourd'hui, / il lit / le même texte / sans erreur / et avec le ton. // Ziad / est fier. // « Comment / as-tu fait ? » / demande / la maîtresse. // « J'ai lu / un peu / chaque jour, / même quand / c'était difficile. » // Pour les vacances, / il emporte / trois livres / de la bibliothèque.",
    questions: [
      { q: "Comment Ziad lisait-il en janvier ?", r: "Lentement, en s'arrêtant à chaque mot.", indice: "Deuxième phrase." },
      { q: "Comment lit-il aujourd'hui ?", r: "Sans erreur et avec le ton.", indice: "Troisième phrase." },
      { q: "Quel est son secret pour progresser ?", r: "Lire un peu chaque jour, même quand c'est difficile.", indice: "Réponse de Ziad." },
      { q: "Et toi, qu'as-tu le plus amélioré cette année ? Donne un exemple.", r: "Réponse personnelle justifiée.", indice: "Pense à ton premier et à ton dernier enregistrement." }
    ],
    dictee: { mots: ["l'effort", "le courage", "ensemble"], phrase: "Je suis fier de mes progrès." }
  }
};
if (typeof module !== "undefined") module.exports = CONTENUS_FR;
if (typeof module !== 'undefined') module.exports = CONTENUS_FR;
