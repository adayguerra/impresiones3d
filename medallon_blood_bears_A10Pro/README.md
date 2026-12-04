# Medallón Blood Bears — Geeetech A10 Pro (boquilla 0,2 mm)

Medallón colgante de 50 mm con oso, maza, espada y el texto «BLOOD BEARS» en relieve. Trasera plana, se imprime boca arriba y sin soportes.

![Vista frontal y en ángulo del STL](medallon_blood_bears_50mm.png)

## Archivos

- `medallon_blood_bears_50mm.stl`: la pieza, ya a tamaño final (no hay que escalar).
- `perfil_A10Pro_boquilla0.2_medallon.ini`: perfil de PrusaSlicer para esta pieza (Archivo → Importar → Importar configuración).
- `medallon_blood_bears_50mm.png`: render del propio STL.

No hay G-code: la pieza no se ha laminado todavía. Abre el STL en PrusaSlicer, importa el perfil y exporta.

## Medidas

| | |
|---|---|
| Diámetro | 50,0 mm (56,4 mm con la anilla) |
| Grosor total | 8,8 mm |
| Base (cama → fondo) | 2,4 mm |
| Borde sobre el fondo | 1,2 mm |
| Letras sobre el fondo | 1,5 mm |
| Hocico del oso sobre el fondo | 6,4 mm |
| Agujero de la anilla | 4,2 mm (4 mm + holgura), pared de 2,4 mm |
| Malla | 500.000 triángulos, estanca, un solo cuerpo |
| Volumen | 7,5 cm³ (unos 9 g de PLA si fuera maciza) |

## Laminado

El perfil parte de `perfil_A10Pro_boquilla0.2_minis_bloques.ini` (mismo G-code de inicio y fin, cama 60 °C, boquilla 210/205 °C, capa 0,08 mm, línea 0,22 mm). Cambios:

| Ajuste | Minis | Medallón | Motivo |
|---|---|---|---|
| Soportes | orgánicos | no | No hay voladizos: todo el relieve sube desde el fondo |
| Perímetros | 2 | 3 | Borde y anilla más rígidos |
| Capas superiores | 7 (0,5 mm) | 10 (0,8 mm) | Todo el relieve es cara vista; evita que se marque el relleno |
| Relleno | 12 % | 15 % | |
| Borde (brim) | 3 mm | no | Apoya 19 cm² de disco plano; súbelo a 3 mm si no agarra |
| Compensación pata de elefante | 0,1 mm | 0 | La pieza ya lleva un chaflán de 0,4 mm a 45° en todo el canto inferior |

Colocación: centrada en X = 110 mm, sobre la franja de la cama en el sentido de avance (eje Y), como en los bloques de miniaturas.

## Qué esperar con boquilla de 0,2

- Trazos de las letras: unos 0,8 mm (3–4 líneas). Entre letras que se tocan hay una ranura de 0,4 mm para que no se fundan.
- Los huecos pequeños de la A y la R miden 0,2–0,3 mm y es probable que se cierren.
- El pelo y los dientes dependen sobre todo de la altura de capa; a 0,08 mm se ven.
- Si quieres las letras más limpias, escala al 120 % en el laminador (60 mm).

## Origen del modelo

Reconstrucción a partir de un vídeo girando el modelo original y tres capturas en color; no es la malla original.

- La profundidad del relieve está medida por paralaje entre 145 fotogramas (margen de ±15 %) y calibrada con la altura de las letras en una captura rasante.
- El detalle fino (pelo, dientes) sale de las sombras de la vista frontal.
- Letras, espada (hoja, guarda, empuñadura y pomo), borde y anilla están modelados geométricamente sobre los contornos del original.
- La altura del borde es estimada.
