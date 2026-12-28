# Lee guion.txt y crea voz/voz.mp3, voz/tiempos.json y voz/frases.txt
import asyncio,edge_tts,json,os,re,unicodedata
os.makedirs('voz',exist_ok=True);G=re.sub(r'\s+',' ',open('guion.txt',encoding='utf8').read()).strip()
async def m():
    c=edge_tts.Communicate(G,'es-ES-AlvaroNeural',rate='+8%',boundary='WordBoundary');w=[]
    with open('voz/voz.mp3','wb') as f:
        async for x in c.stream():
            if x['type']=='audio':f.write(x['data'])
            elif x['type']=='WordBoundary':w.append({'palabra':x['text'],'inicio':round(x['offset']/1e7,2),'fin':round((x['offset']+x['duration'])/1e7,2)})
    return w
w=asyncio.run(m());dura=round(w[-1]['fin']+.85,2);json.dump({'dura':dura,'palabras':w},open('voz/tiempos.json','w',encoding='utf8'),ensure_ascii=False)
n=lambda s:re.sub(r'\W','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode())
fr=[f for f in re.findall(r'[^.!?…]+[.!?…]+',G) if f.strip()];i=0;S=[]
for f in fr:
    k=len(n(f));ini=i;t=''
    while i<len(w) and len(t)<k:t+=n(w[i]['palabra']);i+=1
    S.append((f.strip(),w[ini:i]))
L=[]
for j,(f,p) in enumerate(S):
    a=0 if j==0 else round(p[0]['inicio']-.12,2);b=dura if j==len(S)-1 else round(S[j+1][1][0]['inicio']-.12,2)
    L.append(f'FRASE {j+1}: ini {a} fin {b} | '+' '.join(f"{x['palabra']}({x['inicio']})" for x in p))
open('voz/frases.txt','w',encoding='utf8').write(f'El video dura {dura} segundos\n'+'\n'.join(L));print(open('voz/frases.txt',encoding='utf8').read())
