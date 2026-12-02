# Duelo de Shorts

Vas pasando YouTube Shorts con el pulgar. En este tipo de canal, 1 de cada 4 personas desliza antes de los 2 segundos.
Abajo hay 66 pares de videos. De cada video tienes SOLO lo que se ve y se oye en los primeros 3 segundos.
En cada par, elige cuál deslizarías primero (el que pierde tu atención antes). No hay empates.
Juzga como alguien cualquiera en un feed, no como experto.

Contesta SOLO con un JSON válido:
{"pares": [{"par": "<P1>", "desliza_primero": "<código>", "razon": "<una frase>"}, ...]}

## P1
**XK**
- Cuadro 0: Fondo carbón, de noche. Desde una ventana: grúa torre (~75 % del alto), quieta, cabina apagada, lucecita oro en la punta. Cuadro tranquilo en el primer medio segundo.
- 0–3 s: A los 0,5 s la pluma empieza a girar sola; a los 2 s pasa barriendo cerca de la ventana y llena el ancho del cuadro. HUD CABINA: VACÍA con línea guía.
- Texto en pantalla: NADIE ARRIBA
- Voz 0–3 s: "No hay nadie arriba de esta grúa. Y se está moviendo."

**UQ**
- Cuadro 0: Fondo carbón. Dos grúas torre lado a lado (~70 % del alto cada una) bajo el mismo viento, marcado con líneas oro. La izquierda ya girando; la derecha quieta, con la pluma de costado al viento.
- 0–3 s: Las líneas de viento pasan; la izquierda gira y queda de punta. La derecha no se mueve y el viento le pega a toda la pluma. A los 2 s, HUD TRABADA.
- Texto en pantalla: LA QUIETA ES EL PROBLEMA
- Voz 0–3 s: "Con viento, la grúa que gira está bien. La quieta, no."

## P2
**FP**
- Cuadro 0: Fondo carbón. Dos grúas torre, cada una ~70 % del alto. Líneas de viento oro de costado. La izquierda gira con el viento; la derecha está quieta, la pluma vibra. Sobre la quieta, ✗ rojo.
- 0–3 s: La de la izquierda sigue girando suave. A la derecha, el viento choca contra toda la pluma y la hace temblar. En 'preocúpate' la etiqueta HUD sobre ella dice: QUIETA.
- Texto en pantalla: QUIETA CON VIENTO = MALO
- Voz 0–3 s: "Si una grúa no se mueve con viento, preocúpate."

**ZN**
- Cuadro 0: Fondo carbón. Parte alta de una grúa torre en contrapicado, ~70 % del cuadro, girando. En el anillo de giro, un candado HUD oro abierto con etiqueta: FRENO SUELTO.
- 0–3 s: La pluma gira sobre la cámara; el candado oro se abre del todo con un clic. En 'a propósito' la etiqueta cambia a: A PROPÓSITO ✓.
- Texto en pantalla: FRENO SUELTO A PROPÓSITO
- Voz 0–3 s: "A esta grúa le soltaron el freno a propósito."

## P3
**MV**
- Cuadro 0: Fondo carbón. Parte alta de una grúa torre en contrapicado, ~70 % del cuadro, girando. En el anillo de giro, un candado HUD oro abierto con etiqueta: FRENO SUELTO.
- 0–3 s: La pluma gira sobre la cámara; el candado oro se abre del todo con un clic. En 'a propósito' la etiqueta cambia a: A PROPÓSITO ✓.
- Texto en pantalla: FRENO SUELTO A PROPÓSITO
- Voz 0–3 s: "A esta grúa le soltaron el freno a propósito."

**WJ**
- Cuadro 0: Fondo carbón, de noche. Grúa torre de cerca, ~85 % del alto, pluma meciéndose con el viento oro. Dos botones HUD grandes al pie de la torre: FRENAR y SOLTAR, con un cursor entre los dos.
- 0–3 s: El viento oro empuja la pluma desde el primer cuadro y la luz roja de la punta se mece. En 'frenas' se ilumina FRENAR; en 'sueltas', SOLTAR; '?' sobre la cabina vacía.
- Texto en pantalla: ¿LA FRENAS O LA SUELTAS?
- Voz 0–3 s: "Te vas a casa y viene viento. ¿Frenas esta grúa o la sueltas?"

## P4
**PE**
- Cuadro 0: Fondo carbón. Grúa torre (~80 % del alto) en contrapicado, pluma ya girando. En la unión entre torre y pluma, un candado oro abierto con etiqueta HUD FRENO: SUELTO.
- 0–3 s: El candado oro se abre con un clic y la pluma acelera el giro; las líneas de viento oro la empujan. A los 2 s, la grúa entera gira contra el cielo oscuro.
- Texto en pantalla: SIN FRENO, A PROPÓSITO
- Voz 0–3 s: "A esta grúa le sueltan el freno para que no se caiga."

**CX**
- Cuadro 0: Fondo carbón, de noche. Grúa torre de cerca, ~85 % del alto, la pluma girando sola. Luz roja en la punta, líneas de viento oro. Abajo, el freno de giro abierto con etiqueta HUD: FRENO SUELTO.
- 0–3 s: La pluma barre el cuadro empujada por el viento. En 'no girara' se congela, el freno se cierra y la pluma se pone roja y se curva; vuelve a girar en 'caer'.
- Texto en pantalla: QUIETA, SE PUEDE CAER
- Voz 0–3 s: "Esta grúa gira sola de noche. Si no girara, se podría caer."

## P5
**YX**
- Cuadro 0: Fondo carbón. Dos grúas torre, cada una ~70 % del alto. Líneas de viento oro de costado. La izquierda gira con el viento; la derecha está quieta, la pluma vibra. Sobre la quieta, ✗ rojo.
- 0–3 s: La de la izquierda sigue girando suave. A la derecha, el viento choca contra toda la pluma y la hace temblar. En 'preocúpate' la etiqueta HUD sobre ella dice: QUIETA.
- Texto en pantalla: QUIETA CON VIENTO = MALO
- Voz 0–3 s: "Si una grúa no se mueve con viento, preocúpate."

**NC**
- Cuadro 0: Fondo carbón, de noche. Marco de ventana oscuro en los bordes. Detrás, grúa torre de cerca: torre ~85 % del alto, pluma en diagonal girando. Luz roja en la punta. Viento en líneas oro. Cabina: HUD VACÍA.
- 0–3 s: La pluma barre el cuadro desde el primer cuadro, empujada por las líneas oro. En 'sola' se marca la cabina vacía. En 'nadie' la pluma frena y gira al otro lado.
- Texto en pantalla: NADIE LA ESTÁ MANEJANDO
- Voz 0–3 s: "La grúa frente a tu ventana gira sola de noche. Nadie la maneja."

## P6
**VT**
- Cuadro 0: Fondo carbón. Dos grúas torre, cada una ~70 % del alto. Líneas de viento oro de costado. La izquierda gira con el viento; la derecha está quieta, la pluma vibra. Sobre la quieta, ✗ rojo.
- 0–3 s: La de la izquierda sigue girando suave. A la derecha, el viento choca contra toda la pluma y la hace temblar. En 'preocúpate' la etiqueta HUD sobre ella dice: QUIETA.
- Texto en pantalla: QUIETA CON VIENTO = MALO
- Voz 0–3 s: "Si una grúa no se mueve con viento, preocúpate."

**RM**
- Cuadro 0: Fondo carbón. Veleta de techo de metal con volumen, ~45 % del cuadro, al centro, girando con líneas de viento oro. Detrás, en sombra, una silueta alta y recta.
- 0–3 s: La veleta gira y se acomoda. A los 1,8 s la silueta de atrás se ilumina: es una grúa torre (~80 % del alto) que hace el mismo giro, en el mismo sentido.
- Texto en pantalla: LA MISMA VELETA, GIGANTE
- Voz 0–3 s: "La veleta de tu techo gira con el viento. Esta grúa, también."

## P7
**JG**
- Cuadro 0: Fondo carbón. Marco de ventana oscuro en los bordes (~15 % del cuadro). Detrás, grúa torre de cerca: la pluma cruza todo el ancho, la grúa ocupa ~75 % del alto, ya girando. Luz roja en la punta. Cabina vacía.
- 0–3 s: La pluma barre de izquierda a derecha frente a la ventana; líneas de viento oro empujan. En 'sola' aparece etiqueta HUD junto a la cabina vacía: SIN OPERADOR.
- Texto en pantalla: GIRA SOLA DE NOCHE
- Voz 0–3 s: "Hay una grúa girando sola frente a tu ventana."

**FZ**
- Cuadro 0: Fondo carbón. Veleta de metal de un techo, ~55 % del cuadro, con volumen: flecha y cola, girando con líneas de viento oro. Etiqueta HUD: VELETA.
- 0–3 s: La veleta gira con el viento. En 'grúa' corte: detrás crece una grúa torre de noche, ~85 % del alto, que gira igual que la veleta, al mismo tiempo. Luz roja en la punta.
- Texto en pantalla: ESTO TAMBIÉN ES UNA VELETA
- Voz 0–3 s: "Esto es una veleta. Y esto también: la grúa de tu barrio."

## P8
**SJ**
- Cuadro 0: Fondo carbón. Dos grúas torre, cada una ~70 % del alto. Líneas de viento oro de costado. La izquierda gira con el viento; la derecha está quieta, la pluma vibra. Sobre la quieta, ✗ rojo.
- 0–3 s: La de la izquierda sigue girando suave. A la derecha, el viento choca contra toda la pluma y la hace temblar. En 'preocúpate' la etiqueta HUD sobre ella dice: QUIETA.
- Texto en pantalla: QUIETA CON VIENTO = MALO
- Voz 0–3 s: "Si una grúa no se mueve con viento, preocúpate."

**VM**
- Cuadro 0: Fondo carbón. Dos grúas torre lado a lado (~70 % del alto cada una) bajo el mismo viento, marcado con líneas oro. La izquierda ya girando; la derecha quieta, con la pluma de costado al viento.
- 0–3 s: Las líneas de viento pasan; la izquierda gira y queda de punta. La derecha no se mueve y el viento le pega a toda la pluma. A los 2 s, HUD TRABADA.
- Texto en pantalla: LA QUIETA ES EL PROBLEMA
- Voz 0–3 s: "Con viento, la grúa que gira está bien. La quieta, no."

