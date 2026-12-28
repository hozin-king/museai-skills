import {spawn} from 'child_process';import http from 'http';import fs from 'fs';import path from 'path';import os from 'os';
const [modo='hoja',fps='30',k='0',n='1']=process.argv.slice(2);const dir=process.cwd();
const mime={'.html':'text/html','.js':'text/javascript','.json':'application/json','.png':'image/png','.jpg':'image/jpeg','.css':'text/css'};
const srv=http.createServer((q,r)=>{const u=decodeURIComponent(q.url.split('?')[0]);if(u==='/lista-fotos.json'){r.writeHead(200,{'content-type':'application/json'});r.end(JSON.stringify(fs.readdirSync(path.join(dir,'fotos')).filter(x=>/\.(jpe?g|png)$/i.test(x))));return}const f=path.join(dir,u);fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);r.end();return}r.writeHead(200,{'content-type':mime[path.extname(f)]||'application/octet-stream'});r.end(d)})}).listen(0,'127.0.0.1');
await new Promise(r=>srv.once('listening',r));
const perfil=fs.mkdtempSync(path.join(os.tmpdir(),'cap-'));
const nav=spawn(['/home/hatch/workspace/custom-skills/sen_yapardin_blender_shorts/tools/chrome/chrome-headless-shell-linux64/chrome-headless-shell','/usr/bin/chromium','/usr/bin/google-chrome'].find(f=>fs.existsSync(f)),['--headless=new','--remote-debugging-port=0','--user-data-dir='+perfil,'--use-angle=swiftshader-webgl','--no-sandbox','--enable-unsafe-swiftshader','--no-first-run','about:blank']);
const base=await new Promise(r=>nav.stderr.on('data',d=>{const m=/ws:\/\/([^/]+)/.exec(d);if(m)r('http://'+m[1])}));
const tab=await(await fetch(base+'/json/new?about:blank',{method:'PUT'})).json();
const ws=new WebSocket(tab.webSocketDebuggerUrl);await new Promise(r=>ws.onopen=r);
let id=0;const p={};ws.onmessage=e=>{const m=JSON.parse(e.data);if(m.id){p[m.id]?.(m);delete p[m.id]}else if(m.method==='Runtime.exceptionThrown')console.log('ERROR',m.params.exceptionDetails.exception?.description?.slice(0,400));else if(m.method==='Runtime.consoleAPICalled'&&m.params.type==='error')console.log('consola',JSON.stringify(m.params.args.map(a=>a.value||a.description)).slice(0,300))};
const c=(method,params={})=>new Promise(r=>{p[++id]=r;ws.send(JSON.stringify({id,method,params}))});
const ev=async x=>{const m=await c('Runtime.evaluate',{expression:x,awaitPromise:true,returnByValue:true});if(m.result?.exceptionDetails)console.log('fallo',m.result.exceptionDetails.exception?.description?.slice(0,300));return m.result?.result?.value};
await c('Runtime.enable');await c('Page.enable');await c('Emulation.setDeviceMetricsOverride',{width:1080,height:1920,deviceScaleFactor:1,mobile:false});
await c('Page.navigate',{url:`http://127.0.0.1:${srv.address().port}/index.html`});
let ok;for(let i=0;i<60&&!ok;i++){await new Promise(r=>setTimeout(r,500));ok=await ev('window.listo===true')}
const inf=await ev('window.info')||{dura:1,escenas:[]};
if(+k===0){fs.writeFileSync('salida/info.json',JSON.stringify(inf));if(!inf.escenas.length)console.log('AVISO: no hay escenas');let u=0;for(const s of inf.escenas){if(Math.abs(s.ini-u)>0.02)console.log(`AVISO: hueco o solape entre escenas en ${u} -> ${s.ini}`);u=s.fin}}
const out=modo==='hoja'?'salida/hoja':'salida/cuadros';fs.mkdirSync(out,{recursive:true});
const unos=modo==='hoja'?process.argv[6].split(',').map(Number):null;const N=unos?unos.length:Math.round(inf.dura*+fps);
if(ok)for(let i=+k;i<N;i+=+n){const t=unos?unos[i]:i/+fps;const d=await ev(`(async()=>{window.renderAt(${t});await new Promise(r=>requestAnimationFrame(r));return document.querySelector('canvas').toDataURL('image/jpeg',0.94)})()`);
if(!d){console.log('No se pudo dibujar el segundo',t);continue}fs.writeFileSync(`${out}/${String(i).padStart(4,'0')}.jpg`,Buffer.from(d.split(',')[1],'base64'))}
await c('Browser.close').catch(()=>{});srv.close();setTimeout(()=>process.exit(0),500);
