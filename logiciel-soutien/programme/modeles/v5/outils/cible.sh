# cible.sh dossier d1 d2 … : états finals des diapositives données, en 2 colonnes
cd $1; shift; L=""; for i in $*; do k=$(cut -d' ' -f$i fin.txt); L="$L $(ls v-*.png | sed -n ${k}p)"; done; montage $L -tile 2x -geometry +6+6 C.png; identify C.png