## P9
**WH**
- Cuadro 0: Fondo carbón. Dos grúas torre, cada una ~70 % del alto. Líneas de viento oro de costado. La izquierda gira con el viento; la derecha está quieta, la pluma vibra. Sobre la quieta, ✗ rojo.
- 0–3 s: La de la izquierda sigue girando suave. A la derecha, el viento choca contra toda la pluma y la hace temblar. En 'preocúpate' la etiqueta HUD sobre ella dice: QUIETA.
- Texto en pantalla: QUIETA CON VIENTO = MALO
- Voz 0–3 s: "Si una grúa no se mueve con viento, preocúpate."

**PO**
- Cuadro 0: Fondo carbón. Veleta de metal de un techo, ~55 % del cuadro, con volumen: flecha y cola, girando con líneas de viento oro. Etiqueta HUD: VELETA.
- 0–3 s: La veleta gira con el viento. En 'grúa' corte: detrás crece una grúa torre de noche, ~85 % del alto, que gira igual que la veleta, al mismo tiempo. Luz roja en la punta.
- Texto en pantalla: ESTO TAMBIÉN ES UNA VELETA
- Voz 0–3 s: "Esto es una veleta. Y esto también: la grúa de tu barrio."

## P10
**AP**
- Cuadro 0: Fondo carbón, de noche. Desde una ventana: grúa torre (~75 % del alto), quieta, cabina apagada, lucecita oro en la punta. Cuadro tranquilo en el primer medio segundo.
- 0–3 s: A los 0,5 s la pluma empieza a girar sola; a los 2 s pasa barriendo cerca de la ventana y llena el ancho del cuadro. HUD CABINA: VACÍA con línea guía.
- Texto en pantalla: NADIE ARRIBA
- Voz 0–3 s: "No hay nadie arriba de esta grúa. Y se está moviendo."

**FL**
- Cuadro 0: Fondo carbón, de noche. Marco de una ventana en primer plano, a los bordes. Afuera, una grúa torre (~85 % del alto) con la pluma ya girando en diagonal por el cuadro; cabina apagada; lucecita oro en la punta.
- 0–3 s: La pluma barre de izquierda a derecha y se acorta al girar hacia la cámara. En 1,5 s, etiqueta HUD CABINA: VACÍA con línea guía a la cabina oscura.
- Texto en pantalla: GIRA SOLA
- Voz 0–3 s: "La grúa frente a tu ventana gira sola de noche."

## P11
**EZ**
- Cuadro 0: Fondo carbón, de noche. Grúa torre de cerca, ~85 % del alto, pluma meciéndose con el viento oro. Dos botones HUD grandes al pie de la torre: FRENAR y SOLTAR, con un cursor entre los dos.
- 0–3 s: El viento oro empuja la pluma desde el primer cuadro y la luz roja de la punta se mece. En 'frenas' se ilumina FRENAR; en 'sueltas', SOLTAR; '?' sobre la cabina vacía.
- Texto en pantalla: ¿LA FRENAS O LA SUELTAS?
- Voz 0–3 s: "Te vas a casa y viene viento. ¿Frenas esta grúa o la sueltas?"

**ST**
- Cuadro 0: Fondo carbón, de noche. Marco de ventana oscuro en los bordes. Detrás, grúa torre de cerca: torre ~85 % del alto, pluma en diagonal girando. Luz roja en la punta. Viento en líneas oro. Cabina: HUD VACÍA.
- 0–3 s: La pluma barre el cuadro desde el primer cuadro, empujada por las líneas oro. En 'sola' se marca la cabina vacía. En 'nadie' la pluma frena y gira al otro lado.
- Texto en pantalla: NADIE LA ESTÁ MANEJANDO
- Voz 0–3 s: "La grúa frente a tu ventana gira sola de noche. Nadie la maneja."

## P12
**WI**
- Cuadro 0: Fondo carbón. Parte alta de una grúa torre en contrapicado, ~70 % del cuadro, girando. En el anillo de giro, un candado HUD oro abierto con etiqueta: FRENO SUELTO.
- 0–3 s: La pluma gira sobre la cámara; el candado oro se abre del todo con un clic. En 'a propósito' la etiqueta cambia a: A PROPÓSITO ✓.
- Texto en pantalla: FRENO SUELTO A PROPÓSITO
- Voz 0–3 s: "A esta grúa le soltaron el freno a propósito."

**WM**
- Cuadro 0: Fondo carbón. Dos grúas torre lado a lado (~70 % del alto cada una) bajo el mismo viento, marcado con líneas oro. La izquierda ya girando; la derecha quieta, con la pluma de costado al viento.
- 0–3 s: Las líneas de viento pasan; la izquierda gira y queda de punta. La derecha no se mueve y el viento le pega a toda la pluma. A los 2 s, HUD TRABADA.
- Texto en pantalla: LA QUIETA ES EL PROBLEMA
- Voz 0–3 s: "Con viento, la grúa que gira está bien. La quieta, no."

## P13
**SH**
- Cuadro 0: Fondo carbón. Grúa torre (~80 % del alto) en contrapicado, pluma ya girando. En la unión entre torre y pluma, un candado oro abierto con etiqueta HUD FRENO: SUELTO.
- 0–3 s: El candado oro se abre con un clic y la pluma acelera el giro; las líneas de viento oro la empujan. A los 2 s, la grúa entera gira contra el cielo oscuro.
- Texto en pantalla: SIN FRENO, A PROPÓSITO
- Voz 0–3 s: "A esta grúa le sueltan el freno para que no se caiga."

**NE**
- Cuadro 0: Fondo carbón, de noche. Desde una ventana: grúa torre (~75 % del alto), quieta, cabina apagada, lucecita oro en la punta. Cuadro tranquilo en el primer medio segundo.
- 0–3 s: A los 0,5 s la pluma empieza a girar sola; a los 2 s pasa barriendo cerca de la ventana y llena el ancho del cuadro. HUD CABINA: VACÍA con línea guía.
- Texto en pantalla: NADIE ARRIBA
- Voz 0–3 s: "No hay nadie arriba de esta grúa. Y se está moviendo."

## P14
**BH**
- Cuadro 0: Fondo carbón, de noche. Desde una ventana: grúa torre (~75 % del alto), quieta, cabina apagada, lucecita oro en la punta. Cuadro tranquilo en el primer medio segundo.
- 0–3 s: A los 0,5 s la pluma empieza a girar sola; a los 2 s pasa barriendo cerca de la ventana y llena el ancho del cuadro. HUD CABINA: VACÍA con línea guía.
- Texto en pantalla: NADIE ARRIBA
- Voz 0–3 s: "No hay nadie arriba de esta grúa. Y se está moviendo."

**BQ**
- Cuadro 0: Fondo carbón, de noche. Grúa torre de cerca, ~85 % del alto, la pluma girando sola. Luz roja en la punta, líneas de viento oro. Abajo, el freno de giro abierto con etiqueta HUD: FRENO SUELTO.
- 0–3 s: La pluma barre el cuadro empujada por el viento. En 'no girara' se congela, el freno se cierra y la pluma se pone roja y se curva; vuelve a girar en 'caer'.
- Texto en pantalla: QUIETA, SE PUEDE CAER
- Voz 0–3 s: "Esta grúa gira sola de noche. Si no girara, se podría caer."

## P15
**TL**
- Cuadro 0: Fondo carbón, de noche. Grúa torre de cerca, ~85 % del alto, pluma meciéndose con el viento oro. Dos botones HUD grandes al pie de la torre: FRENAR y SOLTAR, con un cursor entre los dos.
- 0–3 s: El viento oro empuja la pluma desde el primer cuadro y la luz roja de la punta se mece. En 'frenas' se ilumina FRENAR; en 'sueltas', SOLTAR; '?' sobre la cabina vacía.
- Texto en pantalla: ¿LA FRENAS O LA SUELTAS?
- Voz 0–3 s: "Te vas a casa y viene viento. ¿Frenas esta grúa o la sueltas?"

**CI**
- Cuadro 0: Fondo carbón, de noche. Grúa torre de cerca, ~85 % del alto, la pluma girando sola. Luz roja en la punta, líneas de viento oro. Abajo, el freno de giro abierto con etiqueta HUD: FRENO SUELTO.
- 0–3 s: La pluma barre el cuadro empujada por el viento. En 'no girara' se congela, el freno se cierra y la pluma se pone roja y se curva; vuelve a girar en 'caer'.
- Texto en pantalla: QUIETA, SE PUEDE CAER
- Voz 0–3 s: "Esta grúa gira sola de noche. Si no girara, se podría caer."

## P16
**UH**
- Cuadro 0: Fondo carbón. Veleta de techo de metal con volumen, ~45 % del cuadro, al centro, girando con líneas de viento oro. Detrás, en sombra, una silueta alta y recta.
- 0–3 s: La veleta gira y se acomoda. A los 1,8 s la silueta de atrás se ilumina: es una grúa torre (~80 % del alto) que hace el mismo giro, en el mismo sentido.
- Texto en pantalla: LA MISMA VELETA, GIGANTE
- Voz 0–3 s: "La veleta de tu techo gira con el viento. Esta grúa, también."

**HF**
- Cuadro 0: Fondo carbón. Grúa torre (~80 % del alto) en contrapicado, pluma ya girando. En la unión entre torre y pluma, un candado oro abierto con etiqueta HUD FRENO: SUELTO.
- 0–3 s: El candado oro se abre con un clic y la pluma acelera el giro; las líneas de viento oro la empujan. A los 2 s, la grúa entera gira contra el cielo oscuro.
- Texto en pantalla: SIN FRENO, A PROPÓSITO
- Voz 0–3 s: "A esta grúa le sueltan el freno para que no se caiga."

