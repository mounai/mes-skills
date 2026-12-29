# séances complètes de français, 4 à la fois : bash outils/tout_fr.sh 2 3 4 → /tmp/w/sortie/2 Français/S??
cd "$(dirname $0)/.."; export NODE_PATH=/tmp/gen/node_modules
if [ $# -gt 1 ]; then printf '%s\n' $* | xargs -P4 -I{} sh -c 'bash outils/tout_fr.sh {} > /tmp/w/tf{}.log 2>&1; cat /tmp/w/tf{}.log'; exit; fi
n=$1; N=$(printf %02d $n); o="/tmp/w/sortie/2 Français/S$N"; rm -rf "$o"; mkdir -p "$o"; export HOME=/tmp/hf$n; mkdir -p $HOME
export SOUTIEN_IMG=/tmp/w/img$n; mkdir -p $SOUTIEN_IMG; cp -r --update=none /tmp/gen/img5/. $SOUTIEN_IMG/
if [ $n = 1 ]; then python3 fr01.py "$o" && python3 fr01_fiches.py "$o" /tmp/m5/noms.json && python3 fr01_guide.py "$o"; else python3 seance_fr.py $n "$o" && python3 fr_fiches.py $n "$o" /tmp/m5/noms.json && python3 fr_guide.py $n "$o"; fi || { echo "ECHEC $n"; exit; }
( cd "$o"; dotnet /tmp/oxv/out/oxv.dll *.pptx | tail -1; dotnet /tmp/oxw/out/oxw.dll *.docx | tail -1; python3 -I $(cat /tmp/sofpath)/soffice.py --headless --convert-to pdf *.docx >/dev/null 2>&1; for p in *.pdf; do pdfinfo "$p" | grep Pages; done | tr '\n' ' ' ); echo; python3 -I verif.py "$o"/*.pptx
