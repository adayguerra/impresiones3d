# Ocho goblins de rol — Geeetech A10 Pro

Cama 220 × 220 mm; boquilla 0,2 mm; escala original; peanas de 25 mm. Distribución 4 × 2, alturas de 29,84 a 38,03 mm. Ocho objetos y 2.042.748 triángulos. Cajas envolventes: X 20,34–202,24; Y 61,64–157,91 mm; Z 0–38,03 mm.

## Estado de entrega
Los archivos de configuración y documentación están en este repositorio. La cama binaria 3MF y el mapa PNG deben añadirse desde el paquete descargable de la conversación mediante `subir_a_github.sh` (o desde la interfaz web de GitHub). Este repositorio es público: confirmar licencia de redistribución de las figuras antes de publicar las mallas.

## Abrir e imprimir
1. Instalar PrusaSlicer 2.9 o posterior. Abrir `Goblins_A10Pro_02.3mf` como proyecto. Si no carga los ajustes incorporados, importar `perfil_A10Pro_02_PLA.ini` por separado.
2. Verificar boquilla de 0,2 mm, cama de 220 × 220 mm y PLA de 1,75 mm. Ajustar temperatura y retracción al filamento y hotend; nivelar la cama.
3. Pulsar Laminar ahora. Los soportes orgánicos automáticos están configurados para todo el modelo, 50°, separación vertical superior 0,12 mm, inferior 0,16 mm, lateral 0,25 mm y tres capas de interfaz superior (dos inferiores). No hay soportes físicos precalculados en el 3MF: se generan al laminar. Inspeccionar manos, espadas, barbillas y brazos, y añadir refuerzos pintados donde falte soporte. Revisar también los avisos de reparación de malla y la primera capa.
4. Exportar G-code únicamente después de verificar la vista por capas. Imprimir una figura de prueba antes del lote. No usar modo secuencial.

## Perfil de calidad
PLA seco, 0,08 mm de capa, primera capa 0,12 mm, perímetros exteriores 12 mm/s, pequeños 9 mm/s, internos 18 mm/s, puentes 10 mm/s. Aceleración exterior 200 mm/s². Brim 4 mm; elevación Z 0,20 mm.
Ramas orgánicas de 1,8 mm, puntas de 0,6 mm, separación 1 mm, densidad 20 %. Velocidad soporte 15 mm/s e interfaz 10 mm/s. Si cuesta retirarlo, aumentar contacto Z a 0,16 mm y probar una figura.

El CSV calcula área de caras hacia abajo con pendiente inferior a 45, 50 y 55 grados, excluyendo centros de caras a Z ≤ 2 mm. Las ocho figuras presentan voladizos. No equivale al área de contacto final.
Las mallas no son estancas topológicamente. No se simplifican ni se alteran las proporciones. Revisar advertencias de malla, calibrar el filamento y validar inicio/final del G-code y primera capa. No se ha ejecutado el laminador ni se han generado soportes físicos o G-code.

## Estimación
16–24 horas para las ocho figuras, con valor central de 20 horas. Cálculo geométrico aproximado, no laminado real. Véase [estimacion.md](estimacion.md).

## Regeneración local
Con los ocho STL originales en un directorio:
```sh
python3 -m pip install trimesh numpy lxml
python3 preparar.py /ruta/a/los/STL Goblins_A10Pro_02.3mf
```
Laminado por CLI en macOS, si la instalación expone el binario indicado:
```sh
/Applications/PrusaSlicer.app/Contents/MacOS/PrusaSlicer --load perfil_A10Pro_02_PLA.ini --export-gcode --output Goblins_A10Pro_02.gcode Goblins_A10Pro_02.3mf
```
Si la CLI no acepta la configuración o modifica la colocación, utilizar la interfaz gráfica. Verificar temperaturas, origen de cama y recorrido de inicio antes de imprimir.
