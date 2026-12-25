"""Reel: 5 pool ideas. 36 s, 1080x1920. Usage: render_pool.py cover | still | PART PARTS"""
import subprocess,sys
from PIL import Image,ImageDraw,ImageOps
import render_vertical as rv, render_instagram as ri
from render_vertical import W,H,FPS,G,im,font
HI,soft=ri.HI,ri.soft
END=rv.END=36.0; CARD=28.4
S=rv.S=[(0,'wide-freeform-pool',.42,.52,1.03,1.08),(1.9,'pool-black-spheres',.45,.62,1.03,1.05),(3.45,'tall-travertine-patio',.5,.5,1.02,1.08),
(5.0,'tall-spa-pool',.5,.5,1.02,1.10),(6.75,'tall-raised-spa',.5,.5,1.10,1.03),
(8.5,'wide-raised-pool',.72,.84,1.04,1.06),(10.6,'wide-pool-lounge',.72,.84,1.04,1.04),
(12.65,'pool-water-wall',.32,.46,1.04,1.10),
(15.4,'tall-firepit-pool',.5,.5,1.02,1.08),(17.1,'wide-travertine-patio',.24,.52,1.04,1.04),
(18.8,'reviews__154',.30,.56,1.03,1.05),
(22.4,'3d-design__006',.52,.58,1.03,1.08),(25.4,'3d-design__002',.52,.52,1.05,1.12),(CARD,'END',0,0,1,1)]
# start, end, number, title lines, small line
IDEAS=[(5.1,8.5,1,['Spillover spa'],'Spills right into the pool'),(8.6,12.65,2,['Tanning ledge'],'Loungers right in the water'),(12.75,15.4,3,['Water feature','wall'],None),(15.5,18.8,4,['Poolside','fire pit'],None),(19.0,22.4,5,['Color lighting'],'For after dark')]
CAP=[[('Building',0),('a',.4),('pool',.56)],[('in',.8),('Phoenix?',1.04)],[('Steal',2),('these',2.32)],[('5',2.72),('ideas',3.04)],[('before',3.52),('you',3.88),('dig.',4.08)],
[('New',22.48),('pool,',22.72)],[('or',23.36),('a',23.46),('renovation?',23.52)],[('See',25.52),('the',25.92),('design',26.24)],[('in',26.56),('3D',26.92),('first.',27.44)]]
def endcard():
    b=Image.new('RGB',(W,H),G); p=im('wide-pool-pavilion'); b.paste(ImageOps.fit(p,(W,1080),Image.LANCZOS,centering=(.75,.5)),(0,0)); d=ImageDraw.Draw(b)
    d.rounded_rectangle((70,1350,290,1570),18,fill='white'); b.paste(im('common__025').resize((200,200),Image.LANCZOS),(80,1360))
    for x,y,s,w,z,c in [(70,1120,'Free pool estimate','SemiBold',58,'white'),(66,1190,'623-780-8900','Bold',118,'white'),(320,1355,'desertcrestllc.com','SemiBold',56,'white'),(320,1435,'Family owned since 2007','SemiBold',42,'white'),(320,1490,'Licensed, bonded & insured','Medium',38,(205,230,218)),(320,1538,'ROC 239972  •  ROC 280669','Medium',32,(205,230,218))]:
        d.text((x,y),s,font=font(w,z),fill=c)
    # "Save this for later" tag over the photo
    d.rounded_rectangle((70,940,610,1030),45,fill=(255,255,255)); d.polygon([(110,960),(142,960),(142,1010),(126,995),(110,1010)],fill=G); d.text((165,957),'Save this for later',font=font('Bold',46),fill=G)
    return b
