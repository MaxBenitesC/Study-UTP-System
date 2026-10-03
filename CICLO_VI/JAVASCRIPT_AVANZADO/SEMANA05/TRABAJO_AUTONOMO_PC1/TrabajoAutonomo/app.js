// =====================================================
// EXPLORADOR DE PAÍSES
// =====================================================

// -----------------------------------------------------
// 1. VARIABLES PRINCIPALES
// -----------------------------------------------------

let paises = [];

let paginaActual = 1;

const paisesPorPagina = 20;


// Favoritos guardados en localStorage
let favoritos =
    JSON.parse(localStorage.getItem("favoritos")) || [];

// Control de filtro de favoritos
let soloFavoritos = false;


// Países seleccionados para comparar
let comparador = [];


// -----------------------------------------------------
// 2. ELEMENTOS DEL HTML
// -----------------------------------------------------

const searchInput =
    document.getElementById("searchInput");

const regionSelect =
    document.getElementById("regionSelect");

const sortSelect =
    document.getElementById("sortSelect");

const sortDirBtn =
    document.getElementById("sortDirBtn");

const favFilterBtn =
    document.getElementById("favFilterBtn");

const statsPanel =
    document.getElementById("statsPanel");

const countriesGrid =
    document.getElementById("countriesGrid");

const pagination =
    document.getElementById("pagination");

const prevPage =
    document.getElementById("prevPage");

const nextPage =
    document.getElementById("nextPage");

const pageIndicator =
    document.getElementById("pageIndicator");

const comparatorList =
    document.getElementById("comparatorList");

const comparatorMessage =
    document.getElementById("comparatorMessage");

const fetchWeatherBtn =
    document.getElementById("fetchWeatherBtn");

const loading =
    document.getElementById("loading");

const errorMessage =
    document.getElementById("errorMessage");

const resultsCount =
    document.getElementById("resultsCount");


// -----------------------------------------------------
// 3. CARGAR API
// -----------------------------------------------------

async function cargarPaises() {

    loading.textContent =
        "Cargando países... 🌍";

    loading.style.display = "block";

    errorMessage.textContent = "";


    try {

        const res = await fetch(
            "https://countries.dev/countries"
        );


        if (!res.ok) {
            throw new Error(
                "No se pudieron cargar los países."
            );
        }


        // Guardamos TODOS los datos en el array
        // que permanecerá en memoria.

        paises = await res.json();


        loading.style.display = "none";


        // Una vez cargados los datos:
        cargarRegiones();

        mostrarEstadisticas();

        renderizar();


    } catch (error) {

        loading.style.display = "none";

        errorMessage.textContent =
            "Error: " + error.message;
    }
}


// -----------------------------------------------------
// 4. REGIONES DINÁMICAS
//
// map() + Set
// -----------------------------------------------------

function cargarRegiones() {

    const regiones =
        [
            ...new Set(
                paises
                    .map(pais => pais.region)
                    .filter(region => region)
            )
        ].sort();


    regionSelect.innerHTML =
        `
        <option value="">
            Todas las regiones
        </option>
        `

        +

        regiones
            .map(region => `
                <option value="${region}">
                    ${region}
                </option>
            `)
            .join("");
}


// -----------------------------------------------------
// 5. ESTADÍSTICAS
//
// reduce()
// Math.max(...map())
// some()
// every()
// -----------------------------------------------------

