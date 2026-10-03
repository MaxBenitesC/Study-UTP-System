# Avance guardado: Veterinaria Chumpitaz, SEMANA08

Última actualización: **2 de octubre de 2026, 12:55, America/Lima**.

Este archivo permite retomar la conversación y el trabajo sin reconstruirlos desde cero. Describe las decisiones del usuario, los entregables, su ubicación, las explicaciones preparadas y los pendientes. Al continuar, leer primero este documento y comprobar si el usuario modificó archivos desde esta fecha.

## Punto exacto donde nos quedamos

El usuario pidió guardar el avance para continuar mañana. El informe y la presentación están preparados; el bug del modal está corregido; los guiones de exposición están guardados. Se empaquetaron el código corregido, el informe PDF, la PPTX y una copia PDF de las diapositivas. La última aclaración al usuario fue que **el PDF del informe es un documento distinto del PDF de la presentación**, y ambos estaban incluidos en el paquete.

**Detalle encontrado al guardar este checkpoint:** el paquete solicitado y creado se llamaba `VeterinariaChumpitaz_Grupo6.zip`, pero el archivo existente ahora se llama **`SEMANA08/VeterinariaChumpitaz_Grupo5.zip`**. Su SHA-256 coincide exactamente con el registro del ZIP Grupo6. El `LEEME.txt` interno todavía dice Grupo 6. No se conoce el motivo del cambio de nombre; no atribuirlo al usuario como hecho comprobado ni cambiarlo automáticamente. Confirmar el grupo correcto antes de preparar una nueva entrega o corregir nombres y documentación.

## Preferencias e instrucciones del usuario

- Trabajamos en Linux; el usuario utiliza nvim y necesita explicaciones docentes, sencillas y visuales sobre Spring Boot y Bootstrap.
- El usuario inicialmente pidió analizar sin modificar; posteriormente autorizó expresamente corregir el bloqueo del modal para la demostración. Esa corrección ya se realizó. Las consultas recientes fueron explicaciones, preparación de guiones y empaquetado; no autorizan inventar funcionalidades nuevas para aparentar más avance.
- Exposición universitaria para cuatro integrantes. El reparto se hace por temas completos, no por igual número de diapositivas.
- La PPTX tiene **18 diapositivas**. Portada sin rótulos «Avance 2», «SEMANA08» u otros similares. Títulos visibles sin numeración.
- No poner nombres de responsables de exposición en las diapositivas. Los integrantes figuran en la portada, pero no se asigna quién expone cada parte.
- La diapositiva 18 debe contener únicamente **«Gracias por su atención»**; se retiró la invitación a preguntas.
- La parte del usuario es **Interfaz y demostración, diapositivas 13–17**. Primero explica las cinco láminas y después hace la demostración completa en vivo.
- El usuario pidió un guion sencillo para el compañero que inicia, **diapositivas 1–5**. Ese pedido posterior no coincide exactamente con los límites del reparto inicial; conservar ambos registros y no inventar cómo quedó asignada la diapositiva 6.
- No publicar en UTP, enviar WhatsApp o realizar entregas por el usuario sin instrucción explícita. No se realizaron esas acciones.

## Entregables y diferencia entre los PDF

| Archivo actual | Contenido y estado |
|---|---|
| [Informe_Veterinaria_Chumpitaz_hasta_diagramas.pdf](SEMANA08/INFORME/Informe_Veterinaria_Chumpitaz_hasta_diagramas.pdf) | **Informe académico de 26 páginas**, ampliado hasta el capítulo 18. Es el informe que el usuario quería incluir en el ZIP. |
| [Informe_Veterinaria_Chumpitaz_hasta_diagramas.docx](SEMANA08/INFORME/Informe_Veterinaria_Chumpitaz_hasta_diagramas.docx) | Word editable del mismo informe. |
| [Informe_Veterinaria_Chumpitaz_hasta_diagramas.md](SEMANA08/INFORME/Informe_Veterinaria_Chumpitaz_hasta_diagramas.md) | Fuente de texto e imágenes para reconstruir el informe. |
| [APF2_Veterinaria_Chumpitaz.pptx](SEMANA08/PRESENTACION/APF2_Veterinaria_Chumpitaz.pptx) | Presentación editable final, 18 diapositivas. |
| [APF2_Veterinaria_Chumpitaz.pdf](SEMANA08/PRESENTACION/APF2_Veterinaria_Chumpitaz.pdf) | **PDF de las 18 diapositivas**. No sustituye al informe académico. |
| [VeterinariaChumpitaz_Grupo5.zip](SEMANA08/VeterinariaChumpitaz_Grupo5.zip) | Paquete existente al guardar este avance. Fue creado y verificado con el nombre Grupo6; véase la discrepancia registrada arriba. |
| [APF2_Veterinaria_Chumpitaz.zip](SEMANA08/APF2_Veterinaria_Chumpitaz.zip) | Paquete anterior: solamente PPTX y PDF de las diapositivas. **No contiene el proyecto ni el informe.** |

