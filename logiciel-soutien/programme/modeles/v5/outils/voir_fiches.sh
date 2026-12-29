# fiches de français d'une séance, planches de contact : bash outils/voir_fiches.sh n
cd "$(dirname $0)/.."; n=$1; o=/tmp/w/ff/$n; rm -rf $o; mkdir -p $o /tmp/hf$n; python3 fr_fiches.py $n $o /tmp/m5/noms.json 2>&1 | tail -8
cd $o; for t in Fiches Corrigé; do HOME=/tmp/hf$n python3 -I $(cat /tmp/sofpath)/soffice.py --headless --convert-to pdf --outdir $o/$t "$(ls *$t*.docx)" >/dev/null 2>&1; pdftoppm -r 62 -png $t/*.pdf $o/v-$t; done
python3 - $o <<'P'
import sys,glob
from PIL import Image
f=sorted(glob.glob(sys.argv[1]+'/v-*.png'),key=lambda x:('Corr' in x,x)); I=[Image.open(x) for x in f]; w,h=I[0].size; c=6; r=-(-len(I)//c); O=Image.new('RGB',(w*c,h*r),'white')
[O.paste(m,(i%c*w,i//c*h)) for i,m in enumerate(I)]; O.save(sys.argv[1]+'/p.png'); print(len(I),'pages')
P
