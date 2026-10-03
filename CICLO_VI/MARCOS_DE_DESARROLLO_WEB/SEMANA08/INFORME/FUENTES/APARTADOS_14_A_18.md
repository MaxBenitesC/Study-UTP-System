# 14. PROJECT CHARTER

El Project Charter presenta el propósito, los objetivos, el alcance y las condiciones del proyecto. Se toma como referencia el esquema compartido por el equipo y se actualiza su contenido conforme al prototipo disponible. Es una propuesta académica; la información operativa debe validarse con el responsable de la veterinaria.

Los apartados 1–13 conservan la base entregada en PF1. Las maquetas de esa etapa representan el diseño inicial. La decisión de backend que aparecía pendiente en el apartado 13.10 se actualiza aquí: el proyecto actual utiliza Java 21, Spring Boot y Thymeleaf para atender rutas y renderizar páginas. La persistencia y la gestión administrativa siguen siendo parte del desarrollo previsto.

## 14.1. Información general del proyecto

| Campo | Descripción |
|---|---|
| Nombre | Plataforma web para la gestión de citas, servicios y atención al cliente de la Veterinaria Chumpitaz. |
| Empresa / caso académico | Veterinaria Chumpitaz; proyecto universitario de Marcos de Desarrollo Web. |
| Sector | Servicios médicos veterinarios y cuidado de mascotas. |
| Tipo | Diseño y desarrollo de una aplicación web adaptable. |
| Área de aplicación | Información de servicios, solicitud de citas y gestión posterior propuesta. |
| Equipo | Los cuatro integrantes identificados en el apartado 1.1. |
| Año | 2026. |
| Estado | Prototipo web ejecutable y diseño del sistema en desarrollo. |
| Validación del negocio | Pendiente de confirmar con el responsable de la veterinaria. |

## 14.2. Justificación del proyecto

El diagnóstico preliminar identifica coordinación de citas mediante llamadas y atención presencial, junto con información distribuida sobre servicios y contacto. Esto puede dificultar el registro uniforme de solicitudes y la consulta de información. La propuesta consiste en reunir esos contenidos y facilitar que el propietario aporte los datos de su mascota y la atención que desea solicitar.

Se espera que una futura gestión centralizada apoye la organización de la atención. La reducción de tiempos y de cruces de horarios deberá comprobarse mediante pruebas y validación con el negocio; no se presenta como un resultado ya obtenido.

## 14.3. Objetivos

**Objetivo general:** desarrollar una plataforma web adaptable que reúna información veterinaria y facilite la solicitud de citas, con un diseño que permita incorporar posteriormente su gestión administrativa.

**Objetivos específicos:**

- Presentar información organizada sobre servicios veterinarios y acceso al formulario de solicitud.
- Recopilar datos del propietario y mascota, servicio, fecha y turno preferido.
- Integrar las páginas con rutas de Spring Boot y renderización básica de Thymeleaf.
- Utilizar Bootstrap para tarjetas, formularios, modal y distribución adaptable.
- Modelar actores, clases, mensajes y datos que requerirá la gestión de citas.
- Preparar la futura conexión del formulario con validación en servidor, persistencia y administración de estados.

El máximo de cuatro etapas y la meta de éxito en una prueba piloto del apartado 9 son criterios propuestos en PF1. El prototipo actual usa un formulario modal y un comprobante; no se realizó una prueba con usuarios que permita declarar cumplida la meta porcentual ni una validación exhaustiva de todos los dispositivos.

## 14.4. Alcance y entregables

| Situación | Alcance |
|---|---|
| Implementado | Página informativa, tarjetas de servicios y acceso a la reserva. |
| Implementado | Formulario modal, almacenamiento temporal en el navegador y comprobante imprimible. |
| Implementado | Rutas GET, plantillas HTML y ejecución local con Spring Boot. |
| Evidencia disponible | Capturas en escritorio y vista móvil de 390 × 844; tres UML recibidos. |
| Diseño propuesto | Procesamiento de solicitudes, base de datos y gestión de estados de cita. |
| Diseño propuesto | Autenticación, panel administrativo y catálogo de productos. |
| Diseño añadido al informe | DER lógico elaborado a partir del UML de clases; no corresponde a una base de datos implementada. |

Quedan fuera de la versión inicial la pasarela de pagos, la aplicación móvil nativa, las historias clínicas integradas de terceros, el delivery y el despliegue comercial. La existencia de Spring Boot demuestra un servidor web local; no implica que todo el backend de negocio del modelo esté implementado.

## 14.5. Interesados y recursos