El paquete existente del grupo contiene:

```text
VeterinariaChumpitaz_Grupo5.zip
├── Veterinaria/
│   ├── pom.xml
│   ├── mvnw
│   ├── mvnw.cmd
│   ├── .mvn/wrapper/maven-wrapper.properties
│   ├── src/main/...
│   ├── src/test/...
│   └── archivos auxiliares del proyecto
├── Informe_Veterinaria_Chumpitaz.pdf       ← informe académico
├── APF2_Veterinaria_Chumpitaz.pptx         ← presentación editable
├── APF2_Veterinaria_Chumpitaz.pdf          ← PDF de las diapositivas, extra
└── LEEME.txt                              ← arranque y alcance
```

Se incluyeron 15 archivos del proyecto. Se excluyeron `target/` y la configuración de editores/IDE. El Maven Wrapper y `application.properties` sí están incluidos. El informe usa un nombre abreviado dentro del ZIP, pero sus bytes son idénticos al PDF académico de `INFORME/`.

**Comprobación de este checkpoint:** integridad del ZIP correcta; las tres piezas documentales coinciden byte por byte con sus fuentes actuales; el HTML del paquete contiene una única carga de Bootstrap JS.

SHA-256 del ZIP actual, igual al registrado bajo el nombre Grupo6:

```text
806d9aaa5d016e153e191c20bc81d6fe11ba71276e177a9ae4e6cfe271845c14
```

Registro de creación: [VERIFICACION_VeterinariaChumpitaz_Grupo6.json](SEMANA08/VERIFICACION_VeterinariaChumpitaz_Grupo6.json). Este registro conserva el nombre original; no presentarlo como prueba de que el archivo Grupo6 sigue existiendo.

## Informe: qué se terminó y qué falta

La base entregada en PF1 está en `SEMANA04/MEJORADO/`. Se comprobó la correspondencia entre el Word y el PDF del avance anterior. Se recuperó la tipografía y la paleta verde/naranja del documento previo.

El informe actual conserva los capítulos 1–13 y agrega:

14. Project Charter.
15. Diagramas de casos de uso.
16. Diagrama de secuencia.
17. Diagrama de clases.
18. Diagrama Entidad–Relación, DER.

El DER fue elaborado como **diseño propuesto**. El informe distingue el diseño de la aplicación actual y evita presentar como implementados el panel administrativo, catálogo de productos, flujo de cuatro etapas o métricas de pruebas que no están comprobados.

La versión preparada termina en el punto 18, según el alcance pedido. Si más adelante el usuario solicita el informe integral, faltan el capítulo 19 —aplicativo, capturas y descripción—, conclusiones, recomendaciones y bibliografía completa. No dar esos apartados por terminados.

Detalles y reconstrucción: [README del informe](SEMANA08/INFORME/README.md). Material oficial local: [rúbrica APF2](SEMANA08/Rúbrica%20Avance%20de%20Proyecto%20Final%202_LCVMQU_SZKCEC.docx) y [TareaUml.pdf](SEMANA08/TareaUml.pdf).

## Presentación y compatibilidad con iPhone/Keynote

La PPTX inicial se veía en LibreOffice, pero Keynote/iPhone la rechazaba. El archivo de PF1 en `SEMANA04/MEJORADO/Avance01_Veterinaria_Chumpitaz.pptx` sí funcionaba.

La solución utilizada fue construir objetos con **PptxGenJS 3.12.0** e incorporarlos al contenedor interno de la PPTX funcional de PF1, conservando sus patrones, diseño y tema. Se prepararon una versión editable y una alternativa visual; el usuario confirmó que ambas se podían ver y eligió la editable.

**No se aisló la causa exacta del rechazo original.** No atribuirla a una sola propiedad, a JPEG o a python-pptx en general. La solución probada combinó generador y contenedor de PF1.

