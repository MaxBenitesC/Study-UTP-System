# Especificación de construcción de la presentación: Veterinaria Chumpitaz

Documento de trabajo para construir y revisar una presentación universitaria de **18 diapositivas**. Este archivo define el contenido, la composición visual, las evidencias y las notas de exposición. No constituye la PPT ni el informe Word que solicita la rúbrica.

## Decisiones del usuario que deben respetarse

- La presentación tendrá exactamente 18 diapositivas.
- La primera será la portada y la última mostrará «Gracias por su atención».
- El título de portada será «Plataforma web para la Veterinaria Chumpitaz».
- La portada no mostrará «Avance 2», «APF2», «Semana 08», número de semana, número de entrega ni etiquetas equivalentes.
- Ninguna diapositiva mostrará números de diapositiva, prefijos como «01», «Slide 7» o indicadores «7/18». Los identificadores S01–S18 de este documento son referencias internas de construcción.
- Cada diapositiva tendrá un título principal y títulos propios para sus imágenes.
- Las diapositivas de contenido tendrán dos o tres imágenes. Dos recortes diferentes de un mismo UML o de una misma captura son válidos cuando explican partes distintas.
- La portada tendrá una composición propia. El cierre usará dos miniaturas discretas.
- El reparto se hará por bloques temáticos completos, no por cantidades iguales de diapositivas.
- La PPT no identificará quién expone cada bloque. No agregar nombres de responsables en títulos, captions, etiquetas, pies de página, notas del presentador ni metadatos de las slides.
- La portada conservará la lista de integrantes como autoría del proyecto, sin asignarles partes. El cierre solo identificará al equipo.
- Los nombres asociados con bloques en este MD son una propuesta interna y flexible. Cualquier compañero podrá asumir otro bloque sin editar la PPT.
- Las capturas existentes bastan para construir esta versión. Los detalles se obtendrán de los archivos disponibles.
- Durante la construcción se conservarán los originales. Este encargo no autoriza cambios en el código del proyecto.

## Audiencia, propósito y nivel de explicación

### Audiencia principal

El docente del curso Marcos de Desarrollo Web y estudiantes universitarios de Ingeniería de Sistemas y Software. La audiencia conoce o está aprendiendo HTML, CSS, Java y conceptos de programación, pero no debe suponerse dominio de Spring, Thymeleaf ni toda la notación UML.

### Propósito académico

Demostrar que el equipo puede conectar una problemática, un diseño de sistema y una implementación web concreta. El docente debe poder reconocer las evidencias de la rúbrica y distinguir las funcionalidades actuales de las propuestas de desarrollo.

La presentación debe permitir responder estas preguntas:

1. ¿Qué problema aborda la plataforma?
2. ¿Qué puede hacer cada actor en el sistema diseñado?
3. ¿Qué entidades y relaciones necesita ese sistema?
4. ¿Cómo se comunicarían sus componentes para solicitar y gestionar una cita?
5. ¿Qué parte funciona hoy con Spring, Thymeleaf, Bootstrap y JavaScript?
6. ¿Qué evidencia muestra ese funcionamiento y qué queda pendiente?

### Tono de la presentación

Académico, claro y propio de estudiantes que conocen su trabajo. Cada término técnico debe acompañarse de su función en el proyecto: «el controlador relaciona una URL con una vista», «la multiplicidad indica cuántos objetos se relacionan», «sessionStorage conserva los datos temporalmente en el navegador».

Los verbos deben indicar el estado real: **el diseño propone**, **el código actual realiza**, **la captura muestra**, **queda pendiente**. Las notas de exposición deben evitar afirmar que una funcionalidad está implementada porque aparece dibujada en un UML.

### Hilo conductor

Usar una solicitud de cita como ejemplo continuo. El cliente selecciona un servicio y aporta sus datos; el modelo identifica propietario, mascota, cita y servicio; la secuencia propone el registro y la gestión posterior; la demostración muestra lo que el prototipo actual permite realizar.

El ejemplo tiene fines académicos. Las cifras promocionales visibles en la web —pacientes atendidos, valoración y atención permanente— forman parte del contenido del prototipo y no son resultados verificados de la investigación del grupo. No convertirlas en argumentos de impacto del proyecto.

## Documentos fuente y hechos verificados

Las rutas siguientes son relativas al directorio `SEMANA08`, donde está este documento.

| Fuente | Uso en la presentación |
|---|---|
| `Rúbrica Avance de Proyecto Final 2_LCVMQU_SZKCEC.docx` | Criterios de evaluación y selección de evidencias. |
| `TareaUml.pdf` | Contexto del modelado y explicación de los tres UML. |
| `../SEMANA04/Avance01_Veterinaria_Chumpitaz.zip` | Entrega anterior que contiene el informe PDF y la PPT de PF1. |
| `../SEMANA04/MEJORADO/Avance01_Veterinaria_Chumpitaz.pdf` | Problemática y alcance. Su contenido coincide con el PDF del ZIP. |
| `Veterinaria/veterinaria/pom.xml` | Java 21, Spring Boot 4.1.1, Web MVC, Thymeleaf y otras dependencias. |
| `Veterinaria/veterinaria/src/main/java/com/example/veterinaria/controller/InicioVeterinaria.java` | Rutas GET y nombres de las vistas. |
| `Veterinaria/veterinaria/src/main/resources/templates/index.html` | Interfaz, tarjetas, formulario, modal y clases Bootstrap. |
| `Veterinaria/veterinaria/src/main/resources/static/reserva.js` | Objeto de reserva, sessionStorage, cierre del modal y apertura del comprobante. |
| `Veterinaria/veterinaria/src/main/resources/templates/confirmacion.html` | Lectura de datos, comprobante e impresión mediante `window.print()`. |

### Estado actual que puede explicarse como implementado

- La aplicación se ejecutó con Java 21 y Spring Boot 4.1.1.
- El registro de arranque muestra Tomcat en el puerto 8080.
- El controlador devuelve `index` y `confirmacion` para las rutas definidas.
- Las páginas están en `src/main/resources/templates` y el POM incorpora Thymeleaf.
- La integración observada de Thymeleaf es básica: renderización de plantillas. No se encontraron atributos `th:*` ni datos enviados mediante `Model` en las páginas/controlador revisados.
- La interfaz presenta servicios veterinarios, información y un formulario dentro de un modal Bootstrap.
- JavaScript construye `datosReserva` y lo serializa en `sessionStorage`.
- El comprobante se abre con `window.open('/confirmacion.html', '_blank')`.
- El comprobante muestra los datos capturados y permite abrir la impresión del navegador.
- Hay capturas del inicio, formulario y parte superior del comprobante en una vista de 390 × 844.

### Estado del modelo que debe explicarse como propuesto

- Servicio de Citas y operaciones de registro/actualización.
- Persistencia en base de datos con INSERT y UPDATE.
- Respuesta JSON desde un controlador que procese solicitudes.
- Autenticación, cuentas y panel administrativo.
- Consulta y actualización del estado de la solicitud.
- Catálogo de productos; la interfaz actual muestra un catálogo de servicios.
- Clases de dominio del UML como entidades implementadas en Java. Las clases Java verificadas son el punto de entrada y el controlador, no todas las entidades del diagrama.

### Inconsistencias del PDF que no deben trasladarse al guion

- El diagrama de secuencia tiene seis participantes: Cliente, Vista, Controller, Servicio de Citas, Base de Datos y Personal Administrativo. El texto del PDF dice cinco.
- En la imagen de clases, **Propietario solicita** citas y **Usuario gestiona** citas. El texto del PDF describe la relación Usuario–Cita como «solicita».
- La imagen muestra un PanelAdministracion relacionado con varias citas: `1` junto al panel y `0..*` junto a Cita. No explicar esa relación como muchos a muchos.
- La asociación Usuario–PanelAdministracion no tiene multiplicidades visibles en la imagen. No inventarlas.
- En la parte administrativa de la secuencia, el actor envía el mensaje directamente al Controller; el Controller envía `cambiarEstado(...)` al Servicio de Citas. El PDF describe un paso previo por la Vista. El guion seguirá las flechas de la imagen.
- El diagrama representa un diseño; el hecho de que el PDF lo describa como cumplimiento no prueba que ese backend exista en el código.

## Correspondencia con la rúbrica

| Criterio | Puntaje | Diapositivas que aportan evidencia | Qué debe explicarse |
|---|---:|---|---|
| Implementación del backend: Spring y Thymeleaf | 6 | S10, S11 y S12; relación con S07–S09 | Dependencias, ejecución, controlador, resolución de vistas y límites actuales. |
| Frontend y diseño responsivo: Bootstrap | 5 | S13–S17 | Tarjetas, filas/columnas, formulario, modal, flujo y vistas móviles. |
| Coherencia y gestión del tiempo | 4 | Toda la presentación | Mantener el mismo problema y caso de cita; pasar de diseño a evidencia sin contradicciones. |
| Documentación e informe Word | 3 | S02 y las evidencias son insumos | Requiere un informe Word aparte, con problemática, alcance, estructura e imágenes. La PPT y este MD no sustituyen ese entregable. |
| Código, integración, creatividad y UML | 2 | S03–S12 y S14 | Explicar relaciones, organizar el código y reconocer qué integración existe hoy. |

La selección de imágenes y la cantidad de diapositivas no garantizan el puntaje completo. En particular, mostrar Thymeleaf como dependencia no equivale a demostrar uso avanzado de sus funciones.