| Interesado / recurso | Participación prevista |
|---|---|
| Propietarios de mascotas | Consultar información y solicitar atención. |
| Personal administrativo | Revisar y coordinar solicitudes en la etapa de gestión propuesta. |
| Responsable del negocio | Validar información comercial, proceso de citas y criterios de aceptación. |
| Equipo de desarrollo | Elaborar análisis, modelos, interfaz, integración y documentación. |
| Docente | Evaluar el trabajo según el esquema y la rúbrica del curso. |
| Herramientas | Linux, Java 21, Maven Wrapper, Spring Boot, Thymeleaf, Bootstrap, navegador y editor de código. |

No se dispone de un presupuesto aprobado, fechas contractuales ni autorización formal del negocio. Esos datos deben definirse si el caso académico pasa a una implementación real. Las fechas de entrega se ajustarán a las indicaciones del curso.

## 14.6. Hitos y criterios de aceptación

| Hito | Estado / criterio de revisión |
|---|---|
| Análisis y maquetación inicial | Entregados en PF1; revisar problemática, objetivos y alcance. |
| Prototipo web | Ejecutado localmente; comprobar acceso a inicio y comprobante. |
| Modelado UML | Tres diagramas disponibles; explicación alineada con sus flechas y multiplicidades. |
| Modelado de datos | DER propuesto en el punto 18; validar reglas antes de implementar tablas. |
| Integración de solicitudes | Pendiente; deberá incluir procesamiento y validación en servidor. |
| Gestión y persistencia | Pendientes; deberán permitir consultar y actualizar solicitudes centralizadas. |

Antes de una demostración se deben revisar la apertura y cierre del modal, la correspondencia de datos entre formulario y comprobante y la impresión. La adaptación móvil se evaluará en más tamaños al continuar el desarrollo.

## 14.7. Riesgos, supuestos y restricciones

| Riesgo / condición | Acción prevista |
|---|---|
| Diagnóstico preliminar sin entrevista registrada | Validar el proceso de citas con el responsable del negocio. |
| Diferencia entre diseño e implementación | Identificar en el informe y la exposición las funciones propuestas y las actuales. |
| Datos conservados únicamente en sessionStorage | Incorporar procesamiento y persistencia en la siguiente implementación. |
| Bloqueo de la página por fondos residuales del modal | Corregir la carga duplicada de Bootstrap y ensayar el recorrido antes de la demo. |
| Recursos visuales y bibliotecas cargados desde Internet | Verificar conectividad y disponer de capturas para la exposición. |
| Pruebas adaptables limitadas | Ampliar las pruebas de tamaños y revisar los textos de los desplegables. |

# 15. DIAGRAMAS DE CASOS DE USO

## 15.1. Vista general del sistema

El diagrama de casos de uso identifica las funciones previstas y los actores que interactúan con la plataforma. El límite del sistema reúne los casos de uso; los actores representan responsabilidades externas. Se presentan Cliente, Soporte TI y Personal Administrativo.

![Diagrama de casos de uso de la plataforma.](../CAPTURAS_PPT/09_uml_casos_de_uso.jpeg){width=5.55in}

*Figura 7. Diagrama de casos de uso recibido del equipo. Fuente: material UML del proyecto.*

## 15.2. Actores y funcionalidades

| Actor | Funciones representadas |
|---|---|
| Cliente | Consultar información, ver catálogo de productos, enviar solicitud de cita y consultar el estado de la solicitud. |
| Soporte TI | Administrar usuarios y actualizar información de servicios y productos. |
| Personal Administrativo | Revisar solicitudes, confirmar, cancelar o reprogramar citas; también se relaciona con la actualización de contenido. |

El catálogo de productos del diseño no debe confundirse con las tarjetas de servicios de la página actual. La consulta de estados, autenticación y administración todavía no están implementadas.

## 15.3. Solicitud de cita y relaciones «incluye»

Enviar solicitud de cita incluye dos comportamientos: registrar propietario y mascota, y seleccionar servicio, fecha y horario. Son partes necesarias de la solicitud. Revisar, confirmar, cancelar y reprogramar citas incluyen iniciar sesión, según las relaciones dibujadas.

| Elemento | Descripción del caso central |
|---|---|
| Actor principal | Cliente. |
| Propósito | Solicitar atención veterinaria para una mascota. |
| Datos | Propietario, contacto, mascota, especie, servicio, fecha y horario solicitado. |
| Resultado diseñado | Solicitud registrada con un estado que pueda consultarse y gestionarse. |
| Resultado actual | Resumen de los datos en un comprobante generado con almacenamiento temporal del navegador. |

Las excepciones y reglas de disponibilidad deberán detallarse antes de implementar el procesamiento en el servidor. El comprobante actual no prueba que exista una cita guardada en la agenda del negocio.

## 15.4. Relación con el prototipo

El prototipo permite consultar secciones de la veterinaria, abrir el formulario y generar un comprobante. El resto del alcance funcional del diagrama orienta las siguientes etapas. De esta manera, los casos de uso conectan el problema de coordinación de citas con las responsabilidades que deberá cubrir el sistema.

