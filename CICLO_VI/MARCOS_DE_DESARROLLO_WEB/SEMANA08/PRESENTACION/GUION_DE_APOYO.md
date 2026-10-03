# Guion de apoyo de la presentación

Notas independientes de la persona que exponga. Tiempo provisional: 14 min 40 s, más transiciones.


## Plataforma web para la Veterinaria Chumpitaz

OBJETIVO
identificar el proyecto y presentar al equipo con una composición universitaria sobria.

EXPLICACIÓN
Presentamos la plataforma web de la Veterinaria Chumpitaz. Explicaremos el problema que aborda, sus tres modelos UML y la parte del prototipo que ya funciona con tecnologías web

ELEMENTOS QUE SEÑALAR
Relacionar las imágenes y sus captions con la idea central del título.

ESTADO Y PRECISIONES
Contexto del proyecto y exposición universitaria.

TRANSICIÓN Y ENSAYO
Primero recordaremos el problema que orienta el desarrollo
Tiempo provisional: 20 segundos.


## Problemática y objetivo de la plataforma

OBJETIVO
enlazar la entrega anterior con el desarrollo actual sin repetir misión, visión, organigrama o antecedentes.

EXPLICACIÓN
En PF1 identificamos como problema la coordinación manual de citas y la información repartida entre canales. Este es el diagnóstico preliminar del grupo, no un resultado estadístico validado. La plataforma propone reunir información y facilitar la solicitud. Aquí mostramos el prototipo que ya puede ejecutarse en el navegador

ELEMENTOS QUE SEÑALAR
Relacionar las imágenes y sus captions con la idea central del título.

ESTADO Y PRECISIONES
Contexto del proyecto y exposición universitaria. La problemática parte del diagnóstico de PF1. No se presentan métricas de mejora verificadas. Las cifras promocionales visibles en la web no constituyen resultados de investigación.

TRANSICIÓN Y ENSAYO
Para delimitar qué hará el sistema, identificamos sus actores y casos de uso
Tiempo provisional: 45 segundos.


## Casos de uso: visión general

OBJETIVO
ubicar a los actores y el límite del sistema antes de leer sus funciones.

EXPLICACIÓN
Este diagrama responde qué puede hacer cada actor. El rectángulo delimita la plataforma; los actores quedan fuera y se relacionan con las funciones internas. Cliente, Personal Administrativo y Soporte TI representan responsabilidades distintas. Es el alcance diseñado: no todas las funciones se encuentran implementadas

ELEMENTOS QUE SEÑALAR
identificar primero los tres actores y después el rectángulo. No recorrer aún todos los óvalos.

ESTADO Y PRECISIONES
Diseño propuesto: el UML y el DER describen el sistema previsto; las entidades, los servicios y la BD aún no están implementados.

TRANSICIÓN Y ENSAYO
Veamos cómo se distribuyen esas funciones y qué comportamientos son obligatorios
Tiempo provisional: 45 segundos.


## Actores y funcionalidades del sistema

OBJETIVO
explicar el caso central de solicitud y las funciones de administración/soporte.

EXPLICACIÓN
El cliente consulta información y solicita una cita. La relación “incluye” expresa una parte obligatoria: registrar propietario/mascota y seleccionar servicio, fecha y horario. Administración revisaría, confirmaría, cancelaría o reprogramaría citas. Soporte TI gestionaría usuarios y contenido. El catálogo de productos y la consulta de estado pertenecen al diseño; la pantalla actual presenta servicios y un comprobante del prototipo

ELEMENTOS QUE SEÑALAR
seguir ambas flechas desde Enviar solicitud de cita y luego una flecha administrativa hacia Iniciar sesión. No explicar “incluye” como una operación opcional.

ESTADO Y PRECISIONES
Diseño propuesto: el UML y el DER describen el sistema previsto; las entidades, los servicios y la BD aún no están implementados. Las relaciones include representan pasos incluidos en los casos de uso: no opciones independientes. Consulta de productos, seguimiento y gestión son alcance diseñado; no funciones verificadas en el prototipo.

TRANSICIÓN Y ENSAYO
Ya definimos qué hace cada actor. Ahora veremos los datos y relaciones que necesita ese sistema
Tiempo provisional: 70 segundos.


## Diagrama de clases: estructura del sistema

OBJETIVO
presentar el modelo de entidades y ubicar a Cita como su núcleo.

