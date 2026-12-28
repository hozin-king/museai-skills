# Estilo PIZARRA
Fondo blanco y todo dibujado a mano con rotulador, en directo. Negro para dibujar, rojo o azul solo para lo importante.
- Añade `limpia: true` a cada escena: `{ ini, fin, entra, golpes, limpia: true, dibuja(ctx, u, dur, t) }`.
- Empieza cada `dibuja` pintando el fondo. `t0` es siempre el segundo exacto de la palabra en `voz/frases.txt`.
- Usa las funciones de abajo; no vuelvas a dibujar tú lo que ya existe. Si hace falta un objeto que no está, hazlo con piezas sencillas del mismo estilo.
- Textos cortos (de 1 a 4 palabras) entre y=230 y y=480. Nada importante entre y=1480 y y=1720.
- Todo se dibuja poco a poco: `p` va de 0 a 1 y se calcula con `(t - t0) / segundos`. Un dibujo tarda de 0.8 a 1.2 segundos; un texto, de 0.5 a 0.7. Una cosa detrás de otra, no todas a la vez.
- Un dibujo protagonista grande, de unos 600 px, entre y=600 y y=1380.

## Funciones, en `./motor/pizarra.js`
pizarra(ctx,t) el fondo
trazo(ctx,d,x,y,p,{escala,color,grosor,relleno,t}) dibuja un camino como los de SVG, con coordenadas alrededor de 0,0, de -200 a 200. Curvas C y Q para que parezca hecho a mano. relleno: un color suave que aparece al terminar
escribe(ctx,texto,x,y,tam,p,{color}) texto a mano, centrado en x,y
monigote(ctx,x,y,escala,p,{pose,cara,t}) x,y son los pies; escala 1 mide 580 px · pose: quieto, saluda, alegre, piensa, duerme · cara: feliz, triste, sorpresa, dormido
flecha(ctx,x1,y1,x2,y2,p,{color,t}) · rodea(ctx,x,y,rx,ry,p,{t}) círculo rojo a mano · subraya(ctx,x,y,ancho,p,{t})

## Ejemplo
import { pizarra, monigote, escribe, flecha } from './motor/pizarra.js';
dibuja(ctx,u,dur,t){ pizarra(ctx,t); monigote(ctx,320,1360,1,u/0.9,{t,pose:'piensa',cara:'sorpresa'}); flecha(ctx,440,1000,690,900,(u-0.9)/0.4,{t}); escribe(ctx,'1/5',800,760,190,(t-3.44)/0.5,{color:'#e2352b'}); }
