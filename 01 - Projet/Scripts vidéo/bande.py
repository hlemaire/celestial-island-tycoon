# bande.py nom sortie.wav dossier_prises [music|sfx] : musique originale, bruitages de montage et sons du jeu, mixés
import sys,os,wave,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from plan import P,total
import aud
a=sys.argv[sys.argv.index('--')+1:]; nom,out,src=a[:3]
R=48000; rng=np.random.default_rng(7); T=total(nom); N=int(T*R)+R; pl=P[nom]; beat=60/pl['bpm']
def bus(): return np.zeros((N,2))
def put(b,x,t,g=1,pan=0):
    i=int(round(t*R)); 
    if i<0: x=x[-i:]; i=0
    if i>=N or not len(x): return
    if x.ndim==1: x=np.stack([x*np.cos((pan+1)*np.pi/4),x*np.sin((pan+1)*np.pi/4)],1)*1.414
    n=min(len(x),N-i); b[i:i+n]+=x[:n]*g
def tt(d): return np.arange(int(d*R))/R
def filt(x,lo=0,hi=0,p=2):
    n=len(x); F=np.fft.rfft(x,axis=0); f=np.fft.rfftfreq(n,1/R); h=np.ones_like(f)
    if lo: h*=1/np.sqrt(1+(lo/np.maximum(f,1e-3))**(2*p))
    if hi: h*=1/np.sqrt(1+(f/hi)**(2*p))
    return np.fft.irfft(F*(h[:,None] if x.ndim>1 else h),n,axis=0)
def fadeout(x,d=.01):
    k=min(int(d*R),len(x)); x=x.copy(); x[-k:]*=np.linspace(1,0,k) if x.ndim==1 else np.linspace(1,0,k)[:,None]; return x
def noise(d): return rng.standard_normal(int(d*R))
def sweep(f0,f1,d,tau): t=tt(d); f=f1+(f0-f1)*np.exp(-t/tau); return np.sin(2*np.pi*np.cumsum(f)/R)
hz=lambda m:440*2**((m-69)/12)
def saw(f,d,ph=None):
    t=tt(d); y=np.zeros_like(t); ph=rng.random()*6.28 if ph is None else ph
    for k in range(1,min(60,int(9000/f))+1): y+=np.sin(2*np.pi*f*k*t+ph*k)/k
    return y*.55
def nappe(notes,d,hi=2500,att=.02,rel=.15,v=5):
    t=tt(d); L=np.zeros_like(t); Rr=np.zeros_like(t)
    for m in notes:
        for j in range(v):
            y=saw(hz(m)*2**((j-(v-1)/2)*.0045),d); g=(j+.5)/v; L+=y*np.sqrt(1-g); Rr+=y*np.sqrt(g)
    e=np.minimum(1,t/att)*np.minimum(1,(d-t)/rel); x=np.stack([L,Rr],1)*e[:,None]/np.sqrt(len(notes)*v)
    return filt(x,0,hi)
def kick(d=.42): t=tt(d); return np.tanh(1.8*(sweep(190,47,d,.028)*np.exp(-t/.16)+.25*filt(noise(d),2000)*np.exp(-t/.004)))*.9
def taiko(d=1.1,f=62): t=tt(d); return np.tanh(1.6*(sweep(f*2.4,f,d,.04)*np.exp(-t/.33)+.5*filt(noise(d),80,900)*np.exp(-t/.05)))*.9
def caisse(d=.3): t=tt(d); return np.tanh(1.4*(.55*sweep(330,185,d,.02)*np.exp(-t/.06)+.8*filt(noise(d),900,9000)*np.exp(-t/.075)))*.75
def clap(d=.3):
    t=tt(d); n=filt(noise(d),900,7500); e=sum(np.where(t>=o,np.exp(-(t-o)/.007),0) for o in(0,.011,.021))+np.where(t>=.03,np.exp(-(t-.03)/.07),0); return n*e*.5