## Reparto de exposición y tiempo de ensayo

| Expositor | Bloque completo | Referencias internas | Cantidad |
|---|---|---|---:|
| Wilson Lázaro | Problema, alcance y actores/casos de uso | S01–S04 | 4 |
| Jorge Bonifacio | Estructura de datos, clases y relaciones | S05–S06 | 2 |
| Max Benites | Interacción de componentes y soporte técnico actual | S07–S12 | 6 |
| Peter Mendoza | Interfaz, demostración y adaptación móvil | S13–S18 | 6 |

Esta tabla es organización interna del MD: no se copiará a ninguna slide ni a las notas de la PPT. No repartir por número de slides. El bloque de clases necesita menos imágenes, pero requiere explicar las multiplicidades y responsabilidades con suficiente profundidad. El bloque de secuencia e implementación tiene más slides porque enlaza interacción y código. El cambio de expositor ocurre al terminar un bloque, nunca en medio de la explicación de un UML. Si cambia la asistencia, redistribuir los bloques; la presentación debe seguir siendo válida sin alterar sus textos.

El tiempo oficial no ha sido informado. Para construir y ensayar se adopta provisionalmente una exposición de unos **15 minutos**, sin preguntas.

| Referencia | Segundos | Referencia | Segundos | Referencia | Segundos |
|---|---:|---|---:|---|---:|
| S01 | 20 | S07 | 30 | S13 | 35 |
| S02 | 45 | S08 | 60 | S14 | 50 |
| S03 | 45 | S09 | 40 | S15 | 50 |
| S04 | 70 | S10 | 50 | S16 | 40 |
| S05 | 60 | S11 | 60 | S17 | 55 |
| S06 | 90 | S12 | 70 | S18 | 10 |

Total de las intervenciones: **880 segundos, 14 minutos 40 segundos**. Reservar 20 segundos para los cambios de expositor. Si el docente asigna otro tiempo, ajustar las notas y el ensayo, manteniendo las 18 diapositivas y sus títulos. Una demo en vivo reemplaza parte de la explicación de S15–S16; no se agrega al tiempo previsto.

## Sistema visual

### Formato y composición general

- Lienzo panorámico 16:9: **13,333 × 7,5 pulgadas**, equivalente a 33,867 × 19,05 cm.
- Márgenes seguros: al menos 0,55 pulgadas a izquierda/derecha y 0,35 arriba/abajo.
- Fondo principal claro `#F5F7FB`, para facilitar la lectura en aula.
- Títulos en azul oscuro `#0F172A`.
- Verde esmeralda `#059669` para la cita y elementos actuales; cian `#0891B2` para el vínculo entre componentes.
- Texto principal `#1F2937`; texto secundario `#475569`.
- Paneles blancos `#FFFFFF` con borde fino `#D8DFEA`.
- Las capturas conservarán sus colores originales. El código y los UML oscuros funcionarán como paneles de evidencia dentro del lienzo claro.
- La portada y el cierre tendrán fondo azul oscuro `#0B1120`, título blanco y acentos verdes.
- Una línea fina verde puede separar el encabezado del contenido. No añadir elementos decorativos que compitan con las evidencias.

### Tipografía

Fuente principal: **Liberation Sans**, disponible en el Linux revisado. Usar la misma familia en toda la PPT y revisar la exportación al abrirla en otro equipo. La versión PDF debe preservar la apariencia final.

| Elemento | Tamaño y tratamiento |
|---|---|
| Título de portada | 42–46 pt, negrita, máximo tres líneas. |
| Título de contenido | 32–34 pt, negrita; máximo dos líneas. |
| Texto explicativo visible | 22 pt; mínimo 20 pt. |
| Título/caption de una imagen | 18–20 pt, seminegrita. |
| Etiqueta de estado | 18 pt, con palabra además del color. |
| Código añadido como texto editable | DejaVu Sans Mono, 20–22 pt. |
| Datos académicos en portada | 20–22 pt. |

Los números de línea que pertenecen a las capturas de nvim pueden permanecer: no son números de diapositiva. Los nombres de archivo solo se mostrarán cuando aporten a la explicación técnica.

### Cantidad de texto

- Una idea central por diapositiva.
- Habitualmente 20–40 palabras explicativas visibles, aparte del título y captions.
- Máximo tres frases o tres puntos breves por slide. S12 admite dos bloques de tres puntos para comparar el alcance; la portada tiene su propia lista de autoría.
- Todo el guion detallado irá en las notas del expositor, no como párrafos en pantalla.
- No llenar espacios libres con texto de la rúbrica, definiciones largas, objetivos repetidos ni listas de atributos completas.

### Tratamiento de imágenes

- Mantener la relación de aspecto. Ninguna imagen se estira para llenar un rectángulo.
- Usar encuadre/crop dentro de la presentación o copias derivadas; conservar siempre los archivos originales.
- Recortar márgenes de escritorio, navegador, pestañas de nvim y espacios vacíos cuando no aporten información.
- Mantener visibles los nodos, mensajes o líneas de código que se están explicando.
- Un recorte UML se rotulará como **detalle** y no se presentará como un nuevo diagrama completo.
- Conservar las puntas de flecha y las multiplicidades relevantes dentro del encuadre.
- Los paneles llevarán caption inmediatamente debajo, alineado con su imagen.
- Si una etiqueta de un UML completo no es legible, el diagrama se usa como mapa y se explica en la ampliación siguiente. Nunca se pide a la audiencia leer todos sus atributos.
- En el caso del comprobante móvil, el caption debe indicar «parte superior»: la captura no muestra los botones inferiores.
- Antes de cerrar una slide, visualizarla a 1280 × 720 y revisar la lectura. Si el detalle importante no se reconoce, ampliar el recorte o reducir el contenido secundario.

### Estados semánticos

Usar etiquetas discretas y coherentes:

- **Diseño propuesto**: en los slides de UML y funciones no implementadas.
- **Implementado**: sobre evidencia del código o interfaz que sí existe.
- **Pendiente**: en la comparación de alcance.

El color no debe ser la única señal. Estas etiquetas se ubican bajo el título o junto al caption, sin confundirse con estados reales de una cita.

### Transiciones y navegación

- Transición simple de fundido o ninguna transición.
- Sin sonidos, giros, zooms animados ni movimientos de imágenes.
- Un enlace a localhost puede quedar en las notas de S15, no como botón grande de la slide.
- La presentación debe poder explicarse usando solo las capturas, incluso si la aplicación no está disponible en el aula.

## Plantillas de composición

Las coordenadas son en pulgadas desde la esquina superior izquierda. Deben ajustarse dentro de los márgenes si un título ocupa dos líneas; conservar el criterio de legibilidad.

### L2 — Dos evidencias equivalentes

- Título: `x=0,55; y=0,35; w=12,23; h=0,90`.
- Panel izquierdo: `x=0,55; y=1,45; w=6,00; h=4,15`.
- Panel derecho: `x=6,78; y=1,45; w=6,00; h=4,15`.
- Captions: `y=5,72; h=0,42`, con el mismo x/w de su panel.
- Frases breves: banda `x=0,55; y=6,30; w=12,23; h=0,72`.
- Para tres frases, usar tres columnas de texto corto dentro de la banda, no tres renglones largos.

### L3 — Tres evidencias relacionadas

- Título: mismo encabezado de L2.
- Paneles: `x=0,55`, `4,72` y `8,89`; `y=1,45; w=3,89; h=4,15`.
- Captions: debajo de cada panel, `y=5,72; h=0,48`.
- Banda explicativa inferior: `y=6,38; h=0,60`.
- Esta plantilla se reserva para vistas móviles y la panorámica de interfaz; no para tres capturas completas de código.

### LU — UML general y detalle legible

- Diagrama principal: `x=0,55; y=1,40; w=5,90; h=5,35`.
- Caption principal: `x=0,55; y=6,80; w=5,90; h=0,32`.
- Detalle ampliado: `x=6,78; y=1,45; w=6,00; h=3,05`.
- Caption del detalle: `x=6,78; y=4,65; w=6,00; h=0,42`.
- Tres frases breves: `x=6,78; y=5,30; w=6,00; h=1,45`.
- El UML general sirve para ubicar actores/clases; el panel de detalle sirve para leer la relación central.

### LS — Secuencia general y detalle focal

- Diagrama completo: `x=0,55; y=1,45; w=8,80; h=4,97`, con ajuste proporcional.
- Caption: debajo del diagrama, `y=6,55`.
- Segundo panel: `x=9,58; y=1,50; w=3,20; h=2,20`, para un mensaje corto ampliado.
- Caption secundario: `x=9,58; y=3,85; w=3,20; h=0,65`.
- Texto lateral: `x=9,58; y=4,75; w=3,20; h=1,65`.
- Los recorridos completos se ampliarán en las dos slides siguientes.

### LC — Evidencia de código y resultado

- Código: `x=0,55; y=1,45; w=7,20; h=4,65`.
- Resultado o detalle: `x=8,00; y=1,45; w=4,78; h=4,65`.
- Captions: `y=6,20; h=0,42`.
- Frase de relación: `x=0,55; y=6,78; w=12,23; h=0,34`.
- Recortar el código a las líneas que se explican; los espacios vacíos de nvim no deben ocupar el panel.

