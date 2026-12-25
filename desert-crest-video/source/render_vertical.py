"""Vertical 1080x1920 cut. Usage: render_vertical.py still | render_vertical.py PART PARTS"""
import glob,subprocess,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
W,H,FPS,END=1080,1920,30,50.0
G=(0,84,56); F='/usr/share/fonts/opentype/inter/InterDisplay-'
def font(w,s): return ImageFont.truetype(F+w+'.otf',s)
# start, photo, horizontal focus from/to (0 left - 1 right), zoom from/to
S=[(0,'3d-design__006',.52,.58,1.04,1.10),(3.05,'3d-design__013',.58,.70,1.10,1.10),(6.25,'tall-firepit-pool',.5,.5,1.02,1.10),
(9.5,'3d-design__000',.95,.74,1.03,1.08),(11.4,'3d-design__004',.48,.52,1.03,1.08),(13.8,'3d-design__002',.52,.52,1.08,1.13),(16.5,'3d-design__010',.40,.62,1.12,1.12),
(21.7,'tall-spa-pool',.5,.5,1.02,1.09),(22.65,'tall-kitchen',.5,.5,1.09,1.02),(23.9,'our-process__144',.40,.50,1.03,1.05),(24.8,'tall-travertine-patio',.5,.5,1.09,1.02),
(25.8,'tall-desert-path',.5,.5,1.02,1.09),(27.45,'common__032',.30,.45,1.04,1.04),(29.55,'tall-raised-spa',.5,.5,1.02,1.09),(31.15,'tall-pergola-path',.5,.5,1.09,1.02),(32.35,'wide-freeform-pool',.45,.52,1.03,1.05),
(33.4,'TEAM',0,0,1,1),(39.6,'END',0,0,1,1)]
def im(n): return Image.open(glob.glob(f'img/{n}.*')[0]).convert('RGB')
_c={}
def base(k):
    if k in _c: return _c[k]
    n=S[k][1]
    if n=='TEAM':
        b=Image.new('RGB',(W,H),G); b.paste(im('about-us__019').resize((W,W),Image.LANCZOS),(0,170))
    elif n=='END':
        b=ImageOps.fit(im('reviews__154'),(W,H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(9)); b=Image.blend(b,Image.new('RGB',(W,H),(0,30,20)),.6)
        ImageDraw.Draw(b).rounded_rectangle((270,300,810,840),30,fill='white'); b.paste(im('common__025').resize((490,490),Image.LANCZOS),(295,325))
    else:
        b=im(n); s=max(W/b.width,H/b.height)*1.1; b=b.resize((round(b.width*s),round(b.height*s)),Image.LANCZOS)
    _c[k]=b; return b
def shot(k,t):
    s=S[k]; e=S[k+1][0] if k+1<len(S) else END; b=base(k)
    if s[1] in('TEAM','END'): return b.copy()
    p=max(0,min(1.15,(t-s[0])/(e-s[0])))
    r=(b.height/H if b.width/b.height>=W/H else b.width/W)/(s[4]+(s[5]-s[4])*p); w,h=W*r,H*r
    cx=s[2]+(s[3]-s[2])*p; x=max(0,min(b.width-w,cx*b.width-w/2)); y=(b.height-h)/2
    return b.transform((W,H),Image.AFFINE,(r,0,x,0,r,y),Image.BICUBIC)
# Text stays inside x 70-920 and y 220-1540, clear of the apps' buttons and captions.
X=70
def head(a,b,s,small=None):
    ls=s.split('|'); y=1500-len(ls)*112
    return ([(a,b,X,y-62,small,'SemiBold',42,'white','l')] if small else [])+[(a,b,X,y+i*112,l,'Bold',100,'white','l') for i,l in enumerate(ls)]
T=head(.0,2.95,'Stop|guessing.')+head(3.2,6.1,'See it in|3D first.','3D DESIGN')+head(6.5,9.35,'Start with|your wish list.','STEP 1')\
+head(9.7,13.6,'Your yard,|designed in 3D.','STEP 2')+head(14,16.3,'Want changes?|We revise.','3D DESIGN')
T+=[(16.7,21.5,X,1130,'We handle the paperwork','SemiBold',50,'white','l'),(17.7,21.5,X,1215,'✓HOA applications','Bold',80,'white','l'),(19.3,21.5,X,1315,'✓Engineering','Bold',80,'white','l'),(20.4,21.5,X,1415,'✓Building permits','Bold',80,'white','l')]
T+=head(21.8,22.6,'Pools')+head(22.7,23.85,'Outdoor|kitchens')+head(24,24.75,'Pergolas')+head(24.9,25.75,'Patios')+head(25.9,29.4,'Desert|landscaping')+head(29.7,33.3,'Real Desert|Crest projects')
T+=[(33.5,39.6,X,1290,'Family owned','Bold',100,'white','l'),(34.6,39.6,X,1412,'In Phoenix since 2007','SemiBold',58,'white','l'),(37.05,39.6,X,1490,'Licensed, bonded & insured','SemiBold',50,'white','l'),(37.05,39.6,X,1558,'ROC 239972  •  ROC 280669','Medium',38,(205,230,218),'l')]
C=W//2
T+=[(39.7,99,C,900,'Free estimate','SemiBold',68,'white','m'),(39.9,99,C,993,'623-780-8900','Bold',112,'white','m'),(40.3,99,C,1160,'desertcrestllc.com','SemiBold',68,'white','m'),(44.6,99,C,1310,'See it before we build it.','SemiBold',58,(190,235,210),'m')]
g=Image.new('L',(1,H)); [g.putpixel((0,y),int(max(0,min(1,(y-900)/650))**.9*190)) for y in range(H)]
GR=g.resize((W,H)); BL=Image.new('RGB',(W,H),(0,14,10))
def frame(t):
    k=max(i for i in range(len(S)) if S[i][0]<=t); f=shot(k,t); fd=.3 if 21<S[k][0]<33 else .5
    if k and t-S[k][0]<fd: a=(t-S[k][0])/fd; f=Image.blend(shot(k-1,t),f,a*a*(3-2*a))
    if t<33.6: f.paste(BL,(0,0),GR)
    L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    for a,b,x,y,s,w,z,c,al in T:
        if a<=t<b:
            p=1 if a==0 else 1-(1-min(1,(t-a)/.3))**3; o=int(255*min(p,1,(b-t)/.12)); c=(255,255,255) if c=='white' else c; xx=x-(1-p)*(30 if al=='l' else 0)
            if s[0]=='✓':
                r=z*.38; cx,cy=x+r,y+z*.62; d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(0,130,86,o)); d.line((cx-r*.45,cy,cx-r*.1,cy+r*.38,cx+r*.5,cy-r*.38),fill=(255,255,255,o),width=8); s=s[1:]; xx+=84
            d.text((xx,y),s,font=font(w,z),fill=c+(o,),anchor='la' if al=='l' else 'ma')
    bb=L.getbbox()
    if bb:
        bb=(max(0,bb[0]-40),max(0,bb[1]-40),min(W,bb[2]+40),min(H,bb[3]+40)); c=L.crop(bb); m=c.getchannel('A').filter(ImageFilter.BoxBlur(9))
        f.paste((0,18,12),bb,m); f.paste(c,bb,c)
    if t>END-.7: f=Image.blend(f,Image.new('RGB',(W,H)),min(1,(t-END+.7)/.7))
    return f
if __name__=='__main__':
    if sys.argv[1]=='still':
        ts=[0,4.5,8,9.8,11,13,15,21,22.3,23.4,24.5,25.4,27,28.5,30.5,32,33,38.5,42,47]; M=Image.new('RGB',(10*250,2*444))
        for i,t in enumerate(ts): M.paste(frame(t).resize((250,444),Image.LANCZOS),(i%10*250,i//10*444))
        M.save('stills.png')
    else:
        i,n=int(sys.argv[1]),int(sys.argv[2]); N=int(END*FPS)
        p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -preset veryfast -crf 18 -threads 1 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -vf scale=out_color_matrix=bt709:out_range=tv seg/v{i:02d}.mp4'.split(),stdin=subprocess.PIPE)
        for q in range(N*i//n,N*(i+1)//n): p.stdin.write(frame(q/FPS).tobytes())
        p.stdin.close(); sys.exit(p.wait())