function mostrarEstadisticas() {

    // -----------------------------------------------
    // POBLACIÓN TOTAL
    // reduce()
    // -----------------------------------------------

    const poblacionTotal =
        paises.reduce(
            (total, pais) =>
                total + (pais.population || 0),
            0
        );


    // -----------------------------------------------
    // POBLACIÓN MEDIA
    // -----------------------------------------------

    const poblacionMedia =
        paises.length > 0
            ? poblacionTotal / paises.length
            : 0;


    // -----------------------------------------------
    // MAYOR POBLACIÓN
    // Math.max(...array.map())
    // -----------------------------------------------

    const poblacionMaxima =
        Math.max(
            ...paises.map(
                pais => pais.population || 0
            )
        );


    // -----------------------------------------------
    // PAÍS MÁS POBLADO
    // find()
    // -----------------------------------------------

    const paisMasPoblado =
        paises.find(
            pais =>
                (pais.population || 0)
                === poblacionMaxima
        );


    // -----------------------------------------------
    // SOME()
    // ¿Hay algún país sin capital?
    // -----------------------------------------------

    const hayPaisSinCapital =
        paises.some(
            pais =>
                !pais.capital ||
                pais.capital.length === 0
        );


    // -----------------------------------------------
    // EVERY()
    // ¿Todos tienen capital?
    // -----------------------------------------------

    const todosTienenCapital =
        paises.every(
            pais =>
                pais.capital &&
                pais.capital.length > 0
        );


    // -----------------------------------------------
    // MOSTRAR
    // -----------------------------------------------

    statsPanel.innerHTML = `

        <div class="stat">
            <strong>Países</strong>
            <span>${paises.length}</span>
        </div>

        <div class="stat">
            <strong>Población total</strong>
            <span>
                ${poblacionTotal.toLocaleString()}
            </span>
        </div>

        <div class="stat">
            <strong>Población media</strong>
            <span>
                ${Math.round(
                    poblacionMedia
                ).toLocaleString()}
            </span>
        </div>

        <div class="stat">
            <strong>Más poblado</strong>
            <span>
                ${
                    paisMasPoblado
                        ? paisMasPoblado.name
                        : "No disponible"
                }
            </span>
        </div>

        <div class="stat">
            <strong>¿Hay algún país sin capital?</strong>
            <span>
                ${hayPaisSinCapital ? "Sí" : "No"}
            </span>
        </div>

        <div class="stat">
            <strong>¿Todos tienen capital?</strong>
            <span>
                ${todosTienenCapital ? "Sí" : "No"}
            </span>
        </div>

    `;
}


// =====================================================
// 6. RETO EXTRA
//
// BÚSQUEDA + FILTRO + ORDEN + PAGINACIÓN
//
// TODO parte del array original "paises"
// pero NUNCA modificamos "paises".
//
// [ ...paises ]
//     ↓
// filter()
//     ↓
// filter()
//     ↓
// sort()
//     ↓
// reverse()
//     ↓
// slice()
// =====================================================

function obtenerPaginaActual() {

    const texto =
        searchInput.value
            .trim()
            .toLowerCase();


    const region =
        regionSelect.value;


    const criterio =
        sortSelect.value;


    const direccion =
        sortDirBtn.dataset.dir;


    const inicio =
        (paginaActual - 1)
        * paisesPorPagina;


    // =================================================
    // CADENA PRINCIPAL DEL RETO
    // =================================================

    const resultadoOrdenado = [...paises]

        // ---------------------------------------------
        // BUSCADOR
        // filter() + includes()
        // ---------------------------------------------
        .filter(
            pais =>
                pais.name
                    .toLowerCase()
                    .includes(texto)
        )

        // ---------------------------------------------
        // FILTRO POR REGIÓN
        // filter()
        // ---------------------------------------------
        .filter(
            pais =>
                region === ""
                ||
                pais.region === region
        )

        // ---------------------------------------------
        // FILTRO DE FAVORITOS
        // filter() + includes()
        // ---------------------------------------------
        .filter(
            pais =>
                !soloFavoritos
                ||
                favoritos.includes(pais.alpha3Code)
        )

        // ---------------------------------------------
        // ORDENAMIENTO
        // sort()
        // ---------------------------------------------
        .sort(
            (a, b) => {
                if (criterio === "name") {
                    return a.name.localeCompare(b.name);
                }

                if (criterio === "population") {
                    return (
                        (a.population || 0)
                        -
                        (b.population || 0)
                    );
                }

                if (criterio === "area") {
                    return (
                        (a.area || 0)
                        -
                        (b.area || 0)
                    );
                }

                return 0;
            }
        );

    // ---------------------------------------------
    // DIRECCIÓN
    // reverse() según el botón (Asc o Desc)
    // ---------------------------------------------
    const resultado = direccion === "desc"
        ? resultadoOrdenado.reverse()
        : resultadoOrdenado;


    // -----------------------------------------------
    // PAGINACIÓN
    // slice()
    // -----------------------------------------------

    return {

        resultadoCompleto: resultado,

        pagina:
            resultado.slice(
                inicio,
                inicio + paisesPorPagina
            )
    };
}