## P17
**QS**
- Cuadro 0: Fondo carbón. Grúa torre (~80 % del alto) en contrapicado, pluma ya girando. En la unión entre torre y pluma, un candado oro abierto con etiqueta HUD FRENO: SUELTO.
- 0–3 s: El candado oro se abre con un clic y la pluma acelera el giro; las líneas de viento oro la empujan. A los 2 s, la grúa entera gira contra el cielo oscuro.
- Texto en pantalla: SIN FRENO, A PROPÓSITO
- Voz 0–3 s: "A esta grúa le sueltan el freno para que no se caiga."

**WS**
- Cuadro 0: Fondo carbón, de noche. Grúa torre de cerca, ~85 % del alto, pluma meciéndose con el viento oro. Dos botones HUD grandes al pie de la torre: FRENAR y SOLTAR, con un cursor entre los dos.
- 0–3 s: El viento oro empuja la pluma desde el primer cuadro y la luz roja de la punta se mece. En 'frenas' se ilumina FRENAR; en 'sueltas', SOLTAR; '?' sobre la cabina vacía.
- Texto en pantalla: ¿LA FRENAS O LA SUELTAS?
- Voz 0–3 s: "Te vas a casa y viene viento. ¿Frenas esta grúa o la sueltas?"

## P18
**DA**
- Cuadro 0: Fondo carbón. Grúa torre (~80 % del alto) en contrapicado, pluma ya girando. En la unión entre torre y pluma, un candado oro abierto con etiqueta HUD FRENO: SUELTO.
- 0–3 s: El candado oro se abre con un clic y la pluma acelera el giro; las líneas de viento oro la empujan. A los 2 s, la grúa entera gira contra el cielo oscuro.
- Texto en pantalla: SIN FRENO, A PROPÓSITO
- Voz 0–3 s: "A esta grúa le sueltan el freno para que no se caiga."

**VO**
- Cuadro 0: Fondo carbón, de noche. Marco de una ventana en primer plano, a los bordes. Afuera, una grúa torre (~85 % del alto) con la pluma ya girando en diagonal por el cuadro; cabina apagada; lucecita oro en la punta.
- 0–3 s: La pluma barre de izquierda a derecha y se acorta al girar hacia la cámara. En 1,5 s, etiqueta HUD CABINA: VACÍA con línea guía a la cabina oscura.
- Texto en pantalla: GIRA SOLA
- Voz 0–3 s: "La grúa frente a tu ventana gira sola de noche."

## P19
**DF**
- Cuadro 0: Fondo carbón. Parte alta de una grúa torre en contrapicado, ~70 % del cuadro, girando. En el anillo de giro, un candado HUD oro abierto con etiqueta: FRENO SUELTO.
- 0–3 s: La pluma gira sobre la cámara; el candado oro se abre del todo con un clic. En 'a propósito' la etiqueta cambia a: A PROPÓSITO ✓.
- Texto en pantalla: FRENO SUELTO A PROPÓSITO
- Voz 0–3 s: "A esta grúa le soltaron el freno a propósito."

**XN**
- Cuadro 0: Fondo carbón. Marco de ventana oscuro en los bordes (~15 % del cuadro). Detrás, grúa torre de cerca: la pluma cruza todo el ancho, la grúa ocupa ~75 % del alto, ya girando. Luz roja en la punta. Cabina vacía.
- 0–3 s: La pluma barre de izquierda a derecha frente a la ventana; líneas de viento oro empujan. En 'sola' aparece etiqueta HUD junto a la cabina vacía: SIN OPERADOR.
- Texto en pantalla: GIRA SOLA DE NOCHE
- Voz 0–3 s: "Hay una grúa girando sola frente a tu ventana."

## P20
**VW**
- Cuadro 0: Fondo carbón. Veleta de techo de metal con volumen, ~45 % del cuadro, al centro, girando con líneas de viento oro. Detrás, en sombra, una silueta alta y recta.
- 0–3 s: La veleta gira y se acomoda. A los 1,8 s la silueta de atrás se ilumina: es una grúa torre (~80 % del alto) que hace el mismo giro, en el mismo sentido.
- Texto en pantalla: LA MISMA VELETA, GIGANTE
- Voz 0–3 s: "La veleta de tu techo gira con el viento. Esta grúa, también."

**JJ**
- Cuadro 0: Fondo carbón, de noche. Grúa torre de cerca, ~85 % del alto, la pluma girando sola. Luz roja en la punta, líneas de viento oro. Abajo, el freno de giro abierto con etiqueta HUD: FRENO SUELTO.
- 0–3 s: La pluma barre el cuadro empujada por el viento. En 'no girara' se congela, el freno se cierra y la pluma se pone roja y se curva; vuelve a girar en 'caer'.
- Texto en pantalla: QUIETA, SE PUEDE CAER
- Voz 0–3 s: "Esta grúa gira sola de noche. Si no girara, se podría caer."

## P21
**JY**
- Cuadro 0: Fondo carbón. Dos grúas torre lado a lado (~70 % del alto cada una) bajo el mismo viento, marcado con líneas oro. La izquierda ya girando; la derecha quieta, con la pluma de costado al viento.
- 0–3 s: Las líneas de viento pasan; la izquierda gira y queda de punta. La derecha no se mueve y el viento le pega a toda la pluma. A los 2 s, HUD TRABADA.
- Texto en pantalla: LA QUIETA ES EL PROBLEMA
- Voz 0–3 s: "Con viento, la grúa que gira está bien. La quieta, no."

**LN**
- Cuadro 0: Fondo carbón, de noche. Marco de una ventana en primer plano, a los bordes. Afuera, una grúa torre (~85 % del alto) con la pluma ya girando en diagonal por el cuadro; cabina apagada; lucecita oro en la punta.
- 0–3 s: La pluma barre de izquierda a derecha y se acorta al girar hacia la cámara. En 1,5 s, etiqueta HUD CABINA: VACÍA con línea guía a la cabina oscura.
- Texto en pantalla: GIRA SOLA
- Voz 0–3 s: "La grúa frente a tu ventana gira sola de noche."

## P22
**DH**
- Cuadro 0: Fondo carbón. Veleta de techo de metal con volumen, ~45 % del cuadro, al centro, girando con líneas de viento oro. Detrás, en sombra, una silueta alta y recta.
- 0–3 s: La veleta gira y se acomoda. A los 1,8 s la silueta de atrás se ilumina: es una grúa torre (~80 % del alto) que hace el mismo giro, en el mismo sentido.
- Texto en pantalla: LA MISMA VELETA, GIGANTE
- Voz 0–3 s: "La veleta de tu techo gira con el viento. Esta grúa, también."

**CE**
- Cuadro 0: Fondo carbón. Veleta de metal de un techo, ~55 % del cuadro, con volumen: flecha y cola, girando con líneas de viento oro. Etiqueta HUD: VELETA.
- 0–3 s: La veleta gira con el viento. En 'grúa' corte: detrás crece una grúa torre de noche, ~85 % del alto, que gira igual que la veleta, al mismo tiempo. Luz roja en la punta.
- Texto en pantalla: ESTO TAMBIÉN ES UNA VELETA
- Voz 0–3 s: "Esto es una veleta. Y esto también: la grúa de tu barrio."

## P23
**HL**
- Cuadro 0: Fondo carbón. Marco de ventana oscuro en los bordes (~15 % del cuadro). Detrás, grúa torre de cerca: la pluma cruza todo el ancho, la grúa ocupa ~75 % del alto, ya girando. Luz roja en la punta. Cabina vacía.
- 0–3 s: La pluma barre de izquierda a derecha frente a la ventana; líneas de viento oro empujan. En 'sola' aparece etiqueta HUD junto a la cabina vacía: SIN OPERADOR.
- Texto en pantalla: GIRA SOLA DE NOCHE
- Voz 0–3 s: "Hay una grúa girando sola frente a tu ventana."

**IJ**
- Cuadro 0: Fondo carbón. Grúa torre (~80 % del alto) en contrapicado, pluma ya girando. En la unión entre torre y pluma, un candado oro abierto con etiqueta HUD FRENO: SUELTO.
- 0–3 s: El candado oro se abre con un clic y la pluma acelera el giro; las líneas de viento oro la empujan. A los 2 s, la grúa entera gira contra el cielo oscuro.
- Texto en pantalla: SIN FRENO, A PROPÓSITO
- Voz 0–3 s: "A esta grúa le sueltan el freno para que no se caiga."

## P24
**BE**
- Cuadro 0: Fondo carbón. Dos grúas torre, cada una ~70 % del alto. Líneas de viento oro de costado. La izquierda gira con el viento; la derecha está quieta, la pluma vibra. Sobre la quieta, ✗ rojo.
- 0–3 s: La de la izquierda sigue girando suave. A la derecha, el viento choca contra toda la pluma y la hace temblar. En 'preocúpate' la etiqueta HUD sobre ella dice: QUIETA.
- Texto en pantalla: QUIETA CON VIENTO = MALO
- Voz 0–3 s: "Si una grúa no se mueve con viento, preocúpate."

**SN**
- Cuadro 0: Fondo carbón, de noche. Desde una ventana: grúa torre (~75 % del alto), quieta, cabina apagada, lucecita oro en la punta. Cuadro tranquilo en el primer medio segundo.
- 0–3 s: A los 0,5 s la pluma empieza a girar sola; a los 2 s pasa barriendo cerca de la ventana y llena el ancho del cuadro. HUD CABINA: VACÍA con línea guía.
- Texto en pantalla: NADIE ARRIBA
- Voz 0–3 s: "No hay nadie arriba de esta grúa. Y se está moviendo."

## P25
**UV**
- Cuadro 0: Fondo carbón. Marco de ventana oscuro en los bordes (~15 % del cuadro). Detrás, grúa torre de cerca: la pluma cruza todo el ancho, la grúa ocupa ~75 % del alto, ya girando. Luz roja en la punta. Cabina vacía.
- 0–3 s: La pluma barre de izquierda a derecha frente a la ventana; líneas de viento oro empujan. En 'sola' aparece etiqueta HUD junto a la cabina vacía: SIN OPERADOR.
- Texto en pantalla: GIRA SOLA DE NOCHE
- Voz 0–3 s: "Hay una grúa girando sola frente a tu ventana."

