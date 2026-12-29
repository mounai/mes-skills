# diapositives nouvelles d'une séance : première/dernière manip, modèle, vrai-faux, corrections, vie
N=$1; bash fin.sh /tmp/w/ma$N 60 3 | tail -1; D=/tmp/w/ma$N; T=$(wc -w < $D/fin.txt); K=$((T-19)); bash cible.sh $D $((6+K)) $((7+K)) $((8+K)) $((9+K)) $((14+K)) $((15+K))