// -----------------------------------------------------
// 7. RENDERIZAR
// -----------------------------------------------------

function renderizar() {

    const datos =
        obtenerPaginaActual();


    const resultado =
        datos.resultadoCompleto;


    const pagina =
        datos.pagina;


    // -----------------------------------------------
    // TOTAL DE PÁGINAS
    // -----------------------------------------------

    const totalPaginas =
        Math.max(
            1,
            Math.ceil(
                resultado.length /
                paisesPorPagina
            )
        );


    // Si la página actual ya no existe
    if (paginaActual > totalPaginas) {

        paginaActual = 1;

        renderizar();

        return;
    }


    // -----------------------------------------------
    // RESULTADOS
    // -----------------------------------------------

    resultsCount.textContent =
        `Mostrando ${pagina.length} de `
        +
        `${resultado.length} países`;


    // -----------------------------------------------
    // MAP + JOIN
    // -----------------------------------------------

    countriesGrid.innerHTML =
        pagina
            .map(
                pais => crearTarjeta(pais)
            )
            .join("");


    // -----------------------------------------------
    // PAGINACIÓN
    // -----------------------------------------------

    pageIndicator.textContent =
        `Página ${paginaActual} de ${totalPaginas}`;


    prevPage.disabled =
        paginaActual === 1;


    nextPage.disabled =
        paginaActual === totalPaginas;

    // Actualizar botón de favoritos en controles
    if (favFilterBtn) {
        if (soloFavoritos) {
            favFilterBtn.textContent = "🌍 Ver Todos";
            favFilterBtn.classList.add("active");
        } else {
            favFilterBtn.textContent = `⭐ Favoritos (${favoritos.length})`;
            favFilterBtn.classList.remove("active");
        }
    }
}


// -----------------------------------------------------
// 8. CREAR TARJETA
//
// map() + join()
// -----------------------------------------------------

function crearTarjeta(pais) {

    const codigo =
        pais.alpha3Code;


    const esFavorito =
        favoritos.includes(codigo);


    const capital =
        pais.capital
            ? pais.capital
            : "Sin capital";


    const poblacion =
        (pais.population || 0)
            .toLocaleString();


    const superficie =
        (pais.area || 0)
            .toLocaleString();


    return `

        <article
            class="country-card"
            data-code="${codigo}"
        >

            <img
                src="${pais.flags?.svg || ""}"
                alt="Bandera de ${pais.name}"
                class="country-flag"
            >


            <h2>
                ${pais.flag || "🌍"}
                ${pais.name}
            </h2>


            <p>
                <strong>Capital:</strong>
                ${capital}
            </p>


            <p>
                <strong>Región:</strong>
                ${pais.region || "Sin región"}
            </p>


            <p>
                <strong>Población:</strong>
                ${poblacion}
            </p>


            <p>
                <strong>Superficie:</strong>
                ${superficie} km²
            </p>


            <div class="card-buttons">

                <button
                    class="favorite-btn"
                    data-code="${codigo}"
                >
                    ${
                        esFavorito
                            ? "⭐ Quitar"
                            : "☆ Favorito"
                    }
                </button>


                <button
                    class="compare-btn"
                    data-code="${codigo}"
                >
                    ⚖️ Comparar
                </button>

            </div>

        </article>

    `;
}


// =====================================================
// 9. CLIC EN TARJETAS
//
// find()
// =====================================================

countriesGrid.addEventListener(
    "click",
    event => {

        const tarjeta =
            event.target.closest(
                ".country-card"
            );


        if (!tarjeta) {
            return;
        }


        const codigo =
            tarjeta.dataset.code;


        // ---------------------------------------------
        // FAVORITO
        // ---------------------------------------------

        if (
            event.target.classList.contains(
                "favorite-btn"
            )
        ) {

            manejarFavorito(codigo);

            return;
        }


        // ---------------------------------------------
        // COMPARAR
        // ---------------------------------------------

        if (
            event.target.classList.contains(
                "compare-btn"
            )
        ) {

            agregarComparador(codigo);

            return;
        }


        // ---------------------------------------------
        // FIND()
        // ---------------------------------------------

        const pais =
            paises.find(
                pais =>
                    pais.alpha3Code === codigo
            );


        if (pais) {

            mostrarDetalle(pais);
        }

    }
);


