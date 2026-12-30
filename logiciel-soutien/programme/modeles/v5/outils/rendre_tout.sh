# rendre_tout.sh liste.txt journal : rend les scènes listées (une par ligne), 4 à la fois
cd "$(dirname $0)/../manim"; xargs -P4 -n1 env MANIM_OUT=${MANIM_OUT:-/tmp/manim/v} bash videos.sh < "$1" > "$2" 2>&1
