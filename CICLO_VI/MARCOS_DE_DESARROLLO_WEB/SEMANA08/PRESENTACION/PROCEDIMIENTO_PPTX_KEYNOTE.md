# Cómo se construyó realmente la PPTX que funcionó en el iPhone

Registro del 1 de octubre de 2026 para conservar el procedimiento y reutilizarlo en futuras presentaciones.

La versión seleccionada es **APF2_Veterinaria_Chumpitaz.pptx**, editable. Se construyó combinando **PptxGenJS 3.12.0 para los objetos** y **el contenedor interno del archivo funcional de SEMANA04**. El usuario confirmó que podía visualizar tanto esta versión como la alternativa visual en su iPhone, en el contexto de las pruebas con Keynote. Se eligió la editable para compartir y exponer.

## Entrega actual

| Archivo | Ubicación y finalidad |
|---|---|
| [APF2_Veterinaria_Chumpitaz.pptx](APF2_Veterinaria_Chumpitaz.pptx) | Presentación editable de 18 diapositivas, 39 imágenes y 18 notas. |
| [APF2_Veterinaria_Chumpitaz.pdf](APF2_Veterinaria_Chumpitaz.pdf) | Exportación de las mismas 18 diapositivas. Es el PDF de la presentación, no el informe académico. |
| [APF2_Veterinaria_Chumpitaz.zip](../APF2_Veterinaria_Chumpitaz.zip) | Paquete para el equipo, con únicamente la PPTX y el PDF anteriores, sin subcarpetas. |
| [ENTREGA_APF2.json](COMPATIBILIDAD/ENTREGA_APF2.json) | Registro del renombrado, confirmación del usuario y huellas de los entregables. |

El Markdown se conserva en el workspace; no se incluye en el ZIP de entrega. No se compartió el paquete por correo, mensajería ni UTP.

## Qué falló y qué sabemos

1. La primera PPTX se guardó con `python-pptx 1.0.2`. LibreOffice la abría, pero el iPhone/Keynote la rechazaba como formato no válido.
2. Se detectaron metadatos incoherentes: contadores de diapositivas/notas vacíos, etiqueta de formato incorrecta y miniatura blanca. Se corrigieron y se guardó otra PPTX con LibreOffice. El usuario confirmó que esta segunda versión tampoco abría.
3. El usuario indicó que `SEMANA04/MEJORADO/Avance01_Veterinaria_Chumpitaz.pptx` sí funcionaba. Sus propiedades identificaban PptxGenJS. Tenía un solo diseño, patrones sencillos y únicamente PNG.
4. Se reconstruyó el contenido con PptxGenJS y se incorporó al contenedor real de ese archivo funcional. También se preparó una alternativa con una imagen completa por diapositiva.
5. El usuario confirmó: «ambas puedo verlas». La editable fue la opción elegida.

**No se aisló la causa exacta del error original.** Cambiaron varios aspectos a la vez: generador, contenedor, estructura interna y representación de los UML. Por tanto, no atribuir el fallo a un único metadato, al formato JPEG o a python-pptx en general. Tampoco afirmar que PptxGenJS por sí solo fue suficiente: el archivo que se probó también utilizaba el contenedor de SEMANA04.

## Herramientas y versiones realmente utilizadas

| Componente | Versión / función |
|---|---|
| Node.js | 20.19.2; ejecutó el constructor de objetos. |
| npm | 9.2.0; instaló PptxGenJS. |
| PptxGenJS | 3.12.0; generó los textos, formas e imágenes editables. |
| Python | 3.13.5; preparó PNG, manipuló el paquete XML/ZIP y verificó archivos. |
| Pillow del empaquetador | 11.1.0; convirtió las copias de UML JPEG a PNG y revisó sus píxeles. |
| lxml del empaquetador | 5.4.0; procesó y escribió XML de Open XML. |
| python-pptx del verificador | 1.0.2; solo abrió y comprobó la presentación nueva. No la guardó. |
| Entorno aislado del verificador | Pillow 12.3.0 y lxml 6.1.3, en `/tmp/vet_pptx_deps`. |
| LibreOffice | 25.2.3.2; abrió la PPTX final y exportó PDF. |
| Poppler / pdftoppm | 25.03.0; renderizó el PDF para revisión visual. |

Las dependencias npm directas y transitivas se conservan en [DEPENDENCIAS_PPTX/package.json](DEPENDENCIAS_PPTX/package.json) y su [package-lock.json](DEPENDENCIAS_PPTX/package-lock.json). PptxGenJS queda fijado a `3.12.0`. No se depende de recordar qué versión descargó npm ni de conservar un `node_modules` temporal.

