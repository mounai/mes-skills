# séances complètes de maths, 4 à la fois : bash outils/tout_ma.sh 2 3 4 → /tmp/w/sortie/3 Mathématiques/S??
cd "$(dirname $0)/.."; export NODE_PATH=/tmp/gen/node_modules
if [ $# -gt 1 ]; then printf '%s\n' $* | xargs -P4 -I{} sh -c 'bash outils/tout_ma.sh {} > /tmp/w/tm{}.log 2>&1; cat /tmp/w/tm{}.log'; exit; fi
n=$1; N=$(printf %02d $n); o="/tmp/w/sortie/3 Mathématiques/S$N"; rm -rf "$o"; mkdir -p "$o"; export HOME=/tmp/h$n; mkdir -p $HOME
python3 seance_ma.py $n "$o" && python3 ma_fiches.py $n "$o" /tmp/m5/noms.json && python3 ma_guide.py $n "$o" || { echo "ECHEC $n"; exit; }
( cd "$o"; dotnet /tmp/oxv/out/oxv.dll *.pptx | tail -1; dotnet /tmp/oxw/out/oxw.dll *.docx | tail -1; python3 -I $(cat /tmp/sofpath)/soffice.py --headless --convert-to pdf *.docx >/dev/null 2>&1; for p in *.pdf; do pdfinfo "$p" | grep Pages; done | tr '\n' ' ' ); echo; python3 -I verif.py "$o"/*.pptx
