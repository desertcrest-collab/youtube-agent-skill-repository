"""Instagram Reel: 32.5 s, 1080x1920, word-synced captions.
Usage: render_instagram.py audio | cover | still | PART PARTS"""
import subprocess,sys
from PIL import Image,ImageDraw,ImageFilter
import render_vertical as rv
from render_vertical import W,H,FPS,G,im,font
END=rv.END=32.5
# voice-over pieces kept: source start, source end, new start
CUT=[(0,6.2,0),(9.55,13.65,6.25),(16.6,21.6,10.35),(21.8,29.5,15.35),(39.62,47.65,23.05)]
def new(t): return next(n+t-a for a,b,n in CUT if a<=t<=b)
S=rv.S=[(0,'3d-design__006',.52,.56,1.03,1.10),(1.4,'3d-design__013',.72,.66,1.16,1.10),(3.05,'3d-design__004',.48,.52,1.03,1.07),(4.45,'3d-design__002',.52,.52,1.07,1.12),
(6.25,'3d-design__000',.95,.74,1.03,1.08),(8.1,'3d-design__013',.56,.66,1.10,1.10),(10.35,'3d-design__010',.40,.62,1.12,1.12),
(15.3,'tall-spa-pool',.5,.5,1.02,1.09),(16.2,'tall-kitchen',.5,.5,1.09,1.02),(17.5,'our-process__144',.40,.50,1.03,1.05),(18.38,'tall-travertine-patio',.5,.5,1.09,1.02),
(19.35,'tall-desert-path',.5,.5,1.02,1.09),(21.0,'common__032',.30,.45,1.04,1.04),(23.0,'END',0,0,1,1)]
# caption lines: (word, source time)...
CAP=[[('Stop',0),('guessing',.48)],[('what',.96),('your',1.12),('new',1.28)],[('backyard',1.44),('will',2),('look',2.16),('like.',2.32)],[('See',3.12),('it',3.32),('in',3.44),('3D,',3.6)],[('before',4.48),('you',4.96)],[('break',5.12),('ground.',5.36)],
[('We',9.6),('map',9.76),('your',10)],[('property',10.16),('by',10.56),('drone,',10.72)],[('then',11.44),('show',11.6),('you',11.84)],[('the',12),('design',12.08),('in',12.64),('3D.',12.8)],
[('Pools.',21.84)],[('Outdoor',22.72),('kitchens.',23.2)],[('Pergolas.',24)],[('Patios.',24.88)],[('And',25.84),('desert',26.08)],[('landscaping,',26.48)],[('made',27.52),('for',27.84),('the',28)],[('Arizona',28.16),('sun.',28.72)]]
CAP=[[(w,new(t)) for w,t in l] for l in CAP]
CHECK=[(10.4,None,'We handle the paperwork'),(new(17.76),1,'HOA applications'),(new(19.36),1,'Engineering'),(new(20.48),1,'Building permits')]
HI=(142,240,190)
def endcard():
    b=Image.new('RGB',(W,H),G); b.paste(im('about-us__019').resize((W,W),Image.LANCZOS),(0,40)); d=ImageDraw.Draw(b)
    d.rounded_rectangle((70,1365,290,1585),18,fill='white'); b.paste(im('common__025').resize((200,200),Image.LANCZOS),(80,1375))
    for x,y,s,w,z,c in [(70,1148,'Free estimate','SemiBold',58,'white'),(66,1215,'623-780-8900','Bold',118,'white'),(320,1370,'desertcrestllc.com','SemiBold',56,'white'),(320,1450,'Family owned since 2007','SemiBold',42,'white'),(320,1505,'Licensed, bonded & insured','Medium',38,(205,230,218)),(320,1553,'ROC 239972  •  ROC 280669','Medium',32,(205,230,218))]:
        d.text((x,y),s,font=font(w,z),fill=c)
    return b
rv._c[len(S)-1]=endcard()
def soft(f,L):
    bb=L.getbbox()
    if not bb: return
    bb=(max(0,bb[0]-40),max(0,bb[1]-40),min(W,bb[2]+40),min(H,bb[3]+40)); c=L.crop(bb)
    m=c.getchannel('A').filter(ImageFilter.BoxBlur(11)).point(lambda v:min(255,int(v*1.25))); f.paste((0,14,10),bb,m); f.paste(c,bb,c)
