# essai rapide d'animations : bash outils/essai_mod.sh fichier.png S21 C21g1… : dernières images de chaque clip, en planche
cd "$(dirname $0)/../manim"; P=$1; shift; rm -rf /tmp/manim/e; mkdir -p /tmp/manim/e/i; export SRC=${SRC:-scenes_mod}
printf '%s\n' $* | xargs -P4 -I{} sh -c '/tmp/manimenv/bin/manim render -ql --save_sections --media_dir /tmp/manim/e/{} -v ERROR --progress_bar none --disable_caching $SRC.py {} 2>&1 | grep -iE "error|exception|line " ; for f in /tmp/manim/e/{}/videos/$SRC/*/sections/{}_*[0-9].mp4; do b=$(basename $f .mp4); ffmpeg -v error -y -sseof -0.15 -i $f -update 1 /tmp/manim/e/i/$b.png; done'
montage $(ls -v /tmp/manim/e/i/*.png) -label '' -tile 4x -geometry 480x270+4+4 -background '#888' $P; ls /tmp/manim/e/i | wc -l
