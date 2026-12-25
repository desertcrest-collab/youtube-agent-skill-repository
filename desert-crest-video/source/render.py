import sys,subprocess
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
W,H,FPS,END=1920,1080,30,50.0
G=(0,84,56); F='/usr/share/fonts/opentype/inter/InterDisplay-'
def font(w,s): return ImageFont.truetype(F+w+'.otf',s)
# start, photo, vertical crop centre 0-1, zoom from, to
S=[(0,'3d-design__006',.5,1.10,1.20),(3.05,'3d-design__013',.5,1.22,1.10),(6.25,'wide-pool-pavilion',.6,1.02,1.10),
(9.5,'3d-design__000',.5,1.02,1.12),(11.4,'3d-design__004',.5,1.08,1.14),(13.8,'3d-design__002',.5,1.14,1.20),(16.5,'3d-design__010',.55,1.12,1.22),
(21.7,'gallery__106',.6,1.02,1.09),(22.65,'home__123',.55,1.08,1.02),(23.9,'our-process__144',.45,1.02,1.09),(24.8,'wide-travertine-patio',.6,1.09,1.02),
(25.8,'home__114',.5,1.02,1.09),(27.45,'common__032',.6,1.10,1.02),(29.55,'wide-pool-lounge',.6,1.02,1.09),(31.15,'wide-raised-pool',.55,1.09,1.02),(32.35,'wide-freeform-pool',.6,1.02,1.08),
(33.4,'TEAM',.5,1,1),(39.6,'END',.5,1,1)]
def im(n):
    import glob; return Image.open(glob.glob(f'img/{n}.*')[0]).convert('RGB')
def cover(i,w,h,cy=.5): return ImageOps.fit(i,(w,h),Image.LANCZOS,centering=(.5,cy))
_c={}
def base(k):
    if k in _c: return _c[k]
    n,cy=S[k][1],S[k][2]
    if n=='TEAM':
        b=Image.new('RGB',(W,H),G); b.paste(cover(im('about-us__019'),1080,1080),(0,0))
    elif n=='END':
        b=cover(im('reviews__154'),W,H).filter(ImageFilter.GaussianBlur(7)); b=Image.blend(b,Image.new('RGB',(W,H),(0,30,20)),.55)
        d=ImageDraw.Draw(b); d.rounded_rectangle((180,250,760,830),28,fill='white')
        l=im('common__025'); b.paste(l.resize((520,520),Image.LANCZOS),(210,280))
    else: b=cover(im(n),2304,1296,cy)
    _c[k]=b; return b
def shot(k,t):
    s=S[k]; e=S[k+1][0] if k+1<len(S) else END; b=base(k)
    if b.size==(W,H): return b.copy()
    p=max(0,min(1.1,(t-s[0])/(e-s[0]))); z=s[3]+(s[4]-s[3])*p
    w,h=b.width/z,b.height/z; x,y=(b.width-w)/2,(b.height-h)/2
    return b.transform((W,H),Image.AFFINE,(w/W,0,x,0,h/H,y),Image.BICUBIC)