# 16. DIAGRAMA DE SECUENCIA

## 16.1. Participantes y organización

El diagrama representa los mensajes previstos durante una solicitud de cita y su gestión posterior. Contiene **seis participantes**: Cliente, Vista, Controller, Servicio de Citas, Base de Datos y Personal Administrativo. Los mensajes se leen de arriba hacia abajo; el separador distingue los dos momentos del proceso.

![Secuencia del registro y gestión posterior de una cita.](../CAPTURAS_PPT/11_uml_secuencia.jpeg){width=6.35in}

*Figura 8. Diagrama de secuencia recibido del equipo. Fuente: material UML del proyecto.*

## 16.2. Registro de una solicitud

1. El Cliente completa el formulario de la Vista.
2. La Vista valida los campos mediante JavaScript.
3. La Vista envía `enviarSolicitud(datosCita)` al Controller.
4. El Controller delega `registrarCita(datosCita)` al Servicio de Citas.
5. El Servicio propone un INSERT en la Base de Datos con estado PENDIENTE.
6. La confirmación retorna de la Base de Datos al Servicio y al Controller.
7. El Controller devuelve una respuesta JSON a la Vista, que muestra el resumen y estado al Cliente.

Esta secuencia describe el diseño del procesamiento. El INSERT y la respuesta JSON no son operaciones realizadas por el controlador actual.

## 16.3. Gestión posterior

1. Personal Administrativo envía `actualizarEstado(idCita, nuevoEstado)` directamente al Controller, según la flecha del diagrama.
2. El Controller delega `cambiarEstado(idCita, nuevoEstado)` al Servicio de Citas.
3. El Servicio propone un UPDATE del estado en la Base de Datos.
4. La Base de Datos responde; el resultado retorna por Servicio y Controller hasta Personal Administrativo.

La actualización permitiría confirmar, cancelar o reprogramar una cita. La autenticación y el panel que habiliten esas operaciones deben implementarse como parte del alcance de gestión.

## 16.4. Diferencia con el funcionamiento actual

El controlador existente relaciona rutas GET con las vistas `index` y `confirmacion`. JavaScript reúne los datos, los serializa en `sessionStorage` y abre el comprobante en otra pestaña. No se encontró un servicio que registre citas ni una conexión de persistencia.

Por tanto, la integración actual muestra navegación y renderización de páginas. El intercambio con servicio y base de datos es la propuesta que deberá desarrollarse para centralizar las solicitudes.

# 17. DIAGRAMA DE CLASES

## 17.1. Estructura general

El diagrama de clases presenta los datos, operaciones y asociaciones del sistema diseñado. Cita es el elemento central que relaciona la atención solicitada con propietario, mascota y servicio. Las clases del modelo no equivalen a entidades Java ya implementadas.

Los casos de uso explican qué función realiza cada actor; las clases identifican los datos y responsabilidades necesarios; la secuencia describe cómo se comunicarían los componentes. Los tres modelos comparten la solicitud de cita como ejemplo principal.

![Modelo de clases de la plataforma.](../CAPTURAS_PPT/10_uml_clases.jpeg){width=5.85in}

*Figura 9. Diagrama de clases recibido del equipo. Fuente: material UML del proyecto.*

## 17.2. Clases y responsabilidades

| Elemento | Datos / responsabilidad principal |
|---|---|
| Propietario | Identificador, nombre, teléfono y correo; representa al dueño y solicita citas. |
| Mascota | Identificador, nombre, especie, raza y edad; se vincula con su propietario. |
| Usuario | Identificador, nombre, correo, credencial y rol; representa una cuenta que accede y gestiona. |
| Cita | Identificador, fecha, hora y estado; registra la solicitud y permite actualizar su estado. |
| Servicio | Identificador, nombre, descripción y duración; define la atención solicitada. |
| Producto | Identificador, nombre, descripción, precio y disponibilidad; pertenece al catálogo previsto. |
| PanelAdministracion | Componente con operaciones para listar, confirmar, cancelar y reprogramar solicitudes. |
| EstadoCita | Enumeración con PENDIENTE, CONFIRMADA, CANCELADA y REPROGRAMADA. |

## 17.3. Relaciones y multiplicidades

| Relación | Lectura del modelo |
|---|---|
| Propietario–Mascota | Un propietario posee una o varias mascotas; cada mascota se relaciona con un propietario. |
| Propietario–Cita | Un propietario solicita cero o varias citas; cada cita se relaciona con un propietario. |
| Mascota–Cita | Una mascota puede tener cero o varias citas; cada cita corresponde a una mascota. |
| Usuario–Cita | Un usuario gestiona cero o varias citas; el extremo Usuario está representado con multiplicidad 1. |
| Usuario–PanelAdministracion | Usuario usa el panel; la imagen no especifica multiplicidades para esta asociación. |
| PanelAdministracion–Cita | Un panel administra cero o varias citas; el extremo del panel muestra multiplicidad 1. |
| Cita–Servicio | Cada cita corresponde a un servicio; un servicio puede relacionarse con cero o varias citas. |