def hat(d=.07): t=tt(d); return filt(noise(d),7500)*np.exp(-t/(d/3))*.5
def cymbale(d=2.4): t=tt(d); n=np.stack([filt(noise(d),3500,14000),filt(noise(d),3500,14000)],1); return n*(np.exp(-t/.6)*np.minimum(1,t/.004))[:,None]*.4
def cloche(m,d=.9,r=3.98,tau=.28): t=tt(d); f=hz(m); return (np.sin(6.2832*f*t)*np.exp(-t/tau)+.35*np.sin(6.2832*f*r*t)*np.exp(-t/(tau*.3))+.12*np.sin(6.2832*f*9.2*t)*np.exp(-t/.03))*np.minimum(1,t/.002)*.6
def basse(m,d): t=tt(d); f=hz(m); x=np.tanh(1.7*(np.sin(6.2832*f*t)+.45*filt(saw(f,d),0,700))); return x*np.minimum(1,t/.004)*np.minimum(1,(d-t)/.02)*.6
def cuivre(notes,d):
    t=tt(d); x=nappe(notes,d,1500,.03,.3,5); e=(np.exp(-t/(d*.5)))[:,None]; return np.tanh(2.4*x*e)*.7
# --- bruitages de montage
def souffle(d=.5,mont=.6,lo=500,hi=5200):
    n=int(d*R); t=np.arange(n)/n; e=np.where(t<mont,(t/mont)**2.2,((1-t)/(1-mont))**1.6); b1,b2,b3=[filt(noise(d)[:n],l,h,2) for l,h in((200,900),(900,2600),(2600,hi*1.6))]
    w=np.where(t<mont,t/mont,(1-t)/(1-mont)); x=b1*(1-w)*.8+b2*w+b3*w**2; p=np.linspace(-.7,.7,n); return np.stack([x*np.cos((p+1)*np.pi/4),x*np.sin((p+1)*np.pi/4)],1)*e[:,None]*.75
def impact(d=1.6,f=38): t=tt(d); return np.tanh(2*(sweep(150,f,d,.06)*np.exp(-t/.42)+.6*filt(noise(d),60,1600)*np.exp(-t/.09)+.12*filt(noise(d),2500)*np.exp(-t/.05)))*.85
def montee(d):
    n=int(d*R); t=np.arange(n)/n; f=180*2**(t*3); s=np.sin(2*np.pi*np.cumsum(f)/R)+.5*np.sin(2*np.pi*np.cumsum(f*1.5)/R); x=.12*s*t**2+filt(noise(d)[:n],1500,9000)*t**3*.5
    tr=.65+.35*np.sin(2*np.pi*np.cumsum(4+14*t)/R); return fadeout(x*tr,.02)
def pop(m=76): t=tt(.13); return np.sin(2*np.pi*np.cumsum(hz(m)*(1+.5*np.exp(-t/.02)))/R)*np.exp(-t/.035)*.45
def pluie(b,t0,notes,g=.2):
    for i,m in enumerate(notes): put(b,cloche(m,.8,2.76,.22),t0+i*.055,g,(-1)**i*.5)
def reverb(x,d=1.6,g=.2,lo=250):
    n=int(d*R); t=np.arange(n)/R; ir=np.stack([noise(d)[:n],noise(d)[:n]],1)*np.exp(-t/(d/5))[:,None]; ir=filt(ir,lo,6500); ir/=np.sqrt((ir**2).sum(0))
    m=len(x)+n; k=1<<int(np.ceil(np.log2(m))); y=np.fft.irfft(np.fft.rfft(x,k,axis=0)*np.fft.rfft(ir,k,axis=0),k,axis=0)[:len(x)]; return y*g
