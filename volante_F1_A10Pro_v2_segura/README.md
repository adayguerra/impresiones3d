# Volante F1 — A10 Pro — v2 (13/12/2026)

**Estado: revisión técnica y configuración propuesta. NO laminado ni autorizado para imprimir.** Faltan las ocho mallas originales; no se han generado STL, 3MF o G-code sustitutivos. No modificar v1.

## Referencia histórica
- Geeetech A10 Pro: volumen nominal 220 × 220 × 260 mm; boquilla 0,6 mm; PET+.
- Ocho piezas a escala 100 %: placa 259,2 × 154,3 × 6 mm; cuatro empuñaduras (aprox. 52,3 × 147,2 × 12 mm), dos botones (15 × 15,2 × 11 mm) y un buje (66 × 66 × 7 mm).
- Paquete anterior: Volante_F1_A10Pro_2_camas_LISTO_PARA_LAMINAR.zip. Incluía 01_cama_7_piezas.stl/.3mf y 02_placa_vertical_diagonal.stl/.3mf.
- Estimación histórica total: 320 g y 19 h; no es una medición ni una estimación recalculada.

## Geometría y estabilidad
Cama 1: mantener distribución original de siete piezas, comprobar orientación de cada malla, adhesión y soportes en vista previa. Cama 2: placa entera, cara vertical (90° con la cama), eje largo girado 45° en XY; volumen envolvente histórico 187,5 × 187,5 × 154,5 mm. No inclinar a 45° en Z ni cortar la placa. Verificar con malla real y límites efectivos del firmware y pinzas.
- Brim exterior continuo de 12 mm inicialmente; la envolvente aproximada pasa a 211,5 × 211,5 mm (4,25 mm por lado nominal si está centrada). 15 mm dejaría solo 1,25 mm por lado sin contar soportes, por lo que NO se adopta por defecto.
- Diseñar cuatro contrafuertes triangulados sacrificables, dos por cara, cerca de las zonas centrales/intermedias y simétricos cuando lo permita la malla. Altura orientativa 90–110 mm; base con extensión transversal orientativa de 18–30 mm desde cada cara, ajustable; espesor orientativo 2,4–3 mm; conectar al cuerpo en zonas macizas mediante puentes rompibles, nunca en agujeros, uniones o superficies funcionales. No son dimensiones validadas. Diseñar y comprobar la unión desde el inicio de la impresión, sin islas suspendidas. Añadir brim compartido o local en pies. Evitar pilares altos aislados. No forzar retirada que dañe la placa.
- La envolvente de contrafuertes + brim + soportes debe quedar dentro de la zona imprimible real, con margen respecto a pinzas, purga y movimientos. Si no cabe, reducir o recolocar los contrafuertes y ajustar brim localmente, sin escalar la placa. No usar soportes orgánicos como sustituto de anclajes unidos a la pieza.
- Comprobar laminado capa a capa, colisiones, islas, estabilidad, costuras, puenteado y orientación de esfuerzos. La impresión vertical puede debilitar ciertas cargas entre capas. No dar por apta para force feedback sin ensayos del conjunto.

## Parámetros conservadores (punto de partida, no perfil validado)
Boquilla 0,6 mm; altura 0,28 mm; primera capa 0,28 mm; ancho de línea 0,66 mm; 5 perímetros placa, 4–5 resto; 70 % gyroid placa; resto conservar configuración original y verificar según función. Brim cama 1 4 mm, cama 2 12 mm, si cabe. Velocidad primera capa 15 mm/s, exterior placa 20–25, interior 30, relleno 30–35; aceleración de impresión 300 mm/s² placa, 400 cama 1; verificar que firmware y laminador respetan límites. Z-hop opcional 0,4 mm con retracción calibrada, no sustituye estabilidad. Soportes orgánicos solo donde la malla lo requiera; comprobar bases anchas e interfaz separable.
Temperaturas tentativas: 235 °C / 80 °C únicamente si ficha PET+ y límites del hotend lo permiten; calibrar flujo, temperatura, retracción y ventilación con muestra del rollo. Secar según fabricante. Si cama de vidrio, usar capa separadora compatible para PETG cuando proceda, evitar exceso de aplastamiento. Limpiar superficie, nivelar y revisar Z-offset, correas y ruedas.

## Presupuesto de filamento
1/3 de 1 kg = 333,3 g de filamento si la fracción es real y excluye bobina. Contra 320 g quedan 13,3 g (4,2 %). No es margen suficiente para garantizar v2.
Presupuesto provisional, NO resultado del laminador: 350 g para ambas camas reforzadas (hipótesis +30 g); preparar al menos 400 g, sujeto a nuevo laminado. Reserva objetivo 10 % del consumo o más. Con 333 g disponibles, no iniciar ambas camas si el total laminado (incluye soportes, brim y purga) excede 303 g. Pesar bobina y restar tara de una vacía equivalente. Revisar consumo por cama; si no hay suficiente material, adquirir mismo PET+ o reservar otro rollo compatible; no bajar relleno de placa para ajustarse al presupuesto. No se conoce nuevo tiempo total.

## Puertas de aceptación
1. Recuperar las ocho mallas o ZIP original, verificar dimensiones y geometría (cerrada y sin errores).
2. Modelar contrafuertes unidos con conexiones rompibles, comprobar que la placa no ha cambiado de tamaño.
3. Laminar dos camas por separado con perfil real A10 Pro; confirmar trayectorias, envolvente, soportes, consumo y tiempos.
4. Pesar filamento; verificar margen, primera capa y adhesión; supervisar crecimiento de la pieza y detener ante bamboleo, grietas, levantamiento o roce.
5. Tras enfriamiento, retirar refuerzos con cuidado, inspeccionar fisuras, uniones y deformaciones; comprobar resistencia del conjunto con cargas progresivas sin motor antes de uso. No es un componente certificado.

## Fuentes
- https://support.geeetech.com/geeetech-a10-pro-3d-printer-breakingresuming-high-adhesion-building-platform-220x220x260mm-p-1117.html
- https://help.prusa3d.com/article/skirt-and-brim_133969
- https://help.prusa3d.com/article/failing-supports_1807
- https://help.prusa3d.com/article/support-material_1698
