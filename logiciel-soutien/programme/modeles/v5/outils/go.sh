cd /home/user/mes-skills/logiciel-soutien/programme/modeles/v5; export NODE_PATH=/tmp/gen/node_modules; n=$1; N=$(printf %02d $n); d=/tmp/w/ma$n
python3 seance_ma.py $n $d e || exit 1
dotnet /tmp/oxv/out/oxv.dll "$d/MA $N.pptx" | tail -2; python3 -I verif.py "$d/MA $N.pptx" | tail -4; [ -n "$2" ] || bash /tmp/w/voir.sh $d etats.pptx 40
