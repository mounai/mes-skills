import sys,glob;from PIL import Image
d,o,c=sys.argv[1],sys.argv[2],int(sys.argv[3]);f=sorted(glob.glob(d+'/v-*.png'))
if len(sys.argv)>4:f=[f[int(i)-1] for i in sys.argv[4].split(',')]
I=[Image.open(x) for x in f];w,h=I[0].size;r=-(-len(I)//c);O=Image.new('RGB',(w*c,h*r),'white')
for i,m in enumerate(I):O.paste(m,((i%c)*w,(i//c)*h))
O.save(o)
