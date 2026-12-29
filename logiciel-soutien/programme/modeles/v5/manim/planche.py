import sys,glob,subprocess,os
from PIL import Image
n=sys.argv[1]; d=sorted(glob.glob('/tmp/manim/m/videos/scenes_ma/*/sections'),key=os.path.getmtime)[-1]; I=[]
for f in sorted(glob.glob(f'{d}/{n}_*.mp4'),key=lambda f:int(f.split('_')[-1][:-4])):
    D=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
    for t in (D*.45,D-.1):
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',f,'-frames:v','1','/tmp/manim/x.png']); I.append(Image.open('/tmp/manim/x.png').convert('RGB').resize((480,270)))
c=4; W=Image.new('RGB',(c*484,-(-len(I)//c)*274),'black')
for i,m in enumerate(I): W.paste(m,((i%c)*484,(i//c)*274))
W.save(f'/tmp/manim/P{n}.png')