### LR — Dos recortes de código y comparación de alcance

- Recorte superior: `x=0,55; y=1,45; w=7,20; h=2,10`.
- Caption superior: `y=3,65; h=0,35`.
- Recorte inferior: `x=0,55; y=4,10; w=7,20; h=2,10`.
- Caption inferior: `y=6,30; h=0,35`.
- Panel de estado: `x=8,00; y=1,45; w=4,78; h=5,20`.
- Separar «Implementado» y «Pendiente» en dos bloques de texto, con 22 pt.

### LD — Flujo UML ampliado y resultado parcial

- Recorte principal: `x=0,55; y=1,45; w=8,40; h=3,15`.
- Caption: `x=0,55; y=4,72; w=8,40; h=0,45`.
- Segundo recorte: `x=9,20; y=1,45; w=3,58; h=3,15`.
- Caption: `x=9,20; y=4,72; w=3,58; h=0,60`.
- Secuencia de frases: banda `x=0,55; y=5,55; w=12,23; h=1,10`.
- Si el tramo principal queda pequeño, recortar menos espacio vacío o reorganizar ambos paneles; no reducir la letra del texto añadido.

## Inventario de imágenes y uso previsto

Las imágenes están en `CAPTURAS_PPT/`. Los identificadores A01–A20 son internos y no aparecerán en la PPT.

| ID | Archivo exacto | Uso previsto |
|---|---|---|
| A01 | `01_pagina_principal.png` | Portada, contexto, resultado de controlador, navegación y cierre. |
| A02 | `02_formulario_reserva.png` | Formulario de escritorio y demostración de solicitud. |
| A03 | `03_comprobante_cita.png` | Resultado actual, demostración, impresión y cierre. |
| A04 | `04_vista_impresion_pdf.png` | Evidencia de la vista de impresión/guardar PDF. |
| A05 | `05_pagina_principal_con_fondo_oscurecido.png` | Solo diagnóstico; excluir del recorrido principal. |
| A06 | `06_catalogo_especialidades.png` | Catálogo de servicios y navegación. |
| A07 | `07_seccion_emergencias.png` | Sección informativa de urgencias. |
| A08 | `08_arranque_spring_boot.png` | Evidencia de ejecución real. |
| A09 | `09_uml_casos_de_uso.jpeg` | Diagrama completo y detalles de actores. |
| A10 | `10_uml_clases.jpeg` | Diagrama completo y detalles de entidades/relaciones. |
| A11 | `11_uml_secuencia.jpeg` | Secuencia completa, registro y gestión posterior. |
| A12 | `12_codigo_dependencias_pom.png` | Java y dependencias Web MVC/Thymeleaf. |
| A13 | `13_codigo_controlador_rutas.png` | Controlador completo y rutas GET. |
| A14 | `14_codigo_reserva_sessionstorage.png` | Construcción del objeto y almacenamiento temporal. |
| A15 | `15_codigo_bootstrap_columnas.png` | Fila, columnas, tarjeta y vínculo con modal. |
| A16 | `16_inicio_movil_390x844.png` | Inicio móvil. |
| A17 | `17_formulario_movil_vacio_390x844.png` | Respaldo; preferir el formulario completado. |
| A18 | `18_formulario_movil_completado_390x844.png` | Formulario móvil usado en la explicación responsiva. |
| A19 | `19_comprobante_desde_formulario_movil.png` | Respaldo del segundo caso de prueba; no repetir el comprobante de escritorio. |
| A20 | `20_comprobante_movil_390x844.png` | Parte superior del comprobante móvil. |

Existe además `CAPTURAS_PPT/BORRADORES/pom_dependencias_original.png`. No utilizarlo: A12 es la captura elegida por su mayor legibilidad.

Se reutilizan 17 archivos seleccionados del conjunto principal. Los detalles adicionales son recortes de esos archivos. El extracto de PF1 procede del PDF y no exige una nueva captura del usuario.

## Recortes de trabajo

Los límites están expresados como `(x inicial, y inicial, x final, y final)` en píxeles de la imagen original. Son encuadres de partida: revisar visualmente que la flecha, etiqueta o línea requerida quede completa antes de dar el recorte por definitivo. No corregir el significado de un UML mediante el recorte.

| Referencia | Fuente | Encuadre de partida | Contenido que debe conservarse |
|---|---|---|---|
| CU-completo | A09, 884 × 898 | Imagen completa; quitar solo margen exterior inútil | Tres actores, límite del sistema y casos de uso. |
| CU-cliente | A09 | `(0, 5, 884, 355)` | Cliente, solicitud y sus dos relaciones «incluye». |
| CU-gestion | A09 | `(0, 360, 884, 840)` | Soporte TI, Personal Administrativo, acciones e inicio de sesión. |
| CL-completo | A10, 687 × 786 | Imagen completa | Clases, asociaciones, multiplicidades y enum. |
| CL-propietario | A10 | `(0, 4, 255, 385)` | Propietario, Mascota y relación `1` a `1..*`. |
| CL-cita | A10 | `(90, 410, 430, 785)` | Cita, Servicio, EstadoCita y relación con el servicio. |
| SQ-completo | A11, 1263 × 713 | Imagen completa | Seis participantes y separación de gestión posterior. |
| SQ-registro | A11 | `(0, 0, 1060, 402)` | Cliente, Vista, Controller, Servicio de Citas y Base de Datos; excluir el separador administrativo. |
| SQ-insert | A11 | `(750, 235, 1045, 272)` | Mensaje INSERT, estado PENDIENTE y punta de flecha hacia la BD. |
| SQ-gestion | A11 | `(435, 405, 1263, 705)` | Actor administrativo, Controller, Servicio y Base de Datos. |
| SQ-update | A11 | `(745, 495, 1040, 565)` | UPDATE y respuesta de la base de datos. |
| POM-dependencias | A12, 1043 × 1009 | `(40, 70, 1043, 505)` | Java 21 y dependencias Web MVC/Thymeleaf. |
| MVC-controlador | A13, 827 × 931 | `(0, 50, 827, 565)` | Clase, imports, anotación y dos métodos completos. |
| JS-objeto | A14, 1076 × 910 | `(0, 30, 1076, 290)` | Objeto `datosReserva`, líneas 14–23. |
| JS-flujo | A14 | `(0, 305, 1076, 615)` | sessionStorage, hide, reset y window.open, líneas 25–36. |
| BS-columnas | A15, 1852 × 921 | `(205, 40, 955, 160)` | `row g-4`, `col-12 col-md-6 col-lg-4` y tarjeta. |
| MOV-inicio | A16, 741 × 935 | `(168, 70, 561, 915)` | Área de página móvil, sin escritorio lateral. |
| MOV-formulario | A18, 721 × 917 | `(157, 57, 551, 905)` | Modal, campos y botón de confirmar. |
| MOV-comprobante | A20, 697 × 921 | `(153, 63, 547, 908)` | Título y datos visibles del comprobante; parte superior. |

Para A01, A02, A03, A04, A06 y A07, el encuadre se decide por contenido: quitar navegador/escritorio y centrar la sección, modal, tarjeta o página de impresión. A04 muestra una vista previa: no rotularla como un PDF ya guardado si no hay evidencia de ese archivo.

Para A08, conservar tres zonas: encabezado Spring Boot y versión, línea que muestra Java 21, y líneas `Tomcat started on port 8080`/`Started VeterinariaApplication`. Es válido mostrar dos recortes del mismo registro dentro de un único panel rotulado «Arranque de la aplicación».

## Fichas de construcción de las diapositivas

Los títulos entre comillas son los textos exactos que deben aparecer en la PPT. Los identificadores y plantillas son referencias de construcción. Los objetivos, guiones y precisiones se adaptarán a las notas; ninguna ficha asigna un expositor a la slide.

### Ficha S01 — Portada

**Título principal:** «Plataforma web para la Veterinaria Chumpitaz».

**Tiempo de ensayo:** 20 segundos.

**Objetivo:** identificar el proyecto y presentar al equipo con una composición universitaria sobria.

**Diseño específico:** fondo azul oscuro. Columna de título en `x=0,70; y=1,00; w=7,00; h=2,15`. Fuente blanca 44 pt. Subtítulo «Diseño UML e implementación web» en `x=0,70; y=3,30; w=7,00; h=0,55`, 24 pt, cian claro. Una imagen A01 del sitio en `x=8,00; y=1,05; w=4,60; h=4,50`, con encuadre de la cabecera/hero y borde verde fino. La imagen es decorativa contextual: no se espera leer todos sus textos.

**Texto exacto restante:**

- Benites Corazón Max Anderson
- Lázaro Rodríguez Wilson Daniel
- Bonifacio Macari Jorge Antonio
- Mendoza Pérez Peter
- Marcos de Desarrollo Web
- Docente: Hernán Francisco Peña Carnero

Los integrantes se colocan en un bloque de 20 pt bajo el subtítulo. Curso y docente en la franja inferior. No añadir fecha, semana, número de avance, conteo de slides ni logotipos no proporcionados.

**Imagen:** A01, caption «Plataforma web de la veterinaria», 18 pt en blanco suave.

**Nota de exposición:** «Presentamos la plataforma web de la Veterinaria Chumpitaz. Explicaremos el problema que aborda, sus tres modelos UML y la parte del prototipo que ya funciona con tecnologías web».

**Paso a la siguiente:** «Primero recordaremos el problema que orienta el desarrollo».

