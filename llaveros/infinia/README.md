# Llavero Infinia — 88 × 18 × 4 mm

Modelo para Geeetech A10 Pro: base negra de 3,2 mm, relieve de 0,8 mm, agujero de 5,2 mm. Impresión plana, logotipo hacia arriba, sin soportes.

## Archivos
- `Infinia_llavero_88mm.stl`: malla principal de una pieza.
- `Infinia_01_base_negra.stl`, `Infinia_02_simbolo_rojo.stl`, `Infinia_03_letras_blancas.stl`: partes alineadas para impresión multicolor; importar simultáneamente sin recentrarlas.
- `Infinia_vector.svg`, `Infinia_vista_previa.png`: diseño vectorial y vista previa.
- `Infinia_llavero_archivos.zip`: paquete de impresión.

## Regeneración local
El generador incorpora las máscaras originales del logotipo sin necesitar la imagen de origen. Python 3.11 o 3.12:

```bash
python -m pip install numpy==2.3.5 shapely==2.1.2 scikit-image==0.26.0 trimesh==4.11.1 matplotlib==3.10.8
python generar.py
```

## Impresión recomendada
PETG, boquilla de 0,4 mm (0,2 mm para detalle), capa 0,16 mm, 4 perímetros con 0,4 mm, relleno 100 %, 5 capas superiores e inferiores, 25–40 mm/s, primera capa 15–20 mm/s. Temperaturas orientativas 230–245 °C y cama 70–80 °C, ajustar al filamento. En la A10 Pro de un extrusor, imprimir en negro y pintar el relieve rojo y blanco.

El generador valida estanqueidad, orientación, volumen positivo, dimensiones y una sola componente conexa del modelo principal. No se ha generado G-code ni realizado ensayo físico.
