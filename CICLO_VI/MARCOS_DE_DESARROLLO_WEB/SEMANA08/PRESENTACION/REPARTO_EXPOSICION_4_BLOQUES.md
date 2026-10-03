# Reparto de la exposición en cuatro bloques

Presentación: `APF2_Veterinaria_Chumpitaz.pptx`.

Se reparten las 16 diapositivas de contenido. La portada es la diapositiva 1 y el agradecimiento es la 18; ambas quedan fuera del reparto. Las posiciones sirven para ubicar las láminas en el archivo, sin añadir números ni responsables dentro de la PPTX.

Cada compañero elige un bloque y explica su tema completo. Las ampliaciones de un mismo UML y las etapas de la demostración permanecen con la misma persona. El reparto es por contenido, no por igual cantidad de láminas.

| Bloque | Diapositivas | Cantidad | Tema |
|---|---|---:|---|
| Contexto y casos de uso | 2–4 | 3 | Problema, objetivo, actores y funcionalidades. |
| Clases y modelo de datos | 5–6 | 2 | Estructura del sistema, entidades, relaciones, estados y detalle del DER. |
| Secuencia y funcionamiento técnico | 7–12 | 6 | Flujo propuesto, registro y gestión posterior; implementación actual con Spring Boot, controlador y JavaScript. |
| Interfaz y demostración | 13–17 | 5 | Navegación, Bootstrap, reserva, comprobante, impresión y adaptación móvil. |

Total: **3 + 2 + 6 + 5 = 16 diapositivas de contenido**.

## Contexto y casos de uso

- 2: Problemática y objetivo de la plataforma.
- 3: Casos de uso: visión general.
- 4: Actores y funcionalidades del sistema.

Explicar qué problema se busca resolver, cuál es el objetivo de la plataforma y qué pueden hacer el cliente, la administración y el soporte TI en el diseño propuesto. El diagrama general y sus detalles pertenecen a la misma explicación.

Terminar con los actores y las funcionalidades. El siguiente bloque explica cómo se organizan los elementos del sistema para representar esas necesidades.

## Clases y modelo de datos

- 5: Diagrama de clases: estructura del sistema.
- 6: Entidades, relaciones y estados de cita.

Explicar Propietario, Mascota, Cita, Servicio y los demás elementos del modelo, sus relaciones y los estados de una cita. Relacionar el detalle del DER con las claves que identifican y conectan los registros. Presentarlo como diseño propuesto, porque la aplicación actual todavía no persiste estos datos en una base de datos.

Aunque este bloque tiene dos láminas, concentra interpretación de diagramas y relaciones; su preparación y explicación no se miden únicamente por la cantidad de imágenes.

Terminar con las relaciones y los estados. El siguiente bloque muestra cómo intervienen esos elementos durante la solicitud y su gestión.

## Secuencia y funcionamiento técnico

- 7: Diagrama de secuencia: visión general.
- 8: Registro de una solicitud de cita.
- 9: Gestión posterior de la solicitud.
- 10: Configuración y arranque con Spring Boot.
- 11: Controlador y renderización con Thymeleaf.
- 12: Funcionamiento actual y alcance pendiente.

Explicar el recorrido propuesto entre Vista, Controller, Servicio y BD, tanto para registrar como para gestionar la solicitud. Después contrastarlo con el prototipo actual: Spring Boot inicia la aplicación, el controlador sirve las vistas y JavaScript conserva temporalmente la reserva en `sessionStorage` y abre el comprobante.

Las tres láminas del diagrama de secuencia permanecen juntas. Las tres de implementación también permanecen juntas. Se agrupan con la misma persona para conectar el diseño del flujo con lo que realmente está implementado, y precisar qué falta desarrollar.

Terminar diferenciando el funcionamiento actual y el alcance pendiente. El siguiente bloque demuestra lo que el usuario ya puede hacer en la interfaz.

## Interfaz y demostración

- 13: Servicios y navegación de la plataforma.
- 14: Diseño de la interfaz con Bootstrap.
- 15: Demostración de la solicitud de cita.
- 16: Comprobante e impresión.
- 17: Adaptación a dispositivos móviles.

Explicar la navegación, los servicios y la distribución de la interfaz. Mostrar el recorrido completo: abrir el formulario, ingresar datos, confirmar, revisar el comprobante e imprimir o guardar PDF. Cerrar con las evidencias de adaptación móvil.

El formulario y el comprobante permanecen con la misma persona. La distribución Bootstrap y la evidencia móvil también se explican dentro de este bloque. Si se hace una demostración en vivo, esta persona lleva el recorrido completo, incluyendo regresar del comprobante y poder reservar otra vez.

La portada puede servir para una introducción breve de quien inicia. El agradecimiento puede cerrarlo quien termina. Estos dos momentos no añaden bloques ni cambian la distribución de las 16 láminas.

## Encuesta para WhatsApp

Pregunta:

```text
¿Qué bloque completo prefieres exponer?
```

Opciones:

```text
Contexto y casos de uso — diapositivas 2 a 4
Clases y modelo de datos — diapositivas 5 y 6
Secuencia y funcionamiento técnico — diapositivas 7 a 12
Interfaz y demostración — diapositivas 13 a 17
```

Mensaje para acompañar la encuesta:

```text
Compañeros, vamos a repartir la exposición por temas completos. Cada uno se encarga de un bloque, aunque tenga más o menos diapositivas. Así una misma persona termina de explicar el diagrama o la demostración que empieza. La portada y el agradecimiento no cuentan en el reparto. Elijan una opción; si coincidimos en alguna, coordinamos para cubrir los cuatro bloques.
```

Este reparto se guarda separado de la PPTX y no asigna nombres a las láminas. No se modificó la presentación ni el ZIP de entrega, y no se envió ningún mensaje ni se publicó nada en UTP.