EXPLICACIÓN
El diagrama de clases responde con qué datos se construirá la solución. Distinguimos clases del dominio como Propietario, Mascota, Cita y Servicio, una enumeración de estados y un componente de administración. Producto pertenece al catálogo previsto. Estos nombres no deben confundirse con clases Java ya implementadas; actualmente el proyecto contiene el punto de entrada y el controlador web

ELEMENTOS QUE SEÑALAR
señalar Propietario, Mascota, Cita y Servicio en ese orden. Mencionar Usuario, Producto y PanelAdministracion sin leer todos sus atributos.

ESTADO Y PRECISIONES
Diseño propuesto: el UML y el DER describen el sistema previsto; las entidades, los servicios y la BD aún no están implementados. Propietario solicita; Usuario gestiona. PanelAdministracion administra varias citas. No inventar multiplicidades para Usuario–PanelAdministracion. Estas clases no existen todavía como entidades Java en la aplicación.

TRANSICIÓN Y ENSAYO
Las líneas entre estas clases indican responsabilidades y cantidades de objetos relacionados
Tiempo provisional: 60 segundos.


## Entidades, relaciones y estados de cita

OBJETIVO
explicar multiplicidades y estados con el caso de solicitud, sin inventar relaciones ausentes.

EXPLICACIÓN
Según el modelo, un propietario tiene una o varias mascotas. Una mascota puede tener ninguna cita todavía o varias a lo largo del tiempo. Cada cita corresponde a un servicio, mientras un servicio puede aparecer en muchas citas. EstadoCita limita los estados previstos. El código actual no implementa esta enumeración ni un proceso administrativo de cambio de estado. El panel se relaciona con varias citas y Usuario las gestiona; Propietario es quien las solicita

ELEMENTOS QUE SEÑALAR
Relacionar las imágenes y sus captions con la idea central del título.

ESTADO Y PRECISIONES
Diseño propuesto: el UML y el DER describen el sistema previsto; las entidades, los servicios y la BD aún no están implementados. Se incorpora el DER creado para el capítulo 18 del informe sin añadir una diapositiva. Mostrar idCita como PK y las FK de propietario, mascota, gestor, servicio y estado. PK identifica una fila; FK relaciona tablas. El DER completo está en el informe. La relación Propietario–Mascota exige al menos una mascota en este diseño; Mascota puede tener cero o muchas citas. Cada cita corresponde a un servicio. Estados propuestos: PENDIENTE, CONFIRMADA, CANCELADA y REPROGRAMADA. No existe BD implementada; no confundir claves futuras con el código aleatorio del comprobante.

TRANSICIÓN Y ENSAYO
Ahora que tenemos las entidades, explicaremos cómo se comunicarían los componentes y qué parte existe en el prototipo
Tiempo provisional: 90 segundos.


## Diagrama de secuencia: visión general

OBJETIVO
ubicar participantes, orden temporal y separación entre solicitud y gestión.

EXPLICACIÓN
La secuencia explica cómo se comunicarían los participantes a lo largo del tiempo. Tiene seis líneas de vida y dos momentos: envío del cliente y gestión administrativa posterior. El modelo propone un controlador, servicio y base de datos. Ampliaremos cada parte para leer sus mensajes; esta primera imagen nos permite ubicarlas

ELEMENTOS QUE SEÑALAR
recorrer horizontalmente los participantes y señalar el separador «Gestión posterior». No leer todas las flechas en esta slide.

ESTADO Y PRECISIONES
Diseño propuesto: el UML y el DER describen el sistema previsto; las entidades, los servicios y la BD aún no están implementados. Contar seis participantes: Cliente, Vista, Controller, Servicio de Citas, Base de Datos y Personal Administrativo. El texto del PDF original dice cinco; seguir el dibujo. La línea horizontal separa la solicitud de la gestión posterior.

TRANSICIÓN Y ENSAYO
Seguimos primero el recorrido de una nueva solicitud
Tiempo provisional: 30 segundos.


## Registro de una solicitud de cita

OBJETIVO
explicar el recorrido diseñado desde los datos del cliente hasta la respuesta del sistema.

EXPLICACIÓN
El cliente completa el formulario. En el diseño, la Vista envía los datos al Controller y este delega el registro al Servicio de Citas. El servicio guardaría la cita con estado PENDIENTE. El resultado regresaría hasta la Vista para informar al cliente. El mensaje de respuesta JSON pertenece a esta propuesta: la aplicación actual todavía no realiza ese envío ni esa persistencia