**RG**
- Cuadro 0: Fondo carbón, de noche. Marco de ventana oscuro en los bordes. Detrás, grúa torre de cerca: torre ~85 % del alto, pluma en diagonal girando. Luz roja en la punta. Viento en líneas oro. Cabina: HUD VACÍA.
- 0–3 s: La pluma barre el cuadro desde el primer cuadro, empujada por las líneas oro. En 'sola' se marca la cabina vacía. En 'nadie' la pluma frena y gira al otro lado.
- Texto en pantalla: NADIE LA ESTÁ MANEJANDO
- Voz 0–3 s: "La grúa frente a tu ventana gira sola de noche. Nadie la maneja."

## P26
**CN**
- Cuadro 0: Fondo carbón. Veleta de metal de un techo, ~55 % del cuadro, con volumen: flecha y cola, girando con líneas de viento oro. Etiqueta HUD: VELETA.
- 0–3 s: La veleta gira con el viento. En 'grúa' corte: detrás crece una grúa torre de noche, ~85 % del alto, que gira igual que la veleta, al mismo tiempo. Luz roja en la punta.
- Texto en pantalla: ESTO TAMBIÉN ES UNA VELETA
- Voz 0–3 s: "Esto es una veleta. Y esto también: la grúa de tu barrio."

**BI**
- Cuadro 0: Fondo carbón, de noche. Grúa torre de cerca, ~85 % del alto, la pluma girando sola. Luz roja en la punta, líneas de viento oro. Abajo, el freno de giro abierto con etiqueta HUD: FRENO SUELTO.
- 0–3 s: La pluma barre el cuadro empujada por el viento. En 'no girara' se congela, el freno se cierra y la pluma se pone roja y se curva; vuelve a girar en 'caer'.
- Texto en pantalla: QUIETA, SE PUEDE CAER
- Voz 0–3 s: "Esta grúa gira sola de noche. Si no girara, se podría caer."

## P27
**FC**
- Cuadro 0: Fondo carbón. Marco de ventana oscuro en los bordes (~15 % del cuadro). Detrás, grúa torre de cerca: la pluma cruza todo el ancho, la grúa ocupa ~75 % del alto, ya girando. Luz roja en la punta. Cabina vacía.
- 0–3 s: La pluma barre de izquierda a derecha frente a la ventana; líneas de viento oro empujan. En 'sola' aparece etiqueta HUD junto a la cabina vacía: SIN OPERADOR.
- Texto en pantalla: GIRA SOLA DE NOCHE
- Voz 0–3 s: "Hay una grúa girando sola frente a tu ventana."

**DL**
- Cuadro 0: Fondo carbón, de noche. Grúa torre de cerca, ~85 % del alto, pluma meciéndose con el viento oro. Dos botones HUD grandes al pie de la torre: FRENAR y SOLTAR, con un cursor entre los dos.
- 0–3 s: El viento oro empuja la pluma desde el primer cuadro y la luz roja de la punta se mece. En 'frenas' se ilumina FRENAR; en 'sueltas', SOLTAR; '?' sobre la cabina vacía.
- Texto en pantalla: ¿LA FRENAS O LA SUELTAS?
- Voz 0–3 s: "Te vas a casa y viene viento. ¿Frenas esta grúa o la sueltas?"

## P28
**NZ**
- Cuadro 0: Fondo carbón, de noche. Marco de una ventana en primer plano, a los bordes. Afuera, una grúa torre (~85 % del alto) con la pluma ya girando en diagonal por el cuadro; cabina apagada; lucecita oro en la punta.
- 0–3 s: La pluma barre de izquierda a derecha y se acorta al girar hacia la cámara. En 1,5 s, etiqueta HUD CABINA: VACÍA con línea guía a la cabina oscura.
- Texto en pantalla: GIRA SOLA
- Voz 0–3 s: "La grúa frente a tu ventana gira sola de noche."

**ZB**
- Cuadro 0: Fondo carbón, de noche. Marco de ventana oscuro en los bordes. Detrás, grúa torre de cerca: torre ~85 % del alto, pluma en diagonal girando. Luz roja en la punta. Viento en líneas oro. Cabina: HUD VACÍA.
- 0–3 s: La pluma barre el cuadro desde el primer cuadro, empujada por las líneas oro. En 'sola' se marca la cabina vacía. En 'nadie' la pluma frena y gira al otro lado.
- Texto en pantalla: NADIE LA ESTÁ MANEJANDO
- Voz 0–3 s: "La grúa frente a tu ventana gira sola de noche. Nadie la maneja."

## P29
**RR**
- Cuadro 0: Fondo carbón. Grúa torre (~80 % del alto) en contrapicado, pluma ya girando. En la unión entre torre y pluma, un candado oro abierto con etiqueta HUD FRENO: SUELTO.
- 0–3 s: El candado oro se abre con un clic y la pluma acelera el giro; las líneas de viento oro la empujan. A los 2 s, la grúa entera gira contra el cielo oscuro.
- Texto en pantalla: SIN FRENO, A PROPÓSITO
- Voz 0–3 s: "A esta grúa le sueltan el freno para que no se caiga."

**JH**
- Cuadro 0: Fondo carbón, de noche. Marco de ventana oscuro en los bordes. Detrás, grúa torre de cerca: torre ~85 % del alto, pluma en diagonal girando. Luz roja en la punta. Viento en líneas oro. Cabina: HUD VACÍA.
- 0–3 s: La pluma barre el cuadro desde el primer cuadro, empujada por las líneas oro. En 'sola' se marca la cabina vacía. En 'nadie' la pluma frena y gira al otro lado.
- Texto en pantalla: NADIE LA ESTÁ MANEJANDO
- Voz 0–3 s: "La grúa frente a tu ventana gira sola de noche. Nadie la maneja."

## P30
**DI**
- Cuadro 0: Fondo carbón. Veleta de techo de metal con volumen, ~45 % del cuadro, al centro, girando con líneas de viento oro. Detrás, en sombra, una silueta alta y recta.
- 0–3 s: La veleta gira y se acomoda. A los 1,8 s la silueta de atrás se ilumina: es una grúa torre (~80 % del alto) que hace el mismo giro, en el mismo sentido.
- Texto en pantalla: LA MISMA VELETA, GIGANTE
- Voz 0–3 s: "La veleta de tu techo gira con el viento. Esta grúa, también."

**WY**
- Cuadro 0: Fondo carbón. Marco de ventana oscuro en los bordes (~15 % del cuadro). Detrás, grúa torre de cerca: la pluma cruza todo el ancho, la grúa ocupa ~75 % del alto, ya girando. Luz roja en la punta. Cabina vacía.
- 0–3 s: La pluma barre de izquierda a derecha frente a la ventana; líneas de viento oro empujan. En 'sola' aparece etiqueta HUD junto a la cabina vacía: SIN OPERADOR.
- Texto en pantalla: GIRA SOLA DE NOCHE
- Voz 0–3 s: "Hay una grúa girando sola frente a tu ventana."

## P31
**RO**
- Cuadro 0: Fondo carbón. Marco de ventana oscuro en los bordes (~15 % del cuadro). Detrás, grúa torre de cerca: la pluma cruza todo el ancho, la grúa ocupa ~75 % del alto, ya girando. Luz roja en la punta. Cabina vacía.
- 0–3 s: La pluma barre de izquierda a derecha frente a la ventana; líneas de viento oro empujan. En 'sola' aparece etiqueta HUD junto a la cabina vacía: SIN OPERADOR.
- Texto en pantalla: GIRA SOLA DE NOCHE
- Voz 0–3 s: "Hay una grúa girando sola frente a tu ventana."

**SK**
- Cuadro 0: Fondo carbón, de noche. Desde una ventana: grúa torre (~75 % del alto), quieta, cabina apagada, lucecita oro en la punta. Cuadro tranquilo en el primer medio segundo.
- 0–3 s: A los 0,5 s la pluma empieza a girar sola; a los 2 s pasa barriendo cerca de la ventana y llena el ancho del cuadro. HUD CABINA: VACÍA con línea guía.
- Texto en pantalla: NADIE ARRIBA
- Voz 0–3 s: "No hay nadie arriba de esta grúa. Y se está moviendo."

## P32
**JW**
- Cuadro 0: Fondo carbón. Veleta de techo de metal con volumen, ~45 % del cuadro, al centro, girando con líneas de viento oro. Detrás, en sombra, una silueta alta y recta.
- 0–3 s: La veleta gira y se acomoda. A los 1,8 s la silueta de atrás se ilumina: es una grúa torre (~80 % del alto) que hace el mismo giro, en el mismo sentido.
- Texto en pantalla: LA MISMA VELETA, GIGANTE
- Voz 0–3 s: "La veleta de tu techo gira con el viento. Esta grúa, también."

**FV**
- Cuadro 0: Fondo carbón. Dos grúas torre lado a lado (~70 % del alto cada una) bajo el mismo viento, marcado con líneas oro. La izquierda ya girando; la derecha quieta, con la pluma de costado al viento.
- 0–3 s: Las líneas de viento pasan; la izquierda gira y queda de punta. La derecha no se mueve y el viento le pega a toda la pluma. A los 2 s, HUD TRABADA.
- Texto en pantalla: LA QUIETA ES EL PROBLEMA
- Voz 0–3 s: "Con viento, la grúa que gira está bien. La quieta, no."

## P33
**QU**
- Cuadro 0: Fondo carbón. Marco de ventana oscuro en los bordes (~15 % del cuadro). Detrás, grúa torre de cerca: la pluma cruza todo el ancho, la grúa ocupa ~75 % del alto, ya girando. Luz roja en la punta. Cabina vacía.
- 0–3 s: La pluma barre de izquierda a derecha frente a la ventana; líneas de viento oro empujan. En 'sola' aparece etiqueta HUD junto a la cabina vacía: SIN OPERADOR.
- Texto en pantalla: GIRA SOLA DE NOCHE
- Voz 0–3 s: "Hay una grúa girando sola frente a tu ventana."