Las versiones de Pillow/lxml del empaquetador y del verificador procedían de entornos distintos. Si se usa otro entorno en el futuro, registrar sus versiones y comprobar de nuevo el resultado; no presentar esa variante como la misma ejecución validada.

## Fuentes necesarias para repetirlo

Rutas relativas a la raíz del curso `MARCOS_DE_DESARROLLO_WEB`:

- `SEMANA04/MEJORADO/Avance01_Veterinaria_Chumpitaz.pptx`: referencia y contenedor funcional. Se lee sin modificarlo.
- `SEMANA08/PRESENTACION/COMPATIBILIDAD/MODELO_EDITABLE.json`: descripción completa de los 18 lienzos, posiciones, textos, estilos, colores, recortes y notas. Se obtuvo leyendo la composición aprobada de la primera PPTX; no contiene el paquete binario de esa plantilla fallida.
- `SEMANA08/PRESENTACION/MANIFIESTO.json`: títulos, imágenes originales y encuadres, usado para comprobar el resultado.
- `SEMANA08/CAPTURAS_PPT/`: capturas y tres UML recibidos.
- `SEMANA08/INFORME/DIAGRAMAS/DER_Veterinaria_Chumpitaz.png`: detalle del DER.
- `SEMANA08/PRESENTACION/DERIVADOS/Problematica_PF1-06.png`: evidencia de la problemática del informe anterior.
- `SEMANA08/PRESENTACION/HUELLAS_FUENTES.json`: control de integridad de 30 fuentes de aplicación y capturas.

Los originales y las notas completas permanecen en el workspace. Mantener esta carpeta junto con las fuentes que referencian sus JSON.

## Secuencia exacta de construcción

### Preparar copias PNG

`empaquetar_con_plantilla_pf1.py preparar` lee las fuentes del modelo y genera `COMPATIBILIDAD/MAPA_PNG.json`.

- Si una fuente ya es PNG, se inserta sin reescribir sus bytes.
- Los tres UML recibidos como JPEG se decodifican a RGB y se guardan como copias PNG en `DERIVADOS/PNG_COMPATIBILIDAD/`, sin EXIF ni ICC heredados.
- Se compara el tamaño y cada píxel RGB de la copia con la imagen JPEG decodificada. La conversión no recupera información perdida previamente por JPEG; conserva exactamente la imagen que ya teníamos.
- Los JPEG originales siguen intactos.

### Construir los objetos con PptxGenJS

`construir_pptxgenjs.cjs` lee el modelo y el mapa de fuentes PNG.

- Define un lienzo de 13⅓ × 7½ pulgadas, 16:9.
- Añade 115 objetos con texto, 100 formas y 39 imágenes: **254 objetos**.
- Conserva los títulos, tamaños, posiciones, colores y textos del diseño aprobado.
- Usa `Liberation Sans` para textos y `DejaVu Sans Mono` para las anotaciones de código correspondientes.
- Añade las 18 notas de apoyo, sin asignar expositores.
- Guarda un archivo intermedio: `COMPATIBILIDAD/Base_PptxGenJS.pptx`.

Este archivo intermedio no fue el elegido para el equipo. Todavía falta incorporar el contenido al contenedor probado.

### Incorporar el contenido al contenedor de SEMANA04

`empaquetar_con_plantilla_pf1.py editable` abre como ZIP el archivo funcional de SEMANA04 y sustituye los contenidos de `ppt/slides/`, `ppt/notesSlides/` y `ppt/media/`.

Conserva **byte a byte** estas siete partes del archivo funcional:

```text
ppt/slideMasters/slideMaster1.xml
ppt/slideMasters/_rels/slideMaster1.xml.rels
ppt/slideLayouts/slideLayout1.xml
ppt/slideLayouts/_rels/slideLayout1.xml.rels
ppt/theme/theme1.xml
ppt/notesMasters/notesMaster1.xml
ppt/notesMasters/_rels/notesMaster1.xml.rels
```

Después realiza estas operaciones concretas:

