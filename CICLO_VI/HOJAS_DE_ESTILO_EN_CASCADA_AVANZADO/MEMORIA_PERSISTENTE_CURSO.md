# Memoria persistente: Hojas de Estilo en Cascada Avanzado

**Última actualización:** 28 de octubre de 2026 (America/Lima).  
**Especialista Responsable:** Max Anderson Benites Corazón (*Senior Technical Implementation Specialist*).  
**Docente UTP:** Mg. Ing. CIP Hernán Francisco Peña Carnero.  
**Código de Asignatura:** `100000S53T`.  

---

## 📌 Estado Actual del Curso: Avance hasta Semana 12 (PC-03 Implementada)

El 28 de octubre de 2026 se completó la auditoría del curso desde la sesión local de Chrome, descargando los materiales faltantes hasta la Semana 11 y desarrollando el proyecto de práctica calificada **PC-03** (Semana 12).

### Avance conservado hasta este punto:
1. **Auditoría e inventario oficial:** 
   - 38 archivos oficiales descargados y verificados en sus carpetas `SEMANAxx/MATERIALES/` (132.26 MiB en total).
   - Cobertura de Semanas 01 a 11 al 100% (25 archivos validados).
   - Incorporación de los materiales actualizados de la Semana 10 (`S10_s1_Material_VFF_2026_Actualizado.pptx`) y Semana 11 (`S11_s1_Material_VFF_2026_Actualizado.pptx`).
   - Registro de enlaces y repositorios de clase del docente (`transform01`, `Transform3d`, `menuAmburguesaCss`, `efectoBoton`).
2. **Evaluaciones previas:**
   - **PC-01 (Semanas 01-04):** Repaso y simulacro documentados.
   - **Tarea 05 (Semana 05):** Proyecto Grid entregado y empaquetado.
   - **PC-02 (Semana 08):** Proyecto Sass/SCSS resuelto e informe entregado.
3. **Práctica Calificada 3 (PC-03 / Semana 12):**
   - Enunciado oficial recuperado de UTP+Class y documentado en [`SEMANA12/ENUNCIADO_PC3_OFICIAL.md`](SEMANA12/ENUNCIADO_PC3_OFICIAL.md).
   - Proyecto desarrollado en [`SEMANA12/PRACTICANDO/`](SEMANA12/PRACTICANDO/) bajo enfoque estudiantil limpio (sin comentarios en código, diseño junior directo a la rúbrica de 20 puntos).
   - **Repositorio público en GitHub:** [https://github.com/MaxBenitesC/portafolio-interactivo-HOJACASCADAAVANZADA](https://github.com/MaxBenitesC/portafolio-interactivo-HOJACASCADAAVANZADA).

---

## 🚀 Detalle Técnico de la PC-03 (Portafolio Interactivo)

El proyecto cumple con los 5 criterios de la rúbrica oficial (20/20 puntos):

| Criterio | Implementación | Archivo |
|---|---|---|
| **1. Bootstrap 5 (5 pts)** | Barra de navegación fija con menú colapsable (hamburguesa en móviles), sistema Grid (`container`, `row`, `col-sm-12 col-md-4`), formulario con `form-control` y botones (`btn btn-primary` y `btn btn-secondary`) organizados con `d-grid gap-2`. | `index.html` |
| **2. Transformaciones 2D (4 pts)** | 3 cajas `div`: **Caja 1** con `rotate(15deg)`, **Caja 2** con `scale(1.1)`, **Caja 3** con `translateY(-15px)`, todas integrando `transition: transform 0.4s ease`. | `css/estilos.css` |
| **3. Transformación 3D (4 pts)** | Contenedor padre con `perspective: 800px`, tarjeta hija con `transform-style: preserve-3d` y rotación espacial `:hover` en `rotateX(20deg) rotateY(-20deg)`. | `css/estilos.css` |
| **4. Animaciones CSS (4 pts)** | Animación personalizada de titular con `@keyframes deslizar` (1.5s, `ease-out`) y componente de carga (loader spinner) infinito con `@keyframes girar` (1s, `linear`, `infinite`). | `css/estilos.css` |
| **5. Buenas prácticas y Repo (3 pts)** | Maquetación responsive en archivo externo (`css/estilos.css`) y archivo `README.md` explicativo publicado en el repositorio de GitHub. | `README.md` |

---

## 📂 Enlaces y Estructura Local de Archivos

- [`INDICE_MATERIALES_Y_TAREAS.md`](INDICE_MATERIALES_Y_TAREAS.md): Catálogo exhaustivo de temas, tareas y archivos oficiales.
- [`README.md`](README.md): Portada general del curso con créditos profesionales.
- [`SEMANA12/ENUNCIADO_PC3_OFICIAL.md`](SEMANA12/ENUNCIADO_PC3_OFICIAL.md): Enunciado y rúbrica oficial de la evaluación activa.
- [`SEMANA12/PRACTICANDO/`](SEMANA12/PRACTICANDO/):
  - `index.html`: Estructura semántica con Bootstrap 5.
  - `css/estilos.css`: Código CSS nativo de transformaciones y animaciones.
  - `README.md`: Documentación técnica del repositorio en GitHub.

*Nota de seguridad y cumplimiento: Los avances se han preservado localmente y en el repositorio público personal del usuario. No se ha realizado ninguna publicación ni envío de formulario en UTP+Class.*
