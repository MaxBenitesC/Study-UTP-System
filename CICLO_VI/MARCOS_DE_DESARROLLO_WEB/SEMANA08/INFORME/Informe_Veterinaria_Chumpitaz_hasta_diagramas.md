![](FUENTES/MEDIA_PF1/media/image1.png){width=2.25in height=0.69141in}

**FACULTAD DE INGENIERÍA**

Carrera de Ingeniería de Sistemas y Software

**INFORME DEL PROYECTO**

**PLATAFORMA WEB PARA LA  
VETERINARIA “CHUMPITAZ”**

*Gestión de citas, servicios y atención al cliente*

**INTEGRANTES**

Benites Corazón Max Anderson  
Lázaro Rodríguez Wilson Daniel  
Bonifacio Macari Jorge Antonio  
Mendoza Pérez Peter

**CURSO**

Marcos de Desarrollo Web

**DOCENTE**

Hernán Francisco Peña Carnero

**Lima – Perú  
2026**

# ÍNDICE

1. Aspectos generales
2. Empresa
3. Rubro
4. Visión
5. Misión
6. Objetivos generales de la empresa
7. Organigrama
8. Descripción problemática
9. Definición de objetivos del proyecto web
10. Alcances y limitaciones
11. Maquetación
12. Antecedentes
13. Marco teórico
14. Project charter
15. Diagramas de casos de uso
16. Diagrama de secuencia
17. Diagrama de clases
18. Diagrama de entidad–relación (DER)

La versión Word contiene un índice automático con puntos guía y páginas actualizadas; el listado de este Markdown conserva el orden de los capítulos.

# 1. ASPECTOS GENERALES

| **Empresa**             | **Veterinaria “Chumpitaz”**                                                                                               |
|-------------------------|---------------------------------------------------------------------------------------------------------------------------|
| **Nombre del proyecto** | Desarrollo de una plataforma web para la gestión de citas, servicios y atención al cliente de la Veterinaria “Chumpitaz”. |
| **Curso**               | Marcos de Desarrollo Web                                                                                                  |
| **Carrera**             | Ingeniería de Sistemas y Software                                                                                         |
| **Área del proyecto**   | Desarrollo de aplicaciones web y digitalización de procesos de atención.                                                  |
| **Docente**             | Hernán Francisco Peña Carnero                                                                                             |
| **Lugar y fecha**       | Lima – Perú, 2026                                                                                                         |

## 1.1. Integrantes

- Benites Corazón Max Anderson

- Lázaro Rodríguez Wilson Daniel

- Bonifacio Macari Jorge Antonio

- Mendoza Pérez Peter

# 2. EMPRESA

## 2.1. Descripción de la empresa

La Veterinaria “Chumpitaz” es un negocio dedicado a brindar servicios relacionados con la salud, el cuidado y el bienestar de animales de compañía. Sus actividades comprenden la atención médica veterinaria, la prevención de enfermedades y servicios complementarios orientados al cuidado integral de las mascotas.

La empresa busca ofrecer una atención cercana y personalizada a los propietarios. Actualmente, parte de la coordinación se realiza por teléfono o de manera presencial, lo que representa una oportunidad para organizar mejor las citas, centralizar la información y facilitar la comunicación con los clientes.

El proyecto propone una plataforma web que presente los servicios, productos, horarios, ubicación y medios de contacto, y que permita registrar solicitudes de citas. De este modo, la solución apoyará una atención más accesible, ordenada y eficiente.

**Observación metodológica:** La información operativa descrita corresponde al diagnóstico preliminar del grupo. Antes de implementar el sistema deberá validarse con el responsable de la veterinaria mediante entrevista u observación directa.

# 3. RUBRO

La Veterinaria “Chumpitaz” pertenece al rubro de servicios médicos veterinarios, cuidado integral y comercialización de productos para mascotas. Este rubro comprende la atención y prevención de problemas de salud, así como servicios de higiene, orientación y bienestar animal.

La digitalización resulta pertinente porque los clientes necesitan consultar información, comparar servicios y coordinar horarios con rapidez. Una plataforma web permite concentrar estos datos en un canal disponible y fácil de actualizar.

# 4. VISIÓN

Ser una veterinaria líder y reconocida en la comunidad por brindar una atención de calidad, personalizada e innovadora, incorporando herramientas tecnológicas que mejoren continuamente la experiencia de los propietarios y contribuyan al bienestar de sus mascotas.

# 5. MISIÓN

Brindar atención médica veterinaria integral y personalizada, ofreciendo servicios orientados al cuidado y bienestar de las mascotas mediante una atención eficiente y el uso de herramientas tecnológicas que faciliten la información, la reserva de citas y la comunicación con los propietarios.

