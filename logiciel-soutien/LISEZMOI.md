# Logiciel de soutien scolaire 5AEP / 6AEP

Application hors ligne pour deux enseignants (arabe ; français et mathématiques) et deux groupes
de soutien (5AEP, 6AEP), 7 h 30 par semaine chacun. Les données de départ sont **fictives** et
signalées comme telles (bandeau orange, noms suivis de « (fictif) »).

## Lancer le logiciel

Le logiciel est une **application de bureau** (fenêtre à part, sans navigateur).

- **Mac (Apple Silicon)** : ouvrir le dossier `Soutien scolaire - Mac`, puis double-cliquer sur
  `Installer sur le Mac.command`. Il copie « Soutien scolaire » dans Applications et l'ouvre.
  Si macOS bloque le fichier la première fois : clic droit → Ouvrir → Ouvrir.
  Ensuite, lancer « Soutien scolaire » depuis le Launchpad ou le dossier Applications.
- **Windows** : ouvrir le dossier `Soutien scolaire - Windows` et double-cliquer sur `Soutien scolaire.exe`
  (garder tout le dossier ensemble). Si Windows affiche « Windows a protégé votre ordinateur » :
  « Informations complémentaires » puis « Exécuter quand même ».
- Sans installation : double-cliquer sur `index.html` (navigateur).

Dans l'application, les boutons **PowerPoint** et **Word** ouvrent directement le fichier ; une copie
modifiable est placée dans `Documents/Soutien scolaire/`.

Les données sont enregistrées automatiquement dans le navigateur de l'ordinateur.
Pour les garder en sécurité ou les passer à l'autre enseignant : **Paramètres → Exporter une sauvegarde**
(fichier `.json`), puis **Restaurer** sur l'autre ordinateur. Utiliser toujours le même navigateur.

## Version 3 (décembre 2026) : dispositif complet jusqu'à fin juin