// -----------------------------------------------------
// 10. DETALLE
// -----------------------------------------------------

function mostrarDetalle(pais) {

    const capital =
        pais.capital || "Sin capital";


    alert(
        `🌍 ${pais.name}\n\n`
        +
        `Capital: ${capital}\n`
        +
        `Región: ${pais.region}\n`
        +
        `Población: `
        +
        `${(pais.population || 0)
            .toLocaleString()}\n`
        +
        `Superficie: `
        +
        `${(pais.area || 0)
            .toLocaleString()} km²`
    );
}


// =====================================================
// 11. FAVORITOS
//
// includes()
// spread
// filter()
// JSON.stringify()
// localStorage
// =====================================================

function manejarFavorito(codigo) {

    // -----------------------------------------------
    // COMPROBAR CON includes()
    // -----------------------------------------------

    if (
        favoritos.includes(codigo)
    ) {

        // -------------------------------------------
        // QUITAR CON filter()
        // -------------------------------------------

        favoritos =
            favoritos.filter(
                code =>
                    code !== codigo
            );

    } else {

        // -------------------------------------------
        // AÑADIR CON SPREAD
        // -------------------------------------------

        favoritos = [
            ...favoritos,
            codigo
        ];
    }


    // -----------------------------------------------
    // GUARDAR
    // JSON.stringify()
    // -----------------------------------------------

    localStorage.setItem(
        "favoritos",
        JSON.stringify(favoritos)
    );


    renderizar();
}


// =====================================================
// 12. COMPARADOR
//
// Máximo 3
// =====================================================

function agregarComparador(codigo) {

    // -----------------------------------------------
    // No repetir
    // -----------------------------------------------

    if (
        comparador.includes(codigo)
    ) {

        comparatorMessage.textContent =
            "Ese país ya está seleccionado.";

        return;
    }


    // -----------------------------------------------
    // MÁXIMO 3
    // -----------------------------------------------

    if (
        comparador.length >= 3
    ) {

        comparatorMessage.textContent =
            "Solo puedes comparar hasta 3 países.";

        return;
    }


    // -----------------------------------------------
    // SPREAD
    // -----------------------------------------------

    comparador = [
        ...comparador,
        codigo
    ];


    comparatorMessage.textContent = "";


    mostrarComparador();
}


// -----------------------------------------------------
// 13. MOSTRAR COMPARADOR
// -----------------------------------------------------

function mostrarComparador() {

    const paisesComparados =
        comparador

            .map(
                codigo =>
                    paises.find(
                        pais =>
                            pais.alpha3Code
                            === codigo
                    )
            )

            .filter(
                pais => pais
            );


    comparatorList.innerHTML =
        paisesComparados

            .map(
                pais => `

                    <div class="compare-item">

                        <span>
                            ${pais.flag || "🌍"}
                            ${pais.name}
                        </span>


                        <button
                            class="remove-compare"
                            data-code="${pais.alpha3Code}"
                        >
                            ❌
                        </button>

                    </div>

                `
            )

            .join("");
}


// -----------------------------------------------------
// 14. QUITAR COMPARADOR
// filter()
// -----------------------------------------------------

comparatorList.addEventListener(
    "click",
    event => {

        if (
            !event.target.classList.contains(
                "remove-compare"
            )
        ) {
            return;
        }


        const codigo =
            event.target.dataset.code;


        comparador =
            comparador.filter(
                code =>
                    code !== codigo
            );


        mostrarComparador();
    }
);


// =====================================================
// 15. CLIMA
//
// Promise.all()
// =====================================================

fetchWeatherBtn.addEventListener(
    "click",
    consultarClimaFavoritos
);