# 6. OBJETIVOS GENERALES DE LA EMPRESA

- Brindar servicios veterinarios de calidad orientados al cuidado y bienestar de las mascotas.

- Proporcionar una atención personalizada que genere confianza y satisfacción.

- Facilitar el acceso a información sobre servicios y productos disponibles.

- Mejorar la organización de los procesos de atención mediante herramientas tecnológicas.

- Incrementar la presencia digital para facilitar la captación de nuevos clientes.

- Mejorar la coordinación de citas y reducir los posibles cruces de horarios.

- Fortalecer la comunicación con los propietarios de mascotas.

# 7. ORGANIGRAMA

![](FUENTES/MEDIA_PF1/media/image2.png){width=6.15in height=4.30838in}

*Figura 1. Organigrama propuesto de la Veterinaria “Chumpitaz”.*

| **Unidad**              | **Funciones principales**                                                                                                          |
|-------------------------|------------------------------------------------------------------------------------------------------------------------------------|
| **Gerencia General**    | Supervisar las actividades, administrar los recursos y coordinar la atención y los servicios.                                      |
| **Área Médica**         | Realizar consultas, evaluaciones, procedimientos y recomendaciones. Está integrada por médicos veterinarios y auxiliares técnicos. |
| **Área Administrativa** | Organizar la recepción, atención al cliente, registro de solicitudes y coordinación de horarios.                                   |
| **Soporte TI**          | Mantener el contenido de la plataforma, apoyar la administración de usuarios y atender incidencias básicas del sistema.            |

# 8. DESCRIPCIÓN PROBLEMÁTICA

La Veterinaria “Chumpitaz” coordina parte de su atención por llamadas telefónicas y de manera presencial. Cuando la demanda aumenta, este procedimiento dificulta revisar la disponibilidad en tiempo real, comunicar cancelaciones y mantener un registro uniforme de las solicitudes.

La información sobre servicios, horarios, ubicación, productos y contacto también puede encontrarse distribuida entre diferentes canales. En consecuencia, el cliente depende del horario de atención para resolver consultas y la veterinaria limita su presencia digital.

## 8.1. Problema central

La gestión manual de citas y la falta de una plataforma web centralizada dificultan la organización de la atención y el acceso de los clientes a información confiable sobre la Veterinaria “Chumpitaz”.

## 8.2. Causas y consecuencias

| **Principales causas**                              | **Principales consecuencias**                      |
|-----------------------------------------------------|----------------------------------------------------|
| Coordinación por canales tradicionales.             | Posibles cruces o confusiones en las citas.        |
| Ausencia de un registro centralizado.               | Mayor tiempo para consultar y confirmar horarios.  |
| Información distribuida en diferentes medios.       | Dificultad para encontrar datos actualizados.      |
| Dependencia de la atención presencial o telefónica. | Menor accesibilidad fuera del horario de atención. |
| Presencia digital limitada.                         | Menores oportunidades de captar nuevos clientes.   |

## 8.3. Validación del diagnóstico

En el siguiente avance se recomienda validar el diagnóstico con una entrevista al responsable del negocio y registrar evidencias como el procedimiento actual de citas, cantidad aproximada de solicitudes por semana, frecuencia de reprogramaciones y canales utilizados por los clientes. Esto permitirá reemplazar expresiones hipotéticas por datos del contexto real.

# 9. DEFINICIÓN DE OBJETIVOS DEL PROYECTO WEB

## 9.1. Objetivo general

Desarrollar una plataforma web responsive para la Veterinaria “Chumpitaz” que centralice la información de servicios y productos, permita registrar solicitudes de citas y mejore la comunicación con los propietarios de mascotas.

## 9.2. Objetivos específicos

1.  Diseñar un flujo de solicitud de citas que permita seleccionar servicio, fecha y horario.

2.  Presentar información organizada sobre los servicios veterinarios disponibles.

3.  Incorporar un catálogo informativo de productos con descripción, precio y disponibilidad registrada.

4.  Mostrar datos de contacto, ubicación y horarios de atención validados con la empresa.

5.  Desarrollar una interfaz responsive para computadoras, tablets y teléfonos móviles.

6.  Centralizar las solicitudes y permitir que el personal consulte y actualice su estado.

7.  Reducir a un máximo de cuatro etapas el proceso de solicitud de cita.

8.  Evaluar la facilidad de uso del prototipo con usuarios antes de la implementación final.

## 9.3. Indicadores propuestos

