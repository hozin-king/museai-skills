# Saca salida/hoja.jpg con capturas del short: python motor/ver.py [segundos separados por comas]
import ruta
import subprocess,sys,json,shutil,glob
D=json.load(open('voz/tiempos.json',encoding='utf8'))['dura'];t=sys.argv[1] if len(sys.argv)>1 else ','.join(f'{D*(i+.5)/24:.2f}' for i in range(24))
shutil.rmtree('salida/hoja',ignore_errors=True)
import os;os.makedirs('salida',exist_ok=True)
r=subprocess.run(['node','motor/grabar.mjs','hoja','0','0','1',t],capture_output=True,text=True,encoding='utf8');e=(r.stdout+r.stderr).strip()
print('ERRORES O AVISOS:\n'+'\n'.join(sorted(set(e.splitlines()))) if e else 'Sin errores')
n=len(glob.glob('salida/hoja/*.jpg'))
if n:subprocess.run(['ffmpeg','-v','error','-y','-i','salida/hoja/%04d.jpg','-vf',f'scale=270:-1,tile=8x{-(-n//8)}','-frames:v','1','salida/hoja.jpg'],check=True);print('Capturas en salida/hoja.jpg')
