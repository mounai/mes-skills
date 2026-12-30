# fiches arabes de deux pages : bash outils/essai_ar.sh n…  → /tmp/w/faN
cd "$(dirname $0)/.."; export NODE_PATH=/tmp/gen/node_modules SOUTIEN_LANGUE=ar MANIM_OUT=/tmp/manim/var
for n in $*; do o=/tmp/w/fa$n; mkdir -p $o; rm -f $o/*; SOUTIEN_MANQUE=$o/m.json python3 ma_fiches.py $n $o; (cd $o; HOME=/tmp/hx$n python3 -I $(cat /tmp/sofpath)/soffice.py --headless --convert-to pdf *.docx >/dev/null 2>&1; i=0; for p in *.pdf; do i=$((i+1)); pdfinfo "$p" | grep Pages; pdftoppm -r 100 -png "$p" p$i; done; cat m.json 2>/dev/null; ls | head -20); done
