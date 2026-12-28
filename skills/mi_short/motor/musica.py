# Música original de intriga, hecha a medida de la duración (bucle exacto)
import numpy as np,sys
DUR=float(sys.argv[1]);HUECO=[float(v) for v in sys.argv[2].split(',')] if len(sys.argv)>2 and sys.argv[2] else None
NB=max(4,round(DUR/2.5))
from scipy.signal import butter,sosfilt,lfilter,fftconvolve
SR=48000;C=DUR/NB;T=int(DUR*SR);r=np.random.default_rng(7)
seco=np.zeros((T+SR*6,2));rev=np.zeros((T+SR*6,2))
hz=lambda n:440*2**((n-69)/12)
def lp(x,f,o=2):return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
def hp(x,f,o=2):return sosfilt(butter(o,f,'high',fs=SR,output='sos'),x)
def pon(x,t,g,pan=0,env=.4):
    k=int(t*SR);l=np.stack([x*np.cos((pan+1)*np.pi/4),x*np.sin((pan+1)*np.pi/4)],1)*g;n=min(len(l),len(seco)-k);seco[k:k+n]+=l[:n]*(1-env*.4);rev[k:k+n]+=l[:n]*env
def cuerda(n,d=1.6,br=2600):  # cuerda pulsada (laúd / pizzicato)
    f=hz(n);P=SR/f-.5;N=int(P);fr=P-N;m=int(d*SR);x=np.zeros(m);x[:N]=lp(r.uniform(-1,1,N),br,1)
    a=np.zeros(N+3);a[0]=1;k=.996*(.5**(1/(f*1.1)))
    a[N]-=k*.5*(1-fr);a[N+1]-=k*.5;a[N+2]-=k*.5*fr
    y=lfilter([1],a,x);y*=np.minimum(1,np.arange(m)[::-1]/(SR*.15));return y/np.abs(y).max()
def pad(n,d,cor=900):  # sección de cuerdas suave
    t=np.arange(int(d*SR))/SR;y=0
    for det in(-.09,-.04,.03,.08):
        ph=np.cumsum(hz(n+det+.05*np.sin(2*np.pi*(4.6+det)*t+det*50)))/SR+r.random();y=y+2*(ph%1)-1
    y=lp(y,cor,4);e=np.minimum(1,t/.9)*np.minimum(1,(d-t)/.9);y=y*e;return y/np.abs(y).max()
def tambor(d=1.1):
    t=np.arange(int(d*SR))/SR;y=np.sin(2*np.pi*(52*t+10*(1-np.exp(-t*22))))*np.exp(-t*5.5)+.25*lp(r.normal(size=len(t)),380)*np.exp(-t*26);return y/np.abs(y).max()
def campana(n,d=2.6):
    t=np.arange(int(d*SR))/SR;f=hz(n);return (np.sin(2*np.pi*f*t)*np.exp(-t*2)+.35*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*5))*np.minimum(1,t/.004)
AC=dict(Dm=(38,[62,65,69]),Bb=(34,[62,65,70]),Gm=(43,[62,67,70]),F=(41,[60,65,69]),C_=(36,[60,64,67]),A=(45,[61,64,69]))
base=['Dm','Dm','Bb','Dm','Bb','F','Gm','A','Dm','Bb','F','C_','Gm','A','Dm']
seq=[base[i%15] for i in range(NB-1)]+['Dm']
for b,ch in enumerate(seq):
    t0=b*C;raiz,no=AC[ch]
    pon(pad(raiz+12,C+1.2,420),t0,.15,0,.35);pon(pad(raiz,C+1,240),t0,.15,0,.15)
    rico=b%15 in(8,9,10,11)
    for i,n in enumerate(no):pon(pad(n-12 if not rico else n,C+1.2,800 if not rico else 1100),t0,.085 if not rico else .1,(-.6,0,.6)[i],.7)
    # arpegio de intriga en corcheas
    if b<NB-2:
        a=no[0],no[1],no[2],no[1],no[0]+12,no[2],no[1],no[2]
        for i,n in enumerate(a):
            if b in(0,) and i%2:continue
            pon(cuerda(n-(0 if b in(10,11) else 12),1.5),t0+i*C/8+r.normal()*.004,(.62 if i%4==0 else .44)*(1+.1*r.normal()),.45*np.sin(i*1.3),.45)
    if b%15 in(2,3,4,5,6,7,8,12) and b<NB-2:pon(tambor(),t0,.28,0,.4)
    if b%15==9 and b<NB-2:
        for i in(0,3,4,6,7):pon(tambor(.8),t0+i*C/8,.3,.1*(-1)**i,.45)
for t,n in((0,81),(5,77),(7.5,74),(10,77),(15,82),(17.5,81),(20,81),(25,84),(27.5,79),(30,82),(35,81)):
  if t/2.5<NB:pon(campana(n-(0 if n<80 else 12)),t/2.5*C,.17,.3,.9)
ti=np.arange(int(2.6*SR))/SR;ir=np.stack([hp(lp(r.normal(size=len(ti)),4200),180) for _ in(0,1)],1)*np.exp(-ti*2.6)[:,None];ir/=np.sqrt((ir**2).sum(0))
hum=np.stack([fftconvolve(rev[:,c],ir[:,c])[:len(rev)] for c in(0,1)],1)
x=seco+.55*hum
x[:len(x)-T]+=x[T:];x=x[:T]          # la cola del final entra en el principio: bucle limpio
if HUECO:x*=np.interp(np.arange(T)/SR,[HUECO[0]-.4,HUECO[0],HUECO[1],HUECO[1]+.6],[1,.02,.02,1])[:,None]
x=np.stack([hp(x[:,c],45) for c in(0,1)],1);x/=np.sqrt((x**2).mean())
np.save('salida/musica.npy',x*.1)
