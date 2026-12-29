# séances complètes de maths dans /tmp/w/sortie/Mathématiques/S??
cd /home/user/mes-skills/logiciel-soutien/programme/modeles/v5; export NODE_PATH=/tmp/gen/node_modules
for n in $*; do N=$(printf %02d $n); o="/tmp/w/sortie/3 Mathématiques/S$N"; rm -rf "$o"; mkdir -p "$o"; python3 seance_ma.py $n "$o" && python3 ma_fiches.py $n "$o" /tmp/m5/noms.json && python3 ma_guide.py $n "$o" || { echo "ECHEC $n"; continue; }
( cd "$o"; dotnet /tmp/oxv/out/oxv.dll *.pptx | tail -1; dotnet /tmp/oxw/out/oxw.dll *.docx | tail -1; python3 -I $(cat /tmp/sofpath)/soffice.py --headless --convert-to pdf *.docx >/dev/null 2>&1; for p in *.pdf; do pdfinfo "$p" | grep Pages; done | tr '\n' ' ' ); echo; python3 -I verif.py "$o"/*.pptx; done
