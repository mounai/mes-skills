# rendre.sh qualité(l|m) S01 S02… : une vidéo H.264 par clic dans /tmp/manim/SXX-k.mp4
cd "$(dirname "$0")"; q=$1; shift; mkdir -p /tmp/manim
for s in $*; do /tmp/manimenv/bin/manim render -q$q --fps 30 --save_sections --media_dir /tmp/manim/m -v ERROR --progress_bar none --disable_caching scenes_ma.py $s 2>&1 | grep -v Warning | tail -15; d=$(ls -dt /tmp/manim/m/videos/scenes_ma/*/sections | head -1); rm -f /tmp/manim/$s-*.mp4; for f in $d/${s}_*[0-9].mp4 $d/${s}_*.mp4; do [ -f "$f" ] && basename "$f"; done | sort -u | tr '\n' ' '; echo; done
