# Guion de exposición: interfaz y demostración

Preparado el 2 de octubre de 2026 para las diapositivas 13–17 de `APF2_Veterinaria_Chumpitaz.pptx`.

El guion sigue las imágenes y los textos de la presentación actual, contrastados con el código del prototipo. Primero se explican las cinco láminas; después se realiza la demostración completa en el navegador. El cierre se hace en la diapositiva 18, que únicamente dice «Gracias por su atención».

Audiencia: docente y compañeros universitarios del curso Marcos de Desarrollo Web. El propósito es explicar qué puede hacer el usuario, relacionar las pantallas con su implementación y demostrar el recorrido actual sin atribuir al prototipo funciones todavía pendientes.

Esta es una versión amplia para ensayar. Las indicaciones entre corchetes son acciones del expositor y no se leen. Los párrafos en bloque de cita constituyen el discurso. No hace falta memorizar palabra por palabra: conserva el orden de las ideas y los elementos que debes señalar.

El texto hablado contiene aproximadamente 1 390 palabras: unos 10–12 minutos a un ritmo de 120–140 palabras por minuto. Reserva aproximadamente 12–15 minutos incluyendo las acciones de la demostración; confirma el tiempo con un ensayo, porque varias acciones se realizan mientras explicas. Es una estimación de este guion, no el tiempo oficial asignado al grupo.

## Entrada a tu bloque

[Recibes el turno del compañero que explicó el funcionamiento técnico. Mantienes la diapositiva 13 en pantalla.]

> A partir del funcionamiento que acabamos de explicar, voy a mostrar cómo se presenta la plataforma al usuario. Veremos la navegación, la distribución de la interfaz, el formulario de solicitud, el comprobante y la adaptación móvil. Al terminar estas diapositivas, realizaré el recorrido completo en la aplicación.

## Servicios y navegación de la plataforma

Ubicación en el archivo: diapositiva 13.

**Idea que debes transmitir:** el usuario puede consultar la información de la veterinaria y llegar al mismo formulario desde distintos puntos de la página.

**Imágenes que debes señalar, de izquierda a derecha:** «Inicio y acceso a la reserva», «Catálogo de servicios» e «Información de urgencias».

[Señala la primera captura, especialmente la navegación y el botón verde.]

> En esta diapositiva vemos tres secciones de la plataforma. La imagen de la izquierda corresponde al inicio. En la parte superior aparecen la identidad de la veterinaria y los accesos a Inicio, Especialidades, Emergencias y Nosotros. Estos enlaces permiten desplazarse a las secciones de la misma página.
>
> Debajo está el mensaje principal y el botón “Reservar cita médica”. Su función es ofrecer un acceso visible al formulario desde el primer contacto con la plataforma.

[Señala las tarjetas de la imagen central.]

> En la imagen central vemos el catálogo de servicios, con ejemplos como medicina interna, cirugía y vacunación. Cada tarjeta reúne una imagen, el nombre del servicio, una descripción y un botón para agendar. Esta organización permite consultar qué se ofrece antes de iniciar una solicitud.

[Señala el texto y el botón de la imagen derecha.]

> La imagen de la derecha presenta la información de urgencias y otro acceso al formulario. En el prototipo, estos botones conducen al mismo formulario de solicitud.
>
> Por eso, las frases de la parte inferior resumen tres acciones: consultar información, explorar especialidades y acceder a la reserva. La navegación conecta esos contenidos para que el usuario encuentre el servicio y pueda continuar con su solicitud.

**Transición a la siguiente lámina:**

> Ahora veremos cómo se organiza esa distribución desde el código de la interfaz.

**Para tu preparación:** las tarjetas mostradas son de servicios. El catálogo de productos y la gestión administrativa pertenecen al diseño propuesto, no a estas pantallas. Los botones de categorías no tienen lógica de filtrado implementada en el código revisado; no los presentes como filtros funcionales. Los números promocionales del inicio no son resultados medidos del proyecto. La sección de urgencias muestra información y abre el formulario; no verifica disponibilidad clínica.

## Diseño de la interfaz con Bootstrap

Ubicación en el archivo: diapositiva 14.

**Idea que debes transmitir:** las clases del código explican la distribución de las tarjetas; el modal organiza la interacción con el formulario.

**Imágenes que debes señalar:** a la izquierda, el fragmento HTML y las tres reglas de columnas; a la derecha, el formulario dentro de un modal.

