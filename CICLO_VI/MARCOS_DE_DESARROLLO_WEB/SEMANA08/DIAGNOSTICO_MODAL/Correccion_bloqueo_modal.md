# Corrección del bloqueo al regresar del comprobante

Fecha: 1 de octubre de 2026. El usuario autorizó corregir la aplicación para la demostración después de preparar y comprobar la presentación APF2.

## Causa comprobada

`index.html` cargaba dos veces `bootstrap.bundle.min.js` 5.3.3. En el navegador, un clic para abrir la reserva creaba dos fondos de modal (`.modal-backdrop`). Al confirmar, `reserva.js` cerraba la instancia accesible mediante `bootstrap.Modal.getInstance(...)`, pero quedaba un fondo activo y el cuerpo retenía `overflow: hidden`.

El comprobante abría correctamente. Al cerrarlo, la pestaña original seguía con ese fondo, que interceptaba los clics y daba la impresión de estar congelada. La X del formulario por sí sola podía cerrar ambos fondos debido a los manejadores duplicados; el fallo reproducible aparecía al confirmar la reserva.

Los estados del navegador anteriores a la corrección se conservan en [antes.json](antes.json).

## Cambio realizado

Archivo fuente: `SEMANA08/Veterinaria/veterinaria/src/main/resources/templates/index.html`, bloque final de scripts.

- Se conserva una sola carga del bundle de Bootstrap.
- Se retira la antigua función inline `procesarReserva`, que solo mostraba una alerta y estaba sobrescrita por la implementación de `/reserva.js`.
- Se conserva `/reserva.js` y su flujo de reserva, almacenamiento temporal y apertura del comprobante.
- Se conserva el formato CRLF del archivo fuente.

El bloque final queda así:

```html
<!-- Bootstrap 5 Bundle JS -->
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>

<!-- Script de reserva -->
<script src="/reserva.js"></script>
```

No se añadieron limpiezas manuales de fondos ni cambios de diseño. El propio componente de Bootstrap elimina su único fondo al cerrarse. Su documentación describe cómo el modal controla el fondo y el desplazamiento del cuerpo: [Bootstrap: Modal](https://getbootstrap.com/docs/5.3/components/modal/).

## Validación realizada

Se utilizó Chrome 153 headless con un perfil aislado y Selenium contra la aplicación real en `http://127.0.0.1:8080/`. No se utilizó el perfil habitual del usuario.

| Acción | Antes | Después |
|---|---|---|
| Abrir el formulario | Dos fondos de modal. | Un solo fondo. |
| Confirmar una reserva | Quedaba un fondo y `overflow: hidden`. | Ningún fondo; desplazamiento restaurado. |
| Cerrar el comprobante y regresar | La página permanecía bloqueada. | La página acepta clics y permite otra reserva. |

Después del cambio se comprobaron:

- Cierre con la X del formulario.
- Tres ciclos consecutivos de apertura y cierre con Escape.
- Cierre mediante un clic real fuera del cuadro.
- Reserva completa en escritorio, con ventana de 1365 × 900.
- Reserva completa con emulación móvil de 390 × 844, verificando que el ancho CSS era efectivamente 390.
- Datos del tutor, mascota y servicio presentes en el comprobante.
- Cierre del comprobante y reapertura del formulario en ambos tamaños.
- Ausencia de fondos residuales, clase `modal-open`, bloqueo de desplazamiento y errores JavaScript al terminar.

En la automatización, el botón «Cerrar» del comprobante se activó con su clic DOM, que ejecuta el mismo `window.close()` del producto. Los botones de apertura y cierre con X, Escape y el clic exterior se probaron mediante interacciones del navegador. La prueba móvil corresponde a emulación en Chrome, no a un dispositivo físico.

Los estados corregidos están en [despues.json](despues.json). Las imágenes `antes.png` y `despues.png` son evidencias de la página durante la comprobación; los JSON registran el flujo completo.

Se actualizaron los recursos de la aplicación en ejecución mediante:

```bash
cd SEMANA08/Veterinaria/veterinaria
bash ./mvnw -o resources:resources
```

Maven terminó con `BUILD SUCCESS`. Se comprobó que la respuesta HTTP real ya contenía una única carga de Bootstrap y la referencia a `/reserva.js`.

## Preparación de la demostración

La aplicación actual ya sirve el archivo corregido. En una pestaña que quedó bloqueada antes del cambio, recargar con **Ctrl + Shift + R**. Después abrir la reserva, confirmar, cerrar el comprobante y repetir.

Si se vuelve a iniciar la aplicación desde otra sesión, hacerlo desde el directorio del proyecto:

```bash
bash ./mvnw spring-boot:run
```

La corrección afecta al HTML de la aplicación. El código Java, `/reserva.js`, las capturas y el ZIP de entrega APF2 conservan sus contenidos. La huella anterior y actual de `index.html` se registran en `PRESENTACION/CAMBIOS_FUENTES_AUTORIZADOS.json`, manteniendo las huellas históricas de la presentación.

No se publicó ni entregó nada en UTP.