| **Objetivo**       | **Indicador**                                                  | **Criterio de verificación**                      |
|--------------------|----------------------------------------------------------------|---------------------------------------------------|
| Solicitud de citas | Flujo completo de datos, servicio, horario y confirmación.     | 100 % de campos obligatorios validados.           |
| Información        | Servicios, productos, horarios, contacto y ubicación visibles. | Cinco categorías informativas disponibles.        |
| Diseño responsive  | Adaptación de componentes a diferentes pantallas.              | Validación en móvil, tablet y escritorio.         |
| Usabilidad         | Cantidad de etapas para registrar una solicitud.               | Máximo cuatro etapas.                             |
| Administración     | Consulta y actualización del estado de solicitudes.            | Estados pendiente, confirmada y cancelada.        |
| Prueba de usuario  | Usuarios que completan una solicitud sin ayuda.                | Meta inicial: al menos 80 % en una prueba piloto. |

# 10. ALCANCES Y LIMITACIONES

## 10.1. Alcances

| **Módulo**             | **Alcance funcional**                                                                                  |
|------------------------|--------------------------------------------------------------------------------------------------------|
| **Módulo informativo** | Información general, misión, visión, servicios, horarios, ubicación y contacto.                        |
| **Módulo de citas**    | Registro de propietario y mascota; selección de servicio, fecha y horario; envío y consulta de estado. |
| **Catálogo**           | Visualización de productos con nombre, descripción, imagen, precio y disponibilidad registrada.        |
| **Administración**     | Panel básico para revisar solicitudes y actualizar su estado.                                          |
| **Diseño responsive**  | Adaptación a computadoras, tablets y smartphones mediante Bootstrap 5 y estilos propios.               |

## 10.2. Limitaciones

- La primera versión no incluirá pasarela de pagos en línea; los pagos continuarán realizándose presencialmente.

- No se desarrollará una aplicación móvil nativa; se implementará una interfaz web responsive.

- No se integrarán inicialmente historias clínicas electrónicas de terceros ni servicios de delivery.

- La disponibilidad real de citas dependerá de la información actualizada por la veterinaria.

- Los datos comerciales y de contacto definitivos deben ser confirmados por el responsable del negocio.

- La selección de backend, base de datos, autenticación y despliegue se documentará en el siguiente hito técnico.

**Alcance del Avance 01:** Este documento presenta el análisis, los objetivos, los alcances y la maquetación. Las pantallas son prototipos estáticos y no implican que la persistencia de datos o la autenticación ya estén implementadas.

# 11. MAQUETACIÓN

La propuesta visual utiliza una paleta verde asociada con salud y confianza, jerarquía tipográfica clara, tarjetas informativas y controles identificables. Los nombres, precios, personas y horarios mostrados son datos ficticios utilizados exclusivamente para representar la interfaz.

![](FUENTES/MEDIA_PF1/media/image3.png){width=6.2in height=3.875in}

*Figura 2. Página de inicio y accesos principales.*

![](FUENTES/MEDIA_PF1/media/image4.png){width=6.2in height=3.875in}

*Figura 3. Catálogo de servicios y productos.*

![](FUENTES/MEDIA_PF1/media/image5.png){width=6.2in height=3.875in}

*Figura 4. Flujo de solicitud de cita y resumen.*

![](FUENTES/MEDIA_PF1/media/image6.png){width=6.2in height=3.875in}

*Figura 5. Panel básico para gestionar solicitudes.*

![](FUENTES/MEDIA_PF1/media/image7.png){width=6.2in height=3.875in}

*Figura 6. Adaptación responsive para teléfono móvil.*

## 11.1. Criterios aplicados

- Navegación consistente y acción principal visible.

- Formularios agrupados por etapas para reducir carga cognitiva.

- Estados de citas identificados mediante texto y color.

- Diseño mobile first y componentes adaptables con Bootstrap 5.

- Contraste, etiquetas y jerarquía para mejorar accesibilidad y comprensión.

# 12. ANTECEDENTES

## 12.1. García Vergara (2018)

La tesis “Sistema web en la gestión de citas en la Clínica Veterinaria Fauna del distrito de Los Olivos, 2017” evaluó el efecto de un sistema web sobre el registro de clientes, pacientes, búsqueda de mascotas y generación de citas. El trabajo reportó una disminución significativa de los tiempos asociados con estos procesos. Su aporte al presente proyecto consiste en demostrar que la digitalización puede mejorar la coordinación y rapidez de las reservas.

## 12.2. Sánchez Chumpitaz (2022)

El trabajo desarrollado para la veterinaria Zoovet implementó un sistema web y una aplicación móvil para reservas de citas y pagos. El problema inicial incluía registros manuales, errores y tiempos elevados. La solución agilizó los procesos y redujo errores, por lo que sirve como referencia para estructurar el flujo de citas y el registro de información en la Veterinaria “Chumpitaz”.

## 12.3. Gordillo Silva y Talavera Pacheco (2023)