**FW**
- Cuadro 0: Fondo carbón. Dos grúas torre lado a lado (~70 % del alto cada una) bajo el mismo viento, marcado con líneas oro. La izquierda ya girando; la derecha quieta, con la pluma de costado al viento.
- 0–3 s: Las líneas de viento pasan; la izquierda gira y queda de punta. La derecha no se mueve y el viento le pega a toda la pluma. A los 2 s, HUD TRABADA.
- Texto en pantalla: LA QUIETA ES EL PROBLEMA
- Voz 0–3 s: "Con viento, la grúa que gira está bien. La quieta, no."

## P34
**XO**
- Cuadro 0: Fondo carbón. Dos grúas torre, cada una ~70 % del alto. Líneas de viento oro de costado. La izquierda gira con el viento; la derecha está quieta, la pluma vibra. Sobre la quieta, ✗ rojo.
- 0–3 s: La de la izquierda sigue girando suave. A la derecha, el viento choca contra toda la pluma y la hace temblar. En 'preocúpate' la etiqueta HUD sobre ella dice: QUIETA.
- Texto en pantalla: QUIETA CON VIENTO = MALO
- Voz 0–3 s: "Si una grúa no se mueve con viento, preocúpate."

**GV**
- Cuadro 0: Fondo carbón. Grúa torre (~80 % del alto) en contrapicado, pluma ya girando. En la unión entre torre y pluma, un candado oro abierto con etiqueta HUD FRENO: SUELTO.
- 0–3 s: El candado oro se abre con un clic y la pluma acelera el giro; las líneas de viento oro la empujan. A los 2 s, la grúa entera gira contra el cielo oscuro.
- Texto en pantalla: SIN FRENO, A PROPÓSITO
- Voz 0–3 s: "A esta grúa le sueltan el freno para que no se caiga."

## P35
**NA**
- Cuadro 0: Fondo carbón. Parte alta de una grúa torre en contrapicado, ~70 % del cuadro, girando. En el anillo de giro, un candado HUD oro abierto con etiqueta: FRENO SUELTO.
- 0–3 s: La pluma gira sobre la cámara; el candado oro se abre del todo con un clic. En 'a propósito' la etiqueta cambia a: A PROPÓSITO ✓.
- Texto en pantalla: FRENO SUELTO A PROPÓSITO
- Voz 0–3 s: "A esta grúa le soltaron el freno a propósito."

**HM**
- Cuadro 0: Fondo carbón, de noche. Desde una ventana: grúa torre (~75 % del alto), quieta, cabina apagada, lucecita oro en la punta. Cuadro tranquilo en el primer medio segundo.
- 0–3 s: A los 0,5 s la pluma empieza a girar sola; a los 2 s pasa barriendo cerca de la ventana y llena el ancho del cuadro. HUD CABINA: VACÍA con línea guía.
- Texto en pantalla: NADIE ARRIBA
- Voz 0–3 s: "No hay nadie arriba de esta grúa. Y se está moviendo."

## P36
**GJ**
- Cuadro 0: Fondo carbón, de noche. Desde una ventana: grúa torre (~75 % del alto), quieta, cabina apagada, lucecita oro en la punta. Cuadro tranquilo en el primer medio segundo.
- 0–3 s: A los 0,5 s la pluma empieza a girar sola; a los 2 s pasa barriendo cerca de la ventana y llena el ancho del cuadro. HUD CABINA: VACÍA con línea guía.
- Texto en pantalla: NADIE ARRIBA
- Voz 0–3 s: "No hay nadie arriba de esta grúa. Y se está moviendo."

**CP**
- Cuadro 0: Fondo carbón, de noche. Marco de ventana oscuro en los bordes. Detrás, grúa torre de cerca: torre ~85 % del alto, pluma en diagonal girando. Luz roja en la punta. Viento en líneas oro. Cabina: HUD VACÍA.
- 0–3 s: La pluma barre el cuadro desde el primer cuadro, empujada por las líneas oro. En 'sola' se marca la cabina vacía. En 'nadie' la pluma frena y gira al otro lado.
- Texto en pantalla: NADIE LA ESTÁ MANEJANDO
- Voz 0–3 s: "La grúa frente a tu ventana gira sola de noche. Nadie la maneja."

## P37
**WD**
- Cuadro 0: Fondo carbón. Veleta de techo de metal con volumen, ~45 % del cuadro, al centro, girando con líneas de viento oro. Detrás, en sombra, una silueta alta y recta.
- 0–3 s: La veleta gira y se acomoda. A los 1,8 s la silueta de atrás se ilumina: es una grúa torre (~80 % del alto) que hace el mismo giro, en el mismo sentido.
- Texto en pantalla: LA MISMA VELETA, GIGANTE
- Voz 0–3 s: "La veleta de tu techo gira con el viento. Esta grúa, también."

**LK**
- Cuadro 0: Fondo carbón, de noche. Marco de una ventana en primer plano, a los bordes. Afuera, una grúa torre (~85 % del alto) con la pluma ya girando en diagonal por el cuadro; cabina apagada; lucecita oro en la punta.
- 0–3 s: La pluma barre de izquierda a derecha y se acorta al girar hacia la cámara. En 1,5 s, etiqueta HUD CABINA: VACÍA con línea guía a la cabina oscura.
- Texto en pantalla: GIRA SOLA
- Voz 0–3 s: "La grúa frente a tu ventana gira sola de noche."

## P38
**OV**
- Cuadro 0: Fondo carbón. Parte alta de una grúa torre en contrapicado, ~70 % del cuadro, girando. En el anillo de giro, un candado HUD oro abierto con etiqueta: FRENO SUELTO.
- 0–3 s: La pluma gira sobre la cámara; el candado oro se abre del todo con un clic. En 'a propósito' la etiqueta cambia a: A PROPÓSITO ✓.
- Texto en pantalla: FRENO SUELTO A PROPÓSITO
- Voz 0–3 s: "A esta grúa le soltaron el freno a propósito."

**YT**
- Cuadro 0: Fondo carbón. Grúa torre (~80 % del alto) en contrapicado, pluma ya girando. En la unión entre torre y pluma, un candado oro abierto con etiqueta HUD FRENO: SUELTO.
- 0–3 s: El candado oro se abre con un clic y la pluma acelera el giro; las líneas de viento oro la empujan. A los 2 s, la grúa entera gira contra el cielo oscuro.
- Texto en pantalla: SIN FRENO, A PROPÓSITO
- Voz 0–3 s: "A esta grúa le sueltan el freno para que no se caiga."

## P39
**WA**
- Cuadro 0: Fondo carbón. Dos grúas torre, cada una ~70 % del alto. Líneas de viento oro de costado. La izquierda gira con el viento; la derecha está quieta, la pluma vibra. Sobre la quieta, ✗ rojo.
- 0–3 s: La de la izquierda sigue girando suave. A la derecha, el viento choca contra toda la pluma y la hace temblar. En 'preocúpate' la etiqueta HUD sobre ella dice: QUIETA.
- Texto en pantalla: QUIETA CON VIENTO = MALO
- Voz 0–3 s: "Si una grúa no se mueve con viento, preocúpate."

**VS**
- Cuadro 0: Fondo carbón, de noche. Marco de una ventana en primer plano, a los bordes. Afuera, una grúa torre (~85 % del alto) con la pluma ya girando en diagonal por el cuadro; cabina apagada; lucecita oro en la punta.
- 0–3 s: La pluma barre de izquierda a derecha y se acorta al girar hacia la cámara. En 1,5 s, etiqueta HUD CABINA: VACÍA con línea guía a la cabina oscura.
- Texto en pantalla: GIRA SOLA
- Voz 0–3 s: "La grúa frente a tu ventana gira sola de noche."

## P40
**WF**
- Cuadro 0: Fondo carbón. Parte alta de una grúa torre en contrapicado, ~70 % del cuadro, girando. En el anillo de giro, un candado HUD oro abierto con etiqueta: FRENO SUELTO.
- 0–3 s: La pluma gira sobre la cámara; el candado oro se abre del todo con un clic. En 'a propósito' la etiqueta cambia a: A PROPÓSITO ✓.
- Texto en pantalla: FRENO SUELTO A PROPÓSITO
- Voz 0–3 s: "A esta grúa le soltaron el freno a propósito."

**VA**
- Cuadro 0: Fondo carbón, de noche. Marco de una ventana en primer plano, a los bordes. Afuera, una grúa torre (~85 % del alto) con la pluma ya girando en diagonal por el cuadro; cabina apagada; lucecita oro en la punta.
- 0–3 s: La pluma barre de izquierda a derecha y se acorta al girar hacia la cámara. En 1,5 s, etiqueta HUD CABINA: VACÍA con línea guía a la cabina oscura.
- Texto en pantalla: GIRA SOLA
- Voz 0–3 s: "La grúa frente a tu ventana gira sola de noche."

## P41
**ZL**
- Cuadro 0: Fondo carbón. Veleta de techo de metal con volumen, ~45 % del cuadro, al centro, girando con líneas de viento oro. Detrás, en sombra, una silueta alta y recta.
- 0–3 s: La veleta gira y se acomoda. A los 1,8 s la silueta de atrás se ilumina: es una grúa torre (~80 % del alto) que hace el mismo giro, en el mismo sentido.
- Texto en pantalla: LA MISMA VELETA, GIGANTE
- Voz 0–3 s: "La veleta de tu techo gira con el viento. Esta grúa, también."

**KA**
- Cuadro 0: Fondo carbón, de noche. Grúa torre de cerca, ~85 % del alto, pluma meciéndose con el viento oro. Dos botones HUD grandes al pie de la torre: FRENAR y SOLTAR, con un cursor entre los dos.
- 0–3 s: El viento oro empuja la pluma desde el primer cuadro y la luz roja de la punta se mece. En 'frenas' se ilumina FRENAR; en 'sueltas', SOLTAR; '?' sobre la cabina vacía.
- Texto en pantalla: ¿LA FRENAS O LA SUELTAS?
- Voz 0–3 s: "Te vas a casa y viene viento. ¿Frenas esta grúa o la sueltas?"