def frame(t):
    k=max(i for i in range(len(S)) if S[i][0]<=t); f=rv.shot(k,t); fd=.2
    if k and t-S[k][0]<fd: f=Image.blend(rv.shot(k-1,t),f,(t-S[k][0])/fd)
    if t>=23.2: return f if t<END-.4 else Image.blend(f,Image.new('RGB',(W,H)),min(1,(t-END+.4)/.4))
    f.paste(rv.BL,(0,0),rv.GR); L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    if t<23:
        d.text((70,230),'3D DESIGN' if t<15.3 else 'REAL DESERT CREST PROJECT',font=font('SemiBold',36),fill=(255,255,255,235))
    for i,l in enumerate(CAP):
        nxt=CAP[i+1][0][1] if i+1<len(CAP) else 23
        if l[0][1]<=t<min(nxt,l[-1][1]+1.1):
            fo=font('ExtraBold',112); sp=fo.getlength(' '); tw=sum(fo.getlength(w) for w,_ in l)+sp*(len(l)-1); z=min(112,int(112*850/tw)); fo=font('ExtraBold',z); sp=fo.getlength(' ')
            x=70
            cur=max(j for j,(w,s) in enumerate(l) if s<=t)
            for j,(w,s) in enumerate(l): d.text((x,1400),w,font=fo,anchor='ls',fill=(HI if j==cur else (255,255,255))+(255,)); x+=fo.getlength(w)+sp
    y=1130
    for a,ch,s in CHECK:
        z=80 if ch else 50
        if a<=t<15.25:
            o=int(255*min(1,(t-a)/.2)); x=70
            if ch: r=30; cx,cy=x+r,y+50; d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(0,130,86,o)); d.line((cx-14,cy,cx-3,cy+12,cx+15,cy-12),fill=(255,255,255,o),width=8); x+=84
            d.text((x,y),s,font=font('Bold' if ch else 'SemiBold',z),fill=(255,255,255,o))
        y+=100 if ch else 85
    soft(f,L); return f
def cover():
    f=im('3d-design__013'); s=H/f.height*1.1; f=f.resize((round(f.width*s),round(f.height*s)),Image.LANCZOS); x=int(f.width*.70-W/2); f=f.crop((x,96,x+W,96+H))
    f.paste(rv.BL,(0,0),rv.GR); d=ImageDraw.Draw(f); d.rounded_rectangle((70,300,330,560),22,fill='white'); f.paste(im('common__025').resize((236,236),Image.LANCZOS),(82,312))
    L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    for i,s in enumerate(['See your','backyard in 3D','before you build']): d.text((70,1190+i*132),s,font=font('ExtraBold',122),fill=(HI if i==1 else (255,255,255))+(255,))
    soft(f,L); f.save('../instagram-cover.jpg',quality=93)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='audio':
        p=''.join(f'[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.015,afade=t=out:st={b-a-.03}:d=0.03,adelay={round(n*1000)}:all=1[s{i}];' for i,(a,b,n) in enumerate(CUT))
        p+=''.join(f'[s{i}]' for i in range(len(CUT)))+f'amix=inputs={len(CUT)}:normalize=0,apad'
        subprocess.run(['ffmpeg','-v','error','-y','-i','vo.mp3','-filter_complex',p,'-ar','48000','-ac','2','-t',str(END),'vo_ig.wav'],check=True)
    elif m=='cover': cover()
    elif m=='still':
        ts=[0,.7,1.6,3.8,5.5,7,8.7,9.8,12.5,15,15.8,17,18,19,20.2,21.8,22.8,23.1,26,31]; M=Image.new('RGB',(2500,888))
        for i,t in enumerate(ts): M.paste(frame(t).resize((250,444),Image.LANCZOS),(i%10*250,i//10*444))
        M.save('stills.png')
    else:
        i,n=int(m),int(sys.argv[2]); N=round(END*FPS)
        p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -preset veryfast -crf 17 -maxrate 16M -bufsize 32M -g 60 -threads 1 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -vf scale=out_color_matrix=bt709:out_range=tv seg/ig{i:02d}.mp4'.split(),stdin=subprocess.PIPE)
        for q in range(N*i//n,N*(i+1)//n): p.stdin.write(frame(q/FPS).tobytes())
        p.stdin.close(); sys.exit(p.wait())