La edición posterior del cierre modificó directamente tres partes Open XML de la diapositiva 18. Las otras 17 diapositivas permanecieron intactas. El estado actual tiene **245 objetos y 37 imágenes**. Algunos registros iniciales hablan de 254 objetos y 39 imágenes; son cifras históricas previas al cierre simplificado.

La apertura en el iPhone se confirmó antes de esa edición del cierre. La revisión final del cierre se comprobó en Linux; no afirmar que se volvió a probar en el iPhone.

Para continuar, **no regenerar ni volver a guardar la PPTX final con python-pptx o con el filtro PowerPoint de LibreOffice sin necesidad**. Leer antes [PROCEDIMIENTO_PPTX_KEYNOTE.md](SEMANA08/PRESENTACION/PROCEDIMIENTO_PPTX_KEYNOTE.md), incluidas las actualizaciones posteriores. LibreOffice se utilizó para exportar el PDF.

Archivos útiles:

- [MODELO_EDITABLE.json](SEMANA08/PRESENTACION/COMPATIBILIDAD/MODELO_EDITABLE.json): composición y notas.
- [ENTREGA_APF2.json](SEMANA08/PRESENTACION/COMPATIBILIDAD/ENTREGA_APF2.json): huellas de la presentación y su historial.
- [VERIFICACION.md](SEMANA08/PRESENTACION/VERIFICACION.md): verificaciones y revisión del cierre.
- `SEMANA08/PRESENTACION/COMPATIBILIDAD/RESPALDO_ANTES_CIERRE_20261002/`: respaldo anterior al cierre simplificado.

## Proyecto corregido y arranque

Proyecto fuente actual: [SEMANA08/Veterinaria/veterinaria](SEMANA08/Veterinaria/veterinaria).

Configuración observada: Spring Boot 4.1.1, Java 21, Maven Wrapper; dependencias Web MVC, Thymeleaf, DevTools y Spring Cloud Starter. La presencia de Spring Cloud no significa que exista una arquitectura de microservicios implementada.

Desde la raíz del curso:

```bash
cd SEMANA08/Veterinaria/veterinaria
bash ./mvnw spring-boot:run
```

Visitar `http://localhost:8080/` y mantener abierta la terminal. Dentro del ZIP la carpeta es directamente `Veterinaria/`; allí se ejecuta el mismo comando con el wrapper. Se usa `bash ./mvnw` porque el archivo fuente no tiene permiso de ejecución.

No se comprobó en este checkpoint si hay un servidor actualmente en ejecución. No asumir que seguirá levantado mañana.

### Corrección del bloqueo de la página

La causa comprobada fue la carga duplicada de `bootstrap.bundle.min.js`, que generaba dos fondos de modal. Después de confirmar quedaba un fondo y el cuerpo seguía bloqueado.

Se corrigió únicamente el bloque final de scripts de `index.html`:

- Una sola carga de Bootstrap JS.
- Eliminación de la antigua función inline `procesarReserva`.
- Conservación de `/reserva.js` como procesamiento del formulario.

Se verificaron apertura/cierre, X, Escape, clic fuera, confirmación, cierre del comprobante y reapertura del formulario en escritorio y emulación móvil. No hubo fondos residuales ni errores JavaScript al terminar las pruebas. La prueba móvil fue emulación de navegador, no un teléfono físico.

Evidencias: [Correccion_bloqueo_modal.md](SEMANA08/DIAGNOSTICO_MODAL/Correccion_bloqueo_modal.md), `antes.json` y `despues.json`. Huella autorizada: [CAMBIOS_FUENTES_AUTORIZADOS.json](SEMANA08/PRESENTACION/CAMBIOS_FUENTES_AUTORIZADOS.json).

Las notas iniciales de la diapositiva 16 conservan una referencia a la incidencia pendiente. La corrección documentada y el guion nuevo son posteriores; no repetir ese estado antiguo como si el bug siguiera pendiente.

## Alcance real y respuesta sobre casos de uso

El controlador sirve las vistas mediante GET. JavaScript recoge los campos, construye un objeto, lo guarda en `sessionStorage`, cierra el modal, reinicia el formulario y abre `/confirmacion.html` en otra pestaña. El comprobante recupera los datos y permite abrir la impresión del navegador.

**Todavía no hay envío de solicitudes al servidor, persistencia en base de datos, agenda real, autenticación ni gestión administrativa implementada.**