## P42
**AE**
- Cuadro 0: Fondo carbón. Dos grúas torre lado a lado (~70 % del alto cada una) bajo el mismo viento, marcado con líneas oro. La izquierda ya girando; la derecha quieta, con la pluma de costado al viento.
- 0–3 s: Las líneas de viento pasan; la izquierda gira y queda de punta. La derecha no se mueve y el viento le pega a toda la pluma. A los 2 s, HUD TRABADA.
- Texto en pantalla: LA QUIETA ES EL PROBLEMA
- Voz 0–3 s: "Con viento, la grúa que gira está bien. La quieta, no."

**AV**
- Cuadro 0: Fondo carbón, de noche. Grúa torre de cerca, ~85 % del alto, pluma meciéndose con el viento oro. Dos botones HUD grandes al pie de la torre: FRENAR y SOLTAR, con un cursor entre los dos.
- 0–3 s: El viento oro empuja la pluma desde el primer cuadro y la luz roja de la punta se mece. En 'frenas' se ilumina FRENAR; en 'sueltas', SOLTAR; '?' sobre la cabina vacía.
- Texto en pantalla: ¿LA FRENAS O LA SUELTAS?
- Voz 0–3 s: "Te vas a casa y viene viento. ¿Frenas esta grúa o la sueltas?"

## P43
**EI**
- Cuadro 0: Fondo carbón. Dos grúas torre lado a lado (~70 % del alto cada una) bajo el mismo viento, marcado con líneas oro. La izquierda ya girando; la derecha quieta, con la pluma de costado al viento.
- 0–3 s: Las líneas de viento pasan; la izquierda gira y queda de punta. La derecha no se mueve y el viento le pega a toda la pluma. A los 2 s, HUD TRABADA.
- Texto en pantalla: LA QUIETA ES EL PROBLEMA
- Voz 0–3 s: "Con viento, la grúa que gira está bien. La quieta, no."

**LC**
- Cuadro 0: Fondo carbón, de noche. Grúa torre de cerca, ~85 % del alto, la pluma girando sola. Luz roja en la punta, líneas de viento oro. Abajo, el freno de giro abierto con etiqueta HUD: FRENO SUELTO.
- 0–3 s: La pluma barre el cuadro empujada por el viento. En 'no girara' se congela, el freno se cierra y la pluma se pone roja y se curva; vuelve a girar en 'caer'.
- Texto en pantalla: QUIETA, SE PUEDE CAER
- Voz 0–3 s: "Esta grúa gira sola de noche. Si no girara, se podría caer."

## P44
**BB**
- Cuadro 0: Fondo carbón. Marco de ventana oscuro en los bordes (~15 % del cuadro). Detrás, grúa torre de cerca: la pluma cruza todo el ancho, la grúa ocupa ~75 % del alto, ya girando. Luz roja en la punta. Cabina vacía.
- 0–3 s: La pluma barre de izquierda a derecha frente a la ventana; líneas de viento oro empujan. En 'sola' aparece etiqueta HUD junto a la cabina vacía: SIN OPERADOR.
- Texto en pantalla: GIRA SOLA DE NOCHE
- Voz 0–3 s: "Hay una grúa girando sola frente a tu ventana."

**KM**
- Cuadro 0: Fondo carbón, de noche. Marco de una ventana en primer plano, a los bordes. Afuera, una grúa torre (~85 % del alto) con la pluma ya girando en diagonal por el cuadro; cabina apagada; lucecita oro en la punta.
- 0–3 s: La pluma barre de izquierda a derecha y se acorta al girar hacia la cámara. En 1,5 s, etiqueta HUD CABINA: VACÍA con línea guía a la cabina oscura.
- Texto en pantalla: GIRA SOLA
- Voz 0–3 s: "La grúa frente a tu ventana gira sola de noche."

## P45
**MW**
- Cuadro 0: Fondo carbón. Dos grúas torre lado a lado (~70 % del alto cada una) bajo el mismo viento, marcado con líneas oro. La izquierda ya girando; la derecha quieta, con la pluma de costado al viento.
- 0–3 s: Las líneas de viento pasan; la izquierda gira y queda de punta. La derecha no se mueve y el viento le pega a toda la pluma. A los 2 s, HUD TRABADA.
- Texto en pantalla: LA QUIETA ES EL PROBLEMA
- Voz 0–3 s: "Con viento, la grúa que gira está bien. La quieta, no."

**PV**
- Cuadro 0: Fondo carbón. Veleta de metal de un techo, ~55 % del cuadro, con volumen: flecha y cola, girando con líneas de viento oro. Etiqueta HUD: VELETA.
- 0–3 s: La veleta gira con el viento. En 'grúa' corte: detrás crece una grúa torre de noche, ~85 % del alto, que gira igual que la veleta, al mismo tiempo. Luz roja en la punta.
- Texto en pantalla: ESTO TAMBIÉN ES UNA VELETA
- Voz 0–3 s: "Esto es una veleta. Y esto también: la grúa de tu barrio."

## P46
**QP**
- Cuadro 0: Fondo carbón. Dos grúas torre, cada una ~70 % del alto. Líneas de viento oro de costado. La izquierda gira con el viento; la derecha está quieta, la pluma vibra. Sobre la quieta, ✗ rojo.
- 0–3 s: La de la izquierda sigue girando suave. A la derecha, el viento choca contra toda la pluma y la hace temblar. En 'preocúpate' la etiqueta HUD sobre ella dice: QUIETA.
- Texto en pantalla: QUIETA CON VIENTO = MALO
- Voz 0–3 s: "Si una grúa no se mueve con viento, preocúpate."

**DR**
- Cuadro 0: Fondo carbón, de noche. Grúa torre de cerca, ~85 % del alto, pluma meciéndose con el viento oro. Dos botones HUD grandes al pie de la torre: FRENAR y SOLTAR, con un cursor entre los dos.
- 0–3 s: El viento oro empuja la pluma desde el primer cuadro y la luz roja de la punta se mece. En 'frenas' se ilumina FRENAR; en 'sueltas', SOLTAR; '?' sobre la cabina vacía.
- Texto en pantalla: ¿LA FRENAS O LA SUELTAS?
- Voz 0–3 s: "Te vas a casa y viene viento. ¿Frenas esta grúa o la sueltas?"

## P47
**TK**
- Cuadro 0: Fondo carbón, de noche. Desde una ventana: grúa torre (~75 % del alto), quieta, cabina apagada, lucecita oro en la punta. Cuadro tranquilo en el primer medio segundo.
- 0–3 s: A los 0,5 s la pluma empieza a girar sola; a los 2 s pasa barriendo cerca de la ventana y llena el ancho del cuadro. HUD CABINA: VACÍA con línea guía.
- Texto en pantalla: NADIE ARRIBA
- Voz 0–3 s: "No hay nadie arriba de esta grúa. Y se está moviendo."

**AD**
- Cuadro 0: Fondo carbón. Veleta de metal de un techo, ~55 % del cuadro, con volumen: flecha y cola, girando con líneas de viento oro. Etiqueta HUD: VELETA.
- 0–3 s: La veleta gira con el viento. En 'grúa' corte: detrás crece una grúa torre de noche, ~85 % del alto, que gira igual que la veleta, al mismo tiempo. Luz roja en la punta.
- Texto en pantalla: ESTO TAMBIÉN ES UNA VELETA
- Voz 0–3 s: "Esto es una veleta. Y esto también: la grúa de tu barrio."

## P48
**SC**
- Cuadro 0: Fondo carbón. Marco de ventana oscuro en los bordes (~15 % del cuadro). Detrás, grúa torre de cerca: la pluma cruza todo el ancho, la grúa ocupa ~75 % del alto, ya girando. Luz roja en la punta. Cabina vacía.
- 0–3 s: La pluma barre de izquierda a derecha frente a la ventana; líneas de viento oro empujan. En 'sola' aparece etiqueta HUD junto a la cabina vacía: SIN OPERADOR.
- Texto en pantalla: GIRA SOLA DE NOCHE
- Voz 0–3 s: "Hay una grúa girando sola frente a tu ventana."

**QA**
- Cuadro 0: Fondo carbón, de noche. Grúa torre de cerca, ~85 % del alto, la pluma girando sola. Luz roja en la punta, líneas de viento oro. Abajo, el freno de giro abierto con etiqueta HUD: FRENO SUELTO.
- 0–3 s: La pluma barre el cuadro empujada por el viento. En 'no girara' se congela, el freno se cierra y la pluma se pone roja y se curva; vuelve a girar en 'caer'.
- Texto en pantalla: QUIETA, SE PUEDE CAER
- Voz 0–3 s: "Esta grúa gira sola de noche. Si no girara, se podría caer."

## P49
**JZ**
- Cuadro 0: Fondo carbón, de noche. Grúa torre de cerca, ~85 % del alto, la pluma girando sola. Luz roja en la punta, líneas de viento oro. Abajo, el freno de giro abierto con etiqueta HUD: FRENO SUELTO.
- 0–3 s: La pluma barre el cuadro empujada por el viento. En 'no girara' se congela, el freno se cierra y la pluma se pone roja y se curva; vuelve a girar en 'caer'.
- Texto en pantalla: QUIETA, SE PUEDE CAER
- Voz 0–3 s: "Esta grúa gira sola de noche. Si no girara, se podría caer."

**UM**
- Cuadro 0: Fondo carbón, de noche. Marco de ventana oscuro en los bordes. Detrás, grúa torre de cerca: torre ~85 % del alto, pluma en diagonal girando. Luz roja en la punta. Viento en líneas oro. Cabina: HUD VACÍA.
- 0–3 s: La pluma barre el cuadro desde el primer cuadro, empujada por las líneas oro. En 'sola' se marca la cabina vacía. En 'nadie' la pluma frena y gira al otro lado.
- Texto en pantalla: NADIE LA ESTÁ MANEJANDO
- Voz 0–3 s: "La grúa frente a tu ventana gira sola de noche. Nadie la maneja."

## P50
**ZP**
- Cuadro 0: Fondo carbón, de noche. Marco de una ventana en primer plano, a los bordes. Afuera, una grúa torre (~85 % del alto) con la pluma ya girando en diagonal por el cuadro; cabina apagada; lucecita oro en la punta.
- 0–3 s: La pluma barre de izquierda a derecha y se acorta al girar hacia la cámara. En 1,5 s, etiqueta HUD CABINA: VACÍA con línea guía a la cabina oscura.
- Texto en pantalla: GIRA SOLA
- Voz 0–3 s: "La grúa frente a tu ventana gira sola de noche."