**Criterio de aceptación:** el título domina la portada; todos los nombres se leen; no aparece ninguna etiqueta de avance/semana ni número de diapositiva.

### Ficha S02 — Contexto y objetivo

**Título principal:** «Problemática y objetivo de la plataforma».

**Tiempo de ensayo:** 45 segundos.

**Objetivo:** enlazar la entrega anterior con el desarrollo actual sin repetir misión, visión, organigrama o antecedentes.

**Plantilla:** L2. Panel izquierdo: extracto de la página física 6 del PDF de PF1, centrado en «Problema central» y «Causas y consecuencias». Panel derecho: A01, encuadre del sitio, sin navegador.

**Captions exactos:** «Problema identificado en PF1» y «Prototipo web actual».

**Texto visible exacto, en tres columnas inferiores:**

- «Coordinación de citas por canales tradicionales».
- «Información distribuida y registro poco uniforme».
- «Objetivo: organizar información y solicitudes de cita».

**Nota de exposición:** «En PF1 identificamos como problema la coordinación manual de citas y la información repartida entre canales. Este es el diagnóstico preliminar del grupo, no un resultado estadístico validado. La plataforma propone reunir información y facilitar la solicitud. Aquí mostramos el prototipo que ya puede ejecutarse en el navegador».

**Límite:** no afirmar reducción de tiempos, eliminación de cruces o mejora porcentual de atención; no hay mediciones de esos resultados.

**Paso a la siguiente:** «Para delimitar qué hará el sistema, identificamos sus actores y casos de uso».

**Criterio de aceptación:** se entiende la relación problema–objetivo; el fragmento de PF1 se lee; se muestran exactamente dos evidencias.

### Ficha S03 — Casos de uso generales

**Título principal:** «Casos de uso: visión general».

**Tiempo de ensayo:** 45 segundos.

**Objetivo:** ubicar a los actores y el límite del sistema antes de leer sus funciones.

**Plantilla:** LU. Imagen principal CU-completo. Detalle CU-cliente en el panel derecho. Etiqueta «Diseño propuesto» debajo del título.

**Captions exactos:** «Actores y alcance funcional» y «Solicitud de cita: detalle del cliente».

**Texto visible exacto:**

- «Cliente: consulta y solicita».
- «Administración: gestiona las citas».
- «Soporte TI: mantiene usuarios y contenido».

**Nota de exposición:** «Este diagrama responde qué puede hacer cada actor. El rectángulo delimita la plataforma; los actores quedan fuera y se relacionan con las funciones internas. Cliente, Personal Administrativo y Soporte TI representan responsabilidades distintas. Es el alcance diseñado: no todas las funciones se encuentran implementadas».

**Señalamiento:** identificar primero los tres actores y después el rectángulo. No recorrer aún todos los óvalos.

**Paso a la siguiente:** «Veamos cómo se distribuyen esas funciones y qué comportamientos son obligatorios».

**Criterio de aceptación:** los tres actores y el límite son reconocibles; el detalle permite leer la solicitud y sus dos dependencias.

### Ficha S04 — Funciones por actor

**Título principal:** «Actores y funcionalidades del sistema».

**Tiempo de ensayo:** 70 segundos.

**Objetivo:** explicar el caso central de solicitud y las funciones de administración/soporte.

**Plantilla:** L2, con CU-cliente a la izquierda y CU-gestion a la derecha. Reservar la altura de cada panel para los recortes; ajustar el tamaño del detalle administrativo sin deformarlo.

**Captions exactos:** «Cliente: consulta y solicitud» y «Administración y soporte: gestión».

**Texto visible exacto:**

- «La solicitud incluye datos del propietario y mascota».
- «También requiere servicio, fecha y horario».
- «La gestión administrativa requiere inicio de sesión».

**Nota de exposición:** «El cliente consulta información y solicita una cita. La relación “incluye” expresa una parte obligatoria: registrar propietario/mascota y seleccionar servicio, fecha y horario. Administración revisaría, confirmaría, cancelaría o reprogramaría citas. Soporte TI gestionaría usuarios y contenido. El catálogo de productos y la consulta de estado pertenecen al diseño; la pantalla actual presenta servicios y un comprobante del prototipo».

**Señalamiento:** seguir ambas flechas desde Enviar solicitud de cita y luego una flecha administrativa hacia Iniciar sesión. No explicar “incluye” como una operación opcional.

**Transición al bloque de clases:** «Ya definimos qué hace cada actor. Ahora veremos los datos y relaciones que necesita ese sistema».

**Criterio de aceptación:** cada detalle mantiene actor y flechas; las funciones futuras se describen como propuestas; el texto no copia párrafos del PDF.

### Ficha S05 — Clases generales

**Título principal:** «Diagrama de clases: estructura del sistema».

**Tiempo de ensayo:** 60 segundos.

**Objetivo:** presentar el modelo de entidades y ubicar a Cita como su núcleo.

**Plantilla:** LU. CL-completo en el panel principal; CL-cita en el detalle. Etiqueta «Diseño propuesto».

**Captions exactos:** «Modelo de clases del sistema» y «Cita, servicio y estado».

**Texto visible exacto:**

- «Propietario y Mascota identifican al solicitante y paciente».
- «Cita reúne fecha, hora y estado».
- «Servicio define la atención solicitada».

**Nota de exposición:** «El diagrama de clases responde con qué datos se construirá la solución. Distinguimos clases del dominio como Propietario, Mascota, Cita y Servicio, una enumeración de estados y un componente de administración. Producto pertenece al catálogo previsto. Estos nombres no deben confundirse con clases Java ya implementadas; actualmente el proyecto contiene el punto de entrada y el controlador web».

**Señalamiento:** señalar Propietario, Mascota, Cita y Servicio en ese orden. Mencionar Usuario, Producto y PanelAdministracion sin leer todos sus atributos.

**Paso a la siguiente:** «Las líneas entre estas clases indican responsabilidades y cantidades de objetos relacionados».

**Criterio de aceptación:** el diagrama general funciona como mapa; los atributos de Cita y los estados se leen en el detalle ampliado.

### Ficha S06 — Entidades y relaciones

**Título principal:** «Entidades, relaciones y estados de cita».

**Tiempo de ensayo:** 90 segundos.

**Objetivo:** explicar multiplicidades y estados con el caso de solicitud, sin inventar relaciones ausentes.

**Plantilla:** L2, con CL-propietario a la izquierda y CL-cita a la derecha. En cada caption incluir el nombre de las clases ampliadas. Si es necesario, añadir tres etiquetas editables de relación en la banda inferior, no dibujar asociaciones nuevas sobre el original.

**Captions exactos:** «Propietario y sus mascotas» y «Cita, servicio y estados posibles».

**Texto visible exacto:**

- «Propietario–Mascota: 1 a 1..*».
- «Mascota–Cita: 1 a 0..*».
- «Cada cita corresponde a un servicio».

En un pequeño rótulo junto al detalle derecho: «PENDIENTE · CONFIRMADA · CANCELADA · REPROGRAMADA». Fuente 18 pt; dividir en dos líneas si es necesario.

**Nota de exposición:** «Según el modelo, un propietario tiene una o varias mascotas. Una mascota puede tener ninguna cita todavía o varias a lo largo del tiempo. Cada cita corresponde a un servicio, mientras un servicio puede aparecer en muchas citas. EstadoCita limita los estados previstos. El código actual no implementa esta enumeración ni un proceso administrativo de cambio de estado. El panel se relaciona con varias citas y Usuario las gestiona; Propietario es quien las solicita».

**Pregunta que debe poder responder quien presente el bloque:** ¿por qué `0..*` y no `1..*` en las citas de una mascota? Porque el modelo admite mascotas que aún no tienen citas.

**Transición al bloque de secuencia e implementación:** «Ahora que tenemos las entidades, explicaremos cómo se comunicarían los componentes y qué parte existe en el prototipo».

**Criterio de aceptación:** se conservan las multiplicidades visibles; los estados se explican como modelo; no se afirma que Producto participe directamente en el registro de la cita.

### Ficha S07 — Secuencia general

**Título principal:** «Diagrama de secuencia: visión general».

**Tiempo de ensayo:** 30 segundos.

**Objetivo:** ubicar participantes, orden temporal y separación entre solicitud y gestión.

**Plantilla:** LS. Diagrama SQ-completo en el panel principal y SQ-insert como detalle lateral. Etiqueta «Diseño propuesto».

**Captions exactos:** «Seis participantes y dos momentos del proceso» y «Registro previsto con estado PENDIENTE».

**Texto visible exacto:**

- «Los mensajes se leen de arriba hacia abajo».
- «Primero se solicita; después se gestiona».
- «Persistencia y gestión: pendientes de implementación».

**Nota de exposición:** «La secuencia explica cómo se comunicarían los participantes a lo largo del tiempo. Tiene seis líneas de vida y dos momentos: envío del cliente y gestión administrativa posterior. El modelo propone un controlador, servicio y base de datos. Ampliaremos cada parte para leer sus mensajes; esta primera imagen nos permite ubicarlas».

**Señalamiento:** recorrer horizontalmente los participantes y señalar el separador «Gestión posterior». No leer todas las flechas en esta slide.

**Paso a la siguiente:** «Seguimos primero el recorrido de una nueva solicitud».