EstadoCita define el tipo del atributo estado. Producto aparece sin una asociación con Cita; no se añade una relación de ventas o de productos solicitados que no esté representada.

# 18. DIAGRAMA DE ENTIDAD–RELACIÓN (DER)

## 18.1. Modelo lógico propuesto

El DER se elaboró para este informe a partir del diagrama de clases recibido. Representa una propuesta de organización de datos para una futura base de datos relacional. No corresponde a tablas existentes ni demuestra persistencia implementada.

![DER lógico propuesto para la plataforma.](DIAGRAMAS/DER_Veterinaria_Chumpitaz.png){width=6.0in}

*Figura 10. DER propuesto a partir del UML de clases. Elaboración para el proyecto; pendiente de validación e implementación.*

Se proponen las entidades Propietario, Mascota, Usuario, Cita, Servicio y Producto. La enumeración EstadoCita se representa mediante un catálogo de estados. PanelAdministracion mantiene su función de interfaz y operaciones; no se transforma en una tabla, porque en el modelo recibido no define datos propios que deban persistirse.

Las marcas PK identifican claves primarias y FK, claves foráneas propuestas. Las cantidades junto a las relaciones indican cuántos registros se asocian. Producto se conserva como entidad independiente porque el UML no establece una relación con las citas.

## 18.2. Entidades y claves

| Entidad | Clave primaria | Referencias propuestas |
|---|---|---|
| Propietario | idPropietario | Sin referencia a otra entidad en este modelo. |
| Mascota | idMascota | idPropietario → Propietario. |
| Usuario | idUsuario | Cuenta y rol para la gestión prevista. |
| Servicio | idServicio | Datos del servicio solicitado. |
| EstadoCita | estado | Catálogo con los cuatro valores del UML. |
| Cita | idCita | idPropietario, idMascota, idUsuarioGestor, idServicio y estado. |
| Producto | idProducto | Catálogo independiente; no se modelan ventas. |

En Usuario se propone `passwordHash` como dato de la credencial, en lugar de conservar una contraseña en texto claro, siguiendo la orientación de almacenamiento de contraseñas de OWASP.[^credencial] Este cambio es una decisión de implementación futura y no una función de autenticación que ya exista.

## 18.3. Relaciones y decisiones de diseño

| Relación | Cardinalidad propuesta | Referencia |
|---|---|---|
| Propietario–Mascota | 1 a 1..* | Mascota.idPropietario. |
| Propietario–Cita | 1 a 0..* | Cita.idPropietario. |
| Mascota–Cita | 1 a 0..* | Cita.idMascota. |
| Usuario–Cita | 1 a 0..* | Cita.idUsuarioGestor. |
| Servicio–Cita | 1 a 0..* | Cita.idServicio. |
| EstadoCita–Cita | 1 a 0..* | Cita.estado. |

La obligatoriedad de un gestor por cita mantiene la multiplicidad del UML. Antes de implementar, debe definirse cómo se asigna ese usuario al registrar una solicitud. Si el negocio admite solicitudes sin gestor asignado, habrá que ajustar la relación a cero o un gestor y actualizar ambos modelos; no se cambia esa regla silenciosamente en este DER.

La referencia de propietario en Cita debe coincidir con el propietario de la mascota. El mínimo de una mascota por propietario también requiere una regla del proceso, además de la referencia entre registros. Estas condiciones deberán validarse en el servidor.

El formulario actual selecciona un turno preferido, mientras el UML utiliza hora. La asignación de una hora concreta debe definirse para la implementación de la agenda. El código aleatorio CHUMP del comprobante tampoco equivale al identificador persistente idCita.

## 18.4. Alcance pendiente de implementación

La propuesta todavía requiere seleccionar el motor de base de datos, precisar tipos físicos y restricciones, definir asignación de gestores y horarios, implementar validación y persistencia y probar el ciclo de estados. El catálogo EstadoCita podrá materializarse como tabla o como otra restricción compatible con el motor elegido; aquí se presenta la alternativa de catálogo.

El estado inicial PENDIENTE se toma de la secuencia diseñada. CONFIRMADA, CANCELADA y REPROGRAMADA son valores del modelo; los cambios entre ellos deberán sujetarse a reglas de negocio. El prototipo no ejecuta esas actualizaciones y mantiene actualmente los datos del comprobante en el navegador.

[^credencial]: OWASP. *Password Storage Cheat Sheet*. https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html
