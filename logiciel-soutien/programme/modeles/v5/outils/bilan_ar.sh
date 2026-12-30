# bilans de maths en arabe : bash outils/bilan_ar.sh dossier_des_bilans_français(…/3 Mathématiques) → /tmp/w/sortie/Maths_v_arabe/S10 et S19
cd "$(dirname $0)/.."; export SOUTIEN_LANGUE=ar SOUTIEN_IMG=${SOUTIEN_IMG:-/tmp/w/imgar2} SOUTIEN_MANQUE=/tmp/w/ar/finb.json; rm -f $SOUTIEN_MANQUE
for n in 10 19; do o=/tmp/w/sortie/Maths_v_arabe/S$n; mkdir -p "$o"; python3 passation.py ma $n "$o" $1x >/dev/null || echo ECHEC
 for g in 1 2; do c="MA $n - Groupe $g"; python3 docx_ar.py "$1/S$n/$c - Dossier de l'enseignant.docx" "$o/$c - Dossier de l'enseignant.docx"
  python3 bilan_compact.py ma $n $g "/mnt/project-files/soutien/$([ $n = 10 ] && echo bilan-intermediaire || echo bilan-final)/Word/Mathématiques - groupe $g - cahier élève.docx" "$o/$c - Cahier de l'élève.docx" ar; done
 python3 docx_ar.py "$1/S$n/MA $n - Grille de saisie.xlsx" "$o/MA $n - Grille de saisie.xlsx"
 (cd "$o"; mkdir -p /tmp/w/ve/$n; mv etats.pptx /tmp/w/ve/$n/ 2>/dev/null; python3 -I $(cat /tmp/sofpath)/soffice.py --headless --convert-to pdf *.docx >/dev/null 2>&1; dotnet /tmp/oxw/out/oxw.dll *.docx | tail -1; dotnet /tmp/oxv/out/oxv.dll *.pptx | tail -1; for p in *.pdf; do pdfinfo "$p" | grep Pages; done | tr '\n' ' '); python3 -I verif.py "$o"/*.pptx; done
cat $SOUTIEN_MANQUE 2>/dev/null
