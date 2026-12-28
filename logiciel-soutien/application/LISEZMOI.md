# Soutien scolaire, version 4

Application de bureau (Electron) pour piloter le programme de soutien. Données chiffrées sur l'ordinateur, fonctionnement hors ligne.

- `noyau/` : référentiel, calculs, rapports et préparation IA. Aucune dépendance, utilisable avec Node.
- `app/` : interface, vingt modules. `bureau/` : fichiers, chiffrement, Word, PDF, accès OpenAI.
- `outils/construire-contenu.js` rassemble les séances et les supports ; `outils/assembler.js` prépare le dossier de l'application ; `outils/empaqueter.js` crée les versions macOS et Windows ; `bureau/installateur.nsi` crée l'installateur Windows (makensis).
- `tests/calculs.js` (Node), `tests/parcours.js` et `tests/droits.js` (Playwright et Electron, variable `ELECTRON` = chemin du binaire).

Aucun nom d'élève ne doit entrer dans ce dépôt.
