# Busca FFmpeg y Node aunque Windows todavía no los haya añadido a la ruta de los programas abiertos
import glob,os
L=os.environ.get('LOCALAPPDATA','');P=os.environ.get('ProgramFiles','')
os.environ['PATH']=os.pathsep.join(sorted(glob.glob(L+r'\Microsoft\WinGet\Packages\Gyan.FFmpeg*\ffmpeg-*\bin'),key=os.path.getmtime,reverse=True)+[os.environ.get('PATH',''),P+r'\nodejs'])
