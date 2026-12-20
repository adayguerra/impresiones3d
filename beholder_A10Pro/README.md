# Beholder — Geeetech A10 Pro (boquilla 0,2 mm)

Figura de beholder en dos piezas (cuerpo con los ojos y peana redonda con espiga), impresas juntas en una sola tirada, tal cual vienen orientadas en el STL.

> El STL y el G-code **no están en el repo** hasta confirmar la licencia del modelo (el repo es público). Solo van el perfil y estas notas.

![Puntos de extrusión del G-code: modelo en gris, soportes en rojo](vista_soportes.png)

## Medidas

| | Cuerpo | Peana |
|---|---|---|
| Tamaño (X × Y × Z) | 54 × 46 × 48 mm | 49 × 49 × 35 mm |
| Volumen si fuera maciza | 33,0 cm³ | 7,5 cm³ |

Malla estanca, 600.000 triángulos. Solo ~4 % de la superficie tiene voladizos de más de 45°: la parte de abajo de la esfera del cuerpo, que queda tapada por la peana.

## Impresión (PrusaSlicer 2.7.2)

| | Capa 0,08 (elegida) | Capa 0,12 |
|---|---|---|
| Tiempo estimado | 14 h 31 min | 10 h 45 min |
| Filamento | 19,8 g | 21,1 g |

- Material: Deeple Rapid PLA+ (200–230 °C). Boquilla 215 °C (220 °C la primera capa), cama 65 °C, como el dragón del 19-dic.
- 3 perímetros de 0,22 mm, giroide al 15 %, soportes orgánicos (umbral 30°, distancia de contacto 0,12 mm), brim de 3 mm.
- Inicio con `M420 S1` tras `G28` (malla guardada en EEPROM). Al acabar sube la boquilla y saca la cama al frente.
- Primera capa de 0,12 mm aunque el resto vaya a 0,08.

Perfil: `perfil_A10Pro_boquilla0.2_beholder.ini` (parte del de minis en bloques).

## Consejos

- Los soportes rodean la mitad inferior de la esfera: quitarlos con calma, empezando por las ramas exteriores.
- Los tallos de los ojos son finos; si salen con hilos, bajar a 210 °C.
