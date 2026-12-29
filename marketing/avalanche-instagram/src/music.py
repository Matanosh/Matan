# Original score for the reels, synthesised here, so there is no licence to clear.
import numpy as np,sys,wave
R=48000;rng=np.random.default_rng(7);BPM=72;B=60/BPM
hz=lambda m:440*2**((m-69)/12)
def lp(x,fc):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/R);return np.fft.irfft(X/(1+(f/fc)**4),len(x))
def score(dur,cuts,end):
    n=int(R*(dur+4));L=np.zeros(n);Q=np.zeros(n);dry=np.zeros((2,n))
    def add(ch,x,t,g):
        i=int(t*R);m=min(len(x),n-i)
        if m>0: ch[i:i+m]+=x[:m]*g
    chords=[[38,57,62,65,69],[34,58,62,65,70],[41,57,60,65,72],[36,55,60,64,67]]
    bar=B*3;k=0;t=0.
    while t<dur:
        c=chords[k%4] if t<end-.01 else [38,57,62,66,69]
        d=bar+1.6 if t<end-.01 else dur-t+1.5
        tt=np.arange(int(d*R))/R;env=np.minimum(1,tt/.9)*np.minimum(1,(d-tt)/1.6)
        for j,m in enumerate(c[1:]):
            for ch,det in((L,.9985),(Q,1.0015)):
                f=hz(m)*det;x=sum(np.sin(2*np.pi*f*h*tt+rng.random()*6)/h**1.7 for h in range(1,7))
                add(ch,x*env*(1+.15*np.sin(2*np.pi*.23*tt+j)),t,.055)
        sub=np.sin(2*np.pi*hz(c[0])*tt)+.35*np.sin(4*np.pi*hz(c[0])*tt)
        for ch in dry: add(ch,sub*env,t,.17)
        for s,b in enumerate([0,.5,1,1.5,2,2.5]):       # felt-piano arpeggio
            if t+b*B>=dur-2.2: break
            m=c[1:][[0,2,3,1,2,3][s]]+12;tp=np.arange(int(2.2*R))/R
            x=sum(np.sin(2*np.pi*hz(m)*h*(1+.0004*h*h)*tp)*np.exp(-tp*(1.6+h*1.1))/h**1.5 for h in range(1,8))*np.minimum(1,tp/.006)
            p=.35+.3*rng.random();add(L,x,t+b*B,.12*(1-p));add(Q,x,t+b*B,.12*p);add(dry[0],x,t+b*B,.05);add(dry[1],x,t+b*B,.05)
        t+=bar;k+=1
        if t>=end-.01 and k*bar>end+.01: break
    for i,c in enumerate(cuts):                          # soft low hit on each cut
        tp=np.arange(int(1.6*R))/R;g=.5 if c in(0,end) else .24
        x=np.sin(2*np.pi*(38*tp+14*(1-np.exp(-tp*16))/16*6))*np.exp(-tp*3.2)
        for ch in dry: add(ch,x,c,g)
        add(L,lp(rng.normal(size=len(tp)),2600)*np.exp(-tp*9),c,.05);add(Q,lp(rng.normal(size=len(tp)),2600)*np.exp(-tp*9),c,.05)
    rise=int(2.4*R);u=np.arange(rise)/rise                # breath into the end card
    for ch in(L,Q): add(ch,lp(rng.normal(size=rise),5200)*u**3,end-2.4,.10)
    m=int(3.2*R);tr=np.arange(m)/R;out=[]
    for ch,dr in((L,dry[0]),(Q,dry[1])):
        ir=lp(rng.normal(size=m),4200)*np.exp(-tr*1.7);ir/=np.sqrt((ir**2).sum());N=n+m
        out.append(dr+ch*.6+np.fft.irfft(np.fft.rfft(ch,N)*np.fft.rfft(ir,N),N)[:n]*.75)
    x=np.array(out)[:,:int(dur*R)];x[:,-int(1.4*R):]*=np.linspace(1,0,int(1.4*R))**1.3
    return np.tanh(x/np.abs(x).max()*1.5)*.86
def save(p,x):
    w=wave.open(p,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes((x.T*32767).astype('<i2').tobytes());w.close()
if __name__=='__main__':
    dur,cuts,out=float(sys.argv[1]),[float(c) for c in sys.argv[2].split(',')],sys.argv[3];save(out,score(dur,cuts,cuts[-1]))
