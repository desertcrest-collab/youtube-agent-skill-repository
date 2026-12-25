import sys,numpy as np,wave
# usage: music.py [seconds lift_at last_bar outfile]; the last bar is the closing chord
A=sys.argv[1:] or ['50','21.4','17','music.wav']
T=float(A[0]);LIFT=float(A[1]);LAST=int(A[2])
R=44100;out=np.zeros((int(R*(T+4)),2));rng=np.random.default_rng(3)
def hz(m): return 440*2**((m-69)/12)
def pluck(m,d,b):
    n=int(R/hz(m)); x=rng.uniform(-1,1,n)
    for _ in range(b): x=(x+np.roll(x,1))/2
    x-=x.mean(); x/=abs(x).max()+1e-9; L=int(d*R); y=np.empty(L+n); y[:n]=x; i=n
    while i<L+n:
        p=y[i-n:i]; q=.5*(p+np.concatenate(([y[i-n-1] if i>n else p[-1]],p[:-1])))*.997; e=min(n,L+n-i); y[i:i+e]=q[:e]; i+=e
    y=y[:L]; y[-2000:]*=np.linspace(1,0,2000); return y
def add(t,y,g,pan=0):
    i=int(t*R); y=y[:len(out)-i]; out[i:i+len(y),0]+=y*g*(1-pan)**.5; out[i:i+len(y),1]+=y*g*(1+pan)**.5
def pad(t,ms,d,g):
    x=np.arange(int(d*R))/R; e=np.minimum(1,np.minimum(x/1.0,(d-x)/1.2))
    for k,m in enumerate(ms):
        y=sum(np.sin(2*np.pi*hz(m)*c*x+k)*a for c,a in((1,1),(1.003,.7),(2,.18)))*e; add(t,y,g,(-1)**k*.4)
B=60/92; bar=4*B
C=[(38,[57,62,66,69]),(43,[55,59,62,67]),(47,[54,59,62,66]),(45,[57,61,64,69])]  # D G Bm A
n=LAST+1
for b in range(n):
    t=b*bar; r,c=C[b%4]; lift=LIFT<=t+.6 and b<LAST
    if b==n-1: r,c=C[0]
    pad(t,[x for x in c[:3]],(bar+1.1 if b<LAST else 7),.022 if not lift else .032); add(t,pluck(r,3 if b<LAST else 8,6),.34)
    if b==LAST:
        for i,m in enumerate([50,57,62,66,69]): add(t+i*.05,pluck(m,8,4),.22,(i-2)*.2)
        continue
    for i,k in enumerate([0,2,1,3,2,1,3,2]): 
        add(t+i*B/2+rng.normal(0,.004),pluck(c[k],1.8,4),(.2 if i%2==0 else .14),.25 if i%2 else -.25)
        if lift and i%4==2: add(t+i*B/2,pluck(c[3]+12,1.6,5),.09,.5)
    if lift:
        for i in range(8):
            z=rng.normal(0,1,int(.06*R)); z=np.diff(z,prepend=0)*np.exp(-np.arange(len(z))/R*70); add(t+i*B/2,z,.02 if i%2 else .011,.3)
        for i in(0,2):
            x=np.arange(int(.3*R))/R; add(t+i*B,np.sin(2*np.pi*(52*x+ -4*np.exp(-x*30)))*np.exp(-x*14),.22)
w=out.copy()
for d,g in((.031,.2),(.053,.16),(.089,.12),(.137,.08)): k=int(d*R); w[k:,0]+=out[:-k,1]*g; w[k:,1]+=out[:-k,0]*g
w=w[:int(R*T)]; w[-R:]*=np.linspace(1,0,R)[:,None]; w=w/abs(w).max()*.8
f=wave.open(A[3],'wb'); f.setnchannels(2); f.setsampwidth(2); f.setframerate(R); f.writeframes((w*32767).astype('<i2').tobytes())
