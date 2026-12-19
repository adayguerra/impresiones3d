# Bolas navideñas para colorear — Geeetech A10 Pro (boquilla 0,6 mm)

Ocho bolas de Navidad planas (Papá Noel, renos, muñeco de nieve, osito, galleta…) con el dibujo en relieve para pintar después. Van a tamaño original (100 %) en dos camas: 6 bolas en la primera y 2 en la segunda.

![Cama 1](cama1_vista_superior.png)

## Archivos

- `bolas_navidad_cama1_6uds_A10Pro_0.6mm.gcode`: cama 1 (bolas 1 a 6), lista para imprimir.
- `bolas_navidad_cama2_2uds_A10Pro_0.6mm.gcode`: cama 2 (bolas 7 y 8).
- `*.3mf`: proyectos de PrusaSlicer con las piezas ya colocadas y el perfil incrustado.
- `perfil_A10Pro_boquilla0.6_bolas.ini`: perfil completo (Archivo → Importar → Importar configuración).
- `stl_originales/`: los 8 STL del zip, sin tocar.
- `cama1_vista_superior.png`, `cama2_vista_superior.png`: colocación en la cama.

Imprimir desde el miniintel: `tools/lanza.sh bolas1 bolas_navidad_cama1_6uds_A10Pro_0.6mm.gcode` (y `bolas2` para la segunda).

## Medidas

| | |
|---|---|
| Tamaño de cada bola | 70 × 85–89 mm |
| Grosor | 1,6 mm: placa de 1,0 mm + relieve de 0,6 mm |
| Ancho de las líneas del relieve | 1,0–1,2 mm (más del 97 % de las líneas mide más de 0,8 mm) |
| Mallas | No estancas: cada STL son varios cuerpos superpuestos (placa + líneas). PrusaSlicer las une sin problema |

Las 8 no caben a tamaño real en 220 × 220: solo los círculos de 70 mm ya llenan la cama (8 círculos de 70 mm + 3 mm de separación piden un cuadrado de unos 214 mm), y encima están el lazo y la anilla. Al 88 % sí caben las 8 en una sola cama.

## Impresión

| | Cama 1 (6 bolas) | Cama 2 (2 bolas) |
|---|---|---|
| Tiempo estimado | 4 h 43 min | 1 h 35 min |
| Filamento | 38,3 g | 12,8 g |
| Capas | 8 × 0,2 mm | 8 × 0,2 mm |

Con la boquilla de 0,2 (perfil del medallón, capa 0,08) la misma cantidad de piezas tardaba unas 4 veces más (19 h 43 min para 8 bolas frente a 5 h con la de 0,6).

## Laminado (PrusaSlicer 2.7.2, CLI)

El perfil parte de `../medallon_blood_bears_A10Pro/perfil_A10Pro_boquilla0.2_medallon.ini`. Cambios:

| Ajuste | Valor | Motivo |
|---|---|---|
| Boquilla | 0,6 mm | La montada ahora |
| `z_offset` | 0,76 mm | Boquilla de 0,6 unos 0,66 mm más larga que la de 0,2 (calibrado con folio) |
| Altura de capa | 0,2 mm (primera también) | 5 capas de placa + 3 de relieve, cuadra justo con 1,0 + 0,6 |
| Ancho de línea | 0,65 (externo 0,62, primera capa 0,7) | Las líneas de 1,0–1,2 mm salen con 2 pasadas (Arachne) |
| Relleno | 100 %, rectilíneo | Pieza de 1,6 mm: todo es sólido de todos modos |
| Temperatura | 220 °C primera capa, 215 °C resto; cama 60 °C | Deeple Rapid PLA+ (200–230 °C) |
| Velocidades | 20 primera capa, 25 perímetro externo, 35/45/50 | Caudal máx. 8 mm³/s |
| Falda / brim | no | La placa apoya 43 cm² por bola; la línea de purga ceba la boquilla |
| Compensación pata de elefante | 0,1 mm | |
| G-code de inicio | Purga en X 1,2–1,9 a Z = 0,3 + z_offset | El G-code personalizado no recibe el `z_offset`: sin esto la purga rasparía la cama |
| G-code de fin | Sube la boquilla 10 mm y saca la cama al frente (Y 215) | |

## Notas

- Los G-code dependen de que la boquilla de 0,6 siga con `z_offset` 0,76. Si cambias de boquilla, vuelve a laminar.
- Las bolas están a 4,5 mm del borde de la cama y a 3,3 mm entre sí como mínimo. La línea de purga va por X ≈ 1–2.5 mm.
- Si la primera capa no agarra en las esquinas, limpia con alcohol isopropílico; no lleva brim.