# text: start,end,x,y,string,weight,size,colour
def low(a,b,s,small=None): return ([(a,b,110,880,s,'Bold',88,'white')]+([(a,b,114,835,small,'SemiBold',36,(255,255,255))] if small else []))
T=low(.15,2.95,'Stop guessing.')+low(3.2,6.1,'See it in 3D first.','3D DESIGN')+low(6.5,9.35,'Start with your wish list.','STEP 1')\
+low(9.7,13.6,'Your yard, designed in 3D.','STEP 2')+low(14,16.3,'Want changes? We revise.','3D DESIGN')
T+=[(16.7,21.5,110,650,'We handle the paperwork','SemiBold',44,'white'),(17.7,21.5,110,715,'✓  HOA applications','Bold',68,'white'),(19.3,21.5,110,805,'✓  Engineering','Bold',68,'white'),(20.4,21.5,110,895,'✓  Building permits','Bold',68,'white')]
T+=low(21.8,22.6,'Pools')+low(22.7,23.85,'Outdoor kitchens')+low(24,24.75,'Pergolas')+low(24.9,25.75,'Patios')+low(25.9,29.4,'Desert landscaping')+low(29.7,33.3,'Real Desert Crest projects')
T+=[(33.5,39.6,1160,330,'Family owned','Bold',88,'white'),(34.6,39.6,1160,460,'In Phoenix since 2007','SemiBold',58,'white'),(37.05,39.6,1160,560,'Licensed, bonded & insured','SemiBold',46,'white'),(37.05,39.6,1160,630,'ROC 239972  •  ROC 280669','Medium',36,(205,230,218))]
T+=[(39.7,99,850,290,'Free estimate','SemiBold',60,'white'),(39.9,99,845,375,'623-780-8900','Bold',138,'white'),(40.3,99,850,560,'desertcrestllc.com','SemiBold',60,'white'),(44.6,99,850,700,'See it before we build it.','SemiBold',54,(190,235,210))]
def grad():
    g=Image.new('L',(1,H)); [g.putpixel((0,y),int(max(0,(y-520)/560)**.8*205)) for y in range(H)]
    return g.resize((W,H))
GR=grad(); BL=Image.new('RGB',(W,H),(0,14,10))
def frame(t):
    k=max(i for i in range(len(S)) if S[i][0]<=t); f=shot(k,t); fd=.3 if 21<S[k][0]<33 else .5
    if k and t-S[k][0]<fd: 
        a=(t-S[k][0])/fd; f=Image.blend(shot(k-1,t),f,a*a*(3-2*a))
    if t<33.6: f.paste(BL,(0,0),GR)
    L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L); any_=False
    for a,b,x,y,s,w,z,c in T:
        if a<=t<b:
            any_=True; p=min(1,(t-a)/.3); p=1-(1-p)**3; o=int(255*min(p,1,(b-t)/.12)); c=(255,255,255) if c=='white' else c
            xx=x+(1-p)*-30
            if s[0]=='✓':
                r=z*.36; cx,cy=x+r,y+z*.6; d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(0,130,86,o)); d.line((cx-r*.45,cy,cx-r*.1,cy+r*.38,cx+r*.5,cy-r*.38),fill=(255,255,255,o),width=7); s=s[3:]; xx+=70
            d.text((xx,y),s,font=font(w,z),fill=c+(o,))
    if any_:
        bb=L.getbbox() or (0,0,1,1); bb=(max(0,bb[0]-40),max(0,bb[1]-40),min(W,bb[2]+40),min(H,bb[3]+40)); c=L.crop(bb); m=c.getchannel('A').filter(ImageFilter.BoxBlur(9)).point(lambda v:min(255,int(v*1.1)))
        f.paste((0,18,12),bb,m); f.paste(c,bb,c)
    if t<.4: pass
    if t>END-.7: f=Image.blend(f,Image.new('RGB',(W,H)),min(1,(t-END+.7)/.7))
    return f
if sys.argv[1]=='still':
    ts=[1,4.5,8,10.5,13,15,21,22.3,23.4,24.5,25.4,27,28.5,30.5,32,33,38.5,46]
    M=Image.new('RGB',(6*480,3*270))
    for i,t in enumerate(ts): M.paste(frame(t).resize((480,270),Image.LANCZOS),(i%6*480,i//6*270))
    M.save('stills.png')
else:
    i,n=int(sys.argv[1]),int(sys.argv[2]); N=int(END*FPS); a,b=N*i//n,N*(i+1)//n
    p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -preset veryfast -crf 17 -threads 1 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -vf scale=out_color_matrix=bt709:out_range=tv seg/{i:02d}.mp4'.split(),stdin=subprocess.PIPE)
    for q in range(a,b): p.stdin.write(frame(q/FPS).tobytes())
    p.stdin.close(); sys.exit(p.wait())