- Copia las diapositivas, relaciones e imágenes del resultado de PptxGenJS.
- Aplica los recortes originales mediante `a:srcRect`, conservando las imágenes completas dentro del paquete. Los recortes son editables.
- Conserva el radio de las formas redondeadas del montaje aprobado.
- Reconstruye las notas sobre el formato de notas del contenedor funcional, con sus 18 textos completos. Retira los campos de numeración de esas páginas de notas.
- Actualiza la lista de diapositivas y sus relaciones, los tipos de contenido y las propiedades de título, autor, cantidades y formato.
- Establece el tamaño exacto de 12192000 × 6858000 EMU. Omite el atributo `type`, como en la referencia funcional. No atribuir la solución únicamente a esta decisión.
- Conserva un único diseño de diapositiva y un tema.
- Guarda el ZIP Open XML con compresión DEFLATE y comprueba que el archivo de SEMANA04 mantiene su huella.

La PPTX resultante conserva texto, formas e imágenes como objetos individuales. No es una presentación aplanada en imágenes.

### Exportar PDF y comprobar

LibreOffice abre la PPTX reconstruida y la exporta **solo a PDF**. En este procedimiento no se vuelve a guardar la PPTX final con el filtro PowerPoint de LibreOffice.

`verificar_presentacion.py` comprueba las 18 diapositivas, 18 notas, 39 imágenes, proporciones, recortes, metadatos, fuentes, textos, integridad ZIP, lectura XML y relaciones internas. También comprueba las fuentes originales y las 18 páginas del PDF.

El PDF se renderiza a PNG de 1280 × 720. Se revisaron visualmente las 18 páginas, y se compararon con la versión anterior: contenido conservado, con pequeñas diferencias de renderizado.

### Preparar la alternativa visual

`empaquetar_con_plantilla_pf1.py visual --renders RUTA` emplea el mismo contenedor de SEMANA04 e incorpora una PNG completa por diapositiva, junto con las mismas notas. Se verificaron los bytes de las 18 imágenes y su exportación PDF.

La alternativa `Veterinaria_Chumpitaz_visual.pptx` quedó como respaldo. El equipo recibirá la editable.

### Confirmar en el dispositivo y renombrar

La versión editable se probó inicialmente como `Veterinaria_Chumpitaz_reconstruida.pptx`. El usuario confirmó que ambas variantes eran visualizables. Tras elegir la editable, se renombraron esta PPTX y su PDF como `APF2_Veterinaria_Chumpitaz`.

El renombrado no regeneró ni reescribió sus contenidos. Las huellas SHA-256 coinciden exactamente con las versiones revisadas:

```text
Referencia funcional de SEMANA04:
fc6490668bb532aa0e05b5ab494b3aac6ad1ef74fb780439453ef52570d1dcdd

APF2_Veterinaria_Chumpitaz.pptx:
5cc0ee3750194925de573385205e2475e2c36359c7da89ad5798abf7abdbdb9a

APF2_Veterinaria_Chumpitaz.pdf:
4f1576275ea64d028497520f1d0bb71092a17aa7eab691e289edf82edcd61116
```

Los nombres por defecto del empaquetador y del verificador se actualizaron a APF2 para futuras ejecuciones. Los registros de la reconstrucción anterior conservan el nombre usado entonces como trazabilidad histórica.

## Comandos para repetir la construcción editable

Ejecutar desde la raíz del curso. Los comandos de construcción y exportación sustituyen archivos si ya existen: antes de repetirlos, conservar una copia de cualquier edición manual que se desee mantener.

Restaurar las dependencias Node si la instalación temporal desapareció:

```bash
mkdir -p /tmp/veterinaria-pptxgenjs
cp SEMANA08/PRESENTACION/DEPENDENCIAS_PPTX/package.json /tmp/veterinaria-pptxgenjs/
cp SEMANA08/PRESENTACION/DEPENDENCIAS_PPTX/package-lock.json /tmp/veterinaria-pptxgenjs/
npm ci --prefix /tmp/veterinaria-pptxgenjs --cache /tmp/veterinaria-npm-cache --no-audit --no-fund
```

Generar, exportar y revisar:

```bash
python3 SEMANA08/PRESENTACION/empaquetar_con_plantilla_pf1.py preparar
node SEMANA08/PRESENTACION/construir_pptxgenjs.cjs
python3 SEMANA08/PRESENTACION/empaquetar_con_plantilla_pf1.py editable
libreoffice -env:UserInstallation=file:///tmp/lo-veterinaria-pptx --headless --convert-to pdf --outdir SEMANA08/PRESENTACION SEMANA08/PRESENTACION/APF2_Veterinaria_Chumpitaz.pptx
python3 SEMANA08/PRESENTACION/verificar_presentacion.py
pdftoppm -scale-to 1280 -png SEMANA08/PRESENTACION/APF2_Veterinaria_Chumpitaz.pdf SEMANA08/PRESENTACION/PREVISUALIZACION/diapositiva
```

