# Pack Spiderman para colorear (bicolor con cambio de filamento) — Geeetech A10 Pro, boquilla 0,6

Seis placas planas tipo "dibujo para colorear": una **base de 1,0 mm** de un color y encima **líneas en relieve de 1,5 mm** (altura total 2,5 mm) de otro color. Como cada placa es una sola pieza, el bicolor se hace **por altura**: se imprime la base, la impresora se para con `M600`, se cambia el filamento y sigue con las líneas, con la cama caliente todo el rato.

![Distribución de las dos camas](vista_camas.png)

## Archivos

| Archivo | Qué es |
|---|---|
| `spiderman_cama1_A10Pro_06_M600.gcode` | Cama 1: Spidey sentado, máscara grande, Spidey sonriente. ~1 h 50 min, 24 g |
| `spiderman_cama2_A10Pro_06_M600.gcode` | Cama 2: cara con máscara, Spidey saltando, Spidey con cuerpo. ~1 h 40 min, 21 g |
| `cama1_tres_piezas.3mf`, `cama2_tres_piezas.3mf` | Las mismas camas con el perfil incrustado, para abrir en PrusaSlicer y revisar |
| `perfil_A10Pro_boquilla0.6_spiderman_M600.ini` | Perfil usado (incluye el `M600` automático en la capa 5) |
| `stl/*.stl` | Las seis piezas extraídas del 3MF original (Bambu Studio, P1S), sin cambios de escala |
| `original_set_bambu.3mf` | El proyecto original tal cual venía en el zip |

Tiempos y gramos son la estimación de PrusaSlicer.

## Dónde está el cambio de color

- Capa 0,25 mm (primera capa también 0,25). Base = capas 1–4 (0 → 1,0 mm). Líneas = capas 5–10 (1,0 → 2,5 mm).
- El `M600` va justo al empezar la capa 5 (Z 1,25 mm de pieza). Llega aproximadamente **a los 60–70 min** de empezar cada cama.
- En el original el diseñador usó base amarilla y líneas azules; cualquier par con contraste vale (p. ej. blanco + negro/rojo/azul).

## Qué hace el `M600` y qué tienes que hacer tú

`M600 X5 Y220 Z20 U30 L0`:
1. Sube la boquilla 20 mm, la aparca a la izquierda y **saca la cama al frente**.
2. Retrae solo 30 mm (saca la punta del filamento del hotend).
3. **No hace carga rápida** (`L0`), porque la carga rápida con el extrusor se atascó. La cama sigue a 60 °C; si la boquilla se enfría por inactividad, Marlin la recalienta al pulsar.

En la impresora:
1. Cuando pite / salga "Cambia filamento": abre la palanca del extrusor y saca el filamento a mano.
2. Mete el nuevo **despacio, a mano**, empujando por el tubo hasta que salga plástico del nuevo color por la boquilla. Cierra la palanca.
3. Pulsa el mando de la pantalla. Marlin purga un poco; si aún sale mezcla, elige "Purgar más"; si sale limpio, "Continuar".
4. Quita el hilillo de purga de la boquilla antes de que vuelva a la pieza.

## Comprobaciones antes de imprimir (no se han podido hacer desde aquí)

- **Que el firmware tenga `M600` activado** (ADVANCED_PAUSE_FEATURE). Con `tools/gcode.py` manda `M603`: si responde `ok` está; si responde `echo:Unknown command: "M603"` **no está**, y el `M600` se ignoraría y la impresora seguiría con el mismo color. En ese caso no lances estos G-code: hay que cambiar el `M600` por una pausa que entienda el firmware o partir el G-code en dos.
- Que el host (`tools/lanza.sh` / `gcode.py`) aguante la espera: durante la pausa Marlin manda `busy: paused for user`; el servicio no debe cortar por timeout.
- **z_offset = 0,76 mm** en el perfil, el valor medido para la boquilla de 0,6 (folio a Z 0,86). Si en el miniintel ya existe el perfil 0,6 definitivo con otro valor, usa ese y relamina. La línea de purga del inicio también suma el `z_offset`.
- Laminado con PrusaSlicer **2.7.2** (el del contenedor en la nube); el habitual es el 2.9.2 del miniintel. El G-code es Marlin normal, no cambia nada para la impresora; para relaminar en 2.9.2 basta con abrir el 3MF.

## Perfil (resumen)

Deeple Rapid PLA+: boquilla 220 °C primera capa / 215 °C resto, cama 60 °C. Ancho de línea 0,65 mm, Arachne (las líneas del dibujo miden 0,6–1,0 mm, así que salen con 1–2 cordones), 2 perímetros, relleno 100 % (son placas de 1 mm), superior monotónico, sin brim, falda a 4 mm, compensación pata de elefante 0,15 mm. Final: sube la boquilla 10 mm y saca la cama al frente.

Con boquilla de 0,2 también se puede (más detalle, pero unas 3–4 veces más lento); habría que relaminar con capa de 0,1 mm y mover el `M600` a la capa 11.