| Caso de uso del UML | Estado para explicar al docente |
|---|---|
| Consultar información | Parcial: contenidos y servicios visibles; falta completar horarios/contacto verificados. |
| Registrar propietario y mascota | Captura de datos implementada en el formulario; registro permanente pendiente. |
| Seleccionar servicio, fecha y horario | Selección de servicio, fecha y turno implementada; no comprueba disponibilidad ni asigna hora exacta. |
| Enviar solicitud de cita | Parcial: recorrido local y comprobante; recepción y almacenamiento en el servidor pendientes. |
| Ver catálogo de productos | Pendiente. Las tarjetas actuales son de servicios. |
| Consultar estado de solicitud | Pendiente. El comprobante no consulta estados de una agenda. |
| Iniciar sesión | Pendiente. |
| Revisar, confirmar, cancelar y reprogramar citas | Gestión administrativa pendiente. |
| Administrar usuarios | Pendiente. |
| Actualizar información de servicios/productos desde la aplicación | Pendiente. Actualmente se cambia editando el código. |

Precisiones para la demostración:

- El botón «Confirmar y agendar» genera el comprobante; no demuestra confirmación administrativa.
- Cerrar el comprobante no cancela una cita.
- El código CHUMP se genera aleatoriamente y no tiene unicidad verificada en una BD.
- `required` comprueba obligatoriedad; no implementa todas las reglas del negocio. El teléfono no tiene validación específica y la fecha no limita días pasados.
- El comprobante puede mostrar datos de ejemplo cuando se abre sin una solicitud previa; demostrar siempre desde el formulario.
- `window.print()` abre la impresión del navegador, que ofrece guardar PDF. No se implementó generación de PDF en el servidor.
- WhatsApp prepara un enlace con un número de muestra; no hay envío automático. No enviar mensajes en la demostración.
- Los botones de categoría del catálogo no tienen filtrado implementado. Las tarjetas tampoco preseleccionan el servicio al abrir el formulario.
- Las cifras promocionales de la portada no son resultados medidos del proyecto.

## Guiones, reparto y demostración

Guiones preparados:

- [SPEECH_INTERFAZ_Y_DEMOSTRACION.md](SEMANA08/PRESENTACION/SPEECH_INTERFAZ_Y_DEMOSTRACION.md): parte del usuario, diapositivas 13–17, explicación de cada imagen, recorrido en vivo, preparación y respuestas. Texto amplio de unas 1 390 palabras; estimación de 12–15 minutos incluyendo acciones, a confirmar ensayando.
- [SPEECH_INICIO_DIAPOSITIVAS_1_A_5.md](SEMANA08/PRESENTACION/SPEECH_INICIO_DIAPOSITIVAS_1_A_5.md): guion sencillo para el compañero que inicia, unas 493 palabras, alrededor de 4–5 minutos con pausas.
- [REPARTO_EXPOSICION_4_BLOQUES.md](SEMANA08/PRESENTACION/REPARTO_EXPOSICION_4_BLOQUES.md): reparto por temas, sin responsables dentro de la PPTX. El usuario manda la encuesta al equipo por su cuenta.

Reparto inicialmente acordado: 2–4 contexto/casos de uso; 5–6 clases/DER; 7–12 secuencia y funcionamiento técnico; 13–17 interfaz/demostración. Portada y Gracias fuera del reparto. Posteriormente se pidió un guion para que el amigo cubra 1–5; no asumir el reparto definitivo de todo el equipo.

Recorrido preparado para la demostración, **después de explicar la diapositiva 17**:

1. Navegar a Especialidades y abrir el formulario.
2. Opcionalmente mostrar el aviso de campos obligatorios.
3. Completar datos ficticios, una fecha futura y un turno.
4. Confirmar y comparar los datos del comprobante con los ingresados.
5. Mostrar la vista previa de impresión y cancelar para continuar.
6. Conservar la pestaña del comprobante. En la principal activar el modo adaptable de Firefox (`Ctrl + Shift + M`) a 390 × 844 y mostrar inicio/formulario.
7. Activar también el modo adaptable en la pestaña del comprobante y desplazarse hasta sus controles.
8. Cerrar el comprobante, volver a abrir el formulario y mostrar que la página sigue respondiendo.
9. Regresar a la PPTX, avanzar a la 18 y decir únicamente «Gracias por su atención».

## Explicación de Bootstrap y qué código mostrar

El usuario necesitaba entender que el fragmento de Bootstrap controla **las tarjetas de Especialidades de la web**, no las tres capturas colocadas en una diapositiva.

