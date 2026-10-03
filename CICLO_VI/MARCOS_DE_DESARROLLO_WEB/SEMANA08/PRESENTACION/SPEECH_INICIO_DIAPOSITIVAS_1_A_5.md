# Guion sencillo para iniciar la presentación

Presentación: `APF2_Veterinaria_Chumpitaz.pptx`. Alcance: diapositivas 1–5. Preparado a partir de los textos y las imágenes de la presentación actual.

Primero explica estas cinco láminas y después entrega el turno al siguiente compañero. La demostración en vivo corresponde al bloque final de interfaz.

Las indicaciones entre corchetes no se leen. El discurso está en los bloques de cita. Ajusta el saludo al horario de la exposición. No hace falta leer todos los nombres, atributos ni funciones de los diagramas.

## Portada: Plataforma web para la Veterinaria Chumpitaz

[Saluda y señala el título. Después señala brevemente la captura de la página.]

> Buenas tardes, profesor y compañeros. Somos el equipo del proyecto Plataforma web para la Veterinaria Chumpitaz.
>
> Nuestro proyecto busca organizar la información de la veterinaria y facilitar las solicitudes de cita para sus clientes.
>
> Durante la exposición presentaremos el problema identificado, los diagramas UML que describen el sistema y el prototipo web que hemos desarrollado. La imagen de la portada muestra su página principal.

## Problemática y objetivo de la plataforma

[Señala primero el diagnóstico de la izquierda y después la captura de la derecha.]

> En nuestro diagnóstico inicial identificamos que la coordinación manual de citas y la información distribuida entre distintos medios pueden dificultar la atención al cliente.
>
> Por ejemplo, consultar un servicio o coordinar un horario puede requerir llamadas o mensajes, sin contar con un registro centralizado.
>
> La imagen de la izquierda resume ese problema. A la derecha mostramos el prototipo actual de nuestra plataforma.
>
> El objetivo es reunir la información de los servicios y facilitar la solicitud de citas desde una página web. Con esa necesidad definida, pasamos a establecer qué funciones debe tener el sistema.

## Casos de uso: visión general

[En el diagrama izquierdo señala los tres actores y el rectángulo del sistema. En el detalle derecho señala al cliente.]

> Este diagrama de casos de uso muestra quiénes interactúan con la plataforma y qué pueden hacer.
>
> Tenemos tres actores. El cliente consulta información y solicita citas. El personal administrativo gestiona las solicitudes. El soporte TI administra usuarios y actualiza el contenido.
>
> El rectángulo representa los límites de la plataforma y los óvalos representan sus funciones. Las líneas conectan a cada actor con las acciones que le corresponden.
>
> La imagen izquierda muestra el diagrama completo y la derecha amplía las funciones del cliente. Este es el diseño propuesto del sistema; algunas funciones todavía están pendientes de implementación.

## Actores y funcionalidades del sistema

[Señala Enviar solicitud de cita y sus dos relaciones include en la imagen izquierda. Después señala la gestión y el inicio de sesión en la imagen derecha.]

> Aquí vemos con más detalle cómo se distribuyen las funciones.
>
> En la parte izquierda, el cliente puede consultar información y enviar una solicitud de cita. Para solicitarla debe registrar los datos del propietario y la mascota, y seleccionar el servicio, la fecha y el horario.
>
> Las flechas marcadas como “include” indican que esas acciones forman parte obligatoria de la solicitud.
>
> En la parte derecha están las funciones de administración y soporte. El personal administrativo puede revisar, confirmar, cancelar o reprogramar citas. En el diseño, estas operaciones requieren iniciar sesión.
>
> Soporte TI se encarga de usuarios y contenido. Así, cada actor tiene responsabilidades definidas dentro de la plataforma.

## Diagrama de clases: estructura del sistema

[Señala Propietario, Mascota, Cita y Servicio en el modelo completo. Después señala el detalle de Cita y EstadoCita a la derecha.]

> Después de definir las funciones, este diagrama muestra cómo se organiza la información que necesita el sistema.
>
> Propietario representa a la persona responsable de la mascota. Mascota contiene los datos del paciente, como su nombre y especie. Cita reúne la fecha, la hora y el estado de la solicitud. Servicio identifica la atención que se solicita.
>
> La imagen izquierda muestra el modelo completo. La derecha amplía Cita, Servicio y los estados previstos: pendiente, confirmada, cancelada y reprogramada.
>
> Estos estados permiten distinguir cómo avanza una solicitud. Las líneas representan relaciones entre los elementos del modelo.
>
> Este diagrama describe la estructura propuesta; las clases del dominio todavía no están implementadas como entidades Java en el prototipo.

**Entrega del turno:**

> A continuación, mi compañero explicará con más detalle las relaciones entre estos elementos y el modelo de datos.

## Recordatorio breve para ensayar

| Lámina | Idea principal |
|---|---|
| Portada | Presentar el proyecto y lo que explicará el equipo. |
| Problemática | Izquierda: necesidad identificada. Derecha: prototipo. Objetivo: organizar información y solicitudes. |
| Casos de uso | Tres actores, límites del sistema y funciones. |
| Funcionalidades | Datos necesarios para solicitar; administración y soporte; include significa acción incluida obligatoriamente. |
| Clases | Propietario, mascota, cita y servicio; estados; estructura propuesta. |

Presenta la gestión administrativa como parte del diseño previsto. Evita afirmar que ya existe un panel funcional o una agenda conectada a una base de datos. El catálogo de productos y la consulta de estado que aparecen en el UML también pertenecen al alcance propuesto.

No se modificó la presentación ni los entregables. Este documento es únicamente un guion de apoyo para el expositor.
