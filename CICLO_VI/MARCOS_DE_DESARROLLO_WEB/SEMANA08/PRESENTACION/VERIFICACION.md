# Verificación de la reconstrucción

Se reconstruyó con PptxGenJS 3.12.0 y el contenedor de `SEMANA04/MEJORADO/Avance01_Veterinaria_Chumpitaz.pptx`, cuya apertura confirmó el usuario en Keynote. No se usó python-pptx ni LibreOffice para guardar las PPTX finales.

## Versión editable

Archivo de entrega: `APF2_Veterinaria_Chumpitaz.pptx`, antes `Veterinaria_Chumpitaz_reconstruida.pptx`. El renombrado conserva exactamente sus bytes; su PDF se llama `APF2_Veterinaria_Chumpitaz.pdf`.

- 18 diapositivas panorámicas, 245 objetos y 37 imágenes con recortes nativos.
- Los 111 objetos con texto conservan sus textos y el orden aprobado.
- 18 notas completas, idénticas a la especificación editable y sin asignar expositores.
- Portada y cierre acordados; títulos sin numeración ni etiquetas de semana o avance.
- Metadatos con 18 diapositivas y 18 notas; tamaño 12192000 × 6858000 EMU, 16:9.
- ZIP íntegro, XML legibles y todas las relaciones apuntan a partes existentes.
- Siete partes de patrón, diseño, tema y patrón de notas de PF1 conservadas byte a byte.
- Todas las evidencias incorporadas son PNG. Las fuentes PNG conservan sus bytes; las copias de JPEG conservan todos sus píxeles RGB decodificados.
- Proporciones y cajas dentro del lienzo comprobadas; fuentes editables entre 18 y 44 puntos.
- Exportación PDF con LibreOffice: 18 páginas en 16:9, con todos los títulos presentes.
- Revisión visual de las 18 páginas: contenido y composición conservados, con pequeñas diferencias de renderizado respecto a la versión anterior.

## Respaldo visual

Archivo: `Veterinaria_Chumpitaz_visual.pptx`, aproximadamente 3,6 MiB.

- 18 diapositivas, cada una con una PNG completa a 1280 × 720.
- Cada PNG incorporada coincide byte a byte con su render revisado.
- Las mismas 18 notas completas y siete partes internas del contenedor PF1.
- ZIP, XML y relaciones internas comprobados.
- Se abre y exporta a PDF de 18 páginas con LibreOffice.
- Los textos e imágenes proyectados forman parte de la imagen y no se editan individualmente.

## Fuentes y límite de la validación

La construcción de la PPTX conservó las 30 fuentes registradas en `HUELLAS_FUENTES.json`. Posteriormente, el usuario autorizó corregir el bloqueo de la demostración: solo cambió `index.html` para retirar la segunda carga de Bootstrap y una función obsoleta. `CAMBIOS_FUENTES_AUTORIZADOS.json` registra sus huellas anterior y actual; las otras 29 fuentes conservan sus huellas originales. La PPTX funcional de SEMANA04 mantiene su huella.

El usuario confirmó el fallo de las dos variantes anteriores, incluida la guardada nuevamente con LibreOffice. Esas comprobaciones sustituyen las indicaciones previas de prueba pendiente para tales variantes.

**El 1 de octubre de 2026 el usuario confirmó que podía visualizar ambas versiones nuevas en su iPhone.** Se seleccionó la editable. La confirmación corresponde a estos archivos; no identifica por sí sola la causa del rechazo previo ni garantiza cualquier variante futura.

La corrección posterior del modal no regeneró los archivos APF2. No se publicó ni entregó nada en UTP.

## Empaquetado para el equipo

`SEMANA08/APF2_Veterinaria_Chumpitaz.zip` contiene exactamente `APF2_Veterinaria_Chumpitaz.pptx` y `APF2_Veterinaria_Chumpitaz.pdf` en su raíz. Se comprobó la integridad ZIP y la igualdad SHA-256 de cada archivo empaquetado con el archivo renombrado. El Markdown técnico y el respaldo visual permanecen fuera del paquete.

## Revisión del cierre, 2 de octubre de 2026

La diapositiva 18 conserva un solo objeto de texto: «Gracias por su atención», centrado sobre el fondo oscuro. Se retiraron la invitación a preguntas, las imágenes y sus captions, la línea decorativa y el nombre del equipo de esa lámina. Se actualizaron sus notas. Se comprobó que solo cambiaron tres componentes Open XML: la diapositiva 18, sus relaciones y sus notas; todas las demás partes del archivo permanecen iguales. Se revisó visualmente el nuevo cierre exportado a PDF y se comprobó el ZIP con los dos archivos actualizados. La apertura en el iPhone se confirmó previamente para la versión anterior; esta edición no se volvió a probar en ese dispositivo.
