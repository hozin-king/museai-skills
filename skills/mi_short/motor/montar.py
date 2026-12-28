# Graba el short y le pone voz, efectos (sonidos.json) y música. Resultado: salida/short.mp4
import ruta
import json,os,shutil,subprocess,sys,glob
import numpy as np
from scipy.ndimage import uniform_filter1d as media
sys.stdout.reconfigure(encoding='utf8')
SR=48000;D=json.load(open('voz/tiempos.json',encoding='utf8'))['dura'];N=int(SR*D);os.makedirs('salida',exist_ok=True)
# nombre: (capas (archivo, volumen dB), segundos antes del pico, después)
S={'zoom':([('zoom.wav',-22)],.45,.6),'barrido':([('barrido-1.wav',-23)],.45,.6),'barrido2':([('barrido-2.wav',-23)],.45,.6),'barrido_corto':([('barrido-corto.wav',-23)],.3,.4),'barrido_grave':([('barrido-grave.wav',-22)],.45,.6),
'aire':([('aire.wav',-23)],.6,.7),'giro':([('giro.wav',-24)],.2,.3),'caida':([('caida.wav',-26)],.9,1.2),'sello':([('sello.flac',-22),('golpe-grave.wav',-20)],.05,1.0),'golpe':([('golpe-fuerte.wav',-24),('golpe-grave.wav',-21)],.04,1.1),
'golpe_fuerte':([('golpe-fuerte.wav',-18),('sub.wav',-23)],.04,1.3),'papel':([('papel.wav',-22)],.35,.5),'fuego':([('fuego.wav',-21),('barrido-grave.wav',-25)],.45,.8),'espadas':([('espadas.flac',-24)],.05,1.2),'subida':([('subida.wav',-23)],.7,.08),'clic':([('clic.wav',-34)],.02,.1)}
J=json.load(open('sonidos.json',encoding='utf8')) if os.path.exists('sonidos.json') else {'efectos':[]}
malos=[e for e in J['efectos'] if e.get('sonido') not in S or not 0<=float(e.get('t',-1))<=D]
if malos:sys.exit(f'ERROR en sonidos.json: {malos}. Sonidos que existen: {", ".join(S)}')
def lee(f,af='anull'):
    r=subprocess.run(['ffmpeg','-v','error','-i',f,'-af',af,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
    return np.frombuffer(r,'<f4').reshape(-1,2).astype(float)
rms=lambda x,n=2400:np.sqrt(np.maximum(media((x**2).mean(1),n,mode='constant'),0))
def sonido():
    voz=lee('voz/voz.mp3','highpass=75,equalizer=f=200:t=q:w=1:g=1.5,equalizer=f=4500:t=q:w=1:g=2,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120');v=np.zeros((N,2));v[:min(N,len(voz))]=voz[:N];v*=10**(-15/20)/np.percentile(rms(v),90)
    m=np.zeros((N+SR*2,2));C={}
    for e in J['efectos']+[{'t':D-.48,'sonido':'subida'},{'t':D-.46,'sonido':'zoom'}]:
        capas,a,d=S[e['sonido']];t=float(e['t'])
        for f,g in capas:
            x=C.setdefault(f,lee('motor/sonidos/'+f));p=int(rms(x,480).argmax());i0=max(0,p-int(a*SR));y=x[i0:p+int(d*SR)].copy();p-=i0;fi=min(p,int(a*SR*.6))
            if fi:y[:fi]*=np.linspace(0,1,fi)[:,None]**1.5
            fo=min(int(d*.7*SR),len(y)-p);y[-fo:]*=np.linspace(1,0,fo)[:,None]**1.6;y*=10**(g/20)/rms(y).max();k=int(t*SR)-p
            if k<0:y=y[-k:];k=0
            y=y[:len(m)-k];m[k:k+len(y)]+=y
    m=m[:N];m*=(1-.35*media(np.clip(rms(v,4800)/10**(-20/20),0,1),3600))[:,None]
    h=J.get('silencio');subprocess.run([sys.executable,'motor/musica.py',str(D),','.join(map(str,h)) if h else ''],check=True)
    q=media(np.clip(rms(v,4800)/10**(-22/20),0,1),16800);mus=np.load('salida/musica.npy')[:N]*10**((-12-4*q)/20)[:,None]
    o=v+m+np.pad(mus,((0,N-len(mus)),(0,0)));o[-240:]*=np.linspace(1,0,240)[:,None]
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','2','-i','-','-af','loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000','salida/mezcla.wav'],input=o.astype('<f4').tobytes(),check=True)
if 'solo-sonido' not in sys.argv:
    shutil.rmtree('salida/cuadros',ignore_errors=True)
    P=[subprocess.Popen(['node','motor/grabar.mjs','video','30',str(k),'3'],stdout=subprocess.PIPE,text=True,encoding='utf8') for k in range(3)];sonido()
    e=sorted({l for p in P for l in p.communicate()[0].splitlines()});print('AVISOS: '+'\n'.join(e) if e else 'Imagen sin errores')
else:sonido()
n=len(glob.glob('salida/cuadros/*.jpg'))
if n!=round(D*30):sys.exit(f'ERROR: hay {n} fotogramas y hacen falta {round(D*30)}')
subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-i','salida/cuadros/%04d.jpg','-i','salida/mezcla.wav','-t',str(D),'-c:v','libx264','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-movflags','+faststart','salida/short.mp4'],check=True)
print(f'LISTO: salida/short.mp4 ({D} s, {n} fotogramas)')
