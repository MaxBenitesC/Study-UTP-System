# Informe de la Veterinaria Chumpitaz: hasta los diagramas

Versión del 30 de septiembre de 2026. Conserva la base entregada en PF1 (capítulos 1–13) y la amplía hasta el capítulo 18.

El formato se corrigió para recuperar la familia DejaVu Serif y la paleta verde y naranja del PDF de PF1. La portada reutiliza el formato del Word de `SEMANA04/MEJORADO`. Se conserva el rótulo actual «INFORME DEL PROYECTO» y un índice automático con páginas actualizadas.

## Archivos principales

| Archivo | Uso |
|---|---|
| [PDF](Informe_Veterinaria_Chumpitaz_hasta_diagramas.pdf) | Leer y revisar la versión paginada del informe. |
| [Word](Informe_Veterinaria_Chumpitaz_hasta_diagramas.docx) | Editar el documento en Word o LibreOffice. |
| [Markdown](Informe_Veterinaria_Chumpitaz_hasta_diagramas.md) | Fuente completa de texto e imágenes para reconstruir la versión. |
| [DER en PNG](DIAGRAMAS/DER_Veterinaria_Chumpitaz.png) | Insertar el nuevo diagrama en una presentación. |
| [DER en SVG](DIAGRAMAS/DER_Veterinaria_Chumpitaz.svg) | Versión vectorial para ampliar el diagrama conservando nitidez. |
| [DER en Graphviz](DIAGRAMAS/DER_Veterinaria_Chumpitaz.dot) | Editar las entidades y relaciones del nuevo diagrama. |
| [Procedencia](FUENTES/LEEME_FUENTES.md) | Comprobaciones sobre el ZIP, Word/PDF de PF1 y búsqueda del Markdown antiguo. |

## Contenido añadido

14. Project Charter: información general, justificación, objetivos, alcance, interesados, recursos, hitos y riesgos.
15. Casos de uso: actores, funciones, relaciones de inclusión y vínculo con el prototipo.
16. Secuencia: seis participantes, registro de solicitud y actualización administrativa.
17. Clases: responsabilidades, asociaciones y multiplicidades del UML recibido.
18. DER: entidades, PK/FK, cardinalidades y decisiones pendientes de implementación.

El DER es un **diseño propuesto**. La aplicación actual sirve páginas con Spring Boot y Thymeleaf, y el comprobante conserva datos temporalmente en `sessionStorage`. El documento distingue estos comportamientos del procesamiento y la persistencia previstos en los diagramas.

El Project Charter compartido por el compañero se conserva como referencia; se actualiza su contenido en el informe porque el panel administrativo, el catálogo de productos, el flujo de cuatro pasos y las metas de prueba aún no están verificados como funciones o resultados del prototipo actual.

## Reconstruir el Word y PDF

La fuente para reconstruir es el Markdown completo. Requisitos: `pandoc`, `libreoffice`, Python 3 con `python-docx` y `python3-uno`. Para regenerar el DER también se requiere Graphviz (`dot`).

Desde la raíz del curso:

```bash
python3 SEMANA08/INFORME/construir_informe_hasta_diagramas.py
```

Si se desea separar la generación de Word y la actualización del índice / exportación:

```bash
python3 SEMANA08/INFORME/construir_informe_hasta_diagramas.py --prepare-only
python3 SEMANA08/INFORME/construir_informe_hasta_diagramas.py --export-only
```

El script utiliza un perfil temporal aislado de LibreOffice, comprueba el contenido de las tablas antes de exportar y genera un índice nativo con páginas reales. No requiere modificar ni abrir el código del aplicativo.

También exporta en modo de solo lectura el Word histórico a `FUENTES/REVISION_FORMATO/PF1_exportado_directamente_del_Word.pdf`, como comprobación de la correspondencia con el PDF original. El informe actual es el DOCX/PDF principal; las versiones archivadas en `REVISION_FORMATO` sirven únicamente para comparar el diseño.

La regeneración reemplaza los DOCX/PDF de esta carpeta. Si se hacen cambios directamente en Word, deben trasladarse al Markdown antes de regenerar o conservarse en otra copia.

## Continuación del informe

Esta versión termina en el punto 18, según la solicitud de completar hasta los diagramas. Todavía faltan el capítulo 19 (aplicativo, capturas y descripción), las conclusiones, las recomendaciones y la bibliografía completa para la versión integral. La [presentación de 18 diapositivas](../PRESENTACION/Veterinaria_Chumpitaz.pptx) ya está elaborada, con [copia en PDF](../PRESENTACION/Veterinaria_Chumpitaz.pdf) y notas de exposición independientes de la persona que exponga.

Los archivos originales de SEMANA04 y el código de la aplicación no se modificaron. No se realizó ninguna publicación ni entrega en UTP.