ELEMENTOS QUE SEÑALAR
seguir tres tramos: entrada Vista–Controller; Controller–Servicio–BD; regreso de las respuestas. Explicar el recorrido, no leer todos los nombres de métodos.

ESTADO Y PRECISIONES
Diseño propuesto: el UML y el DER describen el sistema previsto; las entidades, los servicios y la BD aún no están implementados. la validación dibujada en JS forma parte del modelo. Actualmente se observan campos HTML obligatorios y captura de valores; no presentar esa evidencia como validación completa de negocio en el servidor. El INSERT, la respuesta JSON y el idCita persistido son parte del diseño. El código actual no envía una solicitud POST a un servicio de negocio; usa JavaScript y sessionStorage.

TRANSICIÓN Y ENSAYO
Después de recibir solicitudes, el diseño contempla su gestión administrativa
Tiempo provisional: 60 segundos.


## Gestión posterior de la solicitud

OBJETIVO
explicar el segundo momento del modelo y sus estados posibles.

EXPLICACIÓN
En este dibujo, Administración envía actualizarEstado al Controller. El Controller llama a cambiarEstado en el Servicio de Citas y se propone un UPDATE en la base de datos. La respuesta confirma la actualización. Aquí podrían confirmarse, cancelarse o reprogramarse citas. El panel y estas operaciones son parte del desarrollo previsto; no tenemos una pantalla administrativa implementada que demostrar

ELEMENTOS QUE SEÑALAR
comenzar en el actor de la derecha, seguir la flecha hacia Controller y luego hacia Servicio/BD. El sentido del primer mensaje es importante.

ESTADO Y PRECISIONES
Diseño propuesto: el UML y el DER describen el sistema previsto; las entidades, los servicios y la BD aún no están implementados. En este tramo la flecha llega directamente desde Personal Administrativo al Controller. El Controller delega cambiarEstado en Servicio de Citas; no añadir un paso por la Vista. El panel y la actualización en BD están pendientes.

TRANSICIÓN Y ENSAYO
Pasemos del diseño a las evidencias de la aplicación que sí estamos ejecutando
Tiempo provisional: 40 segundos.


## Configuración y arranque con Spring Boot

OBJETIVO
demostrar la configuración de tecnologías y la ejecución del servidor.

EXPLICACIÓN
El POM define Java 21 y las dependencias. Web MVC permite atender rutas web y Thymeleaf incorpora la renderización de las plantillas. Spring Boot inicia la aplicación con Tomcat embebido. La captura del registro muestra que arrancó en localhost, puerto 8080. Esto demuestra ejecución; el procesamiento de las citas se revisa por separado

ELEMENTOS QUE SEÑALAR
Relacionar las imágenes y sus captions con la idea central del título.

ESTADO Y PRECISIONES
Implementación observada en capturas y código. El almacenamiento de la solicitud es temporal en el navegador; no existe persistencia en BD. la captura de arranque acredita que la aplicación se inició en esa prueba. No afirmar que es un servidor desplegado públicamente o que tiene disponibilidad de producción. El POM muestra dependencias; el log demuestra el arranque. Tomcat atiende HTTP en el puerto 8080. Web MVC aporta el manejo de solicitudes; Thymeleaf resuelve las plantillas. Spring Cloud aparece en el POM, pero no prueba microservicios implementados. Se usa un recorte para el banner y otro para las líneas de arranque.

TRANSICIÓN Y ENSAYO
Veamos cómo una URL termina mostrando una de nuestras páginas
Tiempo provisional: 50 segundos.


## Controlador y renderización con Thymeleaf

OBJETIVO
explicar una integración real del backend con la interfaz, sin atribuirle lógica inexistente.

EXPLICACIÓN
Controller identifica esta clase como controlador web. GetMapping relaciona las rutas con los métodos. Para la página principal se devuelve el nombre index y para el comprobante, confirmacion. Las plantillas están en templates y el motor Thymeleaf participa en resolver y renderizar esas vistas. La integración es básica: aquí no enviamos un Model con una cita ni recibimos los campos mediante POST. La ruta confirmacion.html es un alias explícito del controlador, no un archivo servido desde static

ELEMENTOS QUE SEÑALAR
mostrar `@Controller`, el primer `@GetMapping`, `return "index"` y el segundo método. Evitar perder tiempo en las tres variantes de mayúsculas de inicio.