**ZI**
- Cuadro 0: Fondo carbón, de noche. Grúa torre de cerca, ~85 % del alto, pluma meciéndose con el viento oro. Dos botones HUD grandes al pie de la torre: FRENAR y SOLTAR, con un cursor entre los dos.
- 0–3 s: El viento oro empuja la pluma desde el primer cuadro y la luz roja de la punta se mece. En 'frenas' se ilumina FRENAR; en 'sueltas', SOLTAR; '?' sobre la cabina vacía.
- Texto en pantalla: ¿LA FRENAS O LA SUELTAS?
- Voz 0–3 s: "Te vas a casa y viene viento. ¿Frenas esta grúa o la sueltas?"

## P51
**DT**
- Cuadro 0: Fondo carbón. Dos grúas torre lado a lado (~70 % del alto cada una) bajo el mismo viento, marcado con líneas oro. La izquierda ya girando; la derecha quieta, con la pluma de costado al viento.
- 0–3 s: Las líneas de viento pasan; la izquierda gira y queda de punta. La derecha no se mueve y el viento le pega a toda la pluma. A los 2 s, HUD TRABADA.
- Texto en pantalla: LA QUIETA ES EL PROBLEMA
- Voz 0–3 s: "Con viento, la grúa que gira está bien. La quieta, no."

**QM**
- Cuadro 0: Fondo carbón, de noche. Marco de ventana oscuro en los bordes. Detrás, grúa torre de cerca: torre ~85 % del alto, pluma en diagonal girando. Luz roja en la punta. Viento en líneas oro. Cabina: HUD VACÍA.
- 0–3 s: La pluma barre el cuadro desde el primer cuadro, empujada por las líneas oro. En 'sola' se marca la cabina vacía. En 'nadie' la pluma frena y gira al otro lado.
- Texto en pantalla: NADIE LA ESTÁ MANEJANDO
- Voz 0–3 s: "La grúa frente a tu ventana gira sola de noche. Nadie la maneja."

## P52
**LX**
- Cuadro 0: Fondo carbón, de noche. Marco de una ventana en primer plano, a los bordes. Afuera, una grúa torre (~85 % del alto) con la pluma ya girando en diagonal por el cuadro; cabina apagada; lucecita oro en la punta.
- 0–3 s: La pluma barre de izquierda a derecha y se acorta al girar hacia la cámara. En 1,5 s, etiqueta HUD CABINA: VACÍA con línea guía a la cabina oscura.
- Texto en pantalla: GIRA SOLA
- Voz 0–3 s: "La grúa frente a tu ventana gira sola de noche."

**AR**
- Cuadro 0: Fondo carbón, de noche. Grúa torre de cerca, ~85 % del alto, la pluma girando sola. Luz roja en la punta, líneas de viento oro. Abajo, el freno de giro abierto con etiqueta HUD: FRENO SUELTO.
- 0–3 s: La pluma barre el cuadro empujada por el viento. En 'no girara' se congela, el freno se cierra y la pluma se pone roja y se curva; vuelve a girar en 'caer'.
- Texto en pantalla: QUIETA, SE PUEDE CAER
- Voz 0–3 s: "Esta grúa gira sola de noche. Si no girara, se podría caer."

## P53
**GU**
- Cuadro 0: Fondo carbón, de noche. Grúa torre de cerca, ~85 % del alto, pluma meciéndose con el viento oro. Dos botones HUD grandes al pie de la torre: FRENAR y SOLTAR, con un cursor entre los dos.
- 0–3 s: El viento oro empuja la pluma desde el primer cuadro y la luz roja de la punta se mece. En 'frenas' se ilumina FRENAR; en 'sueltas', SOLTAR; '?' sobre la cabina vacía.
- Texto en pantalla: ¿LA FRENAS O LA SUELTAS?
- Voz 0–3 s: "Te vas a casa y viene viento. ¿Frenas esta grúa o la sueltas?"

**KK**
- Cuadro 0: Fondo carbón. Veleta de metal de un techo, ~55 % del cuadro, con volumen: flecha y cola, girando con líneas de viento oro. Etiqueta HUD: VELETA.
- 0–3 s: La veleta gira con el viento. En 'grúa' corte: detrás crece una grúa torre de noche, ~85 % del alto, que gira igual que la veleta, al mismo tiempo. Luz roja en la punta.
- Texto en pantalla: ESTO TAMBIÉN ES UNA VELETA
- Voz 0–3 s: "Esto es una veleta. Y esto también: la grúa de tu barrio."

## P54
**AX**
- Cuadro 0: Fondo carbón, de noche. Desde una ventana: grúa torre (~75 % del alto), quieta, cabina apagada, lucecita oro en la punta. Cuadro tranquilo en el primer medio segundo.
- 0–3 s: A los 0,5 s la pluma empieza a girar sola; a los 2 s pasa barriendo cerca de la ventana y llena el ancho del cuadro. HUD CABINA: VACÍA con línea guía.
- Texto en pantalla: NADIE ARRIBA
- Voz 0–3 s: "No hay nadie arriba de esta grúa. Y se está moviendo."

**YL**
- Cuadro 0: Fondo carbón, de noche. Grúa torre de cerca, ~85 % del alto, pluma meciéndose con el viento oro. Dos botones HUD grandes al pie de la torre: FRENAR y SOLTAR, con un cursor entre los dos.
- 0–3 s: El viento oro empuja la pluma desde el primer cuadro y la luz roja de la punta se mece. En 'frenas' se ilumina FRENAR; en 'sueltas', SOLTAR; '?' sobre la cabina vacía.
- Texto en pantalla: ¿LA FRENAS O LA SUELTAS?
- Voz 0–3 s: "Te vas a casa y viene viento. ¿Frenas esta grúa o la sueltas?"

## P55
**SR**
- Cuadro 0: Fondo carbón. Dos grúas torre, cada una ~70 % del alto. Líneas de viento oro de costado. La izquierda gira con el viento; la derecha está quieta, la pluma vibra. Sobre la quieta, ✗ rojo.
- 0–3 s: La de la izquierda sigue girando suave. A la derecha, el viento choca contra toda la pluma y la hace temblar. En 'preocúpate' la etiqueta HUD sobre ella dice: QUIETA.
- Texto en pantalla: QUIETA CON VIENTO = MALO
- Voz 0–3 s: "Si una grúa no se mueve con viento, preocúpate."

**DM**
- Cuadro 0: Fondo carbón, de noche. Grúa torre de cerca, ~85 % del alto, la pluma girando sola. Luz roja en la punta, líneas de viento oro. Abajo, el freno de giro abierto con etiqueta HUD: FRENO SUELTO.
- 0–3 s: La pluma barre el cuadro empujada por el viento. En 'no girara' se congela, el freno se cierra y la pluma se pone roja y se curva; vuelve a girar en 'caer'.
- Texto en pantalla: QUIETA, SE PUEDE CAER
- Voz 0–3 s: "Esta grúa gira sola de noche. Si no girara, se podría caer."

## P56
**UB**
- Cuadro 0: Fondo carbón. Veleta de techo de metal con volumen, ~45 % del cuadro, al centro, girando con líneas de viento oro. Detrás, en sombra, una silueta alta y recta.
- 0–3 s: La veleta gira y se acomoda. A los 1,8 s la silueta de atrás se ilumina: es una grúa torre (~80 % del alto) que hace el mismo giro, en el mismo sentido.
- Texto en pantalla: LA MISMA VELETA, GIGANTE
- Voz 0–3 s: "La veleta de tu techo gira con el viento. Esta grúa, también."

**WK**
- Cuadro 0: Fondo carbón. Parte alta de una grúa torre en contrapicado, ~70 % del cuadro, girando. En el anillo de giro, un candado HUD oro abierto con etiqueta: FRENO SUELTO.
- 0–3 s: La pluma gira sobre la cámara; el candado oro se abre del todo con un clic. En 'a propósito' la etiqueta cambia a: A PROPÓSITO ✓.
- Texto en pantalla: FRENO SUELTO A PROPÓSITO
- Voz 0–3 s: "A esta grúa le soltaron el freno a propósito."

## P57
**OB**
- Cuadro 0: Fondo carbón. Parte alta de una grúa torre en contrapicado, ~70 % del cuadro, girando. En el anillo de giro, un candado HUD oro abierto con etiqueta: FRENO SUELTO.
- 0–3 s: La pluma gira sobre la cámara; el candado oro se abre del todo con un clic. En 'a propósito' la etiqueta cambia a: A PROPÓSITO ✓.
- Texto en pantalla: FRENO SUELTO A PROPÓSITO
- Voz 0–3 s: "A esta grúa le soltaron el freno a propósito."

**XS**
- Cuadro 0: Fondo carbón, de noche. Marco de ventana oscuro en los bordes. Detrás, grúa torre de cerca: torre ~85 % del alto, pluma en diagonal girando. Luz roja en la punta. Viento en líneas oro. Cabina: HUD VACÍA.
- 0–3 s: La pluma barre el cuadro desde el primer cuadro, empujada por las líneas oro. En 'sola' se marca la cabina vacía. En 'nadie' la pluma frena y gira al otro lado.
- Texto en pantalla: NADIE LA ESTÁ MANEJANDO
- Voz 0–3 s: "La grúa frente a tu ventana gira sola de noche. Nadie la maneja."

## P58
**TB**
- Cuadro 0: Fondo carbón. Veleta de metal de un techo, ~55 % del cuadro, con volumen: flecha y cola, girando con líneas de viento oro. Etiqueta HUD: VELETA.
- 0–3 s: La veleta gira con el viento. En 'grúa' corte: detrás crece una grúa torre de noche, ~85 % del alto, que gira igual que la veleta, al mismo tiempo. Luz roja en la punta.
- Texto en pantalla: ESTO TAMBIÉN ES UNA VELETA
- Voz 0–3 s: "Esto es una veleta. Y esto también: la grúa de tu barrio."

