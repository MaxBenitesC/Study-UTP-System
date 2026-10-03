# Presentación: Veterinaria Chumpitaz

Presentación universitaria de 18 diapositivas: capturas originales, tres UML y un detalle del DER del informe. Conserva el formato 16:9, los títulos sin números, la composición aprobada y las notas sin asignar expositores.

## Entregables actuales

| Archivo | Uso |
|---|---|
| [APF2_Veterinaria_Chumpitaz.pptx](APF2_Veterinaria_Chumpitaz.pptx) | Presentación editable seleccionada para el equipo. Visualización confirmada por el usuario en el iPhone. |
| [Veterinaria_Chumpitaz_visual.pptx](Veterinaria_Chumpitaz_visual.pptx) | Respaldo ligero: una PNG completa por diapositiva y las mismas notas. Los textos proyectados son parte de la imagen; no se editan individualmente. |
| [APF2_Veterinaria_Chumpitaz.pdf](APF2_Veterinaria_Chumpitaz.pdf) | PDF de las mismas 18 diapositivas. |
| [APF2_Veterinaria_Chumpitaz.zip](../APF2_Veterinaria_Chumpitaz.zip) | Paquete para el equipo: únicamente la PPTX y el PDF con nombres APF2. |
| [PROCEDIMIENTO_PPTX_KEYNOTE.md](PROCEDIMIENTO_PPTX_KEYNOTE.md) | Registro detallado del método que funcionó, sus versiones, fuentes y comandos. |
| [GUION_DE_APOYO.md](GUION_DE_APOYO.md) | Notas en texto para ensayar. |
| [PREVISUALIZACION](PREVISUALIZACION/) | Renders actuales a 1280 × 720 y vistas de conjunto. |
| [MANIFIESTO.json](MANIFIESTO.json) | Títulos, fuentes y encuadres de las 37 evidencias. |
| [VERIFICACION.md](VERIFICACION.md) | Comprobaciones y límites de la validación en Linux. |

El usuario confirmó que la PPTX inicial y la copia guardada nuevamente con LibreOffice fallan en Keynote. Ambas se conservan en `COMPATIBILIDAD`, pero ya no se recomiendan. La [revisión de compatibilidad](COMPATIBILIDAD/README.md) registra esos resultados y la reconstrucción actual. El usuario confirmó que podía visualizar las dos versiones nuevas y eligió la editable. Esta y su PDF se renombraron a APF2 el 1 de octubre de 2026, conservando exactamente sus bytes.

## Contenido

La portada identifica al equipo como autor del proyecto. El resto de la presentación y las notas no asignan partes a personas. Se mantienen cuatro bloques: problema y casos de uso; clases, relaciones y DER; secuencia e implementación; interfaz y demostración. El ensayo previsto de 14 minutos y 40 segundos más transiciones es una propuesta, no un tiempo oficial de la rúbrica.

- Se mantienen los 18 títulos y el orden aprobado, desde «Plataforma web para la Veterinaria Chumpitaz» hasta «Gracias por su atención». Desde la revisión del 2 de octubre de 2026, el cierre contiene únicamente ese agradecimiento centrado, sin imágenes ni otros textos.
- La diapositiva de entidades incluye un detalle de claves de Cita del DER; el diagrama completo permanece en el informe.
- El arranque de Spring Boot conserva tres encuadres: dependencias, banner y líneas de arranque.
- Los modelos se identifican como diseño propuesto. La implementación actual renderiza vistas con Spring/Thymeleaf y conserva datos temporalmente con JavaScript y `sessionStorage`.
- Las 37 evidencias usan recortes nativos. Los tres UML JPEG se incorporan como copias PNG que conservan exactamente sus píxeles RGB decodificados. Las demás PNG coinciden byte a byte con sus fuentes. Los originales permanecen intactos.
- La captura móvil del comprobante muestra su parte superior. El fallo de cierre del modal se corrigió posteriormente, por indicación del usuario, el 1 de octubre de 2026. El diagnóstico está en [Correccion_bloqueo_modal.md](../DIAGNOSTICO_MODAL/Correccion_bloqueo_modal.md).

## Reconstrucción actual

Requisitos: Node.js, PptxGenJS 3.12.0, Python 3 con lxml y Pillow; LibreOffice y Poppler para exportar y revisar. `python-pptx` se utiliza únicamente para comprobar el resultado, no para guardar la PPTX nueva.

PptxGenJS está instalado para esta sesión en `/tmp/veterinaria-pptxgenjs/node_modules/pptxgenjs`. El constructor acepta otra ubicación mediante `VETERINARIA_PPTXGENJS`. La composición editable está en `COMPATIBILIDAD/MODELO_EDITABLE.json`.

Desde la raíz del curso:

```bash
python3 SEMANA08/PRESENTACION/empaquetar_con_plantilla_pf1.py preparar
node SEMANA08/PRESENTACION/construir_pptxgenjs.cjs
python3 SEMANA08/PRESENTACION/empaquetar_con_plantilla_pf1.py editable
libreoffice -env:UserInstallation=file:///tmp/lo-veterinaria-pptx --headless --convert-to pdf --outdir /tmp/veterinaria-reconstruida SEMANA08/PRESENTACION/APF2_Veterinaria_Chumpitaz.pptx
python3 SEMANA08/PRESENTACION/verificar_presentacion.py SEMANA08/PRESENTACION/APF2_Veterinaria_Chumpitaz.pptx /tmp/veterinaria-reconstruida/APF2_Veterinaria_Chumpitaz.pdf
pdftoppm -scale-to 1280 -png /tmp/veterinaria-reconstruida/APF2_Veterinaria_Chumpitaz.pdf /tmp/veterinaria-reconstruida/diapositiva
python3 SEMANA08/PRESENTACION/empaquetar_con_plantilla_pf1.py visual --renders /tmp/veterinaria-reconstruida
```

LibreOffice se usa para exportar PDF, sin guardar nuevamente las PPTX reconstruidas. El constructor anterior `construir_presentacion.py` conserva el proceso histórico con python-pptx; no usarlo para reemplazar la versión nueva destinada a probar en Keynote.

El empaquetado conserva byte a byte siete partes del patrón, diseño, tema y patrón de notas del archivo funcional de SEMANA04. Reemplaza el contenido y actualiza relaciones y propiedades. La plantilla histórica se lee sin modificarla. El tamaño exacto es 16:9 y no declara el atributo `type`, como en la referencia.

Durante la construcción de la PPTX se conservaron el código y las capturas originales. Después se corrigió la duplicación de Bootstrap en `index.html`, por indicación del usuario. `CAMBIOS_FUENTES_AUTORIZADOS.json` registra ese cambio sin alterar las huellas históricas. Las capturas, los archivos de SEMANA04 y el ZIP de entrega APF2 permanecen intactos. No se publicó ni entregó nada en UTP.

Revisión del 2 de octubre de 2026: la PPTX, el PDF y el ZIP se actualizaron para dejar solo el agradecimiento en la diapositiva 18. Las diapositivas 1 a 17 conservan sus componentes internos. La confirmación previa en el iPhone corresponde a la versión anterior; esta edición mantuvo su contenedor y se comprobó estructuralmente y mediante su PDF.