# --- repères
cuts=[0]; 
for p in pl['plans']: cuts.append(cuts[-1]+p[2])
fin=cuts[-1]; dr,mu,fx,ga=bus(),bus(),bus(),bus(); kicks=[]
def K(t,g=1): put(dr,kick(),t,g); kicks.append(t)
B=lambda k:k*beat
if nom=='ciel':       # ré mineur, 120 : tension, montée, explosion à 8 s
    for t0,ch in((0,(38,50,57,62,65)),(2,(34,46,53,58,65))): put(mu,nappe(ch,2.05,1500,.02,.1),t0,.42); put(mu,basse(ch[0],1.95),t0,.5)
    for k in range(16):
        put(mu,basse((38 if k<8 else 34)+(12 if k%4==2 else 0),beat*.45),k*beat/2,.42)
        if k%8 in(0,3,6): put(dr,taiko(),k*beat/2,.8 if k%8 else 1)
        put(dr,hat(),k*beat/2+beat/4,.25,.3)
    put(mu,cuivre((26,38,45),2.2),0,.75); put(mu,nappe((38,45,50),3.9,700,1.2,.3),4,.5)
    for k,g in((8,.9),(11,.7),(12,.8),(14,.8),(15,.9)): put(dr,taiko(),B(k),g)
    for i in range(8): put(dr,caisse(),7+i*beat/4,.12+.07*i)
    put(mu,cuivre((29,41,48),1.9),5.5,.7)
    prog=[(38,(62,65,69,74)),(34,(58,62,65,70)),(29,(60,65,69,72)),(36,(60,64,67,72))]; mel=[74,77,81,77,82,81,77,74,72,77,81,84,79,76,79,81]
    t=8.0; k=0
    while t<fin-.01:
        q=int((t-8)//1)%4 if True else 0; r,ch=prog[q]
        if k%2==0: K(t); 
        if k%4==2: put(dr,caisse(),t,.8); put(dr,clap(),t,.5)
        put(dr,hat(.09),t+beat/4,.42,-.3); put(mu,basse(r+(12 if k%2 else 0),beat*.46),t,.62)
        if k%2==0: put(mu,nappe(ch,1.02 if k%4==0 else .0+.5,3600,.008,.12),t,.36 if k%4==0 else .0)
        put(mu,cloche(mel[k%16],.5,2,.16),t,.3,.25*(-1)**k); k+=1; t+=beat/2
    for t0 in(8,fin): put(dr,cymbale(),t0,.6)
    put(mu,nappe((26,38,50,57,62,65),2.6,2600,.01,1.4),fin,.5); put(mu,cuivre((26,38,45),2.4),fin,.7); put(dr,taiko(),fin,1); K(fin); put(dr,taiko(),fin+1,.5); put(dr,taiko(),fin+1.5,.6)
    montees=[(2,2),(6,2),(fin-1,1)]
elif nom=='golem':    # mi mineur, 150 : batterie serrée, riff grave
    riff=[40,40,52,40,47,40,52,47]; ch=[(52,59,64,67),(48,55,60,67),(55,59,62,67),(50,57,62,66)]
    t=0; k=0
    while t<fin-.01:
        i=next(j for j in range(len(cuts)-1) if cuts[j]<=t+1e-6<cuts[j+1]); pos=t-cuts[i]
        calme=i==1 and pos<2.35 or i==7; m=riff[k%8]+(0,-4,3,-2)[(k//16)%4]
        if i==1 and calme:
            if k%4==0: put(dr,taiko(1.1,55),t,.55+.15*pos)
        elif i==7:
            if k%4==0: put(mu,nappe(ch[(k//4)%4],beat*2.1,2200,.03,.2),t,.3)
            put(mu,cloche((76,79,83,88,86,83,79,83)[k%8],.6,3.98,.2),t,.3,.3*(-1)**k); put(dr,hat(),t,.2)
            if k%8==0: K(t,.7)
        else:
            if k%8 in(0,3,4): K(t,1)
            if k%8==0: put(dr,taiko(),t,.5)
            if k%4==2: put(dr,caisse(),t,.95); put(dr,clap(),t,.4)
            put(dr,hat(),t+beat/4,.35,.3); put(mu,basse(m-12,beat*.45),t,.62); put(mu,np.tanh(3*nappe((m,m+7),beat*.42,1700,.004,.05,3))*.6,t,.4)
            if k%8==0: put(mu,nappe(ch[(k//16)%4],beat*3.8,3200,.01,.2),t,.24)
        k+=1; t+=beat/2
    for j in(0,2,4,6): put(dr,cymbale(),cuts[j],.45)
    put(mu,cuivre((28,40,47),1.6),0,.7); put(mu,cuivre((28,40,47),2.2),cuts[1]+2.4,.9); put(mu,nappe((28,40,52,59,64,68),2.6,2800,.01,1.3),fin,.5); K(fin); put(dr,cymbale(),fin,.5); put(dr,taiko(),fin,1)
    put(mu,nappe((52,56,59,64,68),1.6,3600,.01,.3),cuts[6],.4)
    montees=[(cuts[1]+.4,2.0),(cuts[5],.9),(fin-.8,.8)]
elif nom=='annonce':  # 120 : choc, départ tout doux, l'île grandit, œufs joueurs, combat sombre, final lumineux
    N1=((41,(60,65,69,72)),(48,(60,64,67,72)),(38,(57,62,65,69)),(46,(58,62,65,70))); mel=[77,None,81,84,None,81,79,77, 76,None,79,84,None,79,76,72, 74,None,77,81,None,77,74,69, 70,None,74,77,82,81,79,77]
    N2=((38,(62,65,69,74)),(34,(58,62,65,70)),(29,(60,65,69,72)),(36,(60,64,67,72))); mel2=[74,77,81,77,82,81,77,74,72,77,81,84,79,76,79,81]
    for t0,ch in((0,(26,38,50,57,62,65)),(2,(22,34,46,53,58,65))): put(mu,nappe(ch,2,1700,.01,.12),t0,.45); put(mu,cuivre(ch[:3],1.9),t0,.75)
    for k in range(16):
        put(mu,basse((38 if k<8 else 34)+(12 if k%4==2 else 0),beat*.45),k*beat/2,.45); put(dr,hat(),k*beat/2+beat/4,.25,.3)
        if k%8 in(0,3,6): put(dr,taiko(),k*beat/2,.85)
        if k%4==2: put(dr,caisse(),k*beat/2,.6)
    t=4.0; k=0
    while t<fin-.01:                       # une croche par tour
        m=int((t-4)//2); sw=0; sombre=28<=t<44-.01; r,ch=(N2 if sombre else N1)[m%4]
        if t<18-.01:                       # construction : les couches entrent une à une
            n=mel[k%32]; g=.34 if t<6 else .38
            if n: put(mu,cloche(n,.7,3.98,.22),t,g,.15)
            if k%8==0: put(mu,nappe(ch,2.05,900+130*(t-4),.12,.2),t,.16+.012*(t-4))
            if t>=6: put(mu,basse(r-12+(12 if k%4==3 else 0),beat*.42),t,.48 if k%2==0 else .22)
            if t>=6 and k%4==0: K(t,.6)
            if t>=8: put(dr,hat(.05),t+beat/4,.28,.3)
            if t>=10 and k%4==2: put(dr,clap(),t,.5)
            if t>=12 and k%2: put(mu,cloche(ch[k%4]+12,.4,3.98,.12),t,.22,-.4)
        elif t<20-.01:                     # l'œuf se fissure : battement seul, montée
            if k%4==0: put(dr,taiko(.8,58),t,.45)
            put(mu,cloche(81+(k-28)%8,.3,2,.09),t,.2,.3*(-1)**k); 
            if k%8==0: put(mu,nappe((53,60,65),2,1300,.4,.1),t,.3)
        elif t<28-.01:                     # pets : rebond
            n=mel[(k+8)%32]
            if k%4==0: K(t,.85)
            if k%4==2: put(dr,clap(),t,.6); put(dr,caisse(),t,.25)
            put(dr,hat(.06),t+beat/4,.35,-.3); put(mu,basse(r-12+(12 if k%2 else 0),beat*.42),t,.55)
            if k%8 in(0,3,6):
                for j,x in enumerate(ch): put(mu,cloche(x,.5,3.98,.13),t+j*.006,.24,(j-1.5)*.3)
            if n: put(mu,cloche(n+12,.6,3.98,.2),t,.32,.15)
            if k%8==0: put(mu,nappe(ch,2.02,2400,.02,.15),t,.26)
        elif sombre:                       # combat
            calme=36<=t<38-.01
            if not calme:
                if k%2==0: K(t)
                if k%4==2: put(dr,caisse(),t,.85); put(dr,clap(),t,.4)
                put(dr,hat(.09),t+beat/4,.4,-.3); put(mu,basse(r+(12 if k%2 else 0),beat*.46),t,.62)
                put(mu,cloche(mel2[k%16],.5,2,.16),t,.28,.25*(-1)**k)
            elif k%4==0: put(dr,taiko(1.1,55),t,.7)
            if k%4==0: put(mu,nappe(ch,1.02,1200 if calme else 3400,.008,.12),t,.4 if calme else .34)
            if k%8==0: put(mu,cuivre((r-12,r,r+7),1.9),t,.5)
        else:                              # terres et final : tout ouvert
            n=mel[k%32]
            if k%2==0: K(t)
            if k%4==2: put(dr,caisse(),t,.8); put(dr,clap(),t,.55)
            put(dr,hat(.09),t+beat/4,.42,.3); put(mu,basse(r-12+(12 if k%2 else 0),beat*.46),t,.6)
            if k%8==0: put(mu,nappe(ch+(ch[0]+12,),2.03,4200,.008,.15),t,.44)
            if n: put(mu,cloche(n,.7,2,.25),t,.36,.1); put(mu,nappe((n,),beat*.6,3800,.01,.08,3),t,.16)
        k+=1; t+=beat/2
    for t0 in(0,2,20,30,40,44,50,fin): put(dr,cymbale(),t0,.5)
    put(mu,nappe((29,41,53,60,65,69,72),3.6,3000,.01,1.8),fin,.5); K(fin); put(dr,taiko(),fin,.8)
    for i,m in enumerate((77,81,84,89,93)): put(mu,cloche(m,1.6,3.98,.5),fin+i*beat/4,.36,(i-2)*.25)
    put(mu,cloche(89,1.4,3.98,.4),fin+beat*4,.3); put(mu,cloche(96,1.6,3.98,.5),fin+beat*4.5,.3); put(mu,basse(29,1.6),fin,.5)
    pluie(fx,20.1,(84,89,93,96,101),.3); pluie(fx,23.1,(84,89,93,96,101),.25); montees=[(18,2),(28.9,1.1),(38.6,1.4),(42.4,1.6),(48.6,1.4),(fin-1,1)]
else:                 # do majeur, 112,5 : marimba, cloches, claps
    pr=[(48,(60,64,67,71)),(45,(57,60,64,67)),(41,(57,60,65,69)),(43,(59,62,67,71))]; mel=[76,None,79,76,84,None,83,79, 81,None,79,76,72,None,74,76, 77,None,81,84,81,None,79,77, 79,83,None,86,83,79,74,79]
    t=0; k=0
    while t<fin-.01:
        r,ch=pr[(k//8)%4]; swing=.03 if k%2 else 0; m=mel[k%32]; popup=cuts[5]<=t+1e-6<cuts[6]
        if k%4==0: put(dr,kick(.3),t,.62); kicks.append(t)
        if k%4==2: put(dr,clap(),t,.45)
        put(dr,hat(.05),t+swing,.22 if k%2 else .12,.3); put(mu,basse(r-12+(7 if k%8==6 else 0),beat*.42),t,.5 if k%2==0 else .0)
        if k%8 in(0,3,6):
            for j,x in enumerate(ch): put(mu,cloche(x,.5,3.98,.13),t+swing+j*.006,.2,(j-1.5)*.3)
        if m: put(mu,cloche(m+(12 if popup else 0),.7,3.98,.22),t+swing,.36,.15)
        k+=1; t+=beat/2
    for i in range(len(cuts)-1): put(mu,nappe(pr[i%4][1],pl['plans'][i][2],1100,.15,.2),cuts[i],.14)
    put(mu,nappe((48,60,64,67,71,76),3,1800,.02,1.6),fin,.22)
    for i,m in enumerate((72,76,79,84,88)): put(mu,cloche(m,1.4,3.98,.45),fin+i*beat/4,.4,(i-2)*.25)
    put(mu,basse(36,1.4),fin,.5); put(dr,kick(.3),fin,.7); put(mu,cloche(84,1.4,3.98,.4),fin+beat*3,.35); put(mu,cloche(91,1.6,3.98,.5),fin+beat*3.5,.35)
    pluie(fx,cuts[5],(84,88,91,95,96,100,103),.3); montees=[(cuts[5]-.8,.8)]
doux=nom=='loutre'
for t0,d in montees: put(fx,montee(d),t0,.35 if doux else .6)
for i,p in enumerate(pl['plans']+[(None,0,0,1,0,'flash',[])]):
    c=cuts[i]; tr=p[5]
    if tr=='fouet': put(fx,souffle(.42,.55),c-.23,.5 if doux else .8)
    if tr=='zoom': put(fx,souffle(.5,.8),c-.4,.45 if doux else .8); put(fx,impact(.7,48),c,.18 if doux else .42)
    if tr in('flash','debut'): put(fx,impact(),c,.22 if doux else .8)
    for s in p[6]: put(fx,impact(1.4,42),c+s,.6)
    if i<len(pl['plans']) and p[7]:
        d0=cuts[3]-c if doux and i==4 else 0
        for j in range(len(p[7])): put(fx,pop(76+5*j) if doux else filt(pop(64+5*j),0,3000),c+d0+.03+.1*j,.55 if doux else .5)
for j in range(3): put(fx,pop(72+4*j),fin+.05+.12*j,.4)
pluie(fx,fin+.15,(84,88,91,96,100),.16)
for i,p in enumerate(pl['plans']+[pl['fin'][:3]+(1,0,'',[],None,None,0,0,0,.5)]):
    v=p[12]
    if not v: continue
    s=aud.Sound(src+'/'+p[0]+'.mp4'); x=s.resample(R,2).data() if s.specs[0]!=R else s.data(); i0=int(p[1]*R); x=x[i0:i0+int(p[2]*R)+2400].astype(float)
    if x.shape[1]==1: x=np.repeat(x,2,1)
    n=len(x); e=np.minimum(1,np.arange(n)/960)*np.minimum(1,(n-np.arange(n))/2400); put(ga,x*e[:,None],cuts[i],v)
ga=filt(ga,45); r=np.sqrt((ga[:int(fin*R)]**2).mean()) or 1; ga*=0 if doux else .085/r; ga=np.tanh(ga*1.4)/1.4
duck=np.ones(N)
for k in kicks:
    i=int(k*R); n=min(int(.22*R),N-i)
    if n>0: duck[i:i+n]=np.minimum(duck[i:i+n],.45+.55*(np.arange(n)/(.22*R))**.8)
env=np.sqrt(np.convolve((ga**2).mean(1)[::240],np.ones(20)/20,'same')); env=np.repeat(env,240)[:N]; env=np.pad(env,(0,N-len(env)),'edge')
mu*=(duck*(1-.35*np.clip(env/.2,0,1)))[:,None]
mu+=reverb(mu,1.8,.22 if doux else .18); fx+=reverb(fx,2.0,.25); dr+=reverb(dr,.9,.12)
S=dict(musique=mu*(.66 if doux else .8),batterie=dr*(.6 if doux else .46),effets=fx*.6,jeu=ga)
for k,x in S.items(): print('  %-9s rms %.3f'%(k,np.sqrt((x[:int(T*R)]**2).mean())))
x=filt(sum(S.values()),28); x=x[:int(T*R)]
def lufs(x):
    y=filt(x,60); f=np.fft.rfftfreq(len(y),1/R); h=1+.58/(1+(1500/np.maximum(f,1))**4); y=np.fft.irfft(np.fft.rfft(y,axis=0)*h[:,None],len(y),axis=0); n=int(.4*R); e=np.array([(y[i:i+n]**2).mean(0).sum() for i in range(0,len(y)-n,n//4)]); L=-.691+10*np.log10(e+1e-12); g=e[L>-70]; m=-.691+10*np.log10(g.mean())-10; return -.691+10*np.log10(e[L>m].mean())
for _ in range(4):   # niveau visé -14, puis limiteur à anticipation
    x=x*10**((-14-lufs(x))/20); pk=np.abs(x).max(1); w=240; m=len(pk)//w+1; b=np.pad(pk,(0,m*w-len(pk))).reshape(m,w).max(1); g=np.minimum(1,.86/np.maximum(b,1e-6)); g=np.min([np.roll(g,s) for s in(-2,-1,0,1)],0)
    rel=g.copy()
    for i in range(1,m): rel[i]=min(g[i],rel[i-1]+.035)
    G=np.interp(np.arange(len(x)),np.arange(m)*w+w/2,rel); x=x*G[:,None]; x=np.clip(x,-.89,.89); x*=np.interp(np.arange(len(x))/R,[0,.05,.25],[.62,.62,1] if nom=='annonce' else [1,1,1])[:,None]   # premier coup adouci : sinon la compression AAC dépasse 1
n=int(.35*R); x[-n:]*=np.linspace(1,0,n)[:,None]**1.5
w=wave.open(out,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
s=[ '%d'%round(20*np.log10(np.sqrt((x[i:i+R//2]**2).mean())+1e-5)) for i in range(0,len(x)-R//4,R//2)]
print('BANDE',nom,'%.2f s LUFS %.1f pic %.2f'%(len(x)/R,lufs(x),np.abs(x).max()),' '.join(s))