- **Deux espaces** : à l'ouverture, choisir **Mounaim** (français + maths) ou **Mohamed** (arabe).
  À la première connexion, chacun choisit un code à 4 chiffres (enregistré seulement sur cet ordinateur ;
  « Changer » en bas du menu pour passer à l'autre espace ; Paramètres → Comptes pour effacer un code oublié).
  Chaque espace voit les deux groupes, ses créneaux, ses séances, ses diaporamas et son cahier-journal.
- **Programme annuel** : 24 semaines (phase 1 = guide, semaines 1-12 ; phases 2-3 = adaptation, semaines 13-24),
  évaluations en semaines 1, 6, 12, 18 et 24. Les lettres A, B, C ouvrent la fiche de chaque séance.
- **Calendrier** : Paramètres → Calendrier (premier lundi et semaines de vacances). Les dates par défaut
  (début le 04/01/2027, vacances les semaines du 25/01 et du 22/03) sont à remplacer par les vraies.
- **Emploi du temps** : chaque créneau porte une lettre (séance A, B ou C de la semaine) ; la séance du jour
  est choisie automatiquement d'après la semaine du programme.
- **336 séances** avec fiche Word (fiche enseignant, fiche élève, corrigé) et PowerPoint modifiable ;
  les séances B de maths contiennent une animation (27 animations dans `ressources/animations/`).
- **Cahier-journal** au format du modèle TARL de l'école : Date, Jour, Période, Séance en cases séparées,
  réalisé, difficultés, reprises, taux de réussite, signatures et cachet de l'inspecteur ; impression A4.
- Documents du dispositif : `ressources/Cahier des charges - soutien prolongé 5AEP-6AEP.docx` et
  `ressources/Grille de programmation 5AEP-6AEP.xlsx` (dates recalculées depuis la feuille Calendrier).
- Régénérer les contenus : `node outils/construire-programme.js` (séances), puis
  `node outils/generer-pptx.js ressources/pptx p-` et `node outils/generer-docx.js ressources/fiches p-` ;
  animations : `python outils/manim/rendre.py` (Manim Community).

## Parcours d'une séance

1. **Tableau de bord** : se connecter à son espace ; les séances de la semaine s'affichent avec leurs dates.
2. **Ouvrir la séance** depuis le tableau de bord ou l'emploi du temps : fiche enseignant complète.
3. **Projeter** : plein écran, seulement le contenu élève. Touches : → ou Espace (suivant), ← (précédent),
   **A** (afficher l'aide), **C** (afficher la correction), Échap (quitter).
   Le PowerPoint modifiable est aussi accessible depuis la fiche (aides et corrections apparaissent au clic).
4. **Renseigner le cahier-journal** après la séance : il est prérempli (créneau, séance, objectif, étapes, ressources) ;
   compléter réalisé, difficultés, acquis, suites, et mettre à jour l'évaluation des élèves.
5. **Cahier-journal** : choisir la période, **Imprimer** (A4, une page par séance, cadre pour les observations,
   signatures Enseignant / Directeur / Inspecteur et cachet) ou **Exporter en Word**.

## Remplacer les données fictives

- **Élèves** : Groupes et suivi → Importer (CSV ou Excel). Modèle : `ressources/modeles/modele_eleves.xlsx`.
- **Emploi du temps** : Emploi du temps → Importer, ou saisie créneau par créneau. Modèle : `ressources/modeles/modele_emploi_du_temps.xlsx`.
  Le total de chaque enseignant et de chaque groupe est comparé à 7 h 30 ; tout écart est signalé en rouge.
- **Établissement, enseignants, quota** : Paramètres.
- **Fiches** : chaque fiche se modifie dans le logiciel (bouton « Modifier la fiche ») ; on peut revenir à la version d'origine.

## Contenus fournis

| Niveau | Discipline | Contenu |
|---|---|---|
| 5AEP et 6AEP | Français, arabe, maths | Progression de soutien : diagnostic, 7 ou 8 compétences avec activités à 3 niveaux d'aide, évaluations courtes, seuils |
| 6AEP | Français | Semaine 1 « Mon quartier » d'après vos plans : 6 séances (séance 4 = pilote complète) ; semaine 5 de révision prévue |
| 5AEP | Français | Pilote : « Le cartable de Yassine » (groupes de sens, repérer et prouver) |
| 6AEP | Français | Pilote : séance 4 « Demain, nous irons à la poste » (dialogue + lecture) |
| 5AEP | Arabe | Pilote : « السوق الأسبوعي » (شدة، تنوين، أل ; texte entièrement vocalisé) |
| 6AEP | Arabe | Pilote : « في مكتبة الحي » (تنغيم، استنتاج ; vocalisation partielle + version vocalisée en aide) |
| 5AEP | Maths | Pilote : représenter et comparer des fractions (bandes, droite graduée) |
| 6AEP | Maths | Pilote : calculer un pourcentage d'une quantité |

Chaque séance a : fiche enseignant, support projetable, PowerPoint (`ressources/pptx/`),
Word avec fiche enseignant + fiche d'exercices élève + corrigé expliqué (`ressources/fiches/`).

**Alignement sur les documents officiels** : seule la séance de maths 6AEP est marquée « vérifiée »
(cadre de référence CNEE 2022, 6e année, et guide « الدعم الممتد » 2025-2026, consultés).
Les autres fiches portent la mention **« à vérifier »** : le programme de 5e et les livrets n'ont pas pu être consultés.
Les références sont listées dans Paramètres.

## Fonctions testées (navigateur Chromium automatisé, données fictives)

- Ajout d'un créneau → écart +0 h 30 signalé ; suppression → retour à 7 h 30 conforme pour les deux enseignants.
- Ouverture d'une séance depuis le tableau de bord avec sa date et son créneau.
- Projection plein écran : navigation, aide et correction révélées à la demande, aucune note enseignant affichée ;
  projection en arabe de droite à gauche.
- Cahier-journal prérempli (objectif, étapes), saisie des observations et des évaluations, impression A4 (PDF, une page par séance), export Word.
- Fermeture et réouverture du navigateur : les saisies et le suivi des reprises sont conservés.
- Import CSV (séparateur « ; ») de 2 élèves et import du modèle Excel d'emploi du temps.
- Toutes les pages du logiciel s'ouvrent sans erreur (nouvelle interface animée).
- Application de bureau : ouverture, données conservées après fermeture, ouverture d'un PowerPoint depuis la fiche.
- Les 11 PowerPoint et 11 Word ont passé les validateurs de format et ont été contrôlés visuellement.

Non testé ici : ouverture réelle dans PowerPoint ou Word (contrôle fait avec LibreOffice), impression sur imprimante physique, Safari.

## Régénérer les PowerPoint et Word (enseignant ou développeur)

Nécessite Node.js : dans ce dossier, `npm install` puis `npm run supports`.
Pour reconstruire les applications Mac et Windows : `node bureau/construire.js` (résultat dans `dist/`).
