# Ep. 18 · La grúa que gira sola de noche — Storyboard (laboratorio nocturno)

Voz de 44,7 s (144 palabras, `words.json`); video de **45,30 s = 1359 cuadros** a 30 fps, 1080×1920 (0,6 s de cola para el loop). Cada cambio cae en el inicio de su palabra (`wp()` en `escena2d/video.py`, que es la fuente de verdad de los tiempos).

**Nota de proceso (3-dic):** el subagente `director-visual` se cortó tres veces (red caída y el Mac dormido toda la noche) sin escribir nada; el storyboard lo armó Claude directo en `video.py` siguiendo la skill `estilo-visual` y este documento lo resume. Ritmo medido (`tools/ritmo.py`): cambios dentro del plano 1,55/s · tiempo con cambio 64 % · tramo quieto máx. 0,9 s · cámara rápida 0 % · 10 cortes (todos al cambiar la idea).

## Concepto
- **Objeto real y grande:** una grúa torre 3D de verdad (`arte18.grua`, celosía, contrapeso, cabeza en A, cabina, carro, luces rojas de aviso) proyectada con cámara 3D: cuando gira, la pluma se acorta y se alarga como en la vida real. Planos desde abajo, la grúa llena el alto.
- **El gancho se ve en el cuadro 0:** la grúa girando detrás de tu ventana, de noche, con la almohada abajo y la píldora `NADIE LA MANEJA`.
- **Oro = lo que explica** (candado del freno suelto, flechas de fuerza, corchete de la punta); **rojo = peligro** (freno puesto, pluma de costado, se dobla, se cae, quieta).
- **Se entiende sin sonido:** `CABINA: VACÍA`, `¿ROTA?` ✗, candado `FRENO DE GIRO · SUELTO`, ✓ `A PROPÓSITO`, `BRAZO LARGO`/`CORTO`, `PLUMA DE 40–50 M`, `VISTA DESDE ARRIBA`, `VIENTO →`, `TORRE`, `VELETA`, barra `FUERZA DEL VIENTO`, `SÓLO VE LA PUNTA`, cartel ✗, bandera ✗, `TRABADA`, `FRENO PUESTO`, `DE COSTADO`, `SE DOBLA`, `SE CAE ENTERA`, fichas `PLUMA DOBLADA / PLUMA CAÍDA / GRÚA VOLCADA` con `FRENO SIN SOLTAR`, `INVESTIGADO EN EL REINO UNIDO`, `5 CASOS CON EL FRENO PUESTO`, ✓ `GIRA` / ✗ `QUIETA`.

## Planos
| # | Segundos | Gatillo | Qué se ve | Sonido |
|---|---|---|---|---|
| 1 | 0,00–5,24 | cuadro 0 · 'sola' 3,26 · 'Nadie' 4,02 | Ventana con cortina y almohada; detrás la grúa grande girando. En 'sola' se ilumina la cabina vacía (`CABINA: VACÍA`); en 'Nadie' la pluma frena y vuelve (cambió el viento). | viento de fondo · whoosh · click |
| 2 | 5,24–9,15 | 'rota' 5,65 · 'soltaron' 6,51 · 'freno' 7,15 · 'propósito' 7,55 · '¿Por' 8,42 | La corona de giro de cerca: `¿ROTA?` y ✗; el candado oro se abre (`FRENO DE GIRO · SUELTO`), la corona brilla; ✓ `A PROPÓSITO`; flecha curva de giro. | pop · click mecánico · ding · swoosh |
| 3 | 9,15–12,10 | 'largo' 10,76 · 'corto' 11,40 | Desde abajo, pluma de costado: flechas grandes de viento empujan la pluma (`BRAZO LARGO`), chicas la contrapluma (`CORTO`); cota `PLUMA DE 40–50 M`. | whoosh rápido · pop |
| 4 | 12,10–21,18 | 'lleva' 12,38 · 'detrás' 13,34 · 'veleta' 15,41 · 'cambia' 16,77 · 'punta' 19,34 · 'menos' 20,48 | `VISTA DESDE ARRIBA`: la pluma gira hasta quedar detrás de la torre a favor del viento (`TORRE`); entra la veleta y gira igual; el viento cambia 90° y las dos lo siguen; corchete `SÓLO VE LA PUNTA`; la barra de fuerza baja mientras se alinea. | whoosh · thud · brillo · swoosh |
| 5 | 21,18–26,93 | 'cartel' 22,93 · 'bandera' 24,40 · 'dejar' 25,81 | Desde abajo: cae una lona `SE ARRIENDA` en la contrapluma ✗; bandera arriba ✗; la grúa se traba en seco (`TRABADA`, pluma rojiza). | papel · buzz · golpe metálico |
| 6 | 26,93–28,79 | 'freno' 27,39 · hueco 28,42 | La corona otra vez: el candado se cierra y, en la pausa, se pone rojo: `FRENO PUESTO`. | click · buzz (en el hueco) |
| 7 | 28,79–31,53 | 'pega' 29,81 · 'costado' 30,15 | Desde arriba, quieta y atravesada: flechas pegan a lo largo de todo el brazo, que se pone rojo; barra de fuerza al máximo; `DE COSTADO`. | whoosh rápido · thud |
| 8 | 31,53–34,74 | 'doblar' 32,01 · hueco 32,92 · 'caer' 33,26 | Desde abajo: la pluma se dobla en rojo y vibra (golpe final en la pausa); la grúa entera se inclina cada vez más rápido; ✗ `SE CAE ENTERA`. | riser → golpe metálico · impacto pesado (hueco) |
| 9 | 34,74–38,76 | 'pasado' 35,06 · 'doblaron' 36,78 · 'cayeron' 37,70 | Fichas de casos reales (HSE RR1172 §4) con sello `FRENO SIN SOLTAR`; `INVESTIGADO EN EL REINO UNIDO`; `5 CASOS CON EL FRENO PUESTO`. | thud por sello |
| 10 | 38,76–42,54 | 'viento' 38,97 · 'asustarte' 40,34 · hueco 42,06 | Dos grúas: la izquierda gira (✓ `GIRA`), la derecha quieta con candado (`QUIETA`), se pone roja y ✗ en la pausa tras 'quieta'. | ding · buzz (hueco, remate) |
| 11 | 42,54–45,30 | 'obra' 44,31 | Vuelve la ventana: la grúa gira y en el último cuadro calza con el cuadro 0; vuelve `NADIE LA MANEJA`. | whoosh · pop |

## Lo que quedó sin hacer (sugerencias del auditor, ronda 3, ya aprobado; tope de 2 rondas)
- Subtítulo 'MÁNDASELO / A' deja la 'A' sola (corte del kit).
- La píldora del loop vuelve recién en 'obra' (43–44 s sin ella).
- El cartel `SE ARRIENDA` queda chico; `TRABADA` sin línea al anillo.
- Las rayas verticales del viento en la vista de arriba se pueden leer como lluvia.
