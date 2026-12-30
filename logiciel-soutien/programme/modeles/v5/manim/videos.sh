# videos.sh S01 S02… : vidéos définitives (720p) dans $MANIM_OUT (défaut /tmp/manim/v) : S01-1.mp4, S01-1-debut.png, S01-1-fin.png
cd "$(dirname "$0")"; O=${MANIM_OUT:-/tmp/manim/v}; mkdir -p $O
for s in $*; do case $s in [SC]2[1-4]*) src=scenes_mod;; [SC]2[5-9]*|[SC]30*) src=scenes_geo;; P*|M*) src=scenes_op;; C*) grep -q "\"$s\"" corr.json && src=scenes_op || src=scenes_corr;; *) src=scenes_ma;; esac; rm -rf /tmp/manim/h/$s; /tmp/manimenv/bin/manim render -qm --fps 30 --save_sections --media_dir /tmp/manim/h/$s -v ERROR --progress_bar none --disable_caching $src.py $s 2>&1 | grep -iE "error|exception" 
 for f in /tmp/manim/h/$s/videos/$src/*/sections/${s}_*.mp4; do k=${f##*_}; k=${k%.mp4}; b=$O/$s-$k
  ffmpeg -v error -y -i $f -an -c:v libx264 -profile:v high -level 4.0 -pix_fmt yuv420p -crf 20 -preset slow -tune animation -g 30 -movflags +faststart $b.mp4
  ffmpeg -v error -y -i $b.mp4 -frames:v 1 $b-debut.png; ffmpeg -v error -y -sseof -0.15 -i $b.mp4 -update 1 $b-fin.png; done; echo $s $(ls $O/$s-*.mp4 | wc -l); done
