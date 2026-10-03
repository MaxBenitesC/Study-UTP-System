# Procedencia del informe de la Veterinaria Chumpitaz

Revisión realizada el 30 de septiembre de 2026 para identificar la base entregada en PF1 y continuar el informe del proyecto.

## Resultado comprobado

- El ZIP entregado en SEMANA04 contiene un PDF y una PPT. No contiene un DOCX ni un Markdown.
- El PDF del ZIP es idéntico, byte por byte, a `SEMANA04/MEJORADO/Avance01_Veterinaria_Chumpitaz.pdf`.
- Al exportar nuevamente `SEMANA04/MEJORADO/Avance01_Veterinaria_Chumpitaz.docx`, el PDF resultante tiene las mismas 14 páginas y exactamente el mismo texto extraído que el PDF entregado.
- El informe entregado contiene los capítulos 1–13 y termina en **13.10. Arquitectura propuesta para el siguiente avance**.
- `SEMANA04/Avance1Marcos de Desarrollo Web.docx` es una versión anterior y distinta. Incluye **14. Conclusiones**, **15. Recomendaciones** y referencias bibliográficas.

## Revisión anterior encontrada en el historial

La sesión de Codex que revisó el documento original registró cuatro enlaces bibliográficos con el parámetro `utm_source=chatgpt.com`. Ese parámetro sigue presente en los enlaces del Word original y no aparece en el Word de MEJORADO. No se identificó una frase del informe que dijera «hecho con IA».

En ese tramo del historial, Codex generó el Word mejorado mediante un script Python con la biblioteca de documentos Word. Un script posterior, denominado `ajustar_al_esquema_docente.py`, abrió el DOCX y eliminó el contenido desde **14. CONCLUSIONES** hasta el final del cuerpo del documento. También reconstruyó el índice con los 13 apartados solicitados.

El historial de Gemini registra una exportación directa del DOCX mejorado a PDF mediante LibreOffice. Las acciones recuperadas explican el proceso DOCX → PDF; no muestran una fuente Markdown del informe en ese proceso concreto.

Esta comprobación confirma el cambio que se recordó durante la conversación: existió una versión con conclusiones, recomendaciones y referencias, y después se dejó únicamente hasta el punto 13. No permite afirmar que nunca haya existido otra transcripción temporal o una copia en otro equipo.

## Búsqueda del Markdown antiguo

Se revisaron:

- Archivos de `/home/ilkay/Documentos/UTP`, incluyendo archivos ocultos e ignorados por Git, por nombre y por contenido relacionado con el proyecto.
- El historial de todas las referencias locales de Git, incluidos cambios y eliminaciones de archivos Markdown.
- Archivos Markdown contenidos en los 20 ZIP encontrados en UTP.
- Las sesiones de Codex relacionadas con los archivos del proyecto.
- Los registros y artefactos Markdown disponibles de Gemini relacionados con esos archivos.

No se localizó un Markdown antiguo que contenga el informe completo. [AVANCE_SEMANA_01_A_05.md](../../../AVANCE_SEMANA_01_A_05.md) sí existía: es un resumen del curso que menciona los entregables de SEMANA04, no la transcripción del informe.

## Transcripción permanente creada ahora

[BASE_PF1_TRANSCRITA.md](BASE_PF1_TRANSCRITA.md) se creó el **30 de septiembre de 2026**, mediante una transcripción del DOCX de MEJORADO con Pandoc. No es un Markdown antiguo encontrado ni una reconstrucción basada en recuerdos.

Se conservan:

- La portada y el contenido del documento entregado.
- Los capítulos 1–13, con sus subapartados y tablas.
- El índice histórico de PF1, cuyas páginas corresponden al PDF original de 14 páginas.
- Siete imágenes extraídas del Word en `MEDIA_PF1/media/`: logotipo, organigrama y cinco maquetas. Todas las rutas de imagen de la transcripción se verificaron.

El índice histórico no deberá reutilizarse con sus números de página después de ampliar el documento. En la versión nueva se generará un índice con títulos y páginas reales, siguiendo el estilo de la imagen de referencia del usuario.

## Archivos que deben tomarse como referencia

| Archivo | Función |
|---|---|
| [ZIP de PF1](../../../SEMANA04/Avance01_Veterinaria_Chumpitaz.zip) | Comprobación del material entregado. |
| [DOCX de MEJORADO](../../../SEMANA04/MEJORADO/Avance01_Veterinaria_Chumpitaz.docx) | Fuente editable que corresponde al PDF del ZIP. |
| [PDF de MEJORADO](../../../SEMANA04/MEJORADO/Avance01_Veterinaria_Chumpitaz.pdf) | Referencia de la versión entregada y su paginación. |
| [Word original](<../../../SEMANA04/Avance1Marcos de Desarrollo Web.docx>) | Versión anterior; permite consultar las conclusiones y referencias que luego se retiraron. |
| [BASE_PF1_TRANSCRITA.md](BASE_PF1_TRANSCRITA.md) | Copia Markdown nueva del contenido entregado; sirve para conservar la base antes de ampliarla. |

## Continuación prevista del informe

La nueva versión conservará la base de PF1 y documentará sus actualizaciones. El orden de los nuevos apartados seguirá la referencia enviada:

14. Project Charter.
15. Diagramas de casos de uso.
16. Diagrama de secuencia.
17. Diagrama de clases.
18. Diagrama de Entidad–Relación (DER).
19. Aplicativo.
    - 19.1. Pantallazos del software.
    - 19.2. Descripción de la aplicación.

Después se incluirán conclusiones, recomendaciones y bibliografía. Las páginas se definirán al construir y revisar el DOCX/PDF; no se copiará la paginación de la imagen de ejemplo.

La referencia incluye una matriz de requerimientos y subapartados de maquetación que no están desarrollados de la misma forma en PF1. Se incorporarán de manera coherente en la versión nueva, sin copiar los saltos de numeración del ejemplo. El DER no está entre los tres UML recibidos; debe identificarse como propuesta si se elabora a partir del modelo de clases.

Los archivos de SEMANA04 y el código de la aplicación se conservaron sin modificaciones. Al terminar la búsqueda inicial todavía no se habían creado el nuevo DOCX/PDF ni una PPT.

## Ampliación realizada después de recuperar la base

El 30 de septiembre de 2026 se construyó una versión nueva del informe hasta el punto 18:

- Se conserva el contenido de los capítulos 1–13 de la base entregada. La portada identifica el documento como informe del proyecto y el índice se reconstruye para la versión ampliada.
- Se añade **14. Project Charter**, ajustado al prototipo disponible. La imagen compartida por el compañero se conserva como referencia sin modificaciones en `Project_Charter_companero_referencia.png`.
- Se incorporan **15. Casos de uso**, **16. Secuencia** y **17. Clases**, con las tres imágenes UML y una explicación que distingue el diseño de las funciones implementadas.
- Se elabora **18. DER lógico propuesto**, a partir del UML de clases. No se afirma que exista una base de datos implementada. Su fuente editable es Graphviz (`.dot`) y se conservan versiones SVG y PNG.
- El contenido nuevo se conserva por separado en [APARTADOS_14_A_18.md](APARTADOS_14_A_18.md) y se incorpora a la fuente completa [Informe en Markdown](../Informe_Veterinaria_Chumpitaz_hasta_diagramas.md).
- Se generan un DOCX editable y un PDF con índice automático, puntos guía y números de página actualizados. El procedimiento queda en [construir_informe_hasta_diagramas.py](../construir_informe_hasta_diagramas.py).

El apartado 14 documenta la actualización técnica del 13.10 histórico: actualmente se utilizan Spring Boot y Thymeleaf para servir las páginas, mientras la persistencia y la gestión administrativa siguen propuestas. La base histórica no se reescribe como si esas decisiones ya se hubieran tomado en PF1.

Esta ampliación termina en los diagramas. El capítulo 19, las conclusiones, las recomendaciones y la bibliografía completa corresponden a una continuación posterior. La PPT permanece pendiente. No se realizó ninguna publicación ni entrega en UTP.

## Corrección del diseño y nueva comprobación de la exportación

Tras comparar las portadas, se comprobó que el DOCX de `SEMANA04/MEJORADO` ya contenía los colores verdes y naranja, las jerarquías tipográficas y el espaciado del informe original. La primera ampliación conservó el texto, pero cambió la presentación al aplicar una fuente Liberation Sans y texto negro. Ese cambio fue introducido por la reconstrucción del documento nuevo.

Se exportó nuevamente el DOCX histórico en modo de solo lectura. El resultado se conserva en [PF1 exportado directamente del Word](REVISION_FORMATO/PF1_exportado_directamente_del_Word.pdf). La comprobación verificó:

- Texto extraído con distribución y saltos de página idénticos al PDF de PF1, en sus 14 páginas.
- Portada renderizada con dimensiones y píxeles idénticos a la portada del PDF original.
- Mismo tamaño de archivo de 749 756 bytes. Esta coincidencia de tamaño no se toma por sí sola como una comprobación de igualdad binaria.

El PDF histórico utiliza la familia DejaVu Serif. El generador del informe ampliado la especifica ahora de manera explícita, reutiliza las propiedades de los trece párrafos de la portada original y aplica su paleta: texto `18312B`, encabezado `0D5F4B`, título principal `073D31`, acento naranja `F59E42` y texto secundario `5E746D`. El rótulo actual sigue siendo «INFORME DEL PROYECTO».

La versión ampliada corregida mantiene 26 páginas y los capítulos 1–18. Su índice se comprobó nuevamente contra la paginación final. La versión anterior de tipografía Sans queda archivada en `REVISION_FORMATO/Version_previa_tipografia_sans.docx` y `.pdf`, únicamente para comparación. Los archivos que deben revisarse son los DOCX/PDF principales de `INFORME`.

## Registro de Gemini aportado por el usuario

El usuario compartió posteriormente un registro técnico de Gemini / Antigravity correspondiente al 1 de septiembre de 2026. Ese registro describe la edición directa del XML del DOCX y PPTX para dejar los cuatro integrantes oficiales, la exportación del DOCX a PDF mediante `libreoffice --headless --convert-to pdf` y el empaquetado del PDF y PPTX en el ZIP de entrega.

La secuencia descrita es **edición del Word → exportación a PDF → empaquetado**. En ese tramo no se utiliza un Markdown ni se describe una exportación manual. Esta información proviene del registro que aportó el usuario y coincide con las comprobaciones locales del contenido del ZIP, el texto del PDF y la reproducción de su portada al exportar el Word de MEJORADO.
