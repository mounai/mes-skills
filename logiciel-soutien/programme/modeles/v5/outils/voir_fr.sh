# états et planche de contact des séances de français, 4 à la fois : bash outils/voir_fr.sh 2 3 …
cd "$(dirname $0)/.."; export NODE_PATH=/tmp/gen/node_modules
if [ $# -gt 1 ]; then printf '%s\n' $* | xargs -P4 -I{} bash outils/voir_fr.sh {}; exit; fi
n=$1; export SOUTIEN_IMG=/tmp/w/img$n; mkdir -p $SOUTIEN_IMG; cp -rn /tmp/gen/img5/. $SOUTIEN_IMG/; o=/tmp/w/f$n; mkdir -p $o /tmp/hf$n; python3 seance_fr.py $n $o e > $o/log 2>&1 || { tail -2 $o/log | cut -c1-300; exit; }
cat $o/log | cut -c1-200; HOME=/tmp/hf$n bash outils/voir.sh $o etats.pptx 45 >/dev/null; python3 /tmp/w/planche.py $o /tmp/w/pl/f$n.png 6 $(tr ' ' ',' < $o/fin.txt) >/dev/null
