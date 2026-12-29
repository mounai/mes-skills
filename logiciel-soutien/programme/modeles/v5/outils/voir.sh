# voir.sh dossier fichier.pptx [ppp] : planche des états
cd "$1"; python3 -I $(cat /tmp/sofpath)/soffice.py --headless --convert-to pdf "$2" >/dev/null 2>&1; rm -f v-*.png P*.png; pdftoppm -r ${3:-40} -png "${2%.pptx}.pdf" v 2>/dev/null; ls v-*.png | wc -l