```html
<div class="row g-4">
    <div class="col-12 col-md-6 col-lg-4">
        <div class="card h-100 animal-card">
```

- `row`: contenedor de las seis columnas/tarjetas; puede producir varias filas visibles.
- Bootstrap usa doce partes de ancho. `col-12` ocupa todo; `col-md-6` la mitad; `col-lg-4` un tercio. Los números indican ancho ocupado, no cantidad de tarjetas.
- En este código: menos de 768 px, una tarjeta por fila; 768–991 px, dos; desde 992 px, tres. Depende del ancho de ventana, no de la marca del dispositivo.
- `g-4`: separación horizontal y vertical, nivel 4 de la escala; no significa cuatro tarjetas ni cuatro píxeles.
- `card`: estructura del componente; `h-100`: altura del contenedor; `animal-card`: clase propia de `estilo.css`.

Apoyo visual creado: [EXPLICACION_VISUAL_BOOTSTRAP.html](SEMANA08/PRESENTACION/EXPLICACION_VISUAL_BOOTSTRAP.html). Abrir en Firefox y probar 390, 900 y 1200 px. Es un esquema didáctico independiente, no una modificación de la aplicación. Se comprobó la sintaxis JavaScript; no se registró una revisión visual automatizada de ese apoyo.

Archivo a enseñar en nvim: `SEMANA08/Veterinaria/veterinaria/src/main/resources/templates/index.html`.

| Salto en nvim | Qué mostrar |
|---|---|
| `14G` | Carga del CSS Bootstrap 5.3.3 desde CDN. |
| `118G` | `row g-4`, columnas adaptables y tarjeta. Fragmento de la diapositiva 14. |
| `137G` | Botón con `data-bs-toggle="modal"` y destino `#modalReserva`. |
| `338G` | Modal con `id="modalReserva"`. |
| `446G` | Única carga del bundle JavaScript de Bootstrap. |

`estilo.css` sirve para explicar personalización visual; el archivo principal para demostrar uso de Bootstrap es `index.html`.

## Explicación de application.properties

El profesor estaba revisando ese archivo y el usuario observó que otros grupos tenían más líneas. Se explicó que su contenido actual es:

```properties
spring.application.name=veterinaria
```

Spring Boot utiliza valores predeterminados, como puerto 8080 y detección de plantillas en `src/main/resources/templates`. El proyecto todavía no tiene una conexión SQL configurada, por lo que no contiene `spring.datasource.url`, usuario o contraseña. No se añadieron líneas cosméticas ni una conexión ficticia. La cantidad de líneas no prueba funcionalidades; el avance limitado del backend debe explicarse con claridad.

Respuesta sugerida al docente: «Nuestro archivo configura el nombre de la aplicación y utilizamos los valores predeterminados para el servidor y Thymeleaf. En este avance, la solicitud se conserva temporalmente en el navegador. La conexión a una base de datos es una parte pendiente del desarrollo».

Referencias oficiales consultadas: [servidor y puerto](https://docs.spring.io/spring-boot/how-to/webserver.html#howto.webserver.change-port), [plantillas](https://docs.spring.io/spring-boot/reference/web/servlet.html), [configuración SQL](https://docs.spring.io/spring-boot/reference/data/sql.html) y [cuadrícula Bootstrap](https://getbootstrap.com/docs/5.3/layout/grid/).

## Cómo retomar mañana

1. Leer este checkpoint y la nueva instrucción del usuario. No regenerar entregables ya terminados si no se pide un cambio.
2. Revisar la discrepancia Grupo5/Grupo6 antes de renombrar o compartir un nuevo ZIP. El paquete actual y el LEEME interno no coinciden en el número de grupo.
3. Si el usuario continúa preparando su exposición, empezar por el guion 13–17 y ensayar el recorrido en vivo. Ajustar duración cuando se conozca el tiempo asignado.
4. Si solicita completar el informe, partir del DOCX/MD actual e identificar los apartados todavía pendientes; preservar el formato recuperado de PF1.
5. Si solicita nuevas funciones de backend, planificar persistencia, recepción de solicitudes, validación y gestión; no afirmar que esos cambios ya existen.
6. Si solicita editar la PPTX, aplicar el procedimiento de compatibilidad y mantener el cierre simple.

No se subieron entregables a UTP ni se enviaron al grupo desde herramientas. El cambio realizado para este checkpoint consiste en guardar esta memoria y enlazarla desde el README del curso.
