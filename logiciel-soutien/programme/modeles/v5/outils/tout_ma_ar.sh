# séances de maths en arabe, 4 à la fois : bash outils/tout_ma_ar.sh 1 2 3 → /tmp/w/sortie/Maths_v_arabe/S?? (vidéos arabes dans /tmp/manim/var)
cd "$(dirname $0)/.."; export NODE_PATH=/tmp/gen/node_modules SOUTIEN_LANGUE=ar MANIM_OUT=/tmp/manim/var
if [ $# -gt 1 ]; then printf '%s\n' $* | xargs -P4 -I{} sh -c 'bash outils/tout_ma_ar.sh {} > /tmp/w/tma{}.log 2>&1; cat /tmp/w/tma{}.log'; exit; fi
n=$1; N=$(printf %02d $n); o="/tmp/w/sortie/Maths_v_arabe/S$N"; rm -rf "$o"; mkdir -p "$o"; export HOME=/tmp/ha$n SOUTIEN_IMG=/tmp/w/imgar$n SOUTIEN_MANQUE=/tmp/w/ar/fin$n.json; rm -f $SOUTIEN_MANQUE; mkdir -p $HOME $SOUTIEN_IMG; cp -r --update=none /tmp/gen/img5/. $SOUTIEN_IMG/
python3 seance_ma.py $n "$o" && python3 ma_fiches.py $n "$o" /tmp/m5/noms.json && python3 ma_guide.py $n "$o" || { echo "ECHEC $n"; exit; }
[ -s $SOUTIEN_MANQUE ] && echo "S$N : $(wc -l < $SOUTIEN_MANQUE) textes sans traduction"
( cd "$o"; dotnet /tmp/oxv/out/oxv.dll *.pptx | tail -1; dotnet /tmp/oxw/out/oxw.dll *.docx | tail -1; python3 -I $(cat /tmp/sofpath)/soffice.py --headless --convert-to pdf *.docx >/dev/null 2>&1; for p in *.pdf; do pdfinfo "$p" | grep Pages; done | tr '\n' ' ' ); echo; python3 -I verif.py "$o"/*.pptx