ESTADO Y PRECISIONES
Implementación observada en capturas y código. El almacenamiento de la solicitud es temporal en el navegador; no existe persistencia en BD. return "index" resuelve templates/index.html; return "confirmacion" resuelve la plantilla del comprobante. /confirmacion.html es una ruta GET del controlador, no una prueba de que sea un archivo servido desde static. La integración de Thymeleaf es básica: no hay atributos th:* ni datos enviados mediante Model.

TRANSICIÓN Y ENSAYO
Los datos del comprobante se preparan actualmente en el navegador, como veremos en JavaScript
Tiempo provisional: 60 segundos.


## Funcionamiento actual y alcance pendiente

OBJETIVO
explicar dónde están los datos hoy y relacionarlo con el modelo futuro.

EXPLICACIÓN
JavaScript reúne los valores en datosReserva. sessionStorage.setItem serializa ese objeto en el navegador. Después se oculta el modal, se reinicia el formulario y se abre el comprobante. Las capturas muestran ese recorrido funcionando. El código aleatorio del comprobante no es un identificador de una fila guardada en base de datos. El siguiente desarrollo técnico debe conectar la solicitud con el procesamiento y la persistencia previstos en los UML

ELEMENTOS QUE SEÑALAR
seleccionar visualmente `datosReserva`, `sessionStorage.setItem` y `window.open`. El cierre y reset del formulario son operaciones de interfaz, no transacciones de base de datos.

ESTADO Y PRECISIONES
Implementación observada en capturas y código. El almacenamiento de la solicitud es temporal en el navegador; no existe persistencia en BD. La generación CHUMP usa un número aleatorio, no una clave de BD. sessionStorage conserva información por sesión/pestaña; el comprobante se abre en una pestaña nueva del mismo origen. El fallo reportado del fondo oscurecido después de cerrar no se corrigió: la exposición usa estas evidencias y cualquier demo debe ensayarse. No afirmar que el cierre del modal quedó reparado.

TRANSICIÓN Y ENSAYO
Veamos cómo esta implementación se presenta al usuario y cómo se adapta al móvil
Tiempo provisional: 70 segundos.


## Servicios y navegación de la plataforma

OBJETIVO
ubicar las secciones principales de la interfaz antes de la demostración.

EXPLICACIÓN
La página organiza la información de la veterinaria en inicio, especialidades, urgencias y otros contenidos. Los botones de reserva abren el mismo formulario. Aquí mostramos un catálogo de servicios; el catálogo de productos del UML es una función propuesta. Tampoco afirmamos que los botones visuales de categorías ya filtren las tarjetas: esa lógica no se verificó en el código

ELEMENTOS QUE SEÑALAR
Relacionar las imágenes y sus captions con la idea central del título.

ESTADO Y PRECISIONES
Implementación observada en capturas y código. El almacenamiento de la solicitud es temporal en el navegador; no existe persistencia en BD. Los servicios presentados son contenido de interfaz; el catálogo de productos del modelo aún es propuesto. Los números promocionales de la portada web no se usan como evidencia de impacto. La captura de urgencias es información de la página, no validación de disponibilidad clínica.

TRANSICIÓN Y ENSAYO
La disposición de estas tarjetas y controles se apoya en Bootstrap
Tiempo provisional: 35 segundos.


## Diseño de la interfaz con Bootstrap

OBJETIVO
relacionar clases reales del código con tarjetas y formulario modal.

EXPLICACIÓN
row agrupa las tarjetas y g-4 establece el espacio entre ellas. col-12 ocupa la fila; col-md-6 usa la mitad y col-lg-4 un tercio, según los puntos de cambio definidos por Bootstrap. card organiza cada servicio y el modal permite abrir el formulario sin abandonar la página. Los campos obligatorios usan required. Las clases prueban la regla de distribución; las capturas móviles muestran parte de la adaptación observada

ELEMENTOS QUE SEÑALAR
mostrar la fila y las tres clases de columna. Luego relacionarlas con la tarjeta y el modal de las fotos.

ESTADO Y PRECISIONES
Implementación observada en capturas y código. El almacenamiento de la solicitud es temporal en el navegador; no existe persistencia en BD. required es validación del navegador; no sustituye las reglas de negocio o la validación futura en el servidor. La evidencia móvil no incluye todas las tarjetas a todos los anchos, por lo que no describirla como prueba exhaustiva de todo el sitio. required es una validación del navegador; las reglas de negocio y la validación en el servidor quedan pendientes. Las clases de columnas prueban la distribución declarada, no una prueba exhaustiva de cada pantalla y navegador.

