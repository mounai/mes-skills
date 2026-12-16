#!/bin/bash
# Installe « Soutien scolaire » sur ce Mac : autorise l'application (signature locale),
# la copie dans Applications si elle n'y est pas encore, puis l'ouvre.
cd "$(dirname "$0")" || exit 1
APP="Soutien scolaire.app"
if [ ! -d "$APP" ]; then echo "Application introuvable à côté de ce fichier."; read -r -p "Appuyez sur Entrée pour fermer."; exit 1; fi
echo "Préparation de l'application…"
xattr -cr "$APP"
codesign --force --deep --sign - "$APP" 2>/dev/null
if [ ! -d "/Applications/$APP" ]; then
  ditto "$APP" "/Applications/$APP" && xattr -cr "/Applications/$APP" && codesign --force --deep --sign - "/Applications/$APP" 2>/dev/null
fi
if [ -d "/Applications/$APP" ]; then open "/Applications/$APP"; else open "$APP"; fi
echo "C'est prêt. Vous pouvez fermer cette fenêtre."