**Criterio de aceptación:** se identifican los dos momentos; el estado PENDIENTE se lee en el detalle; se cuentan seis participantes.

### Ficha S08 — Registro diseñado

**Título principal:** «Registro de una solicitud de cita».

**Tiempo de ensayo:** 60 segundos.

**Objetivo:** explicar el recorrido diseñado desde los datos del cliente hasta la respuesta del sistema.

**Plantilla:** LD. SQ-registro como evidencia principal; SQ-insert como detalle secundario. Conservar Cliente, Vista, Controller, Servicio de Citas y Base de Datos en el tramo principal. Etiqueta «Diseño propuesto».

**Captions exactos:** «Recorrido previsto de la solicitud» y «Persistencia prevista de la cita».

**Texto visible exacto:**

- «Vista: recibe y valida los datos».
- «Controller y Servicio: procesan la solicitud».
- «BD: guarda; la respuesta vuelve a la Vista».

**Nota de exposición:** «El cliente completa el formulario. En el diseño, la Vista envía los datos al Controller y este delega el registro al Servicio de Citas. El servicio guardaría la cita con estado PENDIENTE. El resultado regresaría hasta la Vista para informar al cliente. El mensaje de respuesta JSON pertenece a esta propuesta: la aplicación actual todavía no realiza ese envío ni esa persistencia».

**Señalamiento:** seguir tres tramos: entrada Vista–Controller; Controller–Servicio–BD; regreso de las respuestas. Explicar el recorrido, no leer todos los nombres de métodos.

**Precisión:** la validación dibujada en JS forma parte del modelo. Actualmente se observan campos HTML obligatorios y captura de valores; no presentar esa evidencia como validación completa de negocio en el servidor.

**Paso a la siguiente:** «Después de recibir solicitudes, el diseño contempla su gestión administrativa».

**Criterio de aceptación:** la ida y la vuelta de mensajes permanecen visibles; las líneas de vida no se cortan a mitad de un participante necesario; el guion no afirma un INSERT real.

### Ficha S09 — Gestión diseñada

**Título principal:** «Gestión posterior de la solicitud».

**Tiempo de ensayo:** 40 segundos.

**Objetivo:** explicar el segundo momento del modelo y sus estados posibles.

**Plantilla:** LD. SQ-gestion como evidencia principal y SQ-update como detalle. Mantener Personal Administrativo a la derecha del tramo. Etiqueta «Diseño propuesto».

**Captions exactos:** «Actualización solicitada por administración» y «Cambio de estado previsto en la BD».

**Texto visible exacto:**

- «Administración solicita cambiar el estado».
- «Controller delega la operación al Servicio».
- «La confirmación retorna al actor administrativo».

**Nota de exposición:** «En este dibujo, Administración envía actualizarEstado al Controller. El Controller llama a cambiarEstado en el Servicio de Citas y se propone un UPDATE en la base de datos. La respuesta confirma la actualización. Aquí podrían confirmarse, cancelarse o reprogramarse citas. El panel y estas operaciones son parte del desarrollo previsto; no tenemos una pantalla administrativa implementada que demostrar».

**Señalamiento:** comenzar en el actor de la derecha, seguir la flecha hacia Controller y luego hacia Servicio/BD. El sentido del primer mensaje es importante.

**Paso a la siguiente:** «Pasemos del diseño a las evidencias de la aplicación que sí estamos ejecutando».

**Criterio de aceptación:** el guion coincide con las flechas del JPEG, no con el tramo distinto descrito en el PDF; no se añade una captura de panel inexistente.

### Ficha S10 — Configuración y arranque

**Título principal:** «Configuración y arranque con Spring Boot».

**Tiempo de ensayo:** 50 segundos.

**Objetivo:** demostrar la configuración de tecnologías y la ejecución del servidor.

**Plantilla:** LC. A12/POM-dependencias en el panel de código y A08 en el panel de resultado, con encuadres del registro de arranque. Etiqueta «Implementado».

**Captions exactos:** «pom.xml: Java, Web MVC y Thymeleaf» y «Aplicación iniciada en el puerto 8080».

**Texto visible exacto:** «Java 21 · Spring Boot 4.1.1 · Web MVC · Thymeleaf · Tomcat embebido».

**Tratamiento particular:** resaltar con un borde fino o callout las líneas de Web MVC y Thymeleaf, sin tapar el código. En el registro, ampliar `Tomcat started on port 8080` y `Started VeterinariaApplication`. Las descargas de dependencias que ocupan la parte superior de la terminal no son el contenido central.

**Nota de exposición:** «El POM define Java 21 y las dependencias. Web MVC permite atender rutas web y Thymeleaf incorpora la renderización de las plantillas. Spring Boot inicia la aplicación con Tomcat embebido. La captura del registro muestra que arrancó en localhost, puerto 8080. Esto demuestra ejecución; el procesamiento de las citas se revisa por separado».

**Precisión:** la captura de arranque acredita que la aplicación se inició en esa prueba. No afirmar que es un servidor desplegado públicamente o que tiene disponibilidad de producción.

**Paso a la siguiente:** «Veamos cómo una URL termina mostrando una de nuestras páginas».

**Criterio de aceptación:** se leen los dos starters, Java 21 y una línea de inicio exitoso. Si la captura general del POM queda pequeña, ampliar las líneas relevantes y conservar el caption del archivo.

### Ficha S11 — Controlador y vistas

**Título principal:** «Controlador y renderización con Thymeleaf».

**Tiempo de ensayo:** 60 segundos.

**Objetivo:** explicar una integración real del backend con la interfaz, sin atribuirle lógica inexistente.

**Plantilla:** LC. MVC-controlador a la izquierda; A01, encuadre del resultado en el navegador, a la derecha. Etiqueta «Implementado».

**Captions exactos:** «InicioVeterinaria.java: rutas GET y vistas» y «index.html: página renderizada».

**Texto visible exacto:** «URL → Controller → nombre de vista → plantilla HTML».

Debajo del código, como nota técnica breve de 20 pt: `return "index" → templates/index.html`.

**Nota de exposición:** «Controller identifica esta clase como controlador web. GetMapping relaciona las rutas con los métodos. Para la página principal se devuelve el nombre index y para el comprobante, confirmacion. Las plantillas están en templates y el motor Thymeleaf participa en resolver y renderizar esas vistas. La integración es básica: aquí no enviamos un Model con una cita ni recibimos los campos mediante POST. La ruta confirmacion.html es un alias explícito del controlador, no un archivo servido desde static».

**Señalamiento:** mostrar `@Controller`, el primer `@GetMapping`, `return "index"` y el segundo método. Evitar perder tiempo en las tres variantes de mayúsculas de inicio.

**Pregunta que debe poder responder quien presente el bloque:** ¿por qué el método devuelve un String? En este controlador es el nombre de la vista; no es una respuesta JSON de la reserva.

**Paso a la siguiente:** «Los datos del comprobante se preparan actualmente en el navegador, como veremos en JavaScript».

**Criterio de aceptación:** el código conserva ambos métodos completos; el caption identifica la plantilla; no se afirma que este controlador guarda una cita.

### Ficha S12 — Estado real y alcance pendiente

**Título principal:** «Funcionamiento actual y alcance pendiente».

**Tiempo de ensayo:** 70 segundos.

**Objetivo:** explicar dónde están los datos hoy y relacionarlo con el modelo futuro.

**Plantilla:** LR. JS-objeto arriba y JS-flujo abajo, ambos de A14. El panel derecho contiene la comparación de estado. Exactamente dos imágenes, cada una con su caption.

**Captions exactos:** «Datos que forman el comprobante» y «Guardado temporal y apertura de la vista».

**Texto visible exacto en el panel derecho:**

**Implementado**

- «Formulario y comprobante».
- «Datos temporales en sessionStorage».
- «Impresión del navegador».

**Pendiente**

- «Solicitudes procesadas en el servidor».
- «Servicio y base de datos».
- «Autenticación y gestión administrativa».

**Nota de exposición:** «JavaScript reúne los valores en datosReserva. sessionStorage.setItem serializa ese objeto en el navegador. Después se oculta el modal, se reinicia el formulario y se abre el comprobante. Las capturas muestran ese recorrido funcionando. El código aleatorio del comprobante no es un identificador de una fila guardada en base de datos. El siguiente desarrollo técnico debe conectar la solicitud con el procesamiento y la persistencia previstos en los UML».

**Señalamiento:** seleccionar visualmente `datosReserva`, `sessionStorage.setItem` y `window.open`. El cierre y reset del formulario son operaciones de interfaz, no transacciones de base de datos.

**Transición al bloque de interfaz:** «Veamos cómo esta implementación se presenta al usuario y cómo se adapta al móvil».

**Criterio de aceptación:** la comparación es directa y legible; no se oculta la diferencia entre diseño y código; el color de pendiente no sustituye la palabra.

### Ficha S13 — Interfaz y navegación

**Título principal:** «Servicios y navegación de la plataforma».

**Tiempo de ensayo:** 35 segundos.

**Objetivo:** ubicar las secciones principales de la interfaz antes de la demostración.

**Plantilla:** L3 con A01, A06 y A07, encuadradas al contenido. Esta slide es una panorámica de interfaz: la audiencia debe reconocer las secciones, no leer todos los párrafos promocionales de las fotos.

**Captions exactos:** «Inicio y acceso a la reserva», «Catálogo de servicios» y «Información de urgencias».