TRANSICIÓN Y ENSAYO
Ahora seguimos una solicitud desde el formulario hasta su comprobante
Tiempo provisional: 50 segundos.


## Demostración de la solicitud de cita

OBJETIVO
mostrar los datos que utiliza la solicitud y el resultado del flujo actual.

EXPLICACIÓN
El usuario completa sus datos y los de su mascota, selecciona servicio, fecha y turno, y confirma el formulario. El prototipo prepara el resumen y abre el comprobante. Es una demostración del recorrido de interfaz y del traslado de datos en el navegador. No comprueba disponibilidad real ni confirma una cita en la agenda del negocio

ELEMENTOS QUE SEÑALAR
Relacionar las imágenes y sus captions con la idea central del título.

ESTADO Y PRECISIONES
Implementación observada en capturas y código. El almacenamiento de la solicitud es temporal en el navegador; no existe persistencia en BD. Ambas capturas corresponden al mismo ejemplo de escritorio. La etiqueta de éxito pertenece a la interfaz: no demuestra confirmación administrativa ni agenda persistida. No comprobar disponibilidad real ni enviar WhatsApp en esta demostración.

TRANSICIÓN Y ENSAYO
Ese resumen también tiene una presentación preparada para imprimir
Tiempo provisional: 50 segundos.


## Comprobante e impresión

OBJETIVO
explicar la salida imprimible del prototipo y sus controles.

EXPLICACIÓN
El comprobante reúne los datos de la solicitud. El botón de impresión llama a window.print y la vista previa ofrece guardar como PDF. La captura prueba la apertura de esa vista, no una entrega a la veterinaria. El botón de WhatsApp abre un enlace con un número de muestra; no existe envío automático de mensajes ni confirmación administrativa implementada

ELEMENTOS QUE SEÑALAR
Relacionar las imágenes y sus captions con la idea central del título.

ESTADO Y PRECISIONES
Implementación observada en capturas y código. El almacenamiento de la solicitud es temporal en el navegador; no existe persistencia en BD. window.print abre la vista previa del navegador. La captura demuestra la opción de guardar, no que ya se entregó un PDF al negocio. WhatsApp usa un número de muestra y no envía mensajes automáticamente. El botón Cerrar se muestra como parte de la interfaz, sin afirmar que su incidencia fue corregida.

TRANSICIÓN Y ENSAYO
Finalmente revisamos estas pantallas en una vista móvil
Tiempo provisional: 40 segundos.


## Adaptación a dispositivos móviles

OBJETIVO
mostrar evidencia visual de tres páginas/estados en el ancho móvil probado.

EXPLICACIÓN
Las capturas se tomaron en el modo adaptable de Firefox a 390 por 844. El inicio muestra el menú móvil y los botones; el formulario se ve completo hasta confirmar; el comprobante ajusta su título y los datos. El desplazamiento vertical de una página extensa es normal. El comprobante se abrió en una pestaña nueva, por eso activamos también allí la vista adaptable. Su captura muestra la parte superior y no los controles inferiores

ELEMENTOS QUE SEÑALAR
indicar el botón de navegación móvil, la organización de campos y la división del título del comprobante. No leer datos personales de las capturas.

ESTADO Y PRECISIONES
Implementación observada en capturas y código. El almacenamiento de la solicitud es temporal en el navegador; no existe persistencia en BD. algunas opciones seleccionadas de los desplegables se ven abreviadas por su ancho. No declarar que todos los textos, dispositivos y navegadores se han validado completamente. La prueba presentada es concreta y limitada al tamaño mostrado. La captura del comprobante es parcial: no muestra los botones inferiores. Algunas opciones se abrevian por el ancho disponible. Esta evidencia corresponde al tamaño probado, no a validación de todos los móviles. El desplazamiento vertical de páginas largas es normal.

TRANSICIÓN Y ENSAYO
Con estas evidencias mostramos el diseño y el alcance actual de la plataforma
Tiempo provisional: 55 segundos.


## Gracias por su atención

OBJETIVO
Cerrar la exposición con un agradecimiento breve.

EXPLICACIÓN
Gracias por su atención.

ELEMENTOS QUE SEÑALAR
El mensaje de agradecimiento centrado.

ESTADO Y PRECISIONES
Cierre de la exposición universitaria.

TRANSICIÓN Y ENSAYO
Finalizar la exposición.
Tiempo provisional: 10 segundos.
