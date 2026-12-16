#!/bin/bash
# Régénère les diaporamas PowerPoint, les fiches Word et les modèles Excel
# à partir de data/seances.js. À lancer depuis le dossier logiciel-soutien :
#   bash outils/generer.sh
# Prérequis : Node.js 18+ et Python 3 ; dépendances : npm install pptxgenjs docx jszip ; pip install openpyxl
set -e
cd "$(dirname "$0")/.."
node outils/generer-pptx.js
node outils/generer-docx.js
python3 outils/generer-modeles-xlsx.py