**Texto visible exacto:** «La navegación conecta información, especialidades y acceso al formulario».

**Nota de exposición:** «La página organiza la información de la veterinaria en inicio, especialidades, urgencias y otros contenidos. Los botones de reserva abren el mismo formulario. Aquí mostramos un catálogo de servicios; el catálogo de productos del UML es una función propuesta. Tampoco afirmamos que los botones visuales de categorías ya filtren las tarjetas: esa lógica no se verificó en el código».

**Tratamiento particular:** las tres fotos deben tener igual altura de panel y captions alineados. En A06 conservar el encabezado de especialidades y una fila de tarjetas; en A07 conservar el título y botón de reserva prioritaria.

**Paso a la siguiente:** «La disposición de estas tarjetas y controles se apoya en Bootstrap».

**Criterio de aceptación:** se distinguen las tres secciones y el acceso a reservar; no se usan las cifras promocionales como mediciones del proyecto.

### Ficha S14 — Bootstrap y componentes

**Título principal:** «Diseño de la interfaz con Bootstrap».

**Tiempo de ensayo:** 50 segundos.

**Objetivo:** relacionar clases reales del código con tarjetas y formulario modal.

**Plantilla:** LC, con BS-columnas en el panel izquierdo y A02 encuadrada al modal en el derecho. El recorte del código ocupa la zona superior de su panel; debajo colocar tres etiquetas editables de 22 pt: «col-12: una columna», «col-md-6: dos columnas» y «col-lg-4: tres columnas». No agrandar artificialmente el pequeño recorte para llenar toda la altura.

**Captions exactos:** «Fila y columnas de las tarjetas» y «Formulario dentro de un modal».

**Texto visible exacto:** «Bootstrap organiza la distribución y proporciona componentes de interfaz».

**Nota de exposición:** «row agrupa las tarjetas y g-4 establece el espacio entre ellas. col-12 ocupa la fila; col-md-6 usa la mitad y col-lg-4 un tercio, según los puntos de cambio definidos por Bootstrap. card organiza cada servicio y el modal permite abrir el formulario sin abandonar la página. Los campos obligatorios usan required. Las clases prueban la regla de distribución; las capturas móviles muestran parte de la adaptación observada».

**Señalamiento:** mostrar la fila y las tres clases de columna. Luego relacionarlas con la tarjeta y el modal de las fotos.

**Precisión:** required es validación del navegador; no sustituye las reglas de negocio o la validación futura en el servidor. La evidencia móvil no incluye todas las tarjetas a todos los anchos, por lo que no describirla como prueba exhaustiva de todo el sitio.

**Paso a la siguiente:** «Ahora seguimos una solicitud desde el formulario hasta su comprobante».

**Criterio de aceptación:** las clases de columnas se leen; el modal completo y su botón quedan visibles; el código mostrado coincide con el archivo real.

### Ficha S15 — Solicitud demostrada

**Título principal:** «Demostración de la solicitud de cita».

**Tiempo de ensayo:** 50 segundos.

**Objetivo:** mostrar los datos que utiliza la solicitud y el resultado del flujo actual.

**Plantilla:** L2. A02, encuadre del formulario, a la izquierda; A03, encuadre de la tarjeta de comprobante, a la derecha. Ambas capturas pertenecen al mismo caso de prueba de escritorio y sus datos deben mantenerse coherentes.

**Captions exactos:** «Datos ingresados en el formulario» y «Resumen generado por el prototipo».

**Texto visible exacto:** «Propietario y mascota · Servicio · Fecha y turno».

**Nota de exposición:** «El usuario completa sus datos y los de su mascota, selecciona servicio, fecha y turno, y confirma el formulario. El prototipo prepara el resumen y abre el comprobante. Es una demostración del recorrido de interfaz y del traslado de datos en el navegador. No comprueba disponibilidad real ni confirma una cita en la agenda del negocio».

**Demo en vivo opcional:** abrir el formulario, usar un caso de prueba y generar el comprobante. Ensayar antes; esta acción reemplaza parte del tiempo de explicación. No enviar WhatsApp, no registrar datos en servicios externos y no depender de una impresión real para completar la exposición.

**Tratamiento particular:** en el comprobante puede ampliarse el bloque de datos sobre la cabecera para relacionarlo con los campos. No mezclar A02 del caso de escritorio con A19 del segundo caso móvil como si fueran una misma solicitud.

**Paso a la siguiente:** «Ese resumen también tiene una presentación preparada para imprimir».

**Criterio de aceptación:** los dos lados corresponden al mismo ejemplo; no se agrega una etiqueta de cita confirmada en BD; el público distingue formulario de comprobante.

### Ficha S16 — Comprobante e impresión

**Título principal:** «Comprobante e impresión».

**Tiempo de ensayo:** 40 segundos.

**Objetivo:** explicar la salida imprimible del prototipo y sus controles.

**Plantilla:** L2. A03 a la izquierda, mostrando el comprobante y sus botones; A04 a la derecha, encuadrada a la página de vista previa y un pequeño tramo del selector «Save to PDF».

**Captions exactos:** «Comprobante en el navegador» y «Vista previa para imprimir o guardar PDF».

**Texto visible exacto:** «El navegador permite imprimir el resumen o guardarlo como PDF».

**Nota de exposición:** «El comprobante reúne los datos de la solicitud. El botón de impresión llama a window.print y la vista previa ofrece guardar como PDF. La captura prueba la apertura de esa vista, no una entrega a la veterinaria. El botón de WhatsApp abre un enlace con un número de muestra; no existe envío automático de mensajes ni confirmación administrativa implementada».

**Tratamiento particular:** conservar el aspecto blanco del documento en A04; no aplicar filtros que oscurezcan la impresión. No mostrar como exportado un archivo PDF que no fue proporcionado.

**Paso a la siguiente:** «Finalmente revisamos estas pantallas en una vista móvil».

**Criterio de aceptación:** se aprecia la diferencia entre pantalla e impresión; el caption usa «vista previa»; el botón de guardar no se interpreta como una operación de backend.

### Ficha S17 — Adaptación móvil

**Título principal:** «Adaptación a dispositivos móviles».

**Tiempo de ensayo:** 55 segundos.

**Objetivo:** mostrar evidencia visual de tres páginas/estados en el ancho móvil probado.

**Plantilla:** L3 con MOV-inicio, MOV-formulario y MOV-comprobante, en ese orden. Usar el mismo alto de panel y centrar cada captura vertical. Añadir una etiqueta «Vista probada: 390 × 844» bajo el título, 18 pt.

**Captions exactos:** «Inicio móvil», «Formulario móvil completo» y «Comprobante móvil: parte superior».

**Texto visible exacto:** «Menú adaptable · Campos organizados · Datos ajustados al ancho».

**Nota de exposición:** «Las capturas se tomaron en el modo adaptable de Firefox a 390 por 844. El inicio muestra el menú móvil y los botones; el formulario se ve completo hasta confirmar; el comprobante ajusta su título y los datos. El desplazamiento vertical de una página extensa es normal. El comprobante se abrió en una pestaña nueva, por eso activamos también allí la vista adaptable. Su captura muestra la parte superior y no los controles inferiores».

**Precisión:** algunas opciones seleccionadas de los desplegables se ven abreviadas por su ancho. No declarar que todos los textos, dispositivos y navegadores se han validado completamente. La prueba presentada es concreta y limitada al tamaño mostrado.

**Señalamiento:** indicar el botón de navegación móvil, la organización de campos y la división del título del comprobante. No leer datos personales de las capturas.

**Paso al cierre:** «Con estas evidencias mostramos el diseño y el alcance actual de la plataforma».

**Criterio de aceptación:** aparecen exactamente tres vistas móviles, sin marcos falsos de dispositivo; se conservan sus proporciones; el comprobante parcial se identifica como tal.

### Ficha S18 — Cierre

**Título principal:** «Gracias por su atención».

**Tiempo de ensayo:** 10 segundos.

**Objetivo:** cerrar la presentación y abrir las preguntas, sin introducir contenido nuevo.

**Diseño específico:** fondo azul oscuro. Título blanco 44 pt centrado en `x=0,75; y=1,35; w=11,83; h=1,00`. Texto «¿Preguntas?» en 26 pt, verde claro, centrado debajo. Dos miniaturas de A01 y A03 en `x=3,00` y `x=7,15; y=3,35; w=3,18; h=2,20`, con ajuste proporcional.

**Captions exactos:** «Plataforma web» y «Solicitud demostrada».

**Texto inferior exacto:** «Equipo Veterinaria Chumpitaz», 22 pt, centrado.

**Nota de exposición:** «Gracias por su atención. Quedamos atentos a sus preguntas sobre el modelado y la implementación».

**Criterio de aceptación:** es la última slide; las miniaturas tienen un papel secundario; no aparece resumen largo, bibliografía nueva, número de slide ni mensaje de entrega/semana.

## Resumen de montaje