async function consultarClimaFavoritos() {

    // -----------------------------------------------
    // Comprobar favoritos
    // -----------------------------------------------

    if (
        favoritos.length === 0
    ) {

        comparatorMessage.textContent =
            "No tienes países favoritos.";

        return;
    }


    comparatorMessage.textContent =
        "Consultando clima... 🌤️";


    try {

        // -------------------------------------------
        // Obtener países favoritos
        // -------------------------------------------

        const paisesFavoritos =
            favoritos

                .map(
                    codigo =>
                        paises.find(
                            pais =>
                                pais.alpha3Code
                                === codigo
                        )
                )

                .filter(
                    pais =>
                        pais &&
                        pais.latlng &&
                        pais.latlng.length >= 2
                );


        // -------------------------------------------
        // PROMISE.ALL
        //
        // Una petición por cada favorito
        // -------------------------------------------

        const resultados =
            await Promise.all(

                paisesFavoritos.map(
                    async pais => {
                        try {
                            const lat = pais.latlng[0];
                            const lon = pais.latlng[1];

                            const res =
                                await fetch(
                                    `https://api.open-meteo.com/v1/forecast`
                                    +
                                    `?latitude=${lat}`
                                    +
                                    `&longitude=${lon}`
                                    +
                                    `&current=temperature_2m`
                                );

                            if (!res.ok) {
                                return { pais, clima: null };
                            }

                            const clima = await res.json();

                            return {
                                pais,
                                clima
                            };
                        } catch (e) {
                            return { pais, clima: null };
                        }
                    }
                )
            );

        mostrarClima(resultados);

    } catch (error) {

        comparatorMessage.textContent =
            "Error consultando clima: "
            +
            error.message;
    }
}


// -----------------------------------------------------
// 16. MOSTRAR CLIMA
// -----------------------------------------------------

function mostrarClima(resultados) {

    comparatorList.innerHTML =
        resultados
            .map(
                ({ pais, clima }) => `

                    <div class="weather-item">

                        <strong>
                            ${pais.flag || "🌍"}
                            ${pais.name}
                        </strong>

                        <span>
                            🌡️
                            ${clima?.current?.temperature_2m !== undefined ? `${clima.current.temperature_2m} °C` : "No disponible"}
                        </span>

                    </div>

                `
            )
            .join("");

    comparatorMessage.textContent =
        "Clima actualizado correctamente.";
}


// =====================================================
// 17. EVENTOS DE BÚSQUEDA Y FILTROS
// =====================================================

searchInput.addEventListener(
    "input",
    () => {

        paginaActual = 1;

        renderizar();
    }
);


regionSelect.addEventListener(
    "change",
    () => {

        paginaActual = 1;

        renderizar();
    }
);


sortSelect.addEventListener(
    "change",
    () => {

        paginaActual = 1;

        renderizar();
    }
);


// =====================================================
// 18. ASC / DESC
// =====================================================

sortDirBtn.addEventListener(
    "click",
    () => {

        if (
            sortDirBtn.dataset.dir
            === "asc"
        ) {

            sortDirBtn.dataset.dir =
                "desc";

            sortDirBtn.textContent =
                "Desc ⬇️";

        } else {

            sortDirBtn.dataset.dir =
                "asc";

            sortDirBtn.textContent =
                "Asc ⬆️";
        }


        paginaActual = 1;

        renderizar();
    }
);


// =====================================================
// FILTRAR SOLO FAVORITOS
// =====================================================

if (favFilterBtn) {
    favFilterBtn.addEventListener(
        "click",
        () => {
            soloFavoritos = !soloFavoritos;
            paginaActual = 1;
            renderizar();
        }
    );
}


// =====================================================
// 19. PAGINACIÓN
// =====================================================

prevPage.addEventListener(
    "click",
    () => {

        if (
            paginaActual > 1
        ) {

            paginaActual--;

            renderizar();
        }
    }
);


nextPage.addEventListener(
    "click",
    () => {

        const resultado =
            obtenerPaginaActual()
                .resultadoCompleto;


        const totalPaginas =
            Math.ceil(
                resultado.length /
                paisesPorPagina
            );


        if (
            paginaActual < totalPaginas
        ) {

            paginaActual++;

            renderizar();
        }
    }
);


// =====================================================
// 20. INICIAR
// =====================================================

cargarPaises();