# Reconstrucción basada en la PPTX que abre en Keynote

## Resultados del usuario

| Versión | Apertura en Keynote del iPhone |
|---|---|
| `SEMANA04/MEJORADO/Avance01_Veterinaria_Chumpitaz.pptx` | Confirmada por el usuario. Referencia funcional. |
| `Version_inicial_no_abre_en_Keynote.pptx` | Rechazada: formato de archivo no válido. Generada con python-pptx. |
| `Veterinaria_Chumpitaz_compatible.pptx` | También rechazada. Guardada nuevamente con LibreOffice y metadatos corregidos. Ya no se recomienda. |
| `../APF2_Veterinaria_Chumpitaz.pptx` | Editable: el usuario confirmó que podía visualizarla. Renombrada conservando los mismos bytes. |
| `../Veterinaria_Chumpitaz_visual.pptx` | Respaldo visual: el usuario confirmó que podía visualizarlo. |

## Diferencias observadas

El archivo funcional identifica PptxGenJS en sus propiedades y utiliza un solo diseño de diapositiva, patrones sencillos y únicamente PNG. La primera PPTX nueva usó python-pptx y otra plantilla. Se corrigieron sus metadatos y se guardó nuevamente con LibreOffice, que añadió su propia estructura XML; el usuario confirmó que tampoco abría.

Estas diferencias son hechos observados. No se ha demostrado cuál causa el rechazo en iOS. Poder abrir y exportar PDF en LibreOffice no prueba la importación en Keynote.

## Reconstrucción actual

1. `MODELO_EDITABLE.json` conserva la composición aprobada: 18 diapositivas, 254 objetos, 39 evidencias y las 18 notas.
2. PptxGenJS 3.12.0 reconstruye los objetos. Es el mismo generador identificado en el archivo funcional; no se ha identificado la versión exacta que produjo SEMANA04.
3. El archivo de SEMANA04 se utiliza como contenedor real. Se preservan byte a byte siete partes: patrón de diapositiva, diseño, tema y patrón de notas, incluidas sus relaciones. Se reemplazan diapositivas, imágenes y notas por las actuales y se actualizan relaciones, títulos y cantidades.
4. Las PNG originales conservan sus bytes. Los tres UML JPEG se convierten a copias PNG sin EXIF/ICC y con exactamente los mismos píxeles RGB decodificados. Los archivos originales no se modifican.
5. La versión editable mantiene los textos, recortes nativos, colores, composición y notas. Usa dimensiones exactas de 12192000 × 6858000 EMU, sin atributo `type`, como la referencia.
6. El respaldo visual usa el mismo contenedor con 18 PNG de página completa a 1280 × 720 y las mismas notas. Su contenido proyectado no permite edición individual de textos e imágenes.
7. LibreOffice exportó ambos archivos a PDF para revisión. No se guardaron las PPTX nuevas mediante su filtro PowerPoint.

## Trazabilidad

- `RECONSTRUCCION_EDITABLE.json` y `RECONSTRUCCION_VISUAL.json`: huellas de la referencia y de las nuevas PPTX, partes preservadas y modo de construcción.
- `HUELLAS_ENTREGABLES_RECONSTRUIDOS.json`: huellas de los entregables actuales.
- `MAPA_PNG.json`: relación de fuentes originales y copias PNG.
- `COMPARACION_RECONSTRUIDA.json`: diferencias de renders frente a la variante anterior. Se revisaron las 18 páginas; hay pequeñas diferencias de posición y renderización, sin cambio de contenido.
- `COMPARACION_VISUAL.json`: comparación histórica de la normalización con LibreOffice, posteriormente rechazada por Keynote.
- `Base_PptxGenJS.pptx`: archivo intermedio del generador; no es el entregable final.

Los ZIP, XML y relaciones internas de las dos versiones nuevas son correctos. La editable conserva los 115 objetos con texto, las 39 evidencias y las 18 notas completas. La visual conserva exactamente sus 18 PNG revisadas y las mismas notas. Ambas exportan a PDF de 18 páginas en Linux.

No se dispone de Keynote ni de un dispositivo iOS aquí. El 1 de octubre de 2026 el usuario confirmó «ambas puedo verlas», en el contexto de la prueba de los archivos nuevos en su iPhone. Seleccionó la editable; el renombrado APF2 conserva sus bytes. El procedimiento y los comandos completos están en [PROCEDIMIENTO_PPTX_KEYNOTE.md](../PROCEDIMIENTO_PPTX_KEYNOTE.md). No se modificó SEMANA04, el código ni las capturas originales. No se publicó nada en UTP.

El paquete de entrega actual está en `SEMANA08/APF2_Veterinaria_Chumpitaz.zip` y contiene solo la PPTX editable y el PDF. `ENTREGA_APF2.json` registra los nombres anteriores, actuales y sus huellas. Los registros anteriores conservan los nombres históricos.

## Cierre actualizado, 2 de octubre de 2026

La entrega APF2 actual contiene solo «Gracias por su atención» en la diapositiva 18. La edición conserva el contenedor funcional y las diapositivas 1 a 17. Se actualizaron el PDF, el ZIP y el respaldo visual. Los JSON de reconstrucción y la confirmación del usuario documentan la versión inicial; `REVISION_CIERRE_20261002.json` documenta la edición actual, y `ENTREGA_APF2.json` conserva sus nuevas huellas y el historial de la entrega anterior. El archivo actual tiene 245 objetos y 37 evidencias en 18 diapositivas. El respaldo previo se conserva en `RESPALDO_ANTES_CIERRE_20261002/`.