Si se instala PptxGenJS en otra ruta, el constructor permite indicar el paquete mediante `VETERINARIA_PPTXGENJS`. El verificador detecta `/tmp/vet_pptx_deps` como alternativa cuando `python-pptx` no está en el entorno Python habitual.

Crear un paquete de entrega con solo estos dos archivos:

```bash
python3 - <<'PY'
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

root = Path('SEMANA08/PRESENTACION')
output = Path('SEMANA08/APF2_Veterinaria_Chumpitaz.zip')
with ZipFile(output, 'w', ZIP_DEFLATED, compresslevel=9) as archive:
    for filename in ('APF2_Veterinaria_Chumpitaz.pptx', 'APF2_Veterinaria_Chumpitaz.pdf'):
        archive.write(root / filename, arcname=filename)
with ZipFile(output) as archive:
    assert archive.testzip() is None
    assert set(archive.namelist()) == {
        'APF2_Veterinaria_Chumpitaz.pptx', 'APF2_Veterinaria_Chumpitaz.pdf'
    }
print(output)
PY
```

El paquete de esta entrega también se comprobó leyendo los archivos del ZIP y comparando sus huellas con los originales renombrados. El uso de `w` en el ejemplo reemplaza el ZIP anterior completo y evita acumular archivos de intentos previos.

## Cómo aplicar este precedente en el futuro

- Partir del contenedor funcional conservado, los scripts actuales y las versiones registradas.
- Usar el modelo JSON como fuente de composición y conservar capturas auténticas y notas por separado.
- Generar objetos con PptxGenJS y completar el empaquetado sobre la plantilla PF1; mantener ambos pasos.
- Exportar PDF para comprobar la composición y validar las relaciones y notas.
- Probar una versión nueva en el visor real antes de distribuirla. La confirmación del usuario corresponde a estos archivos concretos, no a cualquier presentación futura.
- Cuando solo se cambie el nombre o se comprima el archivo, conservar los bytes y verificar las huellas, como en esta entrega.
- Conservar `PROCEDIMIENTO_PPTX_KEYNOTE.md`, los scripts, JSON, PNG derivadas, lockfile y la plantilla funcional. Las carpetas de `/tmp` son temporales.

Los intentos con python-pptx y la reexportación PPTX con LibreOffice se mantienen como historial del caso. No reutilizar esos archivos fallidos como el entregable APF2. No se modificaron el código de Spring Boot ni los archivos históricos de SEMANA04.

## Corrección posterior de la aplicación

Después de entregar el ZIP, el usuario autorizó arreglar el bloqueo de la página durante la demostración. El 1 de octubre de 2026 se retiraron de `index.html` una carga duplicada de Bootstrap y una función antigua de reserva. El diagnóstico y las pruebas están en [Correccion_bloqueo_modal.md](../DIAGNOSTICO_MODAL/Correccion_bloqueo_modal.md). La modificación queda registrada en `CAMBIOS_FUENTES_AUTORIZADOS.json`; las huellas originales de la construcción se conservan como historial. Las PPTX, el PDF, el ZIP APF2 y las capturas no se regeneraron ni modificaron por esta corrección.

## Edición posterior del cierre, 2 de octubre de 2026

Por indicación del usuario, la diapositiva 18 pasó a contener únicamente «Gracias por su atención», centrado. Se modificaron directamente su XML, sus relaciones y sus notas dentro del paquete funcional, conservando todas las demás partes byte a byte. No se volvió a guardar la PPTX con python-pptx ni con LibreOffice. Se actualizaron `MODELO_EDITABLE.json`, `MANIFIESTO.json`, el guion y el manejo de alineación vertical del constructor PptxGenJS, para repetir este cierre en futuras generaciones. El resultado actual tiene 245 objetos y 37 imágenes, porque se retiraron las dos imágenes del cierre y sus elementos asociados. Se exportó otra vez el PDF y se rehízo el ZIP. Las huellas citadas arriba documentan la entrega inicial del 1 de octubre; las vigentes están en `COMPATIBILIDAD/ENTREGA_APF2.json`, con la entrega inicial conservada en su historial. El detalle de la modificación está en `COMPATIBILIDAD/REVISION_CIERRE_20261002.json`. Esta edición se revisó en Linux y conserva el contenedor de la versión visualizada en el iPhone.
