# Papá Noel y reno — Geeetech A10 Pro (boquilla 0,2 mm)

Dos figuras navideñas sentadas: Papá Noel con un regalo y un reno con gorro y guirnalda de luces. Van a tamaño original (100 %) y se imprimen juntas, en una sola tirada, en línea a lo largo del eje Y.

![Colocación en la cama y apoyo de la primera capa](colocacion_cama_100.png)

## Archivos

- `papa_noel_y_reno_A10Pro_100.gcode`: listo para la tarjeta SD (PrusaSlicer 2.7.2, mismo G-code de inicio y fin que los bloques de miniaturas: cama 60 °C, boquilla 210/205 °C).
- `papa_noel_y_reno_A10Pro_100.3mf`: proyecto de PrusaSlicer con las dos figuras ya colocadas y el perfil incrustado, por si quieres moverlas o cambiar algo y volver a laminar.
- `perfil_A10Pro_boquilla0.2_papa_noel_reno.ini`: perfil completo, importable en PrusaSlicer (Archivo → Importar → Importar configuración).
- `stl_individuales/Papa_Noel.stl` y `stl_individuales/Reno.stl`: mallas originales, sin tocar.
- `vista_figuras.png`: render de los STL originales con los voladizos de más de 45° en rojo.
- `colocacion_cama_100.png`: vista superior de la cama.

![Vistas de las dos figuras](vista_figuras.png)

## Medidas

| | Papá Noel | Reno |
|---|---|---|
| Tamaño en la cama (X × Y × Z) | 47 × 56 × 75 mm | 69 × 85 × 123 mm |
| Malla | 597.000 triángulos, estanca, un solo cuerpo | 796.000 triángulos, estanca, un solo cuerpo |
| Volumen si fuera maciza | 57 cm³ | 180 cm³ |
| Apoyo en la primera capa | 460 mm² en 6 zonas (pies y trasero) | 1.505 mm² en 3 zonas |

## Impresión

| | |
|---|---|
| Tiempo estimado | 34 h 00 min |
| Filamento | 71,7 g de PLA (24,0 m) |
| Capas | 1.022, a 0,12 mm |
| Altura final | 122,6 mm (desde 75 mm solo se imprime el reno) |

## Laminado

El perfil parte de `../placa_heroes_y_goblins_A10Pro/escala_x1.5/bloques/perfil_A10Pro_boquilla0.2_minis_bloques.ini` (ancho de línea de 0,22 mm, 2 perímetros, giroide al 12 %, soportes orgánicos, brim de 3 mm). Cambios:

| Ajuste | Minis | Papá Noel y reno | Motivo |
|---|---|---|---|
| Altura de capa | 0,08 mm | 0,12 mm | Figuras de 75 y 123 mm: compromiso entre detalle y tiempo. A 0,16 mm bajaría a unas 27 h |
| Umbral de soportes | 20° | 30° | Con capa más gruesa se aguantan peor los voladizos. Cubre la papada y la barba, debajo de los brazos, la bola del gorro y la cara inferior de las astas |
| Resolución del G-code | 0,02 mm | 0,05 mm | Las mallas son muy densas: con 0,02 el G-code pesaba 118 MB (por encima del límite de 100 MB de GitHub) y tenía 3,5 millones de movimientos de extrusión; con 0,05 baja a 85 MB y 2,4 millones. Sigue muy por debajo del ancho de línea |

Con resolución de 0,02 la estimación era de 32 h 49 min.

## Colocación en la cama

- Las dos figuras están giradas 90° sobre Z para que el lado estrecho quede en X: la franja ocupada va de X ≈ 76 a 144 mm.
- Van en una sola columna en el sentido de avance de la cama (eje Y): Papá Noel delante (Y ≈ 33–89 mm) y el reno detrás (Y ≈ 101–187 mm), con 12 mm de separación para que no se junten los brims.
- Si la zona buena de tu cama no es la franja central, abre el `.3mf`, selecciona todo (Ctrl+A), arrastra la columna a izquierda o derecha y vuelve a exportar el G-code.

## Notas

- **Es una tirada de 34 h:** si falla una figura se pierden las dos. Si prefieres partirla, abre el `.3mf`, borra una de las figuras y lamina cada una por separado, como en los bloques de miniaturas.
- **Papá Noel apoya poco** (unos 4,6 cm² repartidos en pies y trasero). Limpia la cama con alcohol isopropílico antes de empezar; el brim de 3 mm es lo que lo sujeta.
- Las astas del reno llevan soportes por debajo: retíralos con cuidado, son la parte más fina.
- Los tiempos son la estimación de PrusaSlicer con los límites de máquina del perfil (aceleración de 500 mm/s²); el tiempo real depende del firmware de la impresora.
- El G-code lleva etiquetas de objeto compatibles con el complemento «Cancel Objects» de OctoPrint.
- Si más adelante las quieres más grandes: en esta misma columna caben hasta el 130 %.

## Origen del modelo

STL facilitados por Aday (`b62eabaa-santa_1.stl` y `Object_1.stl`), sin modificar; solo se han renombrado.
