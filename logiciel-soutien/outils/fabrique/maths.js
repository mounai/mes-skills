/* Fabrique des contenus de mathématiques : un « paquet » par notion (type) et par variante.
 * Les nombres sont tirés d'un générateur pseudo-aléatoire à graine fixe : mêmes exercices à chaque
 * génération, différents entre la séance A (variante 1) et la séance B (variante 2).
 * Chaque paquet : compétence, définition, procédure, règles, exemple résolu, prérequis, exercices
 * guidés / autonomes, problème, ticket de sortie, erreurs fréquentes et aides ciblées, bloc visuel,
 * animation Manim associée (clé de scène) et projet court.
 */
"use strict";

function rng(graine) {
  let h = 1779033703 ^ graine.length;
  for (let i = 0; i < graine.length; i++) { h = Math.imul(h ^ graine.charCodeAt(i), 3432918353); h = (h << 13) | (h >>> 19); }
  let a = h >>> 0;
  const f = () => { a |= 0; a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  f.ent = (min, max) => min + Math.floor(f() * (max - min + 1));
  f.choix = (l) => l[Math.floor(f() * l.length)];
  return f;
}
const nb = (n) => {
  const neg = n < 0; n = Math.abs(n);
  const [e, d] = String(Math.round(n * 1000) / 1000).split(".");
  const ent = e.replace(/\B(?=(\d{3})+(?!\d))/g, " ");
  return (neg ? "−" : "") + ent + (d ? "," + d : "");
};
const arr = (x, k) => Math.round(x * Math.pow(10, k || 2)) / Math.pow(10, k || 2);
const pgcd = (a, b) => (b ? pgcd(b, a % b) : a);
const fr = (n, d) => n + "/" + d;

/* ------------------------------------------------------------------ paquets */
const T = {};

T["entiers-add"] = (R, niv) => {
  const big = niv === "6AEP" ? 100000 : 10000;
  const a = R.ent(big / 10, big - 1), b = R.ent(big / 20, big / 2);
  const ex = () => { const x = R.ent(1000, big / 2), y = R.ent(1000, big / 2); return { q: nb(x) + " + " + nb(y) + " = ?", r: nb(x + y), e: "Je pose l'addition en alignant unités sous unités, je commence par les unités et je reporte chaque retenue dans la colonne suivante." }; };
  return {
    competence: "Lire, écrire et additionner des nombres entiers.",
    definition: "Un nombre entier s'écrit avec des chiffres dont la valeur dépend de leur rang : unités, dizaines, centaines, milliers… Additionner, c'est réunir deux quantités.",
    procedure: ["Je lis le nombre par tranches de trois chiffres (classe des mille, classe des unités).", "Je pose l'addition : unités sous unités, dizaines sous dizaines…", "J'additionne colonne par colonne en commençant par la droite.", "Si une colonne dépasse 9, j'écris les unités et je retiens 1 dans la colonne suivante.", "Je vérifie avec un ordre de grandeur (j'arrondis les nombres)."],
    regles: ["Chaque chiffre a une valeur selon son rang.", "Je commence toujours par la colonne des unités.", "10 unités font 1 dizaine : c'est la retenue."],
    exemple: { enonce: "Calcule " + nb(a) + " + " + nb(b) + ".", etapes: ["Je pose : " + nb(a) + " au-dessus, " + nb(b) + " en dessous, unités alignées.", "Colonne des unités, puis dizaines, centaines… en reportant les retenues.", "Ordre de grandeur : environ " + nb(Math.round(a / 1000) * 1000) + " + " + nb(Math.round(b / 1000) * 1000) + " = " + nb(Math.round(a / 1000) * 1000 + Math.round(b / 1000) * 1000) + "."], reponse: nb(a) + " + " + nb(b) + " = " + nb(a + b) },
    pre: [{ q: "Combien de dizaines dans 340 ?", r: "34" }, { q: "8 + 7 = ?", r: "15 (j'écris 5, je retiens 1)" }, { q: "Écris en chiffres : deux mille cinq.", r: "2 005" }],
    gui: [ex(), ex(), { q: "Écris en chiffres : quarante-trois mille deux cent six.", r: "43 206", e: "« Quarante-trois mille » → 43 dans la classe des mille ; « deux cent six » → 206 dans la classe des unités." }],
    aut: [ex(), ex(), ex(), { q: "Écris en lettres : " + nb(R.ent(10000, 99999)) + ".", r: "(lecture par classes)", e: "Je sépare les classes, je lis la classe des mille puis celle des unités." }],
    pb: (() => { const x = R.ent(1200, 4800), y = R.ent(900, 3900); return { q: "Une coopérative vend " + nb(x) + " litres d'huile en janvier et " + nb(y) + " litres en février. Combien de litres en tout ?", r: nb(x + y) + " litres", e: "On réunit les deux quantités : " + nb(x) + " + " + nb(y) + " = " + nb(x + y) + "." }; })(),
    tic: (() => { const x = R.ent(1000, 9000), y = R.ent(1000, 9000); return [{ q: nb(x) + " + " + nb(y), r: nb(x + y) }, { q: "Écris en chiffres : vingt mille trois cents.", r: "20 300" }, { q: "Range : 9 870 ; 10 002 ; 9 807", r: "9 807 < 9 870 < 10 002" }]; })(),
    err: [{ erreur: "Chiffres mal alignés (milliers sous centaines).", cause: "L'élève aligne à gauche.", aide: "Tableau de numération : j'écris chaque chiffre dans sa colonne avant de calculer." }, { erreur: "Oubli de la retenue.", cause: "La retenue n'est pas notée.", aide: "J'écris la retenue en petit, en rouge, en haut de la colonne suivante." }],
    bloc: { t: "tableau", v: { entetes: ["Classe des mille", "", "", "Classe des unités", "", ""], lignes: [["c", "d", "u", "c", "d", "u"], ["", "4", "3", "2", "0", "6"]] } },
    anim: "addition-retenue",
    projet: "Fabriquer la « banque des nombres » : chaque élève écrit un nombre en chiffres et en lettres sur une étiquette pour l'affichage."
  };
};
T["entiers-sous"] = (R, niv) => {
  const a = R.ent(5000, 9999), b = R.ent(1000, 4999);
  const ex = () => { const x = R.ent(3000, 9999), y = R.ent(1000, x - 500); return { q: nb(x) + " − " + nb(y) + " = ?", r: nb(x - y), e: "Je pose en alignant les unités. Si le chiffre du haut est plus petit, j'échange 1 dizaine contre 10 unités (ou j'ajoute 10 en haut et 1 en bas)." }; };
  return {
    competence: "Soustraire des nombres entiers (technique posée avec retenue).",
    definition: "Soustraire, c'est chercher ce qui reste, ou l'écart entre deux nombres. Le plus grand nombre est écrit en haut.",
    procedure: ["J'écris le plus grand nombre en haut et j'aligne les unités.", "Je commence par les unités.", "Si le chiffre du haut est plus petit, je casse une dizaine : 1 dizaine = 10 unités.", "Je continue colonne par colonne.", "Je vérifie par l'addition : résultat + nombre du bas = nombre du haut."],
    regles: ["Le plus grand nombre en haut.", "Je ne retire jamais le petit chiffre du grand quand ils sont à l'envers : je casse une dizaine.", "Je vérifie toujours avec une addition."],
    exemple: { enonce: "Calcule " + nb(a) + " − " + nb(b) + ".", etapes: ["Je pose la soustraction, unités alignées.", "Je soustrais colonne par colonne en cassant une dizaine quand c'est nécessaire.", "Je vérifie : " + nb(a - b) + " + " + nb(b) + " = " + nb(a) + "."], reponse: nb(a) + " − " + nb(b) + " = " + nb(a - b) },
    pre: [{ q: "13 − 8 = ?", r: "5" }, { q: "1 dizaine = … unités", r: "10" }, { q: "50 − 23 = ?", r: "27" }],
    gui: [ex(), ex(), ex()],
    aut: [ex(), ex(), ex(), (() => { const x = R.ent(10000, 50000), y = R.ent(1000, 9000); return { q: nb(x) + " − " + nb(y) + " = ?", r: nb(x - y), e: "Même technique ; je vérifie par une addition." }; })()],
    pb: (() => { const x = R.ent(2000, 5000), y = R.ent(500, 1900); return { q: "Un vélo coûte " + nb(x) + " DH. Samir a " + nb(y) + " DH. Combien lui manque-t-il ?", r: nb(x - y) + " DH", e: "Ce qui manque est l'écart : " + nb(x) + " − " + nb(y) + " = " + nb(x - y) + "." }; })(),
    tic: (() => { const x = R.ent(4000, 9000), y = R.ent(1000, 3900); return [{ q: nb(x) + " − " + nb(y), r: nb(x - y) }, { q: "1 000 − 1 = ?", r: "999" }, { q: "Vérifie 700 − 250 = 450 par une addition.", r: "450 + 250 = 700 ✔" }]; })(),
    err: [{ erreur: "Retirer le petit du grand dans la colonne (52 − 38 → 26).", cause: "L'élève inverse les chiffres pour éviter la retenue.", aide: "Matériel de numération : 5 dizaines 2 unités ; je casse une dizaine pour avoir 12 unités." }, { erreur: "Oubli de la retenue sur la colonne suivante.", cause: "La dizaine cassée n'est pas retirée.", aide: "Je barre le chiffre et j'écris au-dessus le nouveau chiffre." }],
    bloc: { t: "liste", v: ["52 − 38 : 2 − 8 impossible", "Je casse 1 dizaine : 12 − 8 = 4", "4 dizaines − 3 dizaines = 1", "Résultat : 14"] },
    anim: "soustraction-emprunt",
    projet: "Jeu du marchand : chaque élève achète un objet et calcule la monnaie rendue."
  };
};
T["entiers-addsous"] = (R, niv) => { const a = T["entiers-add"](R, niv), b = T["entiers-sous"](R, niv); return Object.assign({}, a, { competence: "Lire, écrire, additionner et soustraire des nombres entiers.", aut: [a.aut[0], a.aut[1], b.aut[0], b.aut[3]], pb: b.pb, tic: [a.tic[0], b.tic[0], a.tic[1]], err: a.err.concat(b.err.slice(0, 1)) }); };

T["mult-1"] = (R) => {
  const a = R.ent(120, 980), b = R.ent(3, 9);
  const ex = () => { const x = R.ent(105, 4999), y = R.ent(2, 9); return { q: nb(x) + " × " + y + " = ?", r: nb(x * y), e: "Je multiplie chaque chiffre par " + y + " en commençant par les unités et j'ajoute la retenue au produit suivant." }; };
  return {
    competence: "Multiplier un nombre entier par un nombre à un chiffre.",
    definition: "Multiplier, c'est ajouter plusieurs fois le même nombre : 4 × 125 = 125 + 125 + 125 + 125.",
    procedure: ["Je pose la multiplication : le nombre à un chiffre sous les unités.", "Je multiplie les unités, j'écris le chiffre des unités du produit et je retiens les dizaines.", "Je multiplie les dizaines et j'ajoute la retenue.", "Je continue jusqu'au dernier chiffre.", "Je vérifie avec un ordre de grandeur."],
    regles: ["Je connais mes tables de 2 à 9.", "La retenue s'ajoute après la multiplication.", "Ordre de grandeur : 4 × 125 est proche de 4 × 100 = 400."],
    exemple: { enonce: "Calcule " + nb(a) + " × " + b + ".", etapes: ["Unités, puis dizaines, puis centaines, en ajoutant les retenues.", "Ordre de grandeur : " + nb(Math.round(a / 100) * 100) + " × " + b + " = " + nb(Math.round(a / 100) * 100 * b) + "."], reponse: nb(a) + " × " + b + " = " + nb(a * b) },
    pre: [{ q: "7 × 8 = ?", r: "56" }, { q: "6 × 9 = ?", r: "54" }, { q: "40 × 3 = ?", r: "120" }],
    gui: [ex(), ex(), ex()], aut: [ex(), ex(), ex(), ex()],
    pb: (() => { const p = R.ent(25, 95), n = R.ent(4, 9); return { q: "Un cahier coûte " + p + " DH. La maîtresse en achète " + n + ". Combien paie-t-elle ?", r: nb(p * n) + " DH", e: n + " fois le même prix : " + p + " × " + n + " = " + nb(p * n) + "." }; })(),
    tic: (() => { const x = R.ent(100, 900), y = R.ent(3, 9); return [{ q: nb(x) + " × " + y, r: nb(x * y) }, { q: "8 × 7", r: "56" }, { q: "250 × 4", r: "1 000" }]; })(),
    err: [{ erreur: "Retenue oubliée ou ajoutée avant de multiplier.", cause: "Ordre des opérations inversé.", aide: "Je dis : « je multiplie d'abord, j'ajoute la retenue ensuite »." }, { erreur: "Erreur de table.", cause: "Table non mémorisée.", aide: "Carte-table de multiplication disponible ; on la retire après deux réussites." }],
    bloc: { t: "tableau", v: { entetes: ["×", "c", "d", "u"], lignes: [["", "1", "2", "5"], ["× 4", "", "", ""], ["=", "5", "0", "0"]] } },
    anim: "multiplication-posee",
    projet: "Construire la « table de Pythagore » de la classe et y repérer les produits difficiles."
  };
};
T["mult-2"] = (R) => {
  const a = R.ent(120, 870), b = R.ent(12, 48);
  const ex = () => { const x = R.ent(105, 999), y = R.ent(11, 59); return { q: nb(x) + " × " + y + " = ?", r: nb(x * y), e: "Je calcule " + nb(x) + " × " + (y % 10) + " puis " + nb(x) + " × " + (y - (y % 10)) + " (décalage d'un rang), puis j'additionne les deux lignes." }; };
  return {
    competence: "Multiplier un nombre entier par un nombre à deux chiffres.",
    definition: "Multiplier par 23, c'est multiplier par 3, puis par 20, et ajouter : 23 = 20 + 3.",
    procedure: ["Je multiplie par le chiffre des unités (1re ligne).", "Je multiplie par le chiffre des dizaines : j'écris d'abord un 0 aux unités (2e ligne).", "J'additionne les deux lignes.", "Je vérifie avec un ordre de grandeur."],
    regles: ["Multiplier par 20, c'est multiplier par 2 puis par 10.", "Le 0 de la deuxième ligne n'est pas à oublier.", "J'additionne les produits partiels."],
    exemple: { enonce: "Calcule " + nb(a) + " × " + b + ".", etapes: [nb(a) + " × " + (b % 10) + " = " + nb(a * (b % 10)), nb(a) + " × " + (b - b % 10) + " = " + nb(a * (b - b % 10)), "Total : " + nb(a * (b % 10)) + " + " + nb(a * (b - b % 10)) + " = " + nb(a * b)], reponse: nb(a * b) },
    pre: [{ q: "34 × 10 = ?", r: "340" }, { q: "12 × 3 = ?", r: "36" }, { q: "45 × 20 = ?", r: "900" }],
    gui: [ex(), ex(), ex()], aut: [ex(), ex(), ex(), ex()],
    pb: (() => { const p = R.ent(12, 35), n = R.ent(14, 28); return { q: "Une école commande " + n + " paquets de " + p + " crayons. Combien de crayons ?", r: nb(p * n) + " crayons", e: p + " × " + n + " = " + nb(p * n) + "." }; })(),
    tic: (() => { const x = R.ent(100, 400), y = R.ent(11, 25); return [{ q: nb(x) + " × " + y, r: nb(x * y) }, { q: "56 × 10", r: "560" }, { q: "25 × 12", r: "300" }]; })(),
    err: [{ erreur: "Pas de décalage (0 oublié) sur la 2e ligne.", cause: "L'élève multiplie par 2 au lieu de 20.", aide: "J'écris le 0 en couleur avant de commencer la deuxième ligne." }, { erreur: "Addition des lignes mal alignée.", cause: "Colonnes non respectées.", aide: "Papier quadrillé : un chiffre par carreau." }],
    bloc: { t: "liste", v: ["125 × 23", "125 × 3 = 375", "125 × 20 = 2 500", "375 + 2 500 = 2 875"] },
    anim: "multiplication-posee",
    projet: "Calculer le nombre de chaises d'une salle de fête (rangées × chaises par rangée)."
  };
};
T["entiers-multdiv"] = (R, niv) => { const m = T["mult-2"](R, niv), d = T["div-1"](R, niv); return Object.assign({}, m, { competence: "Multiplier et diviser des nombres entiers.", aut: [m.aut[0], m.aut[1], d.aut[0], d.aut[1]], pb: d.pb, tic: [m.tic[0], d.tic[0], m.tic[2]], err: m.err.slice(0, 1).concat(d.err) }); };

T["div-sens"] = (R) => {
  const n = R.ent(3, 6), q = R.ent(6, 12), r = R.ent(1, n - 1), a = n * q + r;
  const ex = () => { const d = R.ent(2, 9), qq = R.ent(4, 12), rr = R.ent(0, d - 1), x = d * qq + rr; return { q: "Partage " + x + " billes entre " + d + " enfants. Combien chacun ? Combien reste-t-il ?", r: qq + " billes chacun, reste " + rr, e: d + " × " + qq + " = " + d * qq + " ; " + x + " − " + d * qq + " = " + rr + " (le reste est plus petit que " + d + ")." }; };
  return {
    competence: "Comprendre le sens de la division (partage, groupement) et trouver quotient et reste.",
    definition: "Diviser, c'est partager une quantité en parts égales ou chercher combien de fois un nombre est contenu dans un autre. Ce qui ne peut pas être partagé est le reste.",
    procedure: ["Je cherche dans la table du diviseur le plus grand produit qui ne dépasse pas le nombre.", "Ce facteur est le quotient.", "Je calcule le reste : nombre − produit.", "Je vérifie : le reste est plus petit que le diviseur.", "J'écris l'égalité : nombre = diviseur × quotient + reste."],
    regles: ["Le reste est toujours plus petit que le diviseur.", "a = b × q + r.", "Je m'aide de la table de multiplication du diviseur."],
    exemple: { enonce: "On partage " + a + " dattes entre " + n + " enfants.", etapes: ["Table de " + n + " : " + n + " × " + q + " = " + n * q + " ; " + n + " × " + (q + 1) + " = " + n * (q + 1) + " (trop grand).", "Quotient : " + q + " ; reste : " + a + " − " + n * q + " = " + r + ".", "Égalité : " + a + " = " + n + " × " + q + " + " + r + "."], reponse: "Chaque enfant reçoit " + q + " dattes ; il en reste " + r + "." },
    pre: [{ q: "6 × 7 = ?", r: "42" }, { q: "Dans la table de 5, quel produit est le plus proche de 37 sans le dépasser ?", r: "35 (5 × 7)" }, { q: "20 − 18 = ?", r: "2" }],
    gui: [ex(), ex(), ex()], aut: [ex(), ex(), ex(), ex()],
    pb: (() => { const d = R.ent(4, 8), qq = R.ent(5, 9), rr = R.ent(1, d - 1), x = d * qq + rr; return { q: "Il y a " + x + " élèves. Une voiture transporte " + d + " élèves. Combien de voitures faut-il pour transporter tous les élèves ?", r: (qq + 1) + " voitures", e: x + " = " + d + " × " + qq + " + " + rr + " : il reste " + rr + " élève(s), il faut une voiture de plus : " + (qq + 1) + "." }; })(),
    tic: [{ q: "29 ÷ 4 : quotient et reste ?", r: "q = 7, r = 1" }, { q: "45 ÷ 5 ?", r: "9, reste 0" }, { q: "Complète : 38 = 6 × … + …", r: "38 = 6 × 6 + 2" }],
    err: [{ erreur: "Reste plus grand que le diviseur.", cause: "Quotient trop petit.", aide: "Je compare le reste au diviseur : s'il est plus grand, je peux encore donner une part à chacun." }, { erreur: "Le reste est ignoré dans le problème.", cause: "Le sens de la question n'est pas lu.", aide: "Je me demande : que fait-on des éléments restants ?" }],
    bloc: { t: "cartes", v: ["29 dattes", "4 enfants", "4 × 7 = 28", "reste 1"] },
    anim: "division-partage",
    projet: "Organiser le partage du goûter de la classe en parts égales."
  };
};
T["div-1"] = (R) => {
  const d = R.ent(3, 9), q = R.ent(102, 640), r = R.ent(0, d - 1), a = d * q + r;
  const ex = () => { const dd = R.ent(2, 9), qq = R.ent(41, 999), rr = R.ent(0, dd - 1), x = dd * qq + rr; return { q: nb(x) + " ÷ " + dd + " = ?", r: "q = " + nb(qq) + (rr ? ", r = " + rr : ", r = 0"), e: "Vérification : " + dd + " × " + nb(qq) + (rr ? " + " + rr : "") + " = " + nb(x) + "." }; };
  return {
    competence: "Diviser un nombre entier par un nombre à un chiffre (technique posée).",
    definition: "La division posée partage le nombre rang par rang, en commençant par la gauche : centaines, puis dizaines, puis unités.",
    procedure: ["Je cherche combien de chiffres aura le quotient (je prends les premiers chiffres ≥ diviseur).", "Je divise, j'écris le chiffre du quotient, je multiplie et je soustrais.", "J'abaisse le chiffre suivant.", "Je recommence jusqu'au dernier chiffre.", "Je vérifie : diviseur × quotient + reste = dividende."],
    regles: ["Je commence par la gauche.", "Après chaque soustraction, le reste est plus petit que le diviseur.", "Je vérifie par la multiplication."],
    exemple: { enonce: "Calcule " + nb(a) + " ÷ " + d + ".", etapes: ["Je divise rang par rang en abaissant les chiffres.", "Quotient : " + nb(q) + " ; reste : " + r + ".", "Vérification : " + d + " × " + nb(q) + " + " + r + " = " + nb(a) + "."], reponse: nb(a) + " = " + d + " × " + nb(q) + " + " + r },
    pre: [{ q: "Dans 17, combien de fois 3 ?", r: "5 fois (reste 2)" }, { q: "8 × 6 = ?", r: "48" }, { q: "52 − 48 = ?", r: "4" }],
    gui: [ex(), ex(), ex()], aut: [ex(), ex(), ex(), ex()],
    pb: (() => { const dd = R.ent(3, 8), qq = R.ent(40, 160), x = dd * qq; return { q: "Une ferme range " + nb(x) + " œufs dans des boîtes de " + dd + ". Combien de boîtes remplit-elle ?", r: nb(qq) + " boîtes", e: nb(x) + " ÷ " + dd + " = " + nb(qq) + "." }; })(),
    tic: (() => { const dd = R.ent(3, 9), qq = R.ent(50, 200), x = dd * qq; return [{ q: nb(x) + " ÷ " + dd, r: nb(qq) }, { q: "96 ÷ 4", r: "24" }, { q: "157 ÷ 5", r: "q = 31, r = 2" }]; })(),
    err: [{ erreur: "Un zéro oublié au quotient (408 ÷ 4 = 12).", cause: "L'élève saute un rang quand le chiffre abaissé est plus petit que le diviseur.", aide: "Pour chaque chiffre abaissé, j'écris un chiffre au quotient, même 0." }, { erreur: "Reste supérieur au diviseur.", cause: "Chiffre du quotient trop petit.", aide: "Je compare toujours le reste au diviseur avant d'abaisser." }],
    bloc: { t: "liste", v: ["845 ÷ 5", "8 ÷ 5 → 1, reste 3", "34 ÷ 5 → 6, reste 4", "45 ÷ 5 → 9, reste 0", "Quotient : 169"] },
    anim: "division-posee",
    projet: "Préparer des sachets de bonbons identiques pour la fête de l'école."
  };
};
T["div-2"] = (R) => {
  const d = R.ent(12, 35), q = R.ent(12, 48), r = R.ent(0, d - 1), a = d * q + r;
  const ex = () => { const dd = R.ent(11, 45), qq = R.ent(11, 60), rr = R.ent(0, dd - 1), x = dd * qq + rr; return { q: nb(x) + " ÷ " + dd + " = ?", r: "q = " + qq + ", r = " + rr, e: "J'estime avec la table du diviseur arrondi, puis je vérifie : " + dd + " × " + qq + " + " + rr + " = " + nb(x) + "." }; };
  return {
    competence: "Diviser par un nombre à deux chiffres et résoudre des problèmes de division.",
    definition: "Pour diviser par un nombre à deux chiffres, j'estime chaque chiffre du quotient en arrondissant le diviseur.",
    procedure: ["J'écris le « répertoire » du diviseur (× 1, × 2, × 5, × 10) pour m'aider.", "Je prends assez de chiffres du dividende.", "J'estime le chiffre du quotient, je multiplie, je soustrais.", "J'abaisse et je recommence.", "Je vérifie : d × q + r = a, avec r < d."],
    regles: ["Le répertoire du diviseur évite les essais au hasard.", "r < d.", "Je vérifie par la multiplication."],
    exemple: { enonce: "Calcule " + nb(a) + " ÷ " + d + ".", etapes: ["Répertoire : " + d + " × 2 = " + 2 * d + " ; × 5 = " + 5 * d + " ; × 10 = " + 10 * d + ".", "Quotient : " + q + " ; reste : " + r + ".", "Vérification : " + d + " × " + q + " + " + r + " = " + nb(a) + "."], reponse: "q = " + q + ", r = " + r },
    pre: [{ q: "24 × 10 = ?", r: "240" }, { q: "24 × 5 = ?", r: "120" }, { q: "Arrondis 38 à la dizaine.", r: "40" }],
    gui: [ex(), ex(), ex()], aut: [ex(), ex(), ex(), ex()],
    pb: (() => { const dd = R.ent(20, 30), qq = R.ent(12, 20), x = dd * qq; return { q: "Un car contient " + dd + " places. Combien de cars pour " + nb(x) + " supporters ?", r: qq + " cars", e: nb(x) + " ÷ " + dd + " = " + qq + " (reste 0)." }; })(),
    tic: [{ q: "390 ÷ 13", r: "30" }, { q: "500 ÷ 24", r: "q = 20, r = 20" }, { q: "Vérifie : 25 × 16 + 7 = ?", r: "407" }],
    err: [{ erreur: "Estimation hasardeuse du quotient.", cause: "Pas d'appui sur un répertoire.", aide: "Je construis d'abord le répertoire du diviseur." }, { erreur: "Reste ≥ diviseur.", cause: "Quotient sous-estimé.", aide: "Je compare le reste au diviseur avant de continuer." }],
    bloc: { t: "tableau", v: { entetes: ["× 1", "× 2", "× 5", "× 10"], lignes: [["24", "48", "120", "240"]] } },
    anim: "division-posee",
    projet: "Organiser une sortie : calculer le nombre de cars et de repas."
  };
};

T["fractions-lire"] = (R) => {
  const d = R.choix([4, 5, 6, 8]), n = R.ent(1, d - 1);
  const ex = () => { const dd = R.choix([2, 3, 4, 5, 6, 8, 10]), nn = R.ent(1, dd - 1); return { q: "Une bande est partagée en " + dd + " parts égales. " + nn + " parts sont coloriées. Quelle fraction ?", r: fr(nn, dd), e: "Le dénominateur dit en combien de parts égales on partage (" + dd + ") ; le numérateur dit combien on en prend (" + nn + ")." }; };
  return {
    competence: "Lire, écrire et représenter une fraction.",
    definition: "Une fraction désigne une partie d'une unité partagée en parts égales. Dans 3/4, 4 (dénominateur) est le nombre de parts égales, 3 (numérateur) le nombre de parts prises.",
    procedure: ["Je vérifie que les parts sont égales.", "Je compte le nombre total de parts : c'est le dénominateur.", "Je compte les parts coloriées : c'est le numérateur.", "J'écris la fraction et je la lis : 3/4 « trois quarts »."],
    regles: ["Les parts doivent être égales.", "Dénominateur en bas, numérateur en haut.", "1/2 un demi, 1/3 un tiers, 1/4 un quart."],
    exemple: { enonce: "Une pizza est coupée en " + d + " parts égales ; on en mange " + n + ".", etapes: ["Nombre de parts égales : " + d + " → dénominateur.", "Parts mangées : " + n + " → numérateur."], reponse: "On a mangé " + fr(n, d) + " de la pizza." },
    pre: [{ q: "Partage un carré en 4 parts égales (dessin).", r: "4 carrés ou 4 triangles égaux" }, { q: "La moitié de 10 ?", r: "5" }, { q: "Combien de parts dans une orange coupée en 2 ?", r: "2" }],
    gui: [ex(), ex(), { q: "Écris en lettres : 2/3.", r: "deux tiers", e: "3 → tiers ; 2 parts prises." }],
    aut: [ex(), ex(), { q: "Écris en chiffres : cinq huitièmes.", r: "5/8", e: "« huitièmes » → 8 en bas ; « cinq » → 5 en haut." }, { q: "Colorie 3/5 d'une bande de 5 cases.", r: "3 cases sur 5", e: "Le dénominateur 5 = nombre de cases." }],
    pb: { q: "Mina a lu 2 chapitres d'un livre qui en compte 7. Quelle fraction du livre a-t-elle lue ?", r: "2/7", e: "Le livre = 7 parts (chapitres) ; 2 lues." },
    tic: [{ q: "Bande de 6 cases, 5 coloriées : fraction ?", r: "5/6" }, { q: "Écris en lettres : 3/4", r: "trois quarts" }, { q: "Écris en chiffres : un tiers", r: "1/3" }],
    err: [{ erreur: "Inverser numérateur et dénominateur.", cause: "Rôle des deux nombres non compris.", aide: "Phrase-clé : « en bas, en combien on coupe ; en haut, combien on prend »." }, { erreur: "Accepter des parts inégales.", cause: "Partage non vérifié.", aide: "Je superpose les parts découpées pour vérifier qu'elles sont égales." }],
    bloc: { t: "bandes", v: [{ parts: d, colorees: n, label: fr(n, d) }] },
    anim: "fraction-bande",
    projet: "Créer un « mur des fractions » avec des bandes de papier pliées."
  };
};
T["fractions-egales"] = (R) => {
  const d = R.choix([2, 3, 4, 5]), n = R.ent(1, d - 1), k = R.ent(2, 4);
  const ex = () => { const dd = R.choix([2, 3, 4, 5, 6]), nn = R.ent(1, dd - 1), kk = R.ent(2, 5); return { q: fr(nn, dd) + " = …/" + dd * kk, r: fr(nn * kk, dd * kk), e: "Le dénominateur est multiplié par " + kk + " ; je multiplie aussi le numérateur par " + kk + "." }; };
  const add = () => { const dd = R.choix([5, 6, 7, 8, 9, 10]), a = R.ent(1, dd - 2), b = R.ent(1, dd - a - 1); return { q: fr(a, dd) + " + " + fr(b, dd) + " = ?", r: fr(a + b, dd), e: "Même dénominateur : j'additionne les numérateurs et je garde le dénominateur." }; };
  return {
    competence: "Reconnaître des fractions égales ; additionner et soustraire des fractions de même dénominateur.",
    definition: "Deux fractions sont égales si elles représentent la même part : 1/2 = 2/4 = 3/6. On obtient une fraction égale en multipliant (ou divisant) le numérateur et le dénominateur par le même nombre.",
    procedure: ["Pour une fraction égale : je multiplie le haut et le bas par le même nombre.", "Pour additionner deux fractions de même dénominateur : j'additionne les numérateurs.", "Je garde le dénominateur.", "Je vérifie sur une bande."],
    regles: ["Même nombre en haut et en bas.", "On n'additionne jamais les dénominateurs.", "a/d + b/d = (a + b)/d."],
    exemple: { enonce: "Compare " + fr(n, d) + " et " + fr(n * k, d * k) + ", puis calcule 2/7 + 3/7.", etapes: [fr(n, d) + " : je multiplie 1 et 2 termes par " + k + " → " + fr(n * k, d * k) + ".", "Les deux bandes ont la même longueur coloriée.", "2/7 + 3/7 : 2 + 3 = 5 septièmes."], reponse: fr(n, d) + " = " + fr(n * k, d * k) + " ; 2/7 + 3/7 = 5/7" },
    pre: [{ q: "Lis : 3/5", r: "trois cinquièmes" }, { q: "2 × 4 = ?", r: "8" }, { q: "Colorie 1/2 d'une bande de 4 cases : combien de cases ?", r: "2" }],
    gui: [ex(), ex(), add()], aut: [ex(), add(), add(), (() => { const dd = R.choix([6, 8, 9]), a = R.ent(4, dd - 1), b = R.ent(1, a - 1); return { q: fr(a, dd) + " − " + fr(b, dd) + " = ?", r: fr(a - b, dd), e: "Je soustrais les numérateurs et je garde le dénominateur." }; })()],
    pb: { q: "Karim mange 2/8 d'un gâteau et sa sœur 3/8. Quelle fraction ont-ils mangée ? Quelle fraction reste-t-il ?", r: "5/8 mangés ; 3/8 restent", e: "2/8 + 3/8 = 5/8 ; le gâteau entier = 8/8 ; 8/8 − 5/8 = 3/8." },
    tic: [{ q: "1/3 = …/6", r: "2/6" }, { q: "3/9 + 4/9", r: "7/9" }, { q: "5/6 − 2/6", r: "3/6 (= 1/2)" }],
    err: [{ erreur: "Additionner les dénominateurs (2/7 + 3/7 = 5/14).", cause: "L'élève applique l'addition aux deux termes.", aide: "Bandes de 7 cases : 2 cases + 3 cases = 5 cases… sur une bande qui a toujours 7 cases." }, { erreur: "Multiplier seulement le dénominateur.", cause: "Règle incomplète.", aide: "Flèches « × 2 » dessinées en haut ET en bas." }],
    bloc: { t: "bandes", v: [{ parts: 2, colorees: 1, label: "1/2" }, { parts: 4, colorees: 2, label: "2/4" }, { parts: 8, colorees: 4, label: "4/8" }] },
    anim: "fractions-egales",
    projet: "Jeu de dominos des fractions égales."
  };
};
T["fractions-simplifier"] = (R) => {
  const ex = () => { const dd = R.choix([2, 3, 4, 5]), nn = R.ent(1, dd - 1), kk = R.ent(2, 6); return { q: "Simplifie " + fr(nn * kk, dd * kk), r: fr(nn / pgcd(nn, dd), dd / pgcd(nn, dd)), e: "Je divise le numérateur et le dénominateur par " + kk * pgcd(nn, dd) + " (diviseur commun)." }; };
  const base = T["fractions-lire"](R);
  return Object.assign({}, base, {
    competence: "Lire, écrire, représenter et simplifier une fraction.",
    procedure: base.procedure.concat(["Pour simplifier : je divise le numérateur et le dénominateur par un même diviseur commun.", "Je continue jusqu'à la fraction irréductible."]),
    regles: ["Les parts doivent être égales.", "Simplifier = diviser en haut et en bas par le même nombre.", "La fraction simplifiée représente la même part."],
    exemple: { enonce: "Simplifie 12/18.", etapes: ["12 et 18 sont dans la table de 6.", "12 ÷ 6 = 2 ; 18 ÷ 6 = 3."], reponse: "12/18 = 2/3" },
    gui: [base.gui[0], ex(), ex()], aut: [ex(), ex(), ex(), base.aut[1]],
    tic: [{ q: "Simplifie 6/8", r: "3/4" }, { q: "Simplifie 10/15", r: "2/3" }, { q: "Écris en lettres : 7/10", r: "sept dixièmes" }],
    err: base.err.concat([{ erreur: "Diviser seulement le numérateur.", cause: "Règle incomplète.", aide: "Je trace les flèches « ÷ » en haut et en bas avant d'écrire." }]),
    bloc: { t: "bandes", v: [{ parts: 6, colorees: 4, label: "4/6" }, { parts: 3, colorees: 2, label: "2/3" }] },
    anim: "fractions-egales"
  });
};
T["fractions-mult"] = (R) => {
  const ex = () => { const a = R.ent(1, 5), b = R.ent(a + 1, 9), c = R.ent(1, 5), d = R.ent(c + 1, 9); const n = a * c, m = b * d, g = pgcd(n, m); return { q: fr(a, b) + " × " + fr(c, d) + " = ?", r: fr(n, m) + (g > 1 ? " = " + fr(n / g, m / g) : ""), e: "Numérateurs : " + a + " × " + c + " = " + n + " ; dénominateurs : " + b + " × " + d + " = " + m + (g > 1 ? " ; je simplifie par " + g : "") + "." }; };
  const exE = () => { const a = R.ent(1, 4), b = R.ent(a + 1, 7), k = R.ent(2, 6); return { q: k + " × " + fr(a, b) + " = ?", r: fr(k * a, b), e: "Je multiplie seulement le numérateur par " + k + "." }; };
  return {
    competence: "Multiplier une fraction par un entier et par une fraction.",
    definition: "Multiplier deux fractions : on multiplie les numérateurs entre eux et les dénominateurs entre eux. Prendre 1/2 de 3/4, c'est calculer 1/2 × 3/4.",
    procedure: ["Fraction × entier : je multiplie le numérateur par l'entier.", "Fraction × fraction : numérateur × numérateur, dénominateur × dénominateur.", "Je simplifie si possible."],
    regles: ["a/b × c/d = (a × c)/(b × d).", "« de » se traduit souvent par « × ».", "Je simplifie le résultat."],
    exemple: { enonce: "Calcule 2/3 × 3/5.", etapes: ["2 × 3 = 6 ; 3 × 5 = 15 → 6/15.", "6 et 15 sont divisibles par 3 → 2/5."], reponse: "2/3 × 3/5 = 6/15 = 2/5" },
    pre: [{ q: "Simplifie 4/8", r: "1/2" }, { q: "3 × 7 = ?", r: "21" }, { q: "1/4 + 1/4 + 1/4 = ?", r: "3/4" }],
    gui: [exE(), ex(), ex()], aut: [exE(), ex(), ex(), ex()],
    pb: { q: "Un champ a une surface de 3/4 d'hectare. On cultive les 2/3 du champ en blé. Quelle fraction d'hectare est en blé ?", r: "1/2 hectare", e: "2/3 × 3/4 = 6/12 = 1/2." },
    tic: [{ q: "4 × 2/9", r: "8/9" }, { q: "1/2 × 3/5", r: "3/10" }, { q: "2/3 × 3/4", r: "6/12 = 1/2" }],
    err: [{ erreur: "Multiplier aussi le dénominateur par l'entier (3 × 2/5 = 6/15).", cause: "Confusion avec les fractions égales.", aide: "Je dessine 3 fois la bande de 2/5 : 6 cinquièmes." }, { erreur: "Additionner au lieu de multiplier.", cause: "Opération mal choisie.", aide: "Je souligne le mot « de » et je le remplace par « × »." }],
    bloc: { t: "bandes", v: [{ parts: 4, colorees: 3, label: "3/4" }, { parts: 12, colorees: 6, label: "2/3 de 3/4 = 6/12" }] },
    anim: "fraction-de-fraction",
    projet: "Recette : multiplier les quantités (fractions) pour la moitié de la classe."
  };
};
T["fractions-div"] = (R) => {
  const ex = () => { const a = R.ent(1, 6), b = R.ent(a + 1, 9), k = R.ent(2, 5); const g = pgcd(a, b * k); return { q: fr(a, b) + " ÷ " + k + " = ?", r: fr(a, b * k) + (g > 1 ? " = " + fr(a / g, b * k / g) : ""), e: "Diviser par " + k + ", c'est multiplier le dénominateur par " + k + " (prendre 1/" + k + " de la fraction)." }; };
  const exF = () => { const a = R.ent(1, 5), b = R.ent(a + 1, 8), c = R.ent(1, 4), d = R.ent(c + 1, 6); const n = a * d, m = b * c, g = pgcd(n, m); return { q: fr(a, b) + " ÷ " + fr(c, d) + " = ?", r: fr(n, m) + (g > 1 ? " = " + fr(n / g, m / g) : ""), e: "Diviser par " + fr(c, d) + ", c'est multiplier par son inverse " + fr(d, c) + " : " + fr(a, b) + " × " + fr(d, c) + "." }; };
  return {
    competence: "Diviser une fraction par un entier et par une fraction.",
    definition: "Diviser une fraction par un entier k, c'est la partager en k parts égales : a/b ÷ k = a/(b × k). Diviser par une fraction, c'est multiplier par son inverse.",
    procedure: ["Fraction ÷ entier : je multiplie le dénominateur par l'entier.", "Fraction ÷ fraction : je multiplie par l'inverse de la deuxième fraction.", "Je simplifie."],
    regles: ["a/b ÷ k = a/(b × k).", "L'inverse de c/d est d/c.", "a/b ÷ c/d = a/b × d/c."],
    exemple: { enonce: "On partage 3/4 d'une tarte entre 3 enfants. Quelle part pour chacun ?", etapes: ["3/4 ÷ 3 = 3/(4 × 3) = 3/12.", "Je simplifie par 3 : 1/4."], reponse: "Chaque enfant reçoit 1/4 de la tarte." },
    pre: [{ q: "2/5 × 3 = ?", r: "6/5" }, { q: "Inverse de 3/7 ?", r: "7/3" }, { q: "Simplifie 3/12", r: "1/4" }],
    gui: [ex(), ex(), exF()], aut: [ex(), exF(), exF(), ex()],
    pb: { q: "Avec 3/4 de litre de jus, on remplit des verres de 1/8 de litre. Combien de verres ?", r: "6 verres", e: "3/4 ÷ 1/8 = 3/4 × 8/1 = 24/4 = 6." },
    tic: [{ q: "2/3 ÷ 2", r: "2/6 = 1/3" }, { q: "1/2 ÷ 1/4", r: "2" }, { q: "Inverse de 5/2", r: "2/5" }],
    err: [{ erreur: "Diviser le numérateur et le dénominateur par l'entier.", cause: "Confusion avec la simplification.", aide: "Bande de 3/4 partagée en 3 : chaque part est plus petite, le dénominateur grandit." }, { erreur: "Inverser la première fraction.", cause: "Règle mal mémorisée.", aide: "Je garde la première, je change ÷ en ×, je retourne la deuxième." }],
    bloc: { t: "liste", v: ["Je garde la 1re fraction", "Je change ÷ en ×", "Je retourne la 2e fraction", "3/4 ÷ 1/8 = 3/4 × 8/1 = 6"] },
    anim: "fraction-de-fraction",
    projet: "Remplir des gobelets : combien de verres avec une bouteille ?"
  };
};
T["fractions-problemes"] = (R, niv) => { const m = T["fractions-mult"](R, niv), d = T["fractions-div"](R, niv), s = T["fractions-simplifier"](R, niv); return Object.assign({}, m, { competence: "Résoudre des problèmes avec des fractions.", gui: [s.aut[0], m.aut[1], d.aut[0]], aut: [m.aut[2], d.aut[1], s.aut[1], d.aut[3]], pb: d.pb, tic: [s.tic[0], m.tic[1], d.tic[1]], err: m.err.concat(d.err.slice(0, 1)) }); };
T["fraction-quantite"] = (R) => {
  const ex = () => { const d = R.choix([2, 3, 4, 5, 10]), n = R.ent(1, d - 1), q = d * R.ent(3, 20); return { q: "Calcule " + fr(n, d) + " de " + q + ".", r: nb(q / d * n), e: q + " ÷ " + d + " = " + q / d + " (une part) ; × " + n + " = " + q / d * n + "." }; };
  return {
    competence: "Calculer une fraction d'une quantité.",
    definition: "Calculer 3/4 de 20, c'est partager 20 en 4 parts égales et en prendre 3.",
    procedure: ["Je divise la quantité par le dénominateur (une part).", "Je multiplie par le numérateur.", "J'écris l'unité."],
    regles: ["÷ dénominateur, puis × numérateur.", "1/2 de 18 = 9.", "Le résultat a l'unité de la quantité."],
    exemple: { enonce: "3/4 des 24 élèves vont à la sortie. Combien d'élèves ?", etapes: ["24 ÷ 4 = 6 : une part.", "6 × 3 = 18."], reponse: "18 élèves." },
    pre: [{ q: "24 ÷ 4 = ?", r: "6" }, { q: "6 × 3 = ?", r: "18" }, { q: "La moitié de 30 ?", r: "15" }],
    gui: [ex(), ex(), ex()], aut: [ex(), ex(), ex(), ex()],
    pb: { q: "Un fermier a 60 moutons. Il en vend les 2/5. Combien en vend-il ? Combien en reste-t-il ?", r: "24 vendus ; 36 restent", e: "60 ÷ 5 = 12 ; 12 × 2 = 24 ; 60 − 24 = 36." },
    tic: [{ q: "1/3 de 27", r: "9" }, { q: "3/4 de 40", r: "30" }, { q: "2/5 de 50 DH", r: "20 DH" }],
    err: [{ erreur: "Diviser par le numérateur.", cause: "Rôles inversés.", aide: "Je dessine la quantité en 4 parts (dénominateur) avant de colorier." }, { erreur: "S'arrêter à une part.", cause: "Étape 2 oubliée.", aide: "Je relis la fraction : combien de parts je prends ?" }],
    bloc: { t: "bandes", v: [{ parts: 4, colorees: 3, label: "3/4 de 24 = 18" }] },
    anim: "fraction-quantite",
    projet: "Enquête : quelle fraction de la classe aime chaque sport ?"
  };
};

T["decimaux-lire"] = (R) => {
  const ex = () => { const e = R.ent(0, 99), d = R.ent(1, 99); const x = e + d / 100; return { q: "Écris sous forme de nombre décimal : " + e + " unité(s) et " + d + " centième(s).", r: nb(x), e: d + " centièmes = " + (d >= 10 ? Math.floor(d / 10) + " dixièmes et " + (d % 10) + " centièmes" : "0 dixième et " + d + " centièmes") + "." }; };
  return {
    competence: "Lire, écrire et décomposer des nombres décimaux.",
    definition: "Un nombre décimal a une partie entière et une partie décimale séparées par une virgule : 3,47 = 3 unités, 4 dixièmes, 7 centièmes.",
    procedure: ["Je repère la virgule : à gauche la partie entière, à droite la partie décimale.", "Le premier chiffre après la virgule : les dixièmes ; le deuxième : les centièmes.", "Je lis : « trois virgule quarante-sept » ou « trois unités et quarante-sept centièmes ».", "Je place le nombre sur une droite graduée."],
    regles: ["1 unité = 10 dixièmes = 100 centièmes.", "La virgule sépare les unités des dixièmes.", "3,5 = 3,50."],
    exemple: { enonce: "Décompose 12,36.", etapes: ["Partie entière : 12.", "3 dixièmes, 6 centièmes.", "12,36 = 12 + 3/10 + 6/100."], reponse: "12,36 = 12 unités, 3 dixièmes, 6 centièmes." },
    pre: [{ q: "Écris 7/10 en lettres.", r: "sept dixièmes" }, { q: "Combien de centimes dans 1 DH ?", r: "100" }, { q: "Écris 45 centimes en DH.", r: "0,45 DH" }],
    gui: [ex(), ex(), { q: "Lis : 4,08", r: "quatre virgule zéro huit (4 unités et 8 centièmes)", e: "Le 0 dit qu'il n'y a aucun dixième." }],
    aut: [ex(), ex(), { q: "Écris le nombre : 5 + 2/10 + 9/100", r: "5,29", e: "dixièmes au 1er rang, centièmes au 2e rang." }, { q: "Quel est le chiffre des dixièmes dans 27,64 ?", r: "6", e: "Premier chiffre après la virgule." }],
    pb: { q: "Un cahier coûte 7 DH et 50 centimes, un stylo 3 DH et 5 centimes. Écris les deux prix avec une virgule.", r: "7,50 DH et 3,05 DH", e: "5 centimes = 0,05 DH (et non 0,5)." },
    tic: [{ q: "Chiffre des centièmes de 8,73 ?", r: "3" }, { q: "Écris : 2 unités et 4 dixièmes", r: "2,4" }, { q: "3,05 ou 3,5 : lequel a 5 dixièmes ?", r: "3,5" }],
    err: [{ erreur: "Écrire 3,5 pour 3 unités et 5 centièmes.", cause: "Rang des centièmes non compris.", aide: "Tableau de numération avec colonnes « dixièmes » et « centièmes » et 0 obligatoire." }, { erreur: "Lire 4,08 « quatre virgule huit ».", cause: "Le 0 est ignoré.", aide: "Je lis rang par rang : 0 dixième, 8 centièmes." }],
    bloc: { t: "tableau", v: { entetes: ["Dizaines", "Unités", ",", "Dixièmes", "Centièmes"], lignes: [["1", "2", ",", "3", "6"]] } },
    anim: "decimaux-droite",
    projet: "Étiquetage des prix d'un petit marché de la classe."
  };
};
T["decimaux-addsous"] = (R) => {
  const ex = (op) => { const a = arr(R.ent(100, 9999) / 100), b = arr(R.ent(100, 4999) / 100); const [x, y] = op === "−" ? [Math.max(a, b), Math.min(a, b)] : [a, b]; const r = op === "−" ? arr(x - y) : arr(x + y); return { q: nb(x) + " " + op + " " + nb(y) + " = ?", r: nb(r), e: "J'aligne les virgules (je complète par des 0 si besoin) et je calcule comme pour les entiers ; la virgule du résultat est sous les autres." }; };
  return {
    competence: "Additionner et soustraire des nombres décimaux.",
    definition: "Pour additionner ou soustraire des décimaux, on aligne les virgules : dixièmes sous dixièmes, centièmes sous centièmes.",
    procedure: ["J'écris les nombres en alignant les virgules.", "Je complète avec des 0 pour avoir le même nombre de chiffres après la virgule.", "Je calcule comme avec des entiers.", "Je place la virgule du résultat sous les autres virgules.", "Je vérifie avec un ordre de grandeur."],
    regles: ["Virgule sous virgule.", "12,5 = 12,50.", "La virgule du résultat est alignée."],
    exemple: { enonce: "Calcule 12,5 + 3,47 puis 20 − 7,35.", etapes: ["12,50 + 3,47 = 15,97.", "20,00 − 7,35 = 12,65.", "Ordres de grandeur : 13 + 3 = 16 ; 20 − 7 = 13."], reponse: "15,97 et 12,65" },
    pre: [{ q: "Écris 12,5 avec deux chiffres après la virgule.", r: "12,50" }, { q: "47 + 38 = ?", r: "85" }, { q: "Chiffre des dixièmes de 3,47 ?", r: "4" }],
    gui: [ex("+"), ex("+"), ex("−")], aut: [ex("+"), ex("−"), ex("−"), ex("+")],
    pb: (() => { const a = arr(R.ent(1200, 3500) / 100), b = arr(R.ent(500, 1500) / 100); return { q: "Leila achète un livre à " + nb(a) + " DH et un compas à " + nb(b) + " DH. Elle paie avec un billet de 100 DH. Combien lui rend-on ?", r: nb(arr(100 - a - b)) + " DH", e: nb(a) + " + " + nb(b) + " = " + nb(arr(a + b)) + " ; 100 − " + nb(arr(a + b)) + " = " + nb(arr(100 - a - b)) + "." }; })(),
    tic: [{ q: "4,5 + 2,35", r: "6,85" }, { q: "10 − 3,6", r: "6,4" }, { q: "7,08 + 0,92", r: "8" }],
    err: [{ erreur: "Aligner à droite (12,5 + 3,47 = 4,72…).", cause: "Méthode des entiers appliquée sans la virgule.", aide: "Je trace une ligne verticale rouge pour les virgules." }, { erreur: "Oublier le 0 (20 − 7,35 → 13,35).", cause: "Les centièmes manquants ne sont pas complétés.", aide: "J'écris 20,00 avant de calculer." }],
    bloc: { t: "liste", v: ["  12,50", "+  3,47", "= 15,97"] },
    anim: "decimaux-virgule",
    projet: "Tenir les comptes d'une petite coopérative scolaire."
  };
};
T["decimaux-comparer"] = (R) => {
  const ex = () => { const a = arr(R.ent(100, 999) / 100), b = arr(a + R.choix([-1, 1]) * R.ent(1, 40) / 100); return { q: "Compare " + nb(a) + " et " + nb(b) + ".", r: nb(a) + (a < b ? " < " : " > ") + nb(b), e: "Même partie entière ? Je compare les dixièmes, puis les centièmes (j'écris le même nombre de chiffres)." }; };
  return {
    competence: "Comparer, ranger et encadrer des nombres décimaux.",
    definition: "Pour comparer deux décimaux, on compare d'abord les parties entières, puis les dixièmes, puis les centièmes.",
    procedure: ["Je compare les parties entières.", "Si elles sont égales, j'écris les deux nombres avec le même nombre de décimales.", "Je compare les dixièmes, puis les centièmes.", "Je place les nombres sur une droite graduée pour vérifier."],
    regles: ["2,5 > 2,35 car 2,50 > 2,35.", "Le nombre de chiffres ne dit pas qui est le plus grand.", "Sur la droite, le plus grand est à droite."],
    exemple: { enonce: "Range : 3,4 ; 3,15 ; 3,09 ; 3,5.", etapes: ["Même partie entière 3.", "J'écris : 3,40 ; 3,15 ; 3,09 ; 3,50.", "Je compare les décimales : 09 < 15 < 40 < 50."], reponse: "3,09 < 3,15 < 3,4 < 3,5" },
    pre: [{ q: "Compare 315 et 340.", r: "315 < 340" }, { q: "Écris 3,4 avec 2 décimales.", r: "3,40" }, { q: "Chiffre des dixièmes de 3,15 ?", r: "1" }],
    gui: [ex(), ex(), ex()], aut: [ex(), ex(), { q: "Range du plus petit au plus grand : 5,2 ; 5,19 ; 5,02", r: "5,02 < 5,19 < 5,2", e: "5,20 ; 5,19 ; 5,02." }, { q: "Encadre 7,46 entre deux dixièmes.", r: "7,4 < 7,46 < 7,5", e: "Je regarde le chiffre des dixièmes (4)." }],
    pb: { q: "Saut en longueur : Amine 3,45 m, Yasmine 3,5 m, Omar 3,08 m. Qui a gagné ?", r: "Yasmine (3,5 m)", e: "3,50 > 3,45 > 3,08." },
    tic: [{ q: "Compare 4,7 et 4,65", r: "4,7 > 4,65" }, { q: "Range : 1,2 ; 1,12 ; 1,02", r: "1,02 < 1,12 < 1,2" }, { q: "Encadre 2,38 entre deux entiers", r: "2 < 2,38 < 3" }],
    err: [{ erreur: "Croire que 3,15 > 3,4 car 15 > 4.", cause: "Partie décimale lue comme un entier.", aide: "J'écris le même nombre de décimales : 3,15 et 3,40." }, { erreur: "Placer 3,09 après 3,5.", cause: "Lecture du 9 seul.", aide: "Droite graduée en dixièmes, zoom sur les centièmes." }],
    bloc: { t: "droite", v: { min: 3, max: 3.6, pas: 0.1, points: [{ v: 3.09, l: "3,09" }, { v: 3.15, l: "3,15" }, { v: 3.4, l: "3,4" }] } },
    anim: "decimaux-droite",
    projet: "Mesurer et classer les sauts de la classe en EPS."
  };
};
T["decimaux-mult-entier"] = (R) => {
  const ex = () => { const a = arr(R.ent(105, 2999) / 100), k = R.ent(2, 9); return { q: nb(a) + " × " + k + " = ?", r: nb(arr(a * k)), e: "Je calcule sans la virgule (" + Math.round(a * 100) + " × " + k + " = " + Math.round(a * 100) * k + "), puis je remets 2 chiffres après la virgule." }; };
  const ex10 = () => { const a = arr(R.ent(105, 9999) / 100), p = R.choix([10, 100, 1000]); return { q: nb(a) + " × " + nb(p) + " = ?", r: nb(arr(a * p)), e: "Multiplier par " + nb(p) + " : la virgule se déplace de " + (String(p).length - 1) + " rang(s) vers la droite." }; };
  return {
    competence: "Multiplier un nombre décimal par un entier et par 10, 100, 1 000.",
    definition: "2,35 × 4, c'est 2,35 + 2,35 + 2,35 + 2,35. On calcule comme avec des entiers et on place la virgule pour garder le même nombre de chiffres après la virgule.",
    procedure: ["Je calcule le produit sans tenir compte de la virgule.", "Je compte les chiffres après la virgule dans le nombre décimal.", "Je place la virgule dans le résultat avec le même nombre de chiffres après la virgule.", "Par 10, 100, 1 000 : je décale la virgule de 1, 2, 3 rangs vers la droite."],
    regles: ["Autant de chiffres après la virgule dans le résultat que dans le décimal.", "× 10 : la virgule va d'un rang à droite.", "Ordre de grandeur : 2,35 × 4 ≈ 2 × 4 = 8."],
    exemple: { enonce: "Un mètre de tissu coûte 12,75 DH. Combien coûtent 6 mètres ?", etapes: ["1 275 × 6 = 7 650.", "12,75 a 2 chiffres après la virgule → 76,50.", "Ordre de grandeur : 13 × 6 = 78 ✔"], reponse: "76,50 DH" },
    pre: [{ q: "235 × 4 = ?", r: "940" }, { q: "Combien de chiffres après la virgule dans 12,75 ?", r: "2" }, { q: "35 × 10 = ?", r: "350" }],
    gui: [ex(), ex10(), ex()], aut: [ex(), ex(), ex10(), ex10()],
    pb: (() => { const p = arr(R.ent(250, 990) / 100), n = R.ent(3, 9); return { q: "Un litre de lait coûte " + nb(p) + " DH. Combien coûtent " + n + " litres ?", r: nb(arr(p * n)) + " DH", e: nb(p) + " × " + n + " = " + nb(arr(p * n)) + "." }; })(),
    tic: [{ q: "3,6 × 5", r: "18" }, { q: "0,45 × 100", r: "45" }, { q: "7,25 × 4", r: "29" }],
    err: [{ erreur: "Mettre la virgule au hasard.", cause: "Règle du nombre de décimales inconnue.", aide: "Je compte les chiffres après la virgule et je les entoure." }, { erreur: "× 10 : ajouter un 0 à la fin (2,5 × 10 = 2,50).", cause: "Règle des entiers appliquée aux décimaux.", aide: "Tableau de numération : chaque chiffre avance d'une colonne." }],
    bloc: { t: "liste", v: ["12,75 × 6", "1 275 × 6 = 7 650", "2 chiffres après la virgule", "= 76,50"] },
    anim: "decimaux-virgule",
    projet: "Calculer le budget d'un pique-nique de classe."
  };
};
T["decimaux-mult"] = (R) => {
  const ex = () => { const a = arr(R.ent(11, 99) / 10, 1), b = arr(R.ent(11, 49) / 10, 1); return { q: nb(a) + " × " + nb(b) + " = ?", r: nb(arr(a * b)), e: "Sans virgules : " + Math.round(a * 10) + " × " + Math.round(b * 10) + " = " + Math.round(a * 10) * Math.round(b * 10) + " ; 1 + 1 = 2 chiffres après la virgule." }; };
  const base = T["decimaux-mult-entier"](R);
  return Object.assign({}, base, {
    competence: "Multiplier deux nombres décimaux.",
    definition: "Pour multiplier deux décimaux, on multiplie sans les virgules puis on place dans le résultat autant de chiffres après la virgule qu'il y en a en tout dans les deux facteurs.",
    procedure: ["Je multiplie comme si les nombres étaient entiers.", "Je compte le nombre total de chiffres après la virgule dans les deux facteurs.", "Je place la virgule dans le produit.", "Je vérifie avec un ordre de grandeur."],
    regles: ["Chiffres après la virgule du produit = somme des chiffres après la virgule des facteurs.", "2,5 × 1,2 ≈ 3 × 1 = 3.", "Multiplier par 0,5, c'est prendre la moitié."],
    exemple: { enonce: "Un terrain rectangulaire mesure 12,5 m sur 4,2 m. Calcule son aire.", etapes: ["125 × 42 = 5 250.", "1 + 1 = 2 chiffres après la virgule → 52,50.", "Ordre de grandeur : 12 × 4 = 48 ✔"], reponse: "52,5 m²" },
    gui: [ex(), ex(), ex()], aut: [ex(), ex(), ex(), { q: "0,5 × 36 = ?", r: "18", e: "× 0,5 = la moitié." }],
    pb: { q: "Un kilogramme de tomates coûte 6,5 DH. Combien coûtent 2,4 kg ?", r: "15,6 DH", e: "65 × 24 = 1 560 ; 2 chiffres après la virgule → 15,60." },
    tic: [{ q: "1,5 × 2,4", r: "3,6" }, { q: "0,3 × 0,2", r: "0,06" }, { q: "4,25 × 0,1", r: "0,425" }],
    err: [{ erreur: "Compter seulement les décimales d'un facteur.", cause: "Règle incomplète.", aide: "J'entoure les chiffres après la virgule dans les DEUX facteurs." }, { erreur: "0,3 × 0,2 = 0,6.", cause: "Pas de 0 ajouté devant.", aide: "Je dois avoir 2 chiffres après la virgule : 0,06." }]
  });
};
T["decimaux-div-entier"] = (R) => {
  const ex = () => { const k = R.ent(2, 9), q = arr(R.ent(105, 999) / 100), a = arr(q * k); return { q: nb(a) + " ÷ " + k + " = ?", r: nb(q), e: "Je divise la partie entière, je place la virgule au quotient quand j'abaisse le premier chiffre des dixièmes, puis je continue." }; };
  const ex10 = () => { const a = R.ent(15, 9999), p = R.choix([10, 100, 1000]); return { q: nb(a) + " ÷ " + nb(p) + " = ?", r: nb(a / p), e: "Diviser par " + nb(p) + " : la virgule se déplace vers la gauche de " + (String(p).length - 1) + " rang(s)." }; };
  return {
    competence: "Diviser un nombre décimal par 10, 100, 1 000 et par un entier.",
    definition: "Diviser par 10, 100, 1 000 rend le nombre 10, 100, 1 000 fois plus petit : la virgule se déplace vers la gauche. Pour diviser un décimal par un entier, on place la virgule au quotient au moment où l'on abaisse les dixièmes.",
    procedure: ["÷ 10, 100, 1 000 : la virgule va de 1, 2, 3 rangs vers la gauche (j'ajoute des 0 si besoin).", "Décimal ÷ entier : je divise la partie entière.", "Quand j'abaisse le chiffre des dixièmes, j'écris la virgule au quotient.", "Je continue la division ; je vérifie par la multiplication."],
    regles: ["÷ 10 : virgule d'un rang vers la gauche.", "La virgule du quotient s'écrit en abaissant les dixièmes.", "Vérification : quotient × diviseur = dividende."],
    exemple: { enonce: "Partage 17,25 m de corde en 5 morceaux égaux.", etapes: ["17 ÷ 5 = 3, reste 2 ; j'abaisse 2 (dixièmes) → j'écris la virgule : 3,", "22 ÷ 5 = 4, reste 2 ; j'abaisse 5 → 25 ÷ 5 = 5.", "Vérification : 3,45 × 5 = 17,25 ✔"], reponse: "3,45 m" },
    pre: [{ q: "345 ÷ 5 = ?", r: "69" }, { q: "45 × 10 = ?", r: "450" }, { q: "Chiffre des dixièmes de 17,25 ?", r: "2" }],
    gui: [ex10(), ex(), ex()], aut: [ex10(), ex10(), ex(), ex()],
    pb: (() => { const k = R.ent(3, 6), q = arr(R.ent(250, 900) / 100), a = arr(q * k); return { q: k + " amis partagent une note de " + nb(a) + " DH. Combien paie chacun ?", r: nb(q) + " DH", e: nb(a) + " ÷ " + k + " = " + nb(q) + "." }; })(),
    tic: [{ q: "45,6 ÷ 10", r: "4,56" }, { q: "8 ÷ 100", r: "0,08" }, { q: "9,6 ÷ 4", r: "2,4" }],
    err: [{ erreur: "Déplacer la virgule vers la droite pour ÷ 10.", cause: "Sens du déplacement confondu.", aide: "Phrase : « je divise, le nombre devient plus petit »." }, { erreur: "Virgule oubliée au quotient.", cause: "Moment de la virgule non repéré.", aide: "Je colorie le chiffre des dixièmes : quand je l'abaisse, j'écris la virgule." }],
    bloc: { t: "tableau", v: { entetes: ["c", "d", "u", ",", "1/10", "1/100"], lignes: [["", "4", "5", ",", "6", ""], ["", "", "4", ",", "5", "6"]] } },
    anim: "decimaux-virgule",
    projet: "Partager équitablement les frais d'une sortie."
  };
};
T["decimaux-quotient"] = (R) => {
  const ex = () => { const d = R.choix([2, 4, 5, 8]), a = R.ent(11, 99); return { q: "Calcule le quotient décimal de " + a + " ÷ " + d + ".", r: nb(a / d), e: "Quand il reste quelque chose, j'écris la virgule, j'ajoute un 0 au reste et je continue." }; };
  const base = T["decimaux-div-entier"](R);
  return Object.assign({}, base, {
    competence: "Calculer le quotient décimal de deux entiers.",
    definition: "Quand une division d'entiers a un reste, on peut continuer : on écrit une virgule au quotient et on ajoute des 0 au dividende (17 = 17,00).",
    procedure: ["Je divise la partie entière.", "S'il reste quelque chose, j'écris la virgule au quotient.", "J'ajoute un 0 au reste et je continue.", "Je m'arrête quand le reste est 0 ou à la précision demandée."],
    regles: ["17 = 17,0 = 17,00.", "Virgule au quotient quand on « entre » dans les dixièmes.", "Quotient au dixième près : 1 chiffre après la virgule."],
    exemple: { enonce: "Calcule 17 ÷ 4.", etapes: ["17 ÷ 4 = 4, reste 1.", "J'écris la virgule ; 10 ÷ 4 = 2, reste 2.", "20 ÷ 4 = 5, reste 0."], reponse: "17 ÷ 4 = 4,25" },
    gui: [ex(), ex(), ex()], aut: [ex(), ex(), ex(), { q: "Calcule 10 ÷ 3 au centième près.", r: "3,33", e: "Le reste revient toujours à 1 : on s'arrête au rang demandé." }],
    pb: { q: "Un ruban de 25 m est coupé en 4 morceaux égaux. Longueur d'un morceau ?", r: "6,25 m", e: "25 ÷ 4 = 6,25." },
    tic: [{ q: "7 ÷ 2", r: "3,5" }, { q: "9 ÷ 4", r: "2,25" }, { q: "13 ÷ 5", r: "2,6" }]
  });
};
T["decimaux-div-problemes"] = (R, niv) => { const a = T["decimaux-div-entier"](R, niv), b = T["decimaux-quotient"](R, niv), m = T["decimaux-mult"](R, niv); return Object.assign({}, a, { competence: "Résoudre des problèmes de division avec des décimaux.", aut: [a.aut[2], b.aut[0], b.aut[3], m.aut[0]], pb: b.pb, tic: [a.tic[2], b.tic[1], m.tic[0]] }); };

T["proportionnalite"] = (R, niv) => {
  const ex = () => { const u = R.ent(3, 15), a = R.ent(2, 6), b = R.ent(7, 12); return { q: a + " cahiers coûtent " + a * u + " DH. Combien coûtent " + b + " cahiers ?", r: b * u + " DH", e: "Prix d'un cahier : " + a * u + " ÷ " + a + " = " + u + " DH ; " + b + " × " + u + " = " + b * u + " DH (passage par l'unité)." }; };
  return {
    competence: "Reconnaître une situation de proportionnalité et calculer une quatrième proportionnelle.",
    definition: "Deux grandeurs sont proportionnelles quand on passe de l'une à l'autre en multipliant toujours par le même nombre (le coefficient de proportionnalité).",
    procedure: ["Je range les données dans un tableau.", "Je cherche le coefficient (× ?) ou la valeur pour 1 (passage par l'unité).", "Je calcule la valeur manquante.", "Je vérifie que la situation est bien proportionnelle (prix unitaire constant)."],
    regles: ["Même coefficient pour toutes les colonnes.", "Passage par l'unité : je calcule pour 1, puis pour n.", "Si je double une grandeur, l'autre double aussi."],
    exemple: { enonce: "3 kg d'oranges coûtent 24 DH. Combien coûtent 5 kg ?", etapes: ["1 kg : 24 ÷ 3 = 8 DH.", "5 kg : 5 × 8 = 40 DH.", "Tableau : 3 → 24 ; 5 → 40 ; coefficient × 8."], reponse: "40 DH" },
    pre: [{ q: "24 ÷ 3 = ?", r: "8" }, { q: "5 × 8 = ?", r: "40" }, { q: "Le double de 12 ?", r: "24" }],
    gui: [ex(), ex(), { q: "Complète le tableau : 2 → 10 ; 4 → ? ; 7 → ?", r: "20 ; 35", e: "Coefficient × 5." }],
    aut: [ex(), ex(), { q: "Est-ce proportionnel ? Âge 5 ans → 110 cm ; 10 ans → 140 cm.", r: "Non", e: "Si l'âge double, la taille ne double pas." }, { q: "Complète : 3 → 12 ; 6 → ? ; 9 → ?", r: "24 ; 36", e: "× 4." }],
    pb: { q: "Pour 4 personnes, il faut 300 g de semoule. Combien pour 10 personnes ?", r: "750 g", e: "1 personne : 300 ÷ 4 = 75 g ; 10 × 75 = 750 g." },
    tic: [{ q: "2 stylos = 9 DH ; 6 stylos = ?", r: "27 DH" }, { q: "Coefficient : 5 → 15", r: "× 3" }, { q: "4 → 28 ; 7 → ?", r: "49" }],
    err: [{ erreur: "Ajouter au lieu de multiplier (3 → 24 ; 5 → 26).", cause: "Raisonnement additif.", aide: "Je calcule toujours le prix pour 1 avant tout." }, { erreur: "Appliquer la proportionnalité partout.", cause: "Situation non vérifiée.", aide: "Je me demande : si je double, est-ce que ça double ?" }],
    bloc: { t: "tableau", v: { entetes: ["Masse (kg)", "1", "3", "5"], lignes: [["Prix (DH)", "8", "24", "40"]] } },
    anim: "proportionnalite-tableau",
    projet: "Adapter une recette marocaine au nombre d'élèves."
  };
};
T["pourcentages"] = (R) => {
  const ex = () => { const p = R.choix([10, 20, 25, 50, 75, 30]), q = R.choix([40, 80, 120, 160, 200, 240, 360]); return { q: "Calcule " + p + " % de " + q + ".", r: nb(q * p / 100), e: q + " × " + p + " ÷ 100 = " + nb(q * p / 100) + "." }; };
  return {
    competence: "Calculer un pourcentage d'une quantité.",
    definition: "p % d'une quantité, c'est p parts quand la quantité est partagée en 100 parts égales.",
    procedure: ["Je repère le tout (100 %).", "J'utilise un repère : 10 % (÷ 10), 50 % (÷ 2), 25 % (÷ 4).", "Ou : Q × p ÷ 100.", "J'écris la réponse avec l'unité."],
    regles: ["50 % = la moitié ; 25 % = le quart ; 10 % = ÷ 10.", "Le résultat a l'unité de la quantité.", "30 % = 3 × 10 %."],
    exemple: { enonce: "Un pantalon coûte 240 DH, réduction de 25 %. Nouveau prix ?", etapes: ["25 % = le quart : 240 ÷ 4 = 60 DH.", "240 − 60 = 180 DH."], reponse: "180 DH" },
    pre: [{ q: "350 ÷ 10", r: "35" }, { q: "84 ÷ 2", r: "42" }, { q: "120 ÷ 4", r: "30" }],
    gui: [ex(), ex(), ex()], aut: [ex(), ex(), ex(), ex()],
    pb: { q: "Une école compte 360 élèves ; 45 % sont des filles. Combien de filles ?", r: "162 filles", e: "10 % = 36 ; 40 % = 144 ; 5 % = 18 ; 45 % = 162." },
    tic: [{ q: "10 % de 90", r: "9" }, { q: "50 % de 64", r: "32" }, { q: "25 % de 160", r: "40" }],
    err: [{ erreur: "Retirer 25 au lieu de 25 %.", cause: "Pourcentage pris pour une quantité.", aide: "Grille de 100 cases : 25 % = un quart." }, { erreur: "Diviser par le pourcentage.", cause: "Confusion « sur 100 » / « ÷ 25 ».", aide: "Tableau 100 → Q ; p → ?" }],
    bloc: { t: "grille", v: { cases: 25 } },
    anim: "pourcentage-grille",
    projet: "Enquête de classe exprimée en pourcentages."
  };
};
T["echelle"] = (R) => {
  const ex = () => { const e = R.choix([100, 1000, 10000, 50000, 100000]), c = R.ent(2, 9); const reel = c * e; return { q: "Échelle 1/" + nb(e) + ". Sur le plan : " + c + " cm. Distance réelle ?", r: reel >= 100000 ? nb(reel / 100000) + " km" : nb(reel / 100) + " m", e: "1 cm sur le plan = " + nb(e) + " cm en réalité ; " + c + " × " + nb(e) + " = " + nb(reel) + " cm." }; };
  return {
    competence: "Utiliser l'échelle d'un plan ou d'une carte.",
    definition: "L'échelle 1/1 000 signifie que 1 cm sur le plan représente 1 000 cm (10 m) en réalité. C'est une situation de proportionnalité.",
    procedure: ["Je lis l'échelle : 1 cm sur le plan → n cm en réalité.", "Je multiplie la mesure du plan par n.", "Je convertis le résultat en m ou en km.", "Pour l'inverse, je divise la distance réelle (en cm) par n."],
    regles: ["Plan → réalité : × n.", "Réalité → plan : ÷ n (en cm).", "100 cm = 1 m ; 100 000 cm = 1 km."],
    exemple: { enonce: "Carte à l'échelle 1/100 000 : Ouezzane–village = 7 cm. Distance réelle ?", etapes: ["7 × 100 000 = 700 000 cm.", "700 000 cm = 7 000 m = 7 km."], reponse: "7 km" },
    pre: [{ q: "300 cm = … m", r: "3 m" }, { q: "5 × 1 000 = ?", r: "5 000" }, { q: "1 km = … m", r: "1 000 m" }],
    gui: [ex(), ex(), ex()], aut: [ex(), ex(), { q: "Échelle 1/500. Une salle mesure 10 m. Longueur sur le plan ?", r: "2 cm", e: "10 m = 1 000 cm ; 1 000 ÷ 500 = 2 cm." }, ex()],
    pb: { q: "Plan de l'école à l'échelle 1/200 : la cour mesure 15 cm sur 10 cm. Dimensions réelles ?", r: "30 m sur 20 m", e: "15 × 200 = 3 000 cm = 30 m ; 10 × 200 = 2 000 cm = 20 m." },
    tic: [{ q: "1/1 000 ; 4 cm → ?", r: "40 m" }, { q: "1/100 000 ; 3 cm → ?", r: "3 km" }, { q: "1/100 ; 5 m réels → ? cm sur le plan", r: "5 cm" }],
    err: [{ erreur: "Oublier de convertir (7 × 100 000 = 700 000 km).", cause: "Unité de départ (cm) ignorée.", aide: "J'écris toujours « cm » à côté du produit avant de convertir." }, { erreur: "Diviser au lieu de multiplier.", cause: "Sens plan/réalité confondu.", aide: "Question : la réalité est-elle plus grande ou plus petite que le plan ?" }],
    bloc: { t: "tableau", v: { entetes: ["Plan (cm)", "1", "7"], lignes: [["Réalité (cm)", "100 000", "700 000"]] } },
    anim: "echelle-zoom",
    projet: "Dessiner le plan de la classe à l'échelle 1/50."
  };
};
T["vitesse"] = (R) => {
  const ex = () => { const v = R.choix([40, 50, 60, 80, 90]), t = R.ent(2, 5); return { q: "Une voiture roule à " + v + " km/h pendant " + t + " h. Distance ?", r: v * t + " km", e: "d = v × t = " + v + " × " + t + " = " + v * t + " km." }; };
  return {
    competence: "Calculer une vitesse moyenne, une distance ou une durée.",
    definition: "La vitesse moyenne est la distance parcourue en une unité de temps : 60 km/h signifie 60 km parcourus en 1 heure. d = v × t ; v = d ÷ t ; t = d ÷ v.",
    procedure: ["J'identifie ce que je cherche : distance, vitesse ou durée.", "Je vérifie les unités (km et h ; m et min).", "J'applique la formule correspondante.", "J'écris l'unité du résultat."],
    regles: ["d = v × t.", "v = d ÷ t.", "30 min = 0,5 h."],
    exemple: { enonce: "Un car parcourt 150 km en 2 h 30 min. Vitesse moyenne ?", etapes: ["2 h 30 min = 2,5 h.", "v = 150 ÷ 2,5 = 60."], reponse: "60 km/h" },
    pre: [{ q: "1 h = … min", r: "60" }, { q: "30 min = … h", r: "0,5 h" }, { q: "180 ÷ 3 = ?", r: "60" }],
    gui: [ex(), { q: "Un cycliste fait 45 km en 3 h. Vitesse moyenne ?", r: "15 km/h", e: "v = 45 ÷ 3." }, ex()],
    aut: [ex(), { q: "Distance 240 km à 80 km/h : durée ?", r: "3 h", e: "t = 240 ÷ 80." }, { q: "Un marcheur à 5 km/h pendant 1 h 30 : distance ?", r: "7,5 km", e: "1 h 30 = 1,5 h ; 5 × 1,5." }, ex()],
    pb: { q: "Un train part de Tanger à 8 h et arrive à Rabat à 9 h 30. Distance : 240 km (environ). Vitesse moyenne ?", r: "160 km/h", e: "Durée 1,5 h ; 240 ÷ 1,5 = 160." },
    tic: [{ q: "70 km/h pendant 2 h : distance ?", r: "140 km" }, { q: "100 km en 2 h : vitesse ?", r: "50 km/h" }, { q: "120 km à 60 km/h : durée ?", r: "2 h" }],
    err: [{ erreur: "2 h 30 min écrit 2,30 h.", cause: "Confusion base 60 / base 10.", aide: "Horloge : 30 min = la moitié d'une heure = 0,5 h." }, { erreur: "Mauvaise formule.", cause: "Grandeur cherchée non identifiée.", aide: "Triangle d / v × t : je cache ce que je cherche." }],
    bloc: { t: "tableau", v: { entetes: ["Durée (h)", "1", "2", "2,5"], lignes: [["Distance (km)", "60", "120", "150"]] } },
    anim: "vitesse-trajet",
    projet: "Calculer les temps de trajet maison–école des élèves."
  };
};
const conv = (R, unites, nom) => { const i = R.ent(0, unites.length - 3), j = i + R.ent(1, 2), x = R.ent(2, 95); return { q: x + " " + unites[i] + " = … " + unites[j], r: nb(x * Math.pow(10, j - i)) + " " + unites[j], e: "De " + unites[i] + " à " + unites[j] + " : " + (j - i) + " colonne(s) vers la droite dans le tableau, × " + nb(Math.pow(10, j - i)) + "." }; };
T["longueurs"] = (R) => {
  const U = ["km", "hm", "dam", "m", "dm", "cm", "mm"], ex = () => conv(R, U);
  return {
    competence: "Mesurer et convertir des longueurs.",
    definition: "Le mètre (m) est l'unité de longueur. Dans le tableau de conversion, chaque unité est 10 fois plus grande que celle de droite.",
    procedure: ["J'écris le nombre dans le tableau : le chiffre des unités dans la colonne de l'unité donnée.", "Je place la virgule (ou je complète avec des 0) jusqu'à la nouvelle unité.", "Je lis le résultat dans la nouvelle unité."],
    regles: ["1 m = 10 dm = 100 cm = 1 000 mm.", "1 km = 1 000 m.", "Vers une unité plus petite : le nombre grandit."],
    exemple: { enonce: "Convertis 3,5 m en cm.", etapes: ["J'écris 3 dans la colonne m, 5 dans la colonne dm.", "Je complète avec un 0 dans la colonne cm."], reponse: "3,5 m = 350 cm" },
    pre: [{ q: "1 m = … cm", r: "100" }, { q: "45 × 10 = ?", r: "450" }, { q: "Quelle unité pour mesurer une gomme ?", r: "cm ou mm" }],
    gui: [ex(), ex(), ex()], aut: [ex(), ex(), ex(), { q: "Range : 1,2 m ; 95 cm ; 1 050 mm", r: "95 cm < 1 050 mm < 1,2 m", e: "Tout en mm : 950 ; 1 050 ; 1 200." }],
    pb: { q: "Rachid court 3 tours d'un terrain de 400 m puis 1,5 km. Distance totale en km ?", r: "2,7 km", e: "3 × 400 = 1 200 m = 1,2 km ; 1,2 + 1,5 = 2,7 km." },
    tic: [{ q: "4 m = … cm", r: "400 cm" }, { q: "2 500 m = … km", r: "2,5 km" }, { q: "35 mm = … cm", r: "3,5 cm" }],
    err: [{ erreur: "Ajouter des 0 dans le mauvais sens.", cause: "Sens de conversion non compris.", aide: "Je me demande : l'unité est-elle plus petite ? Alors il en faut plus." }, { erreur: "Oublier les colonnes intermédiaires (dm).", cause: "Tableau non utilisé.", aide: "Tableau de conversion affiché et complété." }],
    bloc: { t: "tableau", v: { entetes: U, lignes: [["", "", "", "3", "5", "0", ""]] } },
    anim: "conversion-tableau",
    projet: "Mesurer la cour et la classe avec un décamètre."
  };
};
T["masses"] = (R) => {
  const U = ["kg", "hg", "dag", "g"], L = ["L", "dL", "cL", "mL"];
  const b = T["longueurs"](R);
  return Object.assign({}, b, {
    competence: "Convertir des masses et des capacités.",
    definition: "Le gramme (g) mesure les masses, le litre (L) les capacités. 1 kg = 1 000 g ; 1 L = 100 cL = 1 000 mL ; 1 t = 1 000 kg.",
    regles: ["1 kg = 1 000 g.", "1 L = 10 dL = 100 cL = 1 000 mL.", "Même tableau, même méthode que pour les longueurs."],
    exemple: { enonce: "Convertis 2,5 kg en g et 75 cL en L.", etapes: ["2,5 kg : 2 dans kg, 5 dans hg, 0 dans dag, 0 dans g → 2 500 g.", "75 cL : 7 dans dL, 5 dans cL → 0,75 L."], reponse: "2 500 g ; 0,75 L" },
    pre: [{ q: "1 kg = … g", r: "1 000" }, { q: "1 L = … cL", r: "100" }, { q: "Quelle unité pour un sac de farine ?", r: "kg" }],
    gui: [conv(R, U), conv(R, L), conv(R, U)], aut: [conv(R, U), conv(R, L), conv(R, L), { q: "Combien de verres de 25 cL dans une bouteille de 1,5 L ?", r: "6 verres", e: "1,5 L = 150 cL ; 150 ÷ 25 = 6." }],
    pb: { q: "Une recette demande 750 g de farine, 0,5 kg de sucre et 250 g de beurre. Masse totale en kg ?", r: "1,5 kg", e: "750 + 500 + 250 = 1 500 g = 1,5 kg." },
    tic: [{ q: "3 kg = … g", r: "3 000 g" }, { q: "50 cL = … L", r: "0,5 L" }, { q: "1 250 g = … kg", r: "1,25 kg" }],
    bloc: { t: "tableau", v: { entetes: U, lignes: [["2", "5", "0", "0"]] } }
  });
};
T["conversions"] = (R, niv) => { const a = T["longueurs"](R, niv), b = T["masses"](R, niv); return Object.assign({}, a, { competence: "Convertir des longueurs, des masses et des capacités.", aut: [a.aut[0], a.aut[3], b.aut[0], b.aut[3]], pb: b.pb, tic: [a.tic[1], b.tic[1], b.tic[2]] }); };
T["durees"] = (R) => {
  const ex = () => { const h = R.ent(7, 15), m = R.choix([0, 15, 20, 30, 45]), d = R.ent(35, 150); const fin = h * 60 + m + d; const f = (x) => Math.floor(x / 60) + " h " + String(x % 60).padStart(2, "0"); return { q: "Départ à " + f(h * 60 + m) + ", durée " + Math.floor(d / 60) + " h " + (d % 60) + " min. Heure d'arrivée ?", r: f(fin), e: "J'ajoute les heures, puis les minutes ; si j'ai 60 min ou plus, je les transforme en 1 h." }; };
  return {
    competence: "Lire l'heure, calculer et convertir des durées.",
    definition: "Une heure compte 60 minutes, une minute 60 secondes : les durées ne se calculent pas comme les nombres décimaux.",
    procedure: ["J'additionne (ou je soustrais) les heures et les minutes séparément.", "Si les minutes dépassent 60, je retire 60 min et j'ajoute 1 h.", "Pour une soustraction impossible, je transforme 1 h en 60 min.", "Je peux aussi passer par une heure ronde (frise)."],
    regles: ["1 h = 60 min ; 1 min = 60 s.", "1 jour = 24 h.", "La frise du temps aide à compter."],
    exemple: { enonce: "Le film commence à 14 h 45 et dure 1 h 35 min. Heure de fin ?", etapes: ["14 h 45 + 1 h = 15 h 45.", "15 h 45 + 35 min = 15 h 80 min = 16 h 20."], reponse: "16 h 20" },
    pre: [{ q: "1 h = … min", r: "60" }, { q: "45 + 35 = ?", r: "80" }, { q: "80 min = … h … min", r: "1 h 20 min" }],
    gui: [ex(), ex(), { q: "Combien de minutes dans 2 h 15 min ?", r: "135 min", e: "2 × 60 + 15." }],
    aut: [ex(), ex(), { q: "Durée de 8 h 40 à 11 h 15 ?", r: "2 h 35 min", e: "8 h 40 → 9 h : 20 min ; 9 h → 11 h : 2 h ; 11 h → 11 h 15 : 15 min." }, ex()],
    pb: { q: "La séance de soutien commence à 15 h 55 et dure 75 minutes. À quelle heure finit-elle ?", r: "17 h 10", e: "75 min = 1 h 15 ; 15 h 55 + 1 h 15 = 17 h 10." },
    tic: [{ q: "10 h 50 + 25 min", r: "11 h 15" }, { q: "3 h = … min", r: "180" }, { q: "De 9 h 30 à 11 h ?", r: "1 h 30 min" }],
    err: [{ erreur: "Écrire 15 h 80.", cause: "Minutes non converties.", aide: "Dès que j'ai 60 min, j'entoure et je transforme en 1 h." }, { erreur: "Calculer 11 h 15 − 8 h 40 comme 2,75.", cause: "Calcul décimal sur des durées.", aide: "Frise du temps avec bonds jusqu'aux heures rondes." }],
    bloc: { t: "droite", v: { min: 14, max: 17, pas: 0.25, points: [{ v: 14.75, l: "14 h 45" }, { v: 16.33, l: "16 h 20" }] } },
    anim: "durees-horloge",
    projet: "Construire l'emploi du temps de la journée de soutien."
  };
};
T["perimetre"] = (R) => {
  const ex = () => { const L = R.ent(5, 40), l = R.ent(2, L - 1); return R() < 0.5 ? { q: "Périmètre d'un rectangle de " + L + " m sur " + l + " m ?", r: 2 * (L + l) + " m", e: "(L + l) × 2 = (" + L + " + " + l + ") × 2 = " + 2 * (L + l) + "." } : { q: "Périmètre d'un carré de " + l + " cm de côté ?", r: 4 * l + " cm", e: "4 × côté = 4 × " + l + "." }; };
  return {
    competence: "Calculer le périmètre d'un carré et d'un rectangle.",
    definition: "Le périmètre d'une figure est la longueur de son contour.",
    procedure: ["Je repère toutes les longueurs des côtés (même unité).", "Rectangle : P = (L + l) × 2.", "Carré : P = c × 4.", "J'écris l'unité de longueur."],
    regles: ["Périmètre = tour de la figure.", "Rectangle : (L + l) × 2.", "Carré : 4 × c."],
    exemple: { enonce: "Un jardin rectangulaire mesure 12 m sur 7 m. On veut l'entourer d'un grillage.", etapes: ["Contour : 12 + 7 + 12 + 7.", "(12 + 7) × 2 = 19 × 2 = 38."], reponse: "38 m de grillage" },
    pre: [{ q: "12 + 7 = ?", r: "19" }, { q: "Combien de côtés a un rectangle ?", r: "4" }, { q: "1 m = … cm", r: "100" }],
    gui: [ex(), ex(), ex()], aut: [ex(), ex(), ex(), { q: "Un carré a un périmètre de 36 cm. Longueur du côté ?", r: "9 cm", e: "36 ÷ 4." }],
    pb: { q: "On borde une nappe de 1,5 m sur 80 cm avec du ruban. Longueur de ruban ?", r: "4,6 m", e: "80 cm = 0,8 m ; (1,5 + 0,8) × 2 = 4,6 m." },
    tic: [{ q: "Rectangle 9 m × 4 m : P ?", r: "26 m" }, { q: "Carré de 6 cm : P ?", r: "24 cm" }, { q: "Carré de P = 20 m : côté ?", r: "5 m" }],
    err: [{ erreur: "Additionner seulement L + l.", cause: "Contour non parcouru entièrement.", aide: "Je repasse le contour au feutre en comptant les côtés." }, { erreur: "Unités mélangées (m et cm).", cause: "Conversion oubliée.", aide: "Je convertis d'abord dans la même unité." }],
    bloc: { t: "liste", v: ["Longueur L = 12 m", "Largeur l = 7 m", "P = (12 + 7) × 2", "P = 38 m"] },
    anim: "perimetre-contour",
    projet: "Mesurer le périmètre de la cour pour une course."
  };
};
T["aire-rect"] = (R) => {
  const ex = () => { const L = R.ent(4, 25), l = R.ent(2, L - 1); return R() < 0.6 ? { q: "Aire d'un rectangle de " + L + " m sur " + l + " m ?", r: L * l + " m²", e: "L × l = " + L + " × " + l + " = " + L * l + " m²." } : { q: "Aire d'un carré de " + l + " cm de côté ?", r: l * l + " cm²", e: "c × c = " + l + " × " + l + "." }; };
  return {
    competence: "Calculer l'aire d'un carré et d'un rectangle.",
    definition: "L'aire mesure la surface d'une figure. 1 m² est l'aire d'un carré de 1 m de côté.",
    procedure: ["Je vérifie que les longueurs sont dans la même unité.", "Rectangle : A = L × l.", "Carré : A = c × c.", "J'écris l'unité d'aire (cm², m²)."],
    regles: ["Aire = surface ; périmètre = contour.", "Rectangle : L × l.", "Unité : cm², m²."],
    exemple: { enonce: "Une salle mesure 8 m sur 6 m. Combien de m² de carrelage ?", etapes: ["On peut paver la salle par des carrés de 1 m² : 8 rangées de 6.", "A = 8 × 6 = 48."], reponse: "48 m²" },
    pre: [{ q: "8 × 6 = ?", r: "48" }, { q: "Périmètre d'un carré de 3 cm ?", r: "12 cm" }, { q: "Combien de carreaux dans 3 rangées de 4 ?", r: "12" }],
    gui: [ex(), ex(), ex()], aut: [ex(), ex(), ex(), { q: "Un rectangle a une aire de 42 m² et une largeur de 6 m. Longueur ?", r: "7 m", e: "42 ÷ 6." }],
    pb: { q: "Un terrain de 25 m sur 12 m. On sème du gazon : 1 sachet pour 50 m². Combien de sachets ?", r: "6 sachets", e: "25 × 12 = 300 m² ; 300 ÷ 50 = 6." },
    tic: [{ q: "Rectangle 7 × 5 m", r: "35 m²" }, { q: "Carré de 9 cm", r: "81 cm²" }, { q: "A = 24 m², l = 4 m : L ?", r: "6 m" }],
    err: [{ erreur: "Confondre aire et périmètre.", cause: "Les deux notions ne sont pas distinguées.", aide: "Aire : je colorie l'intérieur ; périmètre : je repasse le bord." }, { erreur: "Unité en m au lieu de m².", cause: "Unité d'aire non comprise.", aide: "Carré-unité de 1 m² découpé et manipulé." }],
    bloc: { t: "grille", v: { cases: 48 } },
    anim: "aire-pavage",
    projet: "Calculer la surface de la classe pour un nouveau tapis."
  };
};
T["aire-triangle"] = (R) => {
  const ex = () => { const b = R.ent(3, 20) * 2, h = R.ent(2, 15); return { q: "Aire d'un triangle de base " + b + " cm et de hauteur " + h + " cm ?", r: b * h / 2 + " cm²", e: "(b × h) ÷ 2 = (" + b + " × " + h + ") ÷ 2 = " + b * h / 2 + "." }; };
  return {
    competence: "Calculer l'aire d'un triangle.",
    definition: "Un triangle est la moitié d'un rectangle de même base et de même hauteur : A = (base × hauteur) ÷ 2.",
    procedure: ["Je repère la base et la hauteur correspondante (perpendiculaire à la base).", "Je multiplie base × hauteur.", "Je divise par 2.", "J'écris l'unité d'aire."],
    regles: ["A = (b × h) ÷ 2.", "La hauteur est perpendiculaire à la base.", "Un triangle = la moitié d'un rectangle."],
    exemple: { enonce: "Un fanion triangulaire a une base de 30 cm et une hauteur de 40 cm. Aire ?", etapes: ["Rectangle 30 × 40 = 1 200 cm².", "Le triangle en est la moitié : 1 200 ÷ 2 = 600."], reponse: "600 cm²" },
    pre: [{ q: "Aire d'un rectangle 6 × 4 ?", r: "24" }, { q: "La moitié de 24 ?", r: "12" }, { q: "Trace une droite perpendiculaire (équerre).", r: "angle droit" }],
    gui: [ex(), ex(), ex()], aut: [ex(), ex(), ex(), { q: "Triangle rectangle : côtés de l'angle droit 6 m et 9 m. Aire ?", r: "27 m²", e: "Les deux côtés de l'angle droit sont base et hauteur : 6 × 9 ÷ 2." }],
    pb: { q: "Un toit a deux pans triangulaires de base 8 m et de hauteur 3 m. Aire totale ?", r: "24 m²", e: "Un pan : 8 × 3 ÷ 2 = 12 ; deux pans : 24." },
    tic: [{ q: "b = 10, h = 6", r: "30" }, { q: "b = 7 m, h = 4 m", r: "14 m²" }, { q: "Triangle rectangle 5 × 8", r: "20" }],
    err: [{ erreur: "Oublier de diviser par 2.", cause: "Formule du rectangle appliquée.", aide: "Je découpe un rectangle en deux triangles." }, { erreur: "Prendre un côté oblique comme hauteur.", cause: "Hauteur non perpendiculaire.", aide: "Je vérifie l'angle droit avec l'équerre." }],
    bloc: { t: "liste", v: ["Rectangle : b × h", "Triangle : la moitié", "A = (b × h) ÷ 2"] },
    anim: "aire-triangle",
    projet: "Fabriquer des fanions et calculer le tissu nécessaire."
  };
};
T["aire-trapeze"] = (R) => {
  const exP = () => { const b = R.ent(4, 20), h = R.ent(2, 12); return { q: "Aire d'un parallélogramme de base " + b + " m et de hauteur " + h + " m ?", r: b * h + " m²", e: "A = b × h = " + b * h + "." }; };
  const exT = () => { const B = R.ent(8, 20), b = R.ent(2, B - 2), h = R.ent(2, 10) * 2; return { q: "Aire d'un trapèze : B = " + B + " cm, b = " + b + " cm, h = " + h + " cm ?", r: (B + b) * h / 2 + " cm²", e: "(B + b) × h ÷ 2 = (" + B + " + " + b + ") × " + h + " ÷ 2 = " + (B + b) * h / 2 + "." }; };
  return {
    competence: "Calculer l'aire du parallélogramme et du trapèze.",
    definition: "Un parallélogramme se transforme en rectangle (on déplace un triangle) : A = b × h. Deux trapèzes identiques forment un parallélogramme : A = (B + b) × h ÷ 2.",
    procedure: ["Je repère les bases et la hauteur.", "Parallélogramme : b × h.", "Trapèze : (grande base + petite base) × h ÷ 2.", "J'écris l'unité d'aire."],
    regles: ["Parallélogramme : b × h.", "Trapèze : (B + b) × h ÷ 2.", "La hauteur est perpendiculaire aux bases."],
    exemple: { enonce: "Un champ en trapèze : B = 60 m, b = 40 m, h = 30 m. Aire ?", etapes: ["B + b = 100.", "100 × 30 = 3 000.", "3 000 ÷ 2 = 1 500."], reponse: "1 500 m²" },
    pre: [{ q: "Aire d'un triangle b = 6, h = 4 ?", r: "12" }, { q: "(9 + 5) × 4 = ?", r: "56" }, { q: "56 ÷ 2 = ?", r: "28" }],
    gui: [exP(), exT(), exT()], aut: [exP(), exP(), exT(), exT()],
    pb: { q: "Une table en trapèze : bases 1,2 m et 0,8 m, hauteur 0,5 m. Aire ?", r: "0,5 m²", e: "(1,2 + 0,8) × 0,5 ÷ 2 = 0,5." },
    tic: [{ q: "Parallélogramme b = 9, h = 5", r: "45" }, { q: "Trapèze B = 10, b = 6, h = 4", r: "32" }, { q: "Trapèze B = 7, b = 3, h = 2", r: "10" }],
    err: [{ erreur: "Multiplier les deux bases.", cause: "Formule mal retenue.", aide: "Je dessine les deux trapèzes accolés : la base devient B + b." }, { erreur: "Prendre le côté oblique pour hauteur.", cause: "Hauteur mal identifiée.", aide: "Équerre et pointillés de la hauteur." }],
    bloc: { t: "liste", v: ["Parallélogramme → rectangle", "A = b × h", "Trapèze : (B + b) × h ÷ 2"] },
    anim: "aire-trapeze",
    projet: "Mesurer et calculer l'aire d'un terrain de l'école."
  };
};
T["cercle"] = (R) => {
  const ex = () => { const r = R.ent(2, 15); return R() < 0.5 ? { q: "Périmètre d'un cercle de rayon " + r + " cm (π ≈ 3,14) ?", r: nb(arr(2 * r * 3.14)) + " cm", e: "P = 2 × r × 3,14 = " + nb(arr(2 * r * 3.14)) + "." } : { q: "Aire d'un disque de rayon " + r + " m (π ≈ 3,14) ?", r: nb(arr(r * r * 3.14)) + " m²", e: "A = r × r × 3,14 = " + nb(arr(r * r * 3.14)) + "." }; };
  return {
    competence: "Calculer le périmètre d'un cercle et l'aire d'un disque.",
    definition: "Le périmètre d'un cercle vaut un peu plus de 3 fois son diamètre : P = d × π (π ≈ 3,14). L'aire du disque : A = r × r × π.",
    procedure: ["Je repère le rayon (r) ou le diamètre (d = 2 × r).", "Périmètre : P = d × 3,14.", "Aire : A = r × r × 3,14.", "J'écris l'unité (cm ou cm²)."],
    regles: ["d = 2 × r.", "P = d × 3,14.", "A = r × r × 3,14."],
    exemple: { enonce: "Une roue de vélo a un diamètre de 60 cm. Quelle distance parcourt-elle en un tour ?", etapes: ["P = 60 × 3,14 = 188,4."], reponse: "188,4 cm (environ 1,88 m)" },
    pre: [{ q: "Le diamètre si r = 5 cm ?", r: "10 cm" }, { q: "10 × 3,14 = ?", r: "31,4" }, { q: "4 × 4 = ?", r: "16" }],
    gui: [ex(), ex(), ex()], aut: [ex(), ex(), ex(), ex()],
    pb: { q: "Une fontaine circulaire a un rayon de 3 m. Aire de son bassin ?", r: "28,26 m²", e: "3 × 3 × 3,14 = 28,26." },
    tic: [{ q: "P si d = 10 cm", r: "31,4 cm" }, { q: "A si r = 2 m", r: "12,56 m²" }, { q: "d si r = 7 cm", r: "14 cm" }],
    err: [{ erreur: "Confondre rayon et diamètre.", cause: "Vocabulaire non maîtrisé.", aide: "Compas : l'écartement est le rayon ; le diamètre traverse tout le cercle." }, { erreur: "Aire = 2 × r × 3,14.", cause: "Formules confondues.", aide: "Aire : « r fois r » → unité au carré." }],
    bloc: { t: "liste", v: ["d = 2 × r", "P = d × 3,14", "A = r × r × 3,14"] },
    anim: "cercle-deroule",
    projet: "Mesurer des objets ronds de la classe et vérifier P ≈ 3 × d."
  };
};
T["volumes"] = (R) => {
  const ex = () => { const L = R.ent(3, 12), l = R.ent(2, 8), h = R.ent(2, 9); return R() < 0.7 ? { q: "Volume d'un pavé de " + L + " cm × " + l + " cm × " + h + " cm ?", r: L * l * h + " cm³", e: "L × l × h = " + L * l * h + "." } : { q: "Volume d'un cube de " + l + " cm d'arête ?", r: l * l * l + " cm³", e: l + " × " + l + " × " + l + "." }; };
  return {
    competence: "Calculer le volume d'un cube et d'un pavé droit.",
    definition: "Le volume mesure la place occupée par un solide. 1 cm³ est le volume d'un cube de 1 cm d'arête. 1 dm³ = 1 L.",
    procedure: ["Je repère longueur, largeur et hauteur (même unité).", "Pavé : V = L × l × h.", "Cube : V = a × a × a.", "J'écris l'unité (cm³, dm³, m³)."],
    regles: ["V = L × l × h.", "Cube : a × a × a.", "1 dm³ = 1 L."],
    exemple: { enonce: "Un aquarium mesure 50 cm × 30 cm × 40 cm. Quel volume d'eau ?", etapes: ["50 × 30 = 1 500 (cubes d'une couche).", "1 500 × 40 = 60 000 cm³.", "60 000 cm³ = 60 dm³ = 60 L."], reponse: "60 L" },
    pre: [{ q: "5 × 3 × 2 = ?", r: "30" }, { q: "Aire d'un rectangle 5 × 3 ?", r: "15" }, { q: "1 L = … dm³", r: "1" }],
    gui: [ex(), ex(), ex()], aut: [ex(), ex(), ex(), ex()],
    pb: { q: "Une boîte de 20 cm × 10 cm × 10 cm. Combien de cubes de 5 cm d'arête peut-on y ranger ?", r: "16 cubes", e: "4 × 2 × 2 = 16 (ou 2 000 ÷ 125)." },
    tic: [{ q: "Pavé 4 × 3 × 2", r: "24 cm³" }, { q: "Cube de 3 cm", r: "27 cm³" }, { q: "2 000 cm³ = … L", r: "2 L" }],
    err: [{ erreur: "Additionner les dimensions.", cause: "Volume confondu avec une longueur.", aide: "Empiler de vrais cubes : couche × nombre de couches." }, { erreur: "Unité cm² au lieu de cm³.", cause: "Unité non adaptée.", aide: "Trois dimensions → « cube » (³)." }],
    bloc: { t: "liste", v: ["Une couche : L × l", "Nombre de couches : h", "V = L × l × h"] },
    anim: "volume-cubes",
    projet: "Calculer le volume d'eau du réservoir de l'école."
  };
};
T["angles"] = (R) => ({
  competence: "Reconnaître et tracer des droites parallèles et perpendiculaires ; comparer des angles.",
  definition: "Deux droites perpendiculaires se coupent en formant un angle droit. Deux droites parallèles ne se coupent jamais (l'écart reste le même). Un angle aigu est plus petit qu'un angle droit, un angle obtus plus grand.",
  procedure: ["Pour vérifier un angle droit, je place l'équerre.", "Pour tracer une perpendiculaire, je pose un côté de l'équerre sur la droite.", "Pour tracer une parallèle, je trace deux perpendiculaires à la même droite, ou je fais glisser l'équerre sur la règle.", "Je code l'angle droit par un petit carré."],
  regles: ["Perpendiculaires : angle droit.", "Parallèles : jamais de point commun.", "Aigu < droit < obtus."],
  exemple: { enonce: "Trace la droite (d') perpendiculaire à (d) passant par A, puis une parallèle à (d) passant par B.", etapes: ["Équerre sur (d), angle droit en contact, côté passant par A.", "Pour la parallèle : perpendiculaire à (d') passant par B."], reponse: "Figure codée (angle droit marqué)." },
  pre: [{ q: "Montre un angle droit dans la classe.", r: "coin du tableau, de la table…" }, { q: "Quel instrument pour vérifier un angle droit ?", r: "l'équerre" }, { q: "Combien d'angles droits dans un rectangle ?", r: "4" }],
  gui: [{ q: "Les rails d'un train sont-ils parallèles ou perpendiculaires ?", r: "parallèles", e: "Ils ne se croisent jamais." }, { q: "Classe : 30°, 90°, 120°.", r: "aigu, droit, obtus", e: "Comparaison avec l'angle droit." }, { q: "Trace une perpendiculaire à (d) passant par A.", r: "figure", e: "Équerre posée sur (d)." }],
  aut: [{ q: "Dans un carré, les côtés opposés sont…", r: "parallèles", e: "Ils ne se coupent pas." }, { q: "Les côtés consécutifs d'un rectangle sont…", r: "perpendiculaires", e: "Angle droit." }, { q: "Un angle de 100° est…", r: "obtus", e: "Plus grand que 90°." }, { q: "Trace deux droites parallèles écartées de 3 cm.", r: "figure", e: "Deux perpendiculaires de 3 cm à une même droite." }],
  pb: { q: "Sur le plan du quartier, la rue A coupe la rue B à angle droit et la rue C ne coupe jamais la rue A. Que dire des rues A et C ? B et C ?", r: "A ∥ C ; B ⟂ C", e: "B ⟂ A et A ∥ C, donc B ⟂ C." },
  tic: [{ q: "90° :", r: "angle droit" }, { q: "Deux droites qui ne se coupent jamais :", r: "parallèles" }, { q: "Instrument pour l'angle droit :", r: "équerre" }],
  err: [{ erreur: "Juger « à l'œil ».", cause: "Instruments non utilisés.", aide: "Équerre obligatoire pour valider." }, { erreur: "Croire que deux droites courtes qui ne se touchent pas sont parallèles.", cause: "Les droites sont infinies.", aide: "Je prolonge les traits à la règle." }],
  bloc: { t: "cartes", v: ["aigu < 90°", "droit = 90°", "obtus > 90°"] },
  anim: "angles",
  projet: "Repérer parallèles et perpendiculaires dans l'architecture de l'école."
});
T["problemes"] = (R, niv) => ({
  competence: "Résoudre des problèmes à plusieurs étapes.",
  definition: "Un problème à étapes demande de trouver une ou plusieurs questions intermédiaires avant de répondre à la question finale.",
  procedure: ["Je lis l'énoncé deux fois et je reformule.", "Je souligne la question finale.", "Je cherche ce qu'il faut connaître d'abord (question intermédiaire).", "Je calcule étape par étape en écrivant chaque phrase-réponse.", "Je vérifie que la réponse est vraisemblable."],
  regles: ["Une étape = une question intermédiaire.", "J'écris une phrase-réponse à chaque étape.", "Je vérifie l'ordre de grandeur."],
  exemple: { enonce: "Un commerçant achète 12 caisses de 25 kg de pommes à 6 DH le kg. Il revend tout à 8 DH le kg. Quel est son bénéfice ?", etapes: ["Masse totale : 12 × 25 = 300 kg.", "Prix d'achat : 300 × 6 = 1 800 DH ; prix de vente : 300 × 8 = 2 400 DH.", "Bénéfice : 2 400 − 1 800 = 600 DH (ou 300 × 2)."], reponse: "600 DH" },
  pre: [{ q: "12 × 25 = ?", r: "300" }, { q: "2 400 − 1 800 = ?", r: "600" }, { q: "Souligne la question : « Combien paie-t-il en tout ? »", r: "la question" }],
  gui: [{ q: "Sami achète 3 cahiers à 12 DH et 2 stylos à 4,5 DH. Il paie avec 50 DH. Combien lui rend-on ?", r: "5 DH", e: "36 + 9 = 45 ; 50 − 45 = 5." }, { q: "Un car transporte 48 élèves. Il fait 3 voyages, puis 2 voyages avec 40 élèves. Combien d'élèves en tout ?", r: "224 élèves", e: "48 × 3 = 144 ; 40 × 2 = 80 ; 144 + 80 = 224." }, { q: "Une ferme produit 85 L de lait par jour. Combien en une semaine ? Combien de bouteilles de 1,5 L remplit-on avec la production d'un jour (en entier) ?", r: "595 L ; 56 bouteilles", e: "85 × 7 ; 85 ÷ 1,5 ≈ 56,6." }],
  aut: [{ q: "Une famille dépense 1 200 DH par mois pour la nourriture, soit le quart de son revenu. Quel est le revenu ?", r: "4 800 DH", e: "1 200 × 4." }, { q: "Un terrain de 40 m sur 25 m est vendu 150 DH le m². Prix du terrain ?", r: "150 000 DH", e: "40 × 25 = 1 000 m² ; × 150." }, { q: "Leila lit 18 pages par jour. Son livre a 240 pages. Elle a déjà lu 6 jours. Combien de pages reste-t-il ?", r: "132 pages", e: "18 × 6 = 108 ; 240 − 108." }, { q: "3 kg de viande à 85 DH le kg et 2 kg de légumes à 7,5 DH le kg. Total ?", r: "270 DH", e: "255 + 15." }],
  pb: { q: "L'école organise une sortie pour 156 élèves. Un car contient 50 places et coûte 900 DH. Combien de cars ? Prix par élève (arrondi au DH) ?", r: "4 cars ; environ 23 DH", e: "156 ÷ 50 = 3 reste 6 → 4 cars ; 4 × 900 = 3 600 ; 3 600 ÷ 156 ≈ 23." },
  tic: [{ q: "4 paquets de 6 jus à 3 DH : prix ?", r: "72 DH" }, { q: "500 − (3 × 120) = ?", r: "140" }, { q: "Question intermédiaire de : « 5 sacs de 12 kg ; combien de kg restent si on en vend 25 kg ? »", r: "Combien de kg en tout ? (60 kg)" }],
  err: [{ erreur: "Répondre à la question intermédiaire seulement.", cause: "Question finale non soulignée.", aide: "Je relis la question finale avant d'écrire la réponse." }, { erreur: "Choisir l'opération au hasard.", cause: "Situation non représentée.", aide: "Schéma en barres de la situation." }],
  bloc: { t: "liste", v: ["1. Je lis et je reformule", "2. Je souligne la question", "3. Question intermédiaire", "4. Calcul + phrase", "5. Vérification"] },
  anim: "schema-barres",
  projet: "Inventer un problème à étapes pour la classe."
});
T["donnees"] = (R) => ({
  competence: "Lire, compléter et construire des tableaux et des diagrammes.",
  definition: "Un tableau et un diagramme présentent des données pour les comparer rapidement. Dans un diagramme en barres, la hauteur de la barre indique la quantité.",
  procedure: ["Je lis le titre, les lignes, les colonnes (ou les axes).", "Je repère l'unité et la graduation.", "Je lis la valeur demandée à l'intersection.", "Pour construire : je choisis une graduation adaptée et je trace les barres."],
  regles: ["Toujours lire le titre et les légendes.", "Graduation régulière.", "Comparer = calculer un écart."],
  exemple: { enonce: "Fruits préférés : orange 8, banane 5, pomme 7, datte 4. Construis le diagramme.", etapes: ["Axe vertical gradué de 0 à 10.", "Une barre par fruit, de la hauteur du nombre d'élèves."], reponse: "Orange est le fruit préféré (8) ; 4 élèves de plus que pour la datte." },
  pre: [{ q: "8 − 4 = ?", r: "4" }, { q: "Quel est le plus grand : 5, 8, 7, 4 ?", r: "8" }, { q: "Graduation de 2 en 2 : 0, 2, 4, …", r: "6, 8, 10" }],
  gui: [{ q: "Combien d'élèves préfèrent la pomme ?", r: "7", e: "Je lis la barre « pomme »." }, { q: "Combien d'élèves ont répondu en tout ?", r: "24", e: "8 + 5 + 7 + 4." }, { q: "Quel écart entre orange et banane ?", r: "3", e: "8 − 5." }],
  aut: [{ q: "Températures : lundi 18°, mardi 21°, mercredi 16°. Jour le plus chaud ?", r: "mardi", e: "21 est le plus grand." }, { q: "Écart entre mardi et mercredi ?", r: "5°", e: "21 − 16." }, { q: "Complète le tableau à double entrée filles/garçons (classe de 30, 14 filles).", r: "16 garçons", e: "30 − 14." }, { q: "Construis le diagramme des températures.", r: "barres 18, 21, 16", e: "Graduation de 2 en 2." }],
  pb: { q: "Ventes de la coopérative : janvier 120 DH, février 95 DH, mars 160 DH. Total et mois record ?", r: "375 DH ; mars", e: "120 + 95 + 160 = 375." },
  tic: [{ q: "Lire une valeur dans un tableau", r: "intersection ligne/colonne" }, { q: "8, 5, 7, 4 : total ?", r: "24" }, { q: "Écart entre 160 et 95", r: "65" }],
  err: [{ erreur: "Lire la mauvaise ligne.", cause: "Lecture sans repère.", aide: "Je suis la ligne et la colonne avec deux doigts." }, { erreur: "Graduation irrégulière.", cause: "Pas d'échelle choisie.", aide: "Papier quadrillé : 1 carreau = 1 élève." }],
  bloc: { t: "tableau", v: { entetes: ["Fruit", "Orange", "Banane", "Pomme", "Datte"], lignes: [["Élèves", "8", "5", "7", "4"]] } },
  anim: "diagramme-barres",
  projet: "Enquête de classe et affiche du diagramme."
});
T["moyenne"] = (R) => {
  const b = T["donnees"](R);
  return Object.assign({}, b, {
    competence: "Organiser des données et calculer une moyenne.",
    definition: "La moyenne d'une série est la valeur obtenue si l'on partageait équitablement le total : moyenne = somme des valeurs ÷ nombre de valeurs.",
    procedure: ["J'additionne toutes les valeurs.", "Je compte le nombre de valeurs.", "Je divise la somme par ce nombre.", "Je vérifie que la moyenne est entre la plus petite et la plus grande valeur."],
    regles: ["Moyenne = somme ÷ effectif.", "Elle est entre le minimum et le maximum.", "C'est un partage équitable."],
    exemple: { enonce: "Notes de Sara : 12, 15, 9, 14. Moyenne ?", etapes: ["Somme : 12 + 15 + 9 + 14 = 50.", "4 notes : 50 ÷ 4 = 12,5."], reponse: "12,5" },
    gui: [{ q: "Moyenne de 10, 14, 12 ?", r: "12", e: "36 ÷ 3." }, b.gui[1], { q: "Moyenne de 8, 5, 7, 4 ?", r: "6", e: "24 ÷ 4." }],
    aut: [{ q: "Moyenne de 15, 18, 21 ?", r: "18", e: "54 ÷ 3." }, { q: "Températures 18°, 21°, 16°, 17° : moyenne ?", r: "18°", e: "72 ÷ 4." }, { q: "Moyenne de 7 et 10 ?", r: "8,5", e: "17 ÷ 2." }, b.aut[3]],
    pb: { q: "Omar a 12 et 14 à deux contrôles. Quelle note au 3e contrôle pour avoir 14 de moyenne ?", r: "16", e: "14 × 3 = 42 ; 42 − 26 = 16." },
    tic: [{ q: "Moyenne de 6, 8, 10", r: "8" }, { q: "Moyenne de 20 et 15", r: "17,5" }, { q: "Somme si moyenne 5 sur 4 valeurs", r: "20" }],
    err: [{ erreur: "Diviser par un mauvais nombre de valeurs.", cause: "Effectif mal compté.", aide: "Je numérote les valeurs avant de compter." }].concat(b.err.slice(0, 1)),
    anim: "moyenne-egaliser"
  });
};
T["bilan"] = (R, niv) => {
  const types = niv === "6AEP" ? ["entiers-multdiv", "fractions-mult", "decimaux-mult", "pourcentages", "aire-triangle", "volumes"] : ["entiers-sous", "fractions-egales", "decimaux-addsous", "div-1", "perimetre", "aire-rect"];
  const P = types.map(t => T[t](R, niv));
  return {
    competence: "Réinvestir les acquis de l'année (nombres, calcul, mesure, géométrie).",
    definition: "Le bilan final reprend une question de chaque notion travaillée pour mesurer les progrès et décider des reprises en classe.",
    procedure: ["Je lis chaque question et je repère la notion.", "Je rappelle la méthode (affiche-mémoire).", "Je calcule et je vérifie.", "Je note la notion que je dois encore travailler."],
    regles: ["Une question = une notion.", "Je montre ma démarche.", "Je vérifie chaque résultat."],
    exemple: P[0].exemple,
    pre: P.slice(0, 3).map(p => p.tic[0]),
    gui: P.slice(0, 3).map(p => p.gui[0]),
    aut: P.slice(2, 6).map(p => p.aut[0]),
    pb: P[3].pb,
    tic: P.slice(3, 6).map(p => p.tic[0]),
    err: P.slice(0, 3).map(p => p.err[0]),
    bloc: { t: "liste", v: types.map((t, i) => (i + 1) + ". " + P[i].competence) },
    anim: P[0].anim,
    projet: "Livret de réussite : chaque élève colle sa meilleure production de l'année."
  };
};

function paquet(type, niveau, variante, semaine) {
  if (!T[type]) throw new Error("Type de maths inconnu : " + type);
  return T[type](rng(type + niveau + variante + "-" + semaine), niveau);
}
module.exports = { paquet, types: Object.keys(T), nb };
