#!/bin/bash
# Installe « Soutien scolaire » dans Applications (signature locale), puis l'ouvre. L'ancienne version est renommée, jamais supprimée.
cd "$(dirname "$0")" || exit 1
APP="Soutien scolaire.app"; CIBLE="/Applications/$APP"
if [ ! -d "$APP" ]; then echo "Application introuvable à côté de ce fichier."; read -r -p "Appuyez sur Entrée pour fermer."; exit 1; fi
if [ -d "$CIBLE" ]; then echo "Ancienne version conservée sous un autre nom."; mv "$CIBLE" "/Applications/Soutien scolaire (ancienne version $(date +%Y-%m-%d-%H%M%S)).app"; fi
echo "Installation…"
ditto "$APP" "$CIBLE" && xattr -cr "$CIBLE" && codesign --force --deep --sign - "$CIBLE" && open "$CIBLE" && echo "C'est prêt. Vous pouvez fermer cette fenêtre."
