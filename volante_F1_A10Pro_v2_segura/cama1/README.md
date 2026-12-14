# Cama 1 — v2 — boquilla 0,6 mm

Estado: geometría preparada localmente; binarios pendientes de incorporar a este directorio. Se recuperó el ZIP original. No se ha laminado ni generado G-code.

## Archivos esperados
- 01_cama_7_piezas.stl: siete piezas a escala 100 %, colocadas.
- 01_cama_7_piezas.3mf: siete objetos independientes y posiciones; no incluye perfil de laminado.
- Volante_F1_Cama1_v2_06mm.zip: paquete completo con piezas individuales, plano y validación.

## Validación geométrica
Cuatro empuñaduras reparadas por consolidación de vértices (0,0001 o 0,001 mm) y eliminación de caras degeneradas/duplicadas y componentes residuales diminutos; sin reescalado. STL reimportado: 7 componentes cerrados. No se han certificado tolerancias de ensamblaje ni resistencia. Separación entre envolventes convexas ≥9,50 mm; margen al borde ≥6,91 mm antes del brim; altura máxima 12 mm. Envolvente aprox. 205,84 × 206,06 mm. Importar manteniendo posiciones; no activar autoorganización. Verificar límites reales, purga, pinzas, soportes y brim.

## Parámetros recomendados
Geeetech A10 Pro, cama nominal 220 × 220 mm; boquilla 0,6 mm; PET+. Capa y primera capa 0,28 mm; ancho de línea 0,66 mm; 5 perímetros. Empuñaduras 50 % Gyroid; botones y buje 100 %. Brim exterior 4 mm; primera capa 15 mm/s; exterior 25 mm/s; interior 30–35 mm/s; relleno 35 mm/s; aceleración 400 mm/s². Temperatura tentativa 235/80 °C únicamente según fabricante y límites del hotend. Soportes localizados: revisar buje y botones; no activar soportes globales por defecto. Imprimir por capas, no por objeto secuencial. Calibrar Z-offset/flujo tras cambio de boquilla. Supervisar primera capa.

## Material
Volumen geométrico sólido 183,13 cm³; masa teórica a densidad supuesta de 1,27 g/cm³: 232,6 g a 100 % sólido, sin soportes/brim/purga. No es estimación del laminador. Pesar el rollo de 333 g y aceptar si el laminado total es ≤303 g. Si no, usar otra bobina o dividir trabajo. No se dispone de G-code ni duración real.

## SHA-256 de los archivos locales
- STL: ec614ab2ec3d7845d9a7478938fbff06f4a8546d36c5b4577f440b9f83dc642a
- 3MF: 662dbb087b22ffcae341ec735f1a2a2429b5578454c3cccf3b6f85ecaa6829f3
- ZIP: f7df18d0053378169bade8bce192cb128b15317284c7490bf70b22e72ed81124

La placa principal queda excluida y se imprimirá por separado en la cama 2.