La investigación implementó un sistema web para gestionar historias clínicas de la Clínica Veterinaria “María Auxiliadora”. Con enfoque cuantitativo y diseño preexperimental, reportó reducciones en los tiempos de búsqueda y registro. Aunque el presente proyecto no incluye historias clínicas en su primera versión, el antecedente respalda la centralización de información veterinaria.

## 12.4. Castillo Barranzuela (2025)

La tesis propuso un sistema web para gestionar citas en la veterinaria “Reino Animal”. El 88 % de los empleados manifestó estar de acuerdo con la propuesta y el 80 % con el diseño del sistema. Estos resultados muestran la aceptación que puede alcanzar una solución digital cuando responde a necesidades concretas del personal.

## 12.5. Relación con el proyecto

Los cuatro antecedentes coinciden en que los sistemas web pueden reducir tiempos, organizar registros y mejorar la atención en establecimientos veterinarios. Por ello, sustentan la propuesta de centralizar citas, servicios, productos y comunicación en una plataforma adaptada a la Veterinaria “Chumpitaz”.

# 13. MARCO TEÓRICO

## 13.1. Desarrollo web

El desarrollo web comprende la construcción de sitios y aplicaciones accesibles mediante un navegador. Una solución web combina estructura, presentación, interacción y, cuando el alcance lo requiere, servicios del lado del servidor y persistencia de datos.

## 13.2. HTML5

HTML define la estructura y el significado del contenido web (MDN Web Docs, s. f.-a). En este proyecto permitirá organizar encabezados, navegación, secciones de servicios, tarjetas, formularios, tablas y mensajes de estado.

## 13.3. CSS3 y diseño responsive

CSS controla la presentación visual del documento HTML mediante selectores, propiedades, reglas de distribución y consultas de medios (MDN Web Docs, s. f.-b). Se utilizará para definir colores, tipografías, espaciados y adaptaciones según el tamaño de pantalla.

## 13.4. JavaScript

JavaScript incorpora comportamiento e interactividad en el navegador (MDN Web Docs, s. f.-c). En la plataforma se utilizará para validar formularios, controlar pasos del proceso de cita, presentar mensajes y actualizar componentes de la interfaz.

## 13.5. Bootstrap 5

Bootstrap es un conjunto de herramientas frontend que proporciona una cuadrícula responsive, utilidades, formularios y componentes reutilizables. Su documentación indica que emplea un enfoque mobile first y facilita la adaptación progresiva a pantallas mayores (Bootstrap Team, s. f.). Se propone Bootstrap 5 porque es el marco trabajado durante las prácticas del curso.

## 13.6. Interfaz y experiencia de usuario

La interfaz de usuario reúne los elementos visuales con los que una persona interactúa. La experiencia de usuario considera la facilidad, claridad y percepción durante el uso. En el proyecto se priorizan menús comprensibles, botones identificables, formularios breves y retroalimentación sobre el estado de cada solicitud.

## 13.7. Usabilidad y accesibilidad

La usabilidad busca que el usuario complete sus objetivos de manera efectiva y comprensible. La accesibilidad procura que personas con distintas capacidades puedan percibir, comprender, navegar e interactuar con la Web (W3C WAI, s. f.). La propuesta aplicará contraste suficiente, etiquetas visibles, orden lógico y controles utilizables mediante teclado.

## 13.8. Sistema de gestión de citas

Un sistema de citas registra solicitudes considerando propietario, mascota, servicio, fecha, hora y estado. En la propuesta, el cliente envía una solicitud y el personal puede confirmarla, cancelarla o reprogramarla según la disponibilidad registrada.

## 13.9. Formularios y validación

Los formularios recopilan información necesaria para procesar una solicitud. La validación debe comprobar campos obligatorios, formatos de contacto, fechas y selección de horarios antes de enviar los datos. Los mensajes deben explicar el problema y orientar su corrección.

## 13.10. Arquitectura propuesta para el siguiente avance

| **Capa**     | **Tecnología o decisión** | **Responsabilidad**                                            |
|--------------|---------------------------|----------------------------------------------------------------|
| Presentación | HTML5, CSS3 y Bootstrap 5 | Estructura, estilos, cuadrícula responsive y componentes.      |
| Interacción  | JavaScript                | Validación, navegación por pasos y mensajes de estado.         |
| Servidor     | Por seleccionar           | Reglas de negocio, autenticación y servicios para citas.       |
| Persistencia | Por seleccionar           | Almacenamiento de usuarios, mascotas, servicios y solicitudes. |
| Despliegue   | Por definir               | Publicación, seguridad, copias de respaldo y monitoreo.        |

**Decisión pendiente:** El Avance 01 no define todavía un backend ni una base de datos. La selección deberá documentarse comparando requisitos, experiencia del equipo, seguridad, tiempo disponible y facilidad de despliegue.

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