**TN**
- Cuadro 0: Fondo carbón, de noche. Marco de ventana oscuro en los bordes. Detrás, grúa torre de cerca: torre ~85 % del alto, pluma en diagonal girando. Luz roja en la punta. Viento en líneas oro. Cabina: HUD VACÍA.
- 0–3 s: La pluma barre el cuadro desde el primer cuadro, empujada por las líneas oro. En 'sola' se marca la cabina vacía. En 'nadie' la pluma frena y gira al otro lado.
- Texto en pantalla: NADIE LA ESTÁ MANEJANDO
- Voz 0–3 s: "La grúa frente a tu ventana gira sola de noche. Nadie la maneja."

## P59
**TI**
- Cuadro 0: Fondo carbón. Parte alta de una grúa torre en contrapicado, ~70 % del cuadro, girando. En el anillo de giro, un candado HUD oro abierto con etiqueta: FRENO SUELTO.
- 0–3 s: La pluma gira sobre la cámara; el candado oro se abre del todo con un clic. En 'a propósito' la etiqueta cambia a: A PROPÓSITO ✓.
- Texto en pantalla: FRENO SUELTO A PROPÓSITO
- Voz 0–3 s: "A esta grúa le soltaron el freno a propósito."

**CT**
- Cuadro 0: Fondo carbón, de noche. Grúa torre de cerca, ~85 % del alto, la pluma girando sola. Luz roja en la punta, líneas de viento oro. Abajo, el freno de giro abierto con etiqueta HUD: FRENO SUELTO.
- 0–3 s: La pluma barre el cuadro empujada por el viento. En 'no girara' se congela, el freno se cierra y la pluma se pone roja y se curva; vuelve a girar en 'caer'.
- Texto en pantalla: QUIETA, SE PUEDE CAER
- Voz 0–3 s: "Esta grúa gira sola de noche. Si no girara, se podría caer."

## P60
**MO**
- Cuadro 0: Fondo carbón. Grúa torre (~80 % del alto) en contrapicado, pluma ya girando. En la unión entre torre y pluma, un candado oro abierto con etiqueta HUD FRENO: SUELTO.
- 0–3 s: El candado oro se abre con un clic y la pluma acelera el giro; las líneas de viento oro la empujan. A los 2 s, la grúa entera gira contra el cielo oscuro.
- Texto en pantalla: SIN FRENO, A PROPÓSITO
- Voz 0–3 s: "A esta grúa le sueltan el freno para que no se caiga."

**RC**
- Cuadro 0: Fondo carbón. Dos grúas torre lado a lado (~70 % del alto cada una) bajo el mismo viento, marcado con líneas oro. La izquierda ya girando; la derecha quieta, con la pluma de costado al viento.
- 0–3 s: Las líneas de viento pasan; la izquierda gira y queda de punta. La derecha no se mueve y el viento le pega a toda la pluma. A los 2 s, HUD TRABADA.
- Texto en pantalla: LA QUIETA ES EL PROBLEMA
- Voz 0–3 s: "Con viento, la grúa que gira está bien. La quieta, no."

## P61
**KQ**
- Cuadro 0: Fondo carbón. Veleta de techo de metal con volumen, ~45 % del cuadro, al centro, girando con líneas de viento oro. Detrás, en sombra, una silueta alta y recta.
- 0–3 s: La veleta gira y se acomoda. A los 1,8 s la silueta de atrás se ilumina: es una grúa torre (~80 % del alto) que hace el mismo giro, en el mismo sentido.
- Texto en pantalla: LA MISMA VELETA, GIGANTE
- Voz 0–3 s: "La veleta de tu techo gira con el viento. Esta grúa, también."

**UX**
- Cuadro 0: Fondo carbón, de noche. Desde una ventana: grúa torre (~75 % del alto), quieta, cabina apagada, lucecita oro en la punta. Cuadro tranquilo en el primer medio segundo.
- 0–3 s: A los 0,5 s la pluma empieza a girar sola; a los 2 s pasa barriendo cerca de la ventana y llena el ancho del cuadro. HUD CABINA: VACÍA con línea guía.
- Texto en pantalla: NADIE ARRIBA
- Voz 0–3 s: "No hay nadie arriba de esta grúa. Y se está moviendo."

## P62
**QV**
- Cuadro 0: Fondo carbón. Parte alta de una grúa torre en contrapicado, ~70 % del cuadro, girando. En el anillo de giro, un candado HUD oro abierto con etiqueta: FRENO SUELTO.
- 0–3 s: La pluma gira sobre la cámara; el candado oro se abre del todo con un clic. En 'a propósito' la etiqueta cambia a: A PROPÓSITO ✓.
- Texto en pantalla: FRENO SUELTO A PROPÓSITO
- Voz 0–3 s: "A esta grúa le soltaron el freno a propósito."

**QX**
- Cuadro 0: Fondo carbón. Veleta de metal de un techo, ~55 % del cuadro, con volumen: flecha y cola, girando con líneas de viento oro. Etiqueta HUD: VELETA.
- 0–3 s: La veleta gira con el viento. En 'grúa' corte: detrás crece una grúa torre de noche, ~85 % del alto, que gira igual que la veleta, al mismo tiempo. Luz roja en la punta.
- Texto en pantalla: ESTO TAMBIÉN ES UNA VELETA
- Voz 0–3 s: "Esto es una veleta. Y esto también: la grúa de tu barrio."

## P63
**JC**
- Cuadro 0: Fondo carbón. Dos grúas torre, cada una ~70 % del alto. Líneas de viento oro de costado. La izquierda gira con el viento; la derecha está quieta, la pluma vibra. Sobre la quieta, ✗ rojo.
- 0–3 s: La de la izquierda sigue girando suave. A la derecha, el viento choca contra toda la pluma y la hace temblar. En 'preocúpate' la etiqueta HUD sobre ella dice: QUIETA.
- Texto en pantalla: QUIETA CON VIENTO = MALO
- Voz 0–3 s: "Si una grúa no se mueve con viento, preocúpate."

**TE**
- Cuadro 0: Fondo carbón. Marco de ventana oscuro en los bordes (~15 % del cuadro). Detrás, grúa torre de cerca: la pluma cruza todo el ancho, la grúa ocupa ~75 % del alto, ya girando. Luz roja en la punta. Cabina vacía.
- 0–3 s: La pluma barre de izquierda a derecha frente a la ventana; líneas de viento oro empujan. En 'sola' aparece etiqueta HUD junto a la cabina vacía: SIN OPERADOR.
- Texto en pantalla: GIRA SOLA DE NOCHE
- Voz 0–3 s: "Hay una grúa girando sola frente a tu ventana."

## P64
**FA**
- Cuadro 0: Fondo carbón. Grúa torre (~80 % del alto) en contrapicado, pluma ya girando. En la unión entre torre y pluma, un candado oro abierto con etiqueta HUD FRENO: SUELTO.
- 0–3 s: El candado oro se abre con un clic y la pluma acelera el giro; las líneas de viento oro la empujan. A los 2 s, la grúa entera gira contra el cielo oscuro.
- Texto en pantalla: SIN FRENO, A PROPÓSITO
- Voz 0–3 s: "A esta grúa le sueltan el freno para que no se caiga."

**NL**
- Cuadro 0: Fondo carbón. Veleta de metal de un techo, ~55 % del cuadro, con volumen: flecha y cola, girando con líneas de viento oro. Etiqueta HUD: VELETA.
- 0–3 s: La veleta gira con el viento. En 'grúa' corte: detrás crece una grúa torre de noche, ~85 % del alto, que gira igual que la veleta, al mismo tiempo. Luz roja en la punta.
- Texto en pantalla: ESTO TAMBIÉN ES UNA VELETA
- Voz 0–3 s: "Esto es una veleta. Y esto también: la grúa de tu barrio."

## P65
**ZK**
- Cuadro 0: Fondo carbón. Veleta de techo de metal con volumen, ~45 % del cuadro, al centro, girando con líneas de viento oro. Detrás, en sombra, una silueta alta y recta.
- 0–3 s: La veleta gira y se acomoda. A los 1,8 s la silueta de atrás se ilumina: es una grúa torre (~80 % del alto) que hace el mismo giro, en el mismo sentido.
- Texto en pantalla: LA MISMA VELETA, GIGANTE
- Voz 0–3 s: "La veleta de tu techo gira con el viento. Esta grúa, también."

**SX**
- Cuadro 0: Fondo carbón, de noche. Marco de ventana oscuro en los bordes. Detrás, grúa torre de cerca: torre ~85 % del alto, pluma en diagonal girando. Luz roja en la punta. Viento en líneas oro. Cabina: HUD VACÍA.
- 0–3 s: La pluma barre el cuadro desde el primer cuadro, empujada por las líneas oro. En 'sola' se marca la cabina vacía. En 'nadie' la pluma frena y gira al otro lado.
- Texto en pantalla: NADIE LA ESTÁ MANEJANDO
- Voz 0–3 s: "La grúa frente a tu ventana gira sola de noche. Nadie la maneja."

## P66
**YS**
- Cuadro 0: Fondo carbón, de noche. Marco de una ventana en primer plano, a los bordes. Afuera, una grúa torre (~85 % del alto) con la pluma ya girando en diagonal por el cuadro; cabina apagada; lucecita oro en la punta.
- 0–3 s: La pluma barre de izquierda a derecha y se acorta al girar hacia la cámara. En 1,5 s, etiqueta HUD CABINA: VACÍA con línea guía a la cabina oscura.
- Texto en pantalla: GIRA SOLA
- Voz 0–3 s: "La grúa frente a tu ventana gira sola de noche."

**ZJ**
- Cuadro 0: Fondo carbón. Veleta de metal de un techo, ~55 % del cuadro, con volumen: flecha y cola, girando con líneas de viento oro. Etiqueta HUD: VELETA.
- 0–3 s: La veleta gira con el viento. En 'grúa' corte: detrás crece una grúa torre de noche, ~85 % del alto, que gira igual que la veleta, al mismo tiempo. Luz roja en la punta.
- Texto en pantalla: ESTO TAMBIÉN ES UNA VELETA
- Voz 0–3 s: "Esto es una veleta. Y esto también: la grúa de tu barrio."
