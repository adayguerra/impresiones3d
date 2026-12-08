# Ocho goblins de rol — Geeetech A10 Pro

Proyecto de cama 220 × 220 mm, boquilla 0,2 mm, escala original (peana de 25 mm). Distribución 4 × 2, centrada; cada STL se conserva como objeto independiente. Alturas de 29,84 a 38,03 mm. No se modifican las proporciones. Se normaliza la Z mínima de cada modelo a 0 y se fusionan únicamente vértices coincidentes.

## Abrir e imprimir

1. Instalar PrusaSlicer 2.9 o posterior. Abrir `Goblins_A10Pro_02.3mf` como proyecto. Si no carga los ajustes incorporados, usar Archivo > Importar > Importar configuración y seleccionar `perfil_A10Pro_02_PLA.ini`.
2. Verificar boquilla de 0,2 mm, cama de 220 × 220 mm y PLA de 1,75 mm. El perfil presupone PLA normal; ajustar temperatura y retracción a tu filamento y hotend. El perfil no incluye autonivelación: nivelar manualmente si procede.
3. Pulsar Laminar ahora. Los soportes orgánicos automáticos están configurados para todo el modelo, 50°, separación vertical superior 0,12 mm, inferior 0,16 mm, lateral 0,25 mm y tres capas de interfaz superior (dos inferiores). No hay soportes físicos precalculados en el 3MF: se generan al laminar. Inspeccionar manos, espadas, barbillas y brazos, y añadir refuerzos pintados donde falte soporte. Revisar también los avisos de reparación de malla y la primera capa.
4. Exportar G-code únicamente después de verificar la vista por capas. Imprimir una figura de prueba antes del lote si la boquilla es nueva. No usar el modo secuencial (una pieza completa cada vez).

## Calidad y soportes

Perfil revisado: 0,08 mm de capa; pared exterior 12 mm/s, perímetros pequeños 9 mm/s, perímetros internos 18 mm/s, puentes 10 mm/s, soportes 15 mm/s e interfaz 10 mm/s. Aceleración exterior 200 mm/s². Brim 4 mm; elevación Z 0,20 mm. Ramas orgánicas de 1,8 mm, puntas de 0,6 mm, separación entre ramas 1 mm y densidad de puntas 20 %. Se permite apoyo sobre la propia figura para alcanzar zonas interiores; revisar que no se atrapen soportes entre espada y torso. Si cuesta retirarlos, aumentar contacto Z a 0,16 mm y probar una figura.

`analisis_voladizos.csv` cuantifica las caras orientadas hacia abajo con ángulo desde el plano horizontal inferior a 45, 50 y 55 grados, excluyendo centros de caras a Z ≤ 2 mm. Las ocho figuras presentan voladizos. `mapa_voladizos.png` proyecta sus posiciones en XZ; no es una simulación de extrusión ni muestra contacto real. Revisar visualmente en el laminador extremos y partes inferiores de armas, manos, codos y barbillas. La presencia de caras inclinadas no implica que todas requieran apoyo (puentes, continuidad con capas anteriores, etc.).

Con una boquilla de 0,2 mm, utilizar PLA seco sin partículas y calibrar flujo y retracción. Confirmar que el inicio/final del G-code se corresponde con el firmware y perfil de máquina instalado; no enviar a la impresora hasta verificar la previsualización. Para reducir riesgo, primero imprimir un goblin de prueba con el perfil.

## Regeneración local

Con los ocho STL originales en un directorio, ejecutar:

```sh
python3 -m pip install trimesh numpy lxml
python3 preparar.py /ruta/a/los/STL Goblins_A10Pro_02.3mf
```

Laminado por CLI en macOS, si la instalación expone el binario indicado:

```sh
/Applications/PrusaSlicer.app/Contents/MacOS/PrusaSlicer --load perfil_A10Pro_02_PLA.ini --export-gcode --output Goblins_A10Pro_02.gcode Goblins_A10Pro_02.3mf
```

Si la CLI no acepta la configuración o modifica la colocación, utilizar la interfaz gráfica. Verificar temperaturas, origen de cama y recorrido de inicio antes de imprimir.

## Estado de validación

- Ocho objetos, 2.042.748 triángulos, distribución sin intersección entre cajas envolventes. Cama: X 20,34–202,24; Y 61,64–157,91 mm; Z 0–38,03 mm. Separación mínima entre cajas contiguas superior a 12 mm.
- Los ocho STL no son estancos topológicamente. No se han aplicado operaciones booleanas ni simplificación agresiva. Revisar reparación y vista por capas en el laminador.
- El contenedor carece de PrusaSlicer y no permite descargarlo. No se ha generado ni validado G-code, soportes físicos, consumo o tiempo de impresión. El perfil es una propuesta inicial, no una calibración física.
- Antes de publicar modelos de terceros en un repositorio público, confirmar que su licencia permite redistribuirlos.