[Señala el fragmento de código de la izquierda. Después recorre las tres reglas verdes.]

> Aquí relacionamos el resultado visual con su implementación. Utilizamos Bootstrap, que proporciona estilos y componentes para construir la interfaz. El contenido está en HTML, mientras que los estilos propios y JavaScript completan la apariencia y el comportamiento del proyecto.
>
> En el fragmento izquierdo, `row` agrupa las tarjetas en una fila y `g-4` establece separación entre ellas. Las clases de columna determinan cuánto espacio ocupa cada tarjeta según el ancho disponible.
>
> Bootstrap divide la fila en doce partes. Con `col-12`, cada tarjeta ocupa toda la fila. Con `col-md-6`, ocupa seis partes, es decir, la mitad, y se distribuyen dos tarjetas por fila. Con `col-lg-4`, ocupa cuatro partes, un tercio, y se distribuyen tres tarjetas por fila. Así se entiende la relación entre las clases del código y las reglas escritas debajo de la captura.
>
> También aparece `card`, que estructura la tarjeta de cada servicio.

[Señala el formulario de la derecha y el fondo oscurecido.]

> A la derecha vemos otro componente: el modal. Es el cuadro que se abre sobre la página para completar la solicitud. El fondo se oscurece para concentrar la atención en el formulario, mientras la página principal permanece detrás.
>
> El usuario puede completar los campos o cerrar el cuadro y seguir consultando los servicios. Bootstrap organiza estos componentes; la función JavaScript del proyecto recoge y procesa los datos ingresados.

**Transición:**

> Con esa estructura de interfaz, podemos seguir una solicitud desde los datos ingresados hasta el resumen que obtiene el usuario.