rv._c.clear(); rv._c[len(S)-1]=endcard()
def frame(t):
    k=max(i for i in range(len(S)) if S[i][0]<=t); f=rv.shot(k,t); fd=.2
    if k and t-S[k][0]<fd: f=Image.blend(rv.shot(k-1,t),f,(t-S[k][0])/fd)
    if t>=CARD+fd: return f if t<END-.4 else Image.blend(f,Image.new('RGB',(W,H)),min(1,(t-END+.4)/.4))
    f.paste(rv.BL,(0,0),rv.GR); L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    if t<CARD and not 18.8<=t<22.4: d.text((70,230),'3D DESIGN' if t>=22.4 else 'REAL DESERT CREST PROJECT',font=font('SemiBold',36),fill=(255,255,255,235))
    for a,b,n,ls,sm in IDEAS:
        if a<=t<b:
            p=min(1,(t-a)/.25); e=1-(1-p)**3; o=int(255*min(e,1,(b-t)/.1)); y=470 if n==4 else 1430-len(ls)*112-(60 if sm else 0)  # idea 4 sits in the sky so the fire pit shows
            r=int(78*(.6+.4*e)); cx,cy=148,y-100; d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=G+(o,),outline=(255,255,255,o),width=6)
            d.text((cx,cy),str(n),font=font('ExtraBold',int(100*(.6+.4*e))),fill=(255,255,255,o),anchor='mm')
            for i in range(5): d.rounded_rectangle((250+i*62,cy-6,300+i*62,cy+6),6,fill=(HI if i<n else (255,255,255))+(o if i<n else o//3,))
            for i,l in enumerate(ls): d.text((70-30*(1-e),y+i*112),l,font=font('ExtraBold',108),fill=(255,255,255,o))
            if sm: d.text((74,y+len(ls)*112+18),sm,font=font('SemiBold',52),fill=HI+(o,))
    for i,l in enumerate(CAP):
        nxt=CAP[i+1][0][1] if i+1<len(CAP) else CARD
        if l[0][1]<=t<min(nxt,l[-1][1]+1.0) and not 4.98<=t<22.4:
            fo=font('ExtraBold',120); tw=fo.getlength(' '.join(w for w,_ in l)); fo=font('ExtraBold',min(120,int(120*850/tw))); sp=fo.getlength(' '); x=70; cur=max(j for j,(w,s) in enumerate(l) if s<=t)
            for j,(w,s) in enumerate(l): d.text((x,1400),w,font=fo,anchor='ls',fill=(HI if j==cur else (255,255,255))+(255,)); x+=fo.getlength(w)+sp
    soft(f,L); return f
def cover():
    f=im('tall-spa-pool'); f=ImageOps.fit(f,(W,H),Image.LANCZOS); f.paste(rv.BL,(0,0),rv.GR); d=ImageDraw.Draw(f)
    d.rounded_rectangle((70,300,330,560),22,fill='white'); f.paste(im('common__025').resize((236,236),Image.LANCZOS),(82,312))
    L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    d.text((66,1130),'5 pool ideas',font=font('ExtraBold',152),fill=HI+(255,)); d.text((70,1320),"from backyards",font=font('ExtraBold',104),fill=(255,255,255,255)); d.text((70,1432),"we've built",font=font('ExtraBold',104),fill=(255,255,255,255))
    soft(f,L); f.save('../pool-ideas-cover.jpg',quality=93)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='cover': cover()
    elif m=='still':
        ts=[0,1.3,2.8,4.2,5.9,7.5,9.4,11.4,13.4,14.9,16.2,18,19.8,21.8,23,24.3,26.3,27.6,29,33]; M=Image.new('RGB',(2500,888))
        for i,t in enumerate(ts): M.paste(frame(t).resize((250,444),Image.LANCZOS),(i%10*250,i//10*444))
        M.save('stills.png')
    else:
        i,n=int(m),int(sys.argv[2]); N=round(END*FPS)
        p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -preset veryfast -crf 17 -maxrate 14M -bufsize 28M -g 60 -threads 1 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -vf scale=out_color_matrix=bt709:out_range=tv seg/pool{i:02d}.mp4'.split(),stdin=subprocess.PIPE)
        for q in range(N*i//n,N*(i+1)//n): p.stdin.write(frame(q/FPS).tobytes())
        p.stdin.close(); sys.exit(p.wait())
