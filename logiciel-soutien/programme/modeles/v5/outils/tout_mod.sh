# modules de mathématiques hors calendrier : bash outils/tout_mod.sh 21 22 … → /tmp/w/sortie/4 Modules de mathématiques/Module NN
cd "$(dirname $0)/.."; export NODE_PATH=/tmp/gen/node_modules
if [ $# -gt 1 ]; then printf '%s\n' $* | xargs -P4 -I{} sh -c 'bash outils/tout_mod.sh {} > /tmp/w/tmod{}.log 2>&1; cat /tmp/w/tmod{}.log'; exit; fi
n=$1; N=$(printf %02d $((n-20))); o="/tmp/w/sortie/4 Modules de mathématiques/Module $N"; rm -rf "$o"; mkdir -p "$o"; export HOME=/tmp/hm$n; mkdir -p $HOME; export SOUTIEN_IMG=/tmp/w/imgm$n; mkdir -p $SOUTIEN_IMG; cp -r --update=none /tmp/gen/img5/. $SOUTIEN_IMG/
python3 seance_ma.py $n "$o" && python3 ma_fiches.py $n "$o" /tmp/m5/noms.json && python3 ma_guide.py $n "$o" || { echo "ECHEC $n"; exit; }
( cd "$o"; dotnet /tmp/oxv/out/oxv.dll *.pptx | tail -1; dotnet /tmp/oxw/out/oxw.dll *.docx | tail -1; python3 -I $(cat /tmp/sofpath)/soffice.py --headless --convert-to pdf *.docx >/dev/null 2>&1; for p in *.pdf; do pdfinfo "$p" | grep Pages; done | tr -s '\n ' ' ' ); echo; python3 -I verif.py "$o"/*.pptx