**Referencia de preparación:** las columnas y sus puntos de cambio se explican en la [documentación oficial de la cuadrícula de Bootstrap](https://getbootstrap.com/docs/5.3/layout/grid/). `md` empieza en 768 píxeles y `lg` en 992 píxeles de ancho de la ventana. Son umbrales de ancho, no tipos de dispositivo. El número de `g-4` pertenece a la escala de separación; no significa cuatro píxeles ni cuatro tarjetas. `h-100`, también visible en el fragmento, aplica una altura del 100 % respecto a su contenedor; no establece una altura fija para toda la página.

**Pronunciación útil:** puedes decir «col doce», «col eme de seis» y «col ele ge cuatro». Lo esencial es explicar ancho completo, mitad y tercio.

## Demostración de la solicitud de cita

Ubicación en el archivo: diapositiva 15.

**Idea que debes transmitir:** ambas capturas corresponden a un mismo ejemplo; permiten comparar los datos de entrada y su resultado.

**Imágenes que debes señalar:** «Datos ingresados en el formulario», a la izquierda; «Resumen generado por el prototipo», a la derecha. La imagen derecha es un detalle del comprobante, no una segunda pantalla de ingreso.

[Señala los grupos de campos del formulario. Todavía no cambies al navegador.]

> Esta diapositiva muestra el recorrido de una solicitud mediante dos capturas del mismo ejemplo. A la izquierda está el formulario completado. Primero se ingresan el nombre del tutor y su teléfono de contacto. Luego se identifica a la mascota mediante su nombre y especie.
>
> Después se seleccionan el servicio, la fecha deseada y el turno preferido. El turno representa una franja, como mañana o tarde; todavía no equivale a una hora exacta asignada por la veterinaria.

[Relaciona visualmente el nombre de la mascota y el servicio de ambas imágenes. No leas el número telefónico.]

> A la derecha vemos el resumen de esos datos. Por ejemplo, la mascota Coker y el servicio de vacunación y desparasitación aparecen tanto en el formulario como en el comprobante. Esta comparación muestra que la información ingresada se utiliza para construir el resultado.
>
> Al confirmar, JavaScript recoge los campos, prepara los datos de la solicitud y los conserva temporalmente mediante `sessionStorage`. Después cierra el formulario y abre el comprobante en una pestaña nueva.
>
> Como se explicó en el bloque técnico, este avance demuestra el recorrido de la interfaz. La integración con una base de datos y la verificación de disponibilidad de la agenda siguen pendientes. Por ello, el resumen representa la solicitud realizada en el prototipo.

**Transición:**

> Ese resumen también tiene una presentación completa y una opción para imprimirlo o conservarlo como PDF.

**Referencia de preparación:** `sessionStorage` guarda datos durante la sesión de la página y puede conservarlos al recargar. No es la base de datos del negocio. En este flujo, la pestaña abierta por el código recibe inicialmente una copia del almacenamiento de la pestaña que la abrió; no se trata de almacenamiento compartido permanentemente entre todas las pestañas. Véase [MDN: sessionStorage](https://developer.mozilla.org/en-US/docs/Web/API/Window/sessionStorage).

**Precisión sobre el formulario:** los campos `required` activan la validación de obligatoriedad del navegador. El código actual no comprueba que el teléfono pertenezca a una persona, que la fecha esté disponible ni que exista un cupo en el turno. El botón de una tarjeta tampoco selecciona automáticamente su servicio: la selección se hace dentro del formulario.

## Comprobante e impresión

Ubicación en el archivo: diapositiva 16.

**Idea que debes transmitir:** el mismo contenido se presenta para consulta en pantalla y para impresión; la vista previa pertenece al navegador.

**Imágenes que debes señalar:** «Comprobante en el navegador», a la izquierda; «Vista previa para imprimir o guardar PDF», a la derecha.

[Recorre la captura izquierda desde el encabezado hasta los controles inferiores.]

> Aquí vemos el comprobante completo. En la imagen izquierda aparecen la identidad de la veterinaria, el código generado para el ejemplo y los datos de la solicitud. Se presentan el tutor, la mascota, la especie, el servicio, la fecha y el turno.
>
> También se incluye una indicación para la visita y, debajo, los controles de WhatsApp, impresión y cierre. El comprobante permite revisar la información que se acaba de ingresar y tener un resumen para conservar.

[Señala la hoja blanca y la opción de destino en la imagen derecha.]

> En la imagen derecha vemos qué ocurre al pulsar “Imprimir o guardar PDF”. El botón utiliza `window.print()` para abrir el diálogo de impresión del navegador. Desde allí se puede elegir una impresora o la opción de guardar como PDF.
>
> La apariencia cambia porque el proyecto incluye estilos CSS para impresión: se utiliza un fondo claro y se ocultan los botones de interacción. Los datos de la solicitud permanecen, pero se presentan de una forma adecuada para la hoja.
>
> El acceso a WhatsApp prepara un mensaje mediante un enlace; actualmente utiliza un número de muestra. El envío requeriría la acción del usuario. En la demostración nos concentraremos en revisar el comprobante, abrir la impresión y regresar a la página.

**Transición:**

> Finalmente, revisamos cómo se presentan estas pantallas cuando el ancho disponible corresponde a una vista móvil.

**Referencia de preparación:** [MDN: window.print()](https://developer.mozilla.org/en-US/docs/Web/API/Window/print) documenta la apertura del diálogo de impresión. En el proyecto, la transformación visual está en `@media print` y los controles se agrupan con `no-print`. La opción PDF de esta demostración la proporciona el navegador; no existe una generación de PDF implementada en el servidor.

**Precisión sobre el comprobante:** el código `CHUMP-` seguido de cuatro cifras se genera aleatoriamente. No se comprueba su unicidad en una base de datos. El mensaje visual de éxito no prueba confirmación administrativa. El botón Cerrar utiliza `window.close()` sobre la pestaña abierta desde el formulario.

## Adaptación a dispositivos móviles

Ubicación en el archivo: diapositiva 17.

**Idea que debes transmitir:** las tres capturas evidencian cómo se reorganiza la interfaz en el tamaño concreto probado: 390 × 844.

**Imágenes que debes señalar, de izquierda a derecha:** «Inicio móvil», «Formulario móvil completo» y «Comprobante móvil: parte superior».

[Señala la etiqueta del tamaño probado y la primera captura.]

> Esta diapositiva presenta tres estados de la aplicación en una vista de 390 por 844 píxeles, obtenida con el modo adaptable del navegador. Nos permite observar cómo responde la interfaz al disponer de menos ancho.
>
> En la imagen izquierda, el inicio reorganiza el contenido. El menú se presenta mediante el botón de tres líneas, el título ocupa varias líneas y el acceso para reservar permanece visible. Esta distribución facilita consultar la información en una pantalla estrecha.

[Señala los campos y el botón de confirmación de la imagen central.]

> En la imagen central vemos el formulario móvil completado. El nombre del tutor y el teléfono se colocan uno debajo del otro; otros datos, como mascota y especie, conservan una distribución en pareja. Los campos se organizan para aprovechar el ancho disponible y el botón de confirmación aparece al final del formulario.

[Señala el encabezado y el bloque de datos de la tercera captura.]

> La imagen derecha muestra la parte superior del comprobante. El nombre de la veterinaria y algunas etiquetas se distribuyen en varias líneas. Si el contenido supera la altura de la pantalla, se accede a la parte inferior mediante desplazamiento vertical.
>
> Estas imágenes muestran una adaptación concreta del inicio, el formulario y el comprobante. La evidencia corresponde al tamaño indicado; las pruebas en otros dispositivos y navegadores pueden ampliar esta validación.

**Transición a la demostración, después de explicar toda la lámina:**

> Ahora voy a comprobar este recorrido en la aplicación: consultar un servicio, completar la solicitud, revisar el comprobante, abrir la impresión y mostrar su adaptación móvil.

[Cambias de la presentación al navegador. Todavía no avanzas a Gracias.]

**Precisión para señalar las capturas:** la tercera imagen muestra solo la parte superior del comprobante. Sus botones están más abajo y no aparecen en ese recorte. Algunas opciones de los selectores se ven abreviadas por el ancho del control; evita afirmar que todos los textos se ven completos en todos los dispositivos. La vista adaptable simula dimensiones de la ventana, no demuestra por sí sola una prueba en un teléfono físico.

## Demostración en vivo: después de las cinco láminas

Realiza una sola solicitud en escritorio. Conserva su pestaña de comprobante abierta para mostrarla después en modo móvil. Así puedes enseñar las tres pantallas móviles sin volver a ingresar todos los datos.

### Preparación antes de que empiece la exposición

1. Inicia la aplicación, si todavía no está funcionando, desde una terminal que permanecerá abierta:

   ```bash
   cd /home/ilkay/Documentos/UTP/CICLO_VI/MARCOS_DE_DESARROLLO_WEB/SEMANA08/Veterinaria/veterinaria
   bash ./mvnw spring-boot:run
   ```

2. Abre `http://localhost:8080/` en Firefox y comprueba que cargue la página. La navegación en vivo se hace desde la aplicación, no abriendo los HTML como archivos locales.
3. Recarga con `Ctrl + Shift + R` después de levantar la versión corregida. Ensaya una confirmación, el cierre de su comprobante y la reapertura del formulario. Luego deja únicamente la página principal, sin modales abiertos ni modo móvil activado.
4. Ten preparada la PPTX en la diapositiva 13 y practica cambiar de ventana con `Alt + Tab`.
5. Usa conexión a Internet para los recursos externos de la página. Comprueba antes que carguen los estilos, componentes e imágenes.
6. Practica el modo adaptable de Firefox con `Ctrl + Shift + M` y fija ancho 390 y alto 844. Debes activarlo también en la pestaña del comprobante. El [manual de Firefox](https://firefox-source-docs.mozilla.org/devtools-user/responsive_design_mode/) explica el atajo y los controles de dimensiones.

Datos ficticios propuestos para el ensayo y la demostración:

| Campo | Valor de ejemplo |
|---|---|
| Tutor | Carlos Mendoza |
| Teléfono | 999000111 |
| Mascota | Luna |
| Especie | Gato (Felino) |
| Servicio | Consulta Médica General |
| Fecha | Una fecha futura respecto al día de la exposición |
| Turno | Tarde (2pm – 7pm) |

No necesitas repetir las personas y teléfonos de las capturas. Lo que debes comprobar es que los datos elegidos en vivo reaparezcan en su comprobante. El código de la solicitud será distinto porque se genera en cada ejecución.

### Inicio y navegación

[Muestra la página principal. Haz clic en Especialidades y señala una tarjeta. Puedes mostrar Emergencias brevemente si el tiempo lo permite.]

> Esta es la aplicación funcionando en el navegador. Desde el menú accedo a Especialidades y puedo revisar el nombre y la descripción de cada servicio. Los accesos de reserva me permiten abrir el formulario desde estas secciones.

### Apertura del formulario

[Pulsa Agendar Cita en una tarjeta. Señala el modal y el fondo oscurecido.]

> Al pulsar Agendar Cita se abre el formulario sobre la página. El servicio se elige dentro del formulario y se completan los datos del tutor y la mascota.

### Campos obligatorios

[Si tienes tiempo, pulsa Confirmar con el formulario vacío. Deja que aparezca el aviso del navegador.]

> Aquí vemos una validación básica: el navegador solicita completar los campos obligatorios antes de continuar.

[No pruebes teléfonos inválidos ni fechas pasadas como si el prototipo ya los rechazara: esas reglas no están implementadas.]

### Ingreso de los datos

[Completa el ejemplo de Carlos y Luna. Selecciona manualmente Consulta Médica General, una fecha futura y Tarde. Habla al iniciar la acción; después deja unos segundos para completar los campos.]

> Para este ejemplo voy a solicitar una consulta general para Luna. Ingreso los datos de contacto, selecciono la especie, la fecha deseada y el turno de tarde.

### Confirmación y revisión

[Pulsa Confirmar y Agendar Cita. En la nueva pestaña, señala mascota, servicio, fecha y turno.]

> Al confirmar se abre el comprobante. Podemos verificar que aparecen Luna, la consulta general y la fecha y el turno que acabo de seleccionar. Esto muestra el traslado de los datos desde el formulario hasta el resumen.

[Si el navegador bloquea la pestaña, utiliza su aviso para permitir ventanas de este sitio y repite la solicitud. Evita abrir directamente la dirección de confirmación: sin los datos del formulario puede mostrar información de ejemplo y no demostraría este recorrido.]

### Impresión y opción PDF

[Pulsa Imprimir o Guardar PDF. Señala la hoja y el destino Guardar como PDF. Después pulsa Cancelar para continuar. Conserva abierta la pestaña del comprobante.]

> Este botón abre la vista de impresión. Aquí se conserva la información de la solicitud y se ocultan los controles de la página. Desde el destino de impresión puedo elegir guardar el documento como PDF.

### Vista móvil del inicio y del formulario

[Regresa a la pestaña principal. Vuelve a Inicio. Activa `Ctrl + Shift + M` y fija 390 × 844. Abre y cierra el menú de tres líneas. Abre el formulario, señala su distribución y ciérralo con la X. No necesitas volver a enviar otra solicitud.]

> Ahora reduzco la vista a las dimensiones utilizadas en las capturas. El menú adopta su presentación móvil y el contenido se reorganiza. Al abrir el formulario podemos observar cómo se distribuyen sus campos con este ancho.

### Vista móvil del comprobante

[Vuelve a la pestaña del comprobante que dejaste abierta. Activa también allí `Ctrl + Shift + M` y fija 390 × 844. Señala los datos y desplázate hasta los botones inferiores.]

> El comprobante conserva los datos del mismo ejemplo. Su encabezado y sus etiquetas se ajustan al ancho. Al desplazarme hacia abajo puedo acceder a los controles que no aparecían en la captura de la diapositiva.

### Cierre y continuación de la navegación

[Pulsa Cerrar dentro del comprobante. En la página principal pulsa otra vez Reservar Cita y luego cierra el modal con la X. Puedes desactivar el modo móvil antes de regresar a la presentación.]

> Finalmente cierro el comprobante y regreso a la página principal. Puedo abrir nuevamente el formulario y continuar utilizando la plataforma.

[Esta acción demuestra el comportamiento actual después de la corrección del bloqueo. No necesitas contar el incidente durante el discurso si no te lo preguntan.]

### Regreso a la presentación

[Vuelve con `Alt + Tab`. Avanza de la diapositiva 17 a la 18.]

> Gracias por su atención.

No añadas una invitación a preguntas como parte del cierre preparado. Si el docente inicia una ronda, responde cuando corresponda.

## Respuestas breves si el docente profundiza

Estas respuestas son material para preparar la exposición; no se leen dentro del discurso principal.

| Consulta | Respuesta sugerida |
|---|---|
| ¿Qué relación tiene esta interfaz con los diagramas? | La solicitud utiliza los conceptos de propietario, mascota, servicio y cita descritos en el modelo. El prototipo muestra esos datos en pantalla; la persistencia y la gestión administrativa del diseño requieren desarrollo posterior. |
| ¿Dónde interviene Spring Boot? | Inicia la aplicación y atiende las rutas que entregan las vistas. El procesamiento actual de los campos y el almacenamiento temporal se realizan con JavaScript en el navegador. |
| ¿Por qué usan Bootstrap? | Nos proporciona una estructura de distribución y componentes comunes, como tarjetas, navegación y modal. El proyecto añade su contenido, estilos y comportamiento. |
| ¿Qué representa el seis de col-md-6? | Seis de las doce partes de una fila: la mitad del ancho. Esa regla comienza en el punto de cambio md. |
| ¿Una cita ya quedó guardada en la veterinaria? | El prototipo construye un resumen temporal en el navegador. Para registrar la solicitud en una agenda compartida falta conectarla a servicios del servidor y una base de datos. |
| ¿La fecha o el turno están disponibles? | Son preferencias seleccionadas. El prototipo aún no consulta una agenda ni verifica cupos. |
| ¿Qué valida required? | Que se complete el campo obligatorio. Las reglas específicas de teléfono, fechas, disponibilidad y validación en el servidor deben implementarse por separado. |
| ¿Los datos se pierden al recargar? | sessionStorage puede conservar los datos durante la sesión incluso al recargar. No proporciona un registro central permanente del negocio. |
| ¿El código es único? | En este avance se genera aleatoriamente. Su unicidad no está respaldada por una base de datos. |
| ¿El servidor genera el PDF? | La interfaz invoca window.print y el navegador ofrece guardar como PDF. Los estilos CSS de impresión preparan su apariencia. |
| ¿Se envía automáticamente un WhatsApp? | El enlace prepara un texto y utiliza un número de muestra. El usuario tendría que realizar el envío; no hay mensajería automática implementada. |
| ¿Por qué el comprobante móvil está cortado en la captura? | La captura recoge la parte superior de una página más alta que la vista. Los controles inferiores se alcanzan mediante desplazamiento vertical. |
| ¿Por qué la nueva pestaña aparece inicialmente en escritorio? | El modo adaptable se activa en la pestaña que se está inspeccionando. Por eso también se activa en el comprobante. |
| ¿Ya corrigieron el bloqueo al cerrar? | Sí. Se eliminó la carga duplicada de Bootstrap y se mantuvo un único flujo de procesamiento del formulario. Se verificó confirmar, cerrar el comprobante y volver a abrir el formulario en escritorio y vista móvil. |

La corrección y sus verificaciones están documentadas en [Correccion_bloqueo_modal.md](../DIAGNOSTICO_MODAL/Correccion_bloqueo_modal.md). El estado corregido es posterior a las notas iniciales de la PPTX sobre esa incidencia.

## Tarjeta de apoyo para exponer sin leer todo

| Momento | Secuencia de ideas que debes recordar |
|---|---|
| Servicios y navegación | Izquierda: inicio. Centro: servicios. Derecha: urgencias. Distintos accesos al mismo formulario. |
| Bootstrap | Código → fila y separación → doce partes → una, dos o tres tarjetas → modal. |
| Solicitud | Tutor y mascota → servicio → fecha y turno → mismos datos en el resumen → almacenamiento temporal. |
| Comprobante e impresión | Datos completos → controles → vista previa → CSS de impresión → opción PDF del navegador. |
| Móvil | Tamaño probado → menú → campos → comprobante → desplazamiento vertical. |
| Demostración | Navegar → abrir → completar → confirmar → comparar → imprimir → vista móvil → cerrar → reabrir. |
| Cierre | Volver a la presentación → Gracias por su atención. |

Si necesitas acortar, conserva la explicación de cada imagen y reduce los comentarios secundarios. En vivo puedes omitir la visita a urgencias y la prueba del formulario vacío. Mantén la confirmación, la comparación de datos, la impresión, la evidencia móvil y la posibilidad de regresar y abrir nuevamente el formulario.

## Archivos revisados para preparar el guion

- [APF2_Veterinaria_Chumpitaz.pptx](APF2_Veterinaria_Chumpitaz.pptx): presentación actual.
- [MODELO_EDITABLE.json](COMPATIBILIDAD/MODELO_EDITABLE.json): títulos, textos y capturas efectivas de las láminas 13–18.
- [REPARTO_EXPOSICION_4_BLOQUES.md](REPARTO_EXPOSICION_4_BLOQUES.md): límites del bloque y continuidad de cada tema.
- [index.html](../Veterinaria/veterinaria/src/main/resources/templates/index.html): navegación, tarjetas, modal y campos.
- [reserva.js](../Veterinaria/veterinaria/src/main/resources/static/reserva.js): lectura de datos, almacenamiento temporal y apertura del comprobante.
- [confirmacion.html](../Veterinaria/veterinaria/src/main/resources/templates/confirmacion.html): resumen, impresión, enlace de contacto y cierre.

Este archivo es una guía aparte. Para prepararlo no se modificó el código, la PPTX, el PDF ni el ZIP de entrega. No se enviaron mensajes ni se realizó una publicación en UTP.