| Referencia interna | Bloque temático | Plantilla | Número de imágenes | Fuente de las imágenes |
|---|---|---|---:|---|
| S01 | Contexto y casos de uso | Portada propia | 1 | A01 |
| S02 | Contexto y casos de uso | L2 | 2 | PDF PF1, página 6; A01 |
| S03 | Contexto y casos de uso | LU | 2 | A09 completo; A09 detalle cliente |
| S04 | Contexto y casos de uso | L2 | 2 | A09 detalle cliente; A09 detalle gestión |
| S05 | Clases y relaciones | LU | 2 | A10 completo; A10 detalle de Cita |
| S06 | Clases y relaciones | L3 | 3 | A10 detalle Propietario/Mascota; A10 detalle Cita/Servicio/Estado; DER detalle de claves de Cita |
| S07 | Secuencia e implementación | LS | 2 | A11 completo; A11 detalle INSERT |
| S08 | Secuencia e implementación | LD | 2 | A11 tramo registro; A11 detalle INSERT |
| S09 | Secuencia e implementación | LD | 2 | A11 tramo gestión; A11 detalle UPDATE |
| S10 | Secuencia e implementación | LC | 3 | A12; A08 banner; A08 líneas de arranque |
| S11 | Secuencia e implementación | LC | 2 | A13; A01 |
| S12 | Secuencia e implementación | LR | 2 | A14 objeto; A14 flujo |
| S13 | Interfaz y demostración | L3 | 3 | A01; A06; A07 |
| S14 | Interfaz y demostración | LC | 2 | A15 detalle columnas; A02 modal |
| S15 | Interfaz y demostración | L2 | 2 | A02 formulario; A03 comprobante |
| S16 | Interfaz y demostración | L2 | 2 | A03; A04 |
| S17 | Interfaz y demostración | L3 | 3 | A16; A18; A20 |
| S18 | Interfaz y demostración | Cierre propio | 2 | A01; A03 |

Hay reutilización intencional cuando cambia la pregunta que se explica: A01 representa contexto, resultado de una ruta o navegación; A03 representa transferencia de datos o salida imprimible. No mostrar dos comprobantes equivalentes en una misma slide para aumentar artificialmente la evidencia.

## Representaciones ASCII de las familias de diseño

Son esquemas del documento, no contenido para insertar como imágenes en la PPT. Las posiciones definitivas siguen las coordenadas y las fichas anteriores.

### Dos evidencias equivalentes: L2

```text
+------------------------------------------------------------------+
| TITULO PRINCIPAL                                                  |
|                                                                  |
| +-----------------------------+ +------------------------------+ |
| | EVIDENCIA / DETALLE          | | EVIDENCIA / RESULTADO         | |
| | encuadre proporcional       | | encuadre proporcional        | |
| +-----------------------------+ +------------------------------+ |
|   Caption de la izquierda        Caption de la derecha           |
|                                                                  |
| Frase breve          Frase breve          Frase breve              |
+------------------------------------------------------------------+
```

### Tres vistas relacionadas: L3

```text
+------------------------------------------------------------------+
| TITULO PRINCIPAL                                                  |
|                                                                  |
| +-------------------+ +-------------------+ +-------------------+ |
| | VISTA             | | VISTA             | | VISTA             | |
| | proporciones      | | proporciones      | | proporciones      | |
| | conservadas       | | conservadas       | | conservadas       | |
| +-------------------+ +-------------------+ +-------------------+ |
|   Caption             Caption             Caption                |
|                                                                  |
| Una frase que conecta las tres evidencias                         |
+------------------------------------------------------------------+
```

### UML completo y ampliación: LU

```text
+------------------------------------------------------------------+
| TITULO PRINCIPAL                       Diseno propuesto           |
|                                                                  |
| +----------------------------+ +-------------------------------+ |
| |                            | | DETALLE AMPLIADO              | |
| | UML COMPLETO               | | flechas y etiquetas legibles  | |
| |                            | +-------------------------------+ |
| | mapa general del modelo    |   Caption del detalle             |
| |                            |                                   |
| |                            |   Idea central                    |
| |                            |   Responsabilidad                 |
| +----------------------------+   Relacion con la solicitud        |
|   Caption del modelo                                             |
+------------------------------------------------------------------+
```

### Código y alcance: LR

```text
+------------------------------------------------------------------+
| TITULO PRINCIPAL                                                  |
|                                                                  |
| +-----------------------------------+ +------------------------+ |
| | RECORTE DE DATOS                  | | IMPLEMENTADO           | |
| +-----------------------------------+ | hechos observados      | |
|   Caption del primer recorte          |                        | |
|                                       | PENDIENTE              | |
| +-----------------------------------+ | desarrollo propuesto   | |
| | RECORTE DEL FLUJO                 | |                        | |
| +-----------------------------------+ +------------------------+ |
|   Caption del segundo recorte                                    |
+------------------------------------------------------------------+
```

## Notas de exposición y preparación del equipo

Cada diapositiva tendrá notas con cinco partes, que no se mostrarán al público. Las notas serán independientes de la persona que exponga: no copiar los campos de responsable ni los nombres del reparto interno.

1. Objetivo de la slide: una oración.
2. Explicación propuesta: el guion de su ficha, adaptado al habla del compañero.
3. Elementos que señalar: actor, relación, mensaje, línea de código o control.
4. Precisión sobre el estado: implementado/diseñado/pendiente.
5. Frase de transición y tiempo máximo de ensayo.

El guion es una ayuda para ensayar; no debe leerse literalmente durante toda la exposición. Cada compañero debe poder describir su tema con sus propias palabras y apoyarse en el dibujo o en la captura. Las fichas incluyen tiempos, pero ninguna identifica a una persona; el reparto tentativo queda únicamente en la tabla de organización interna de este MD.

### Enlace entre bloques, independiente del expositor

| Transición | Qué se deja explicado | Qué recibe el siguiente expositor |
|---|---|---|
| Casos de uso → Clases | Problema y actores; solicitud como función central. | Entidades que necesitan representar esa solicitud. |
| Clases → Secuencia e implementación | Clases, relaciones y estados del modelo. | Mensajes entre los componentes que procesarían esas entidades. |
| Implementación → Interfaz y demostración | Diseño de interacción y alcance técnico actual. | Pantallas y recorrido que el usuario realmente puede probar. |

### Preguntas previsibles del docente

| Pregunta | Respuesta que debe prepararse | Bloque relacionado |
|---|---|---|
| ¿Qué diferencia hay entre los tres UML? | Casos de uso: funciones por actor. Clases: datos y relaciones. Secuencia: mensajes en el tiempo. | Todos los bloques |
| ¿Qué significa «incluye»? | Una parte obligatoria y reutilizada dentro del caso de uso. En la solicitud se requieren datos y selección de atención. | Casos de uso |
| ¿Todas las funciones del caso de uso están implementadas? | No. El modelo abarca el sistema previsto; las pantallas actuales cubren información, formulario y comprobante. | Casos de uso |
| ¿Por qué una mascota tiene 0..* citas? | Puede estar representada antes de tener una cita y posteriormente relacionarse con varias. | Clases |
| ¿Qué aporta EstadoCita? | Define los valores previstos para el estado; evita tratarlos como etiquetas arbitrarias en el modelo. Aún no se implementa en el código actual. | Clases |
| ¿Usuario y Propietario son lo mismo? | El modelo separa información del propietario y cuenta/rol del sistema. La relación de identidad concreta debe definirse al implementar autenticación; no asumir una herencia ausente del UML. | Clases |
| ¿Cuál es el sentido del diagrama de secuencia? | Se lee de arriba abajo; cada flecha indica emisor y receptor. El actor administrativo envía hacia Controller en el dibujo actual. | Secuencia |
| ¿Ya existe la base de datos? | No hay implementación de persistencia en el proyecto revisado. INSERT/UPDATE pertenecen al diseño. | Secuencia e implementación |
| ¿Qué hace Thymeleaf aquí? | Resuelve y renderiza las plantillas usadas por el controlador. Su uso observado es básico; no se encontraron atributos th:* ni un Model con datos de cita. | Implementación |
| ¿Se recibe el formulario mediante POST? | Actualmente no. JavaScript construye el comprobante y conserva datos en sessionStorage. | Implementación |
| ¿sessionStorage equivale a una BD? | No. Es almacenamiento temporal del navegador y no centraliza solicitudes de varios clientes. | Implementación |
| ¿El código CHUMP identifica una reserva persistida? | Es un código aleatorio del prototipo, no un ID de base de datos. | Implementación y demostración |
| ¿Por qué la confirmación abrió en escritorio al probar móvil? | Se abrió otra pestaña con window.open; la simulación móvil se activó también allí para obtener A20. | Interfaz y demostración |
| ¿La imagen prueba todos los tamaños de pantalla? | Prueba la vista mostrada a 390 × 844. Las clases Bootstrap también definen la distribución; no se hicieron pruebas exhaustivas de todo el sitio. | Interfaz y demostración |
| ¿El botón de WhatsApp envía automáticamente? | Abre un enlace; el número de destino actual es de muestra. No se implementó envío automático ni gestión administrativa por ese botón. | Interfaz y demostración |
| ¿Qué falta para la siguiente implementación? | Procesamiento de solicitudes, validación en servidor, servicio, persistencia y gestión de estados/autenticación según el alcance definido. | Implementación y demostración |

## Comprobación técnica previa a una demo en vivo

Esta comprobación se registra como tarea pendiente, separada de la creación del MD y de la PPT.

### Bloqueo del modal identificado

En `index.html` siguen presentes dos cargas de `bootstrap.bundle.min.js`, en las líneas 446 y 460 del archivo revisado. También hay una función inline `procesarReserva()` y otra en `reserva.js`; la externa se carga al final y es la utilizada por el flujo capturado.

El diagnóstico en una copia temporal reprodujo dos fondos de modal al abrir y uno restante después de confirmar. Ese fondo interceptaba la interacción al regresar del comprobante. La misma copia con una sola carga de Bootstrap terminó con cero fondos después de cerrar el modal.

La corrección mínima propuesta es mantener una sola carga de Bootstrap. La unificación de `procesarReserva()` sería una limpieza adicional de código. No se aplicaron esas modificaciones durante la preparación de esta especificación.

### Recorrido que debe ensayarse después de cualquier corrección

- Abrir la página en escritorio.
- Abrir y cerrar el formulario con su control de cierre.
- Volver a abrirlo, completar un caso de prueba y confirmar.
- Revisar que los datos del comprobante corresponden al formulario.
- Cerrar el comprobante y comprobar clics/desplazamiento en la página principal.
- Repetir el ciclo para detectar fondos residuales.
- Revisar inicio y formulario en vista móvil.
- Abrir la impresión, cancelar y volver al comprobante.

Si la corrección no se ha realizado o el ensayo falla, construir la PPT con las capturas disponibles y usar una demostración explicada a partir de ellas. No presentar el cierre del modal como una operación ya corregida ni fabricar una evidencia posterior.

## Procedimiento para construir la PPT después de revisar este documento

### Preparación de materiales

- Crear un directorio de salida `PRESENTACION/` dentro de `SEMANA08`.
- Si se necesitan recortes materializados, guardarlos en `PRESENTACION/DERIVADOS/`, conservando el archivo fuente y su referencia interna.
- Extraer la página física 6 del PDF de PF1 para S02. El extracto debe mostrar la problemática, no una nueva portada del avance anterior.
- Preparar los detalles UML y de código descritos en la tabla de recortes.
- Para las vistas móviles, preparar encuadres de la página que quiten escritorio lateral; el caption conserva el tamaño probado.
- Revisar que los recortes mantengan las flechas y líneas necesarias antes de insertarlos.

### Construcción

- Definir una plantilla general 16:9 con los estilos de este documento.
- Crear exactamente 18 slides, en el orden de las fichas S01–S18.
- Usar los títulos exactos y los captions exactos.
- Colocar dos o tres evidencias por slide de contenido según el resumen de montaje.
- Insertar el texto explicativo como objetos editables, no como imagen de texto.
- Incorporar las notas de exposición con las fuentes y precisiones correspondientes.
- Ajustar encuadres y alineaciones manteniendo los tamaños mínimos de los textos explicativos.
- Añadir bordes o callouts únicamente para señalar elementos reales del material, sin reescribir relaciones UML.

### Revisión visual y de contenido

- Exportar una previsualización de cada slide y revisar todas, no solo la portada.
- Revisar títulos, captions, nombres, tildes, saltos de línea y elementos fuera del lienzo.
- Comprobar que ninguna slide ni nota de presentación identifica a un expositor. Los nombres de integrantes en portada son autoría, no reparto.
- Comprobar que no aparecen números de slide, semanas ni etiquetas de avance en la portada/cierre.
- Verificar lectura de los puntos señalados en cada ficha a tamaño de proyección.
- Confirmar que las fotos no se deformaron y que el código relevante no quedó cortado.
- Comprobar los tres UML contra sus originales y sus etiquetas de diseño propuesto.
- Verificar consistencia entre los datos de cada formulario y el comprobante usado como su resultado.
- Revisar que la prueba móvil se describe con su tamaño real y alcance parcial.
- Revisar notas y tiempo de ensayo por expositor.

### Salidas previstas

| Archivo o carpeta | Contenido |
|---|---|
| `PRESENTACION/Veterinaria_Chumpitaz.pptx` | Presentación editable con exactamente 18 diapositivas y notas. |
| `PRESENTACION/Veterinaria_Chumpitaz.pdf` | Versión de lectura y respaldo de apariencia. |
| `PRESENTACION/PREVISUALIZACION/` | Imágenes de control visual de las slides; la numeración de estos archivos no aparecerá en pantalla. |
| `PRESENTACION/DERIVADOS/` | Recortes utilizados, cuando se necesiten como archivos separados. |

Estas rutas son una previsión de construcción. La existencia de este documento no significa que dichos archivos ya se hayan creado.

## Checklist de aceptación de la presentación

- [ ] La PPT contiene exactamente 18 diapositivas.
- [ ] La portada dice «Plataforma web para la Veterinaria Chumpitaz» y presenta a los cuatro integrantes.
- [ ] La última slide dice «Gracias por su atención».
- [ ] Los títulos no tienen números y no se agregaron contadores de página.
- [ ] La portada no menciona avance, semana, APF2 ni número de entrega.
- [ ] Se conservan los cuatro bloques completos y se ensaya el reparto que acuerde el equipo.
- [ ] Los bloques se pueden reasignar sin editar las slides ni las notas.
- [ ] No aparecen nombres de responsables de exposición en títulos, captions, pies, etiquetas, notas ni metadatos de las slides.
- [ ] Los nombres de integrantes figuran únicamente como autoría en la portada, sin asignación de temas.
- [ ] Cada slide de contenido tiene dos o tres imágenes con sus captions.
- [ ] Los recortes UML se identifican como detalles y conservan las relaciones explicadas.
- [ ] Los textos editables tienen el tamaño de lectura establecido.
- [ ] Se distingue catálogo de servicios actual de catálogo de productos propuesto.
- [ ] Los UML no se presentan como prueba de persistencia implementada.
- [ ] Se explica el rol real y básico de Thymeleaf, sin inventar Model o atributos th:*.
- [ ] Se explica que la reserva actual usa sessionStorage y no una BD.
- [ ] La impresión se presenta como vista previa del navegador.
- [ ] La comparación móvil usa inicio, formulario completado y parte superior del comprobante.
- [ ] El ejemplo de escritorio mantiene datos coherentes entre sus capturas.
- [ ] La pantalla bloqueada y las capturas redundantes quedaron fuera del recorrido principal.
- [ ] Cada slide tiene notas con objetivo, explicación, señalamiento, precisión y transición.
- [ ] Se revisaron visualmente las 18 slides y la versión PDF.
- [ ] El ensayo respeta el tiempo que finalmente indique el docente.
- [ ] La demo en vivo, si se usa, pasó el recorrido técnico previo.

## Pendientes separados de la construcción visual

| Pendiente | Por qué importa | Estado al redactar este documento |
|---|---|---|
| Conocer el tiempo oficial del docente | La rúbrica evalúa su cumplimiento. | No informado; ensayo provisional de unos 15 minutos. |
| Resolver y ensayar el bloqueo del modal | Afecta la interacción después de confirmar. | Diagnóstico confirmado; código original sin corrección aplicada. |
| Completar el informe Word de APF2 | Es un criterio independiente de 3 puntos. | En SEMANA08 se identificaron la rúbrica DOCX y el PDF de UML, no un informe Word de APF2 completo. |
| Alinear la explicación del PDF con los UML | Evita contradicciones en actores, relaciones y secuencia. | Correcciones conceptuales incorporadas al guion de esta especificación. |
| Implementar el resto del backend diseñado | Conecta solicitudes, persistencia y gestión administrativa. | Desarrollo futuro; no se representa como completado. |

La acción terminada por este documento es la definición detallada de la presentación. La construcción de la PPT, la edición del código y el informe Word son trabajos distintos.

## Registro de construcción completada

La presentación ya se construyó en [PRESENTACION/Veterinaria_Chumpitaz.pptx](PRESENTACION/Veterinaria_Chumpitaz.pptx), con [copia PDF de 18 páginas](PRESENTACION/Veterinaria_Chumpitaz.pdf). Se conservaron los 18 títulos, el orden de los cuatro bloques, la autoría en portada y el cierre previsto. Las notas no identifican expositores.

El montaje final adapta S06 a tres columnas para incorporar las claves del nuevo DER junto a los detalles de clases. El DER completo permanece en el informe; en la presentación se explica como diseño propuesto. S10 utiliza dos detalles de la captura de arranque, además del POM. Los captions de las ampliaciones UML indican que son detalles. Se ajustaron alturas de paneles, frases breves y separación de captions tras revisar los renders a 1280 × 720; esos ajustes conservan el contenido de las fichas. En S15 se amplía el bloque de datos del comprobante para comparar el mismo ejemplo con el formulario.

Se comprobaron las 18 diapositivas y el PDF, los encuadres sin deformación, las notas, los tamaños de texto editable, la ausencia de campos automáticos de numeración y la conservación del código/capturas. [PRESENTACION/VERIFICACION.md](PRESENTACION/VERIFICACION.md) registra los resultados. El ensayo del equipo, el tiempo oficial y cualquier demo en vivo siguen siendo preparación posterior. El informe disponible llega hasta el capítulo 18; su continuación es independiente de esta PPT. No se corrigió el código de la aplicación ni se realizó una entrega en UTP.


## Ajuste aprobado del cierre — 2 de octubre de 2026

Esta revisión sustituye la composición anterior de la diapositiva 18: mostrar únicamente «Gracias por su atención», centrado en blanco sobre el fondo oscuro. Retirar invitación a preguntas, imágenes, captions, línea decorativa y texto del equipo. Conservar las otras 17 diapositivas. La fuente editable, guion, PPTX, PDF y ZIP de entrega se actualizaron conforme a esta indicación.
