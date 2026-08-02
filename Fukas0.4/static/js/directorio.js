/* ==========================
   DIRECTORIO (catálogo completo con filtros)
   ========================== */

const Directorio = {

    todos: [],
    filtrosActuales: {
        texto: ""
    },

    /**
     * Recibe la lista completa de contenidos (la misma que usa
     * Hero/Search) y prepara los selects de filtros a partir de
     * los valores que realmente existen en la biblioteca.
     */
    init(contenidos) {

        this.todos = contenidos || [];

        this.poblarFiltro("filtroAnio", this.valoresUnicos("anio"));
        this.poblarFiltro("filtroTemporada", this.valoresUnicos("temporada"));
        this.poblarFiltro("filtroGenero", this.valoresUnicosGenero());
        this.poblarFiltro("filtroEstado", this.valoresUnicos("estado"));

        this.configurarEventos();

        this.render(this.todos);
    },

    valoresUnicos(campo) {

        const set = new Set();

        this.todos.forEach(item => {
            if (item[campo] !== null && item[campo] !== undefined && item[campo] !== "") {
                set.add(item[campo]);
            }
        });

        return [...set].sort();
    },

    valoresUnicosGenero() {

        const set = new Set();

        this.todos.forEach(item => {
            if (!item.genero) return;
            item.genero
                .split(",")
                .map(g => g.trim())
                .filter(Boolean)
                .forEach(g => set.add(g));
        });

        return [...set].sort();
    },

    poblarFiltro(idSelect, valores) {

        const select = document.getElementById(idSelect);

        if (!select) return;

        valores.forEach(valor => {
            const option = document.createElement("option");
            option.value = valor;
            option.textContent = valor;
            select.appendChild(option);
        });
    },

    configurarEventos() {

        const ids = [
            "filtroAnio",
            "filtroTemporada",
            "filtroGenero",
            "filtroEstado",
            "filtroOrden"
        ];

        ids.forEach(id => {
            const el = document.getElementById(id);
            if (el) {
                el.addEventListener("change", () => this.aplicarFiltros());
            }
        });

        const limpiar = document.getElementById("filtroLimpiar");

        if (limpiar) {
            limpiar.onclick = () => {
                ids.forEach(id => {
                    const el = document.getElementById(id);
                    if (el) el.value = "";
                });
                const orden = document.getElementById("filtroOrden");
                if (orden) orden.value = "titulo-asc";

                const searchBox = document.getElementById("searchBox");
                if (searchBox) searchBox.value = "";
                this.filtrosActuales.texto = "";

                this.aplicarFiltros();
            };
        }
    },

    /**
     * Aplica a la vez el texto de búsqueda (viene de search.js)
     * y los selects de filtro, luego ordena el resultado.
     */
    aplicarFiltros() {

        const anio = document.getElementById("filtroAnio")?.value || "";
        const temporada = document.getElementById("filtroTemporada")?.value || "";
        const genero = document.getElementById("filtroGenero")?.value || "";
        const estado = document.getElementById("filtroEstado")?.value || "";
        const orden = document.getElementById("filtroOrden")?.value || "titulo-asc";
        const texto = (this.filtrosActuales.texto || "").toLowerCase().trim();

        let resultado = this.todos.filter(item => {

            if (texto && !item.titulo.toLowerCase().includes(texto)) return false;

            if (anio && String(item.anio) !== anio) return false;

            if (temporada && item.temporada !== temporada) return false;

            if (genero) {
                const generos = (item.genero || "")
                    .split(",")
                    .map(g => g.trim());
                if (!generos.includes(genero)) return false;
            }

            if (estado && item.estado !== estado) return false;

            return true;
        });

        resultado = this.ordenar(resultado, orden);

        this.render(resultado);
    },

    ordenar(lista, criterio) {

        const copia = [...lista];

        switch (criterio) {

            case "titulo-desc":
                return copia.sort((a, b) => b.titulo.localeCompare(a.titulo));

            case "anio-desc":
                return copia.sort((a, b) => (b.anio || 0) - (a.anio || 0));

            case "anio-asc":
                return copia.sort((a, b) => (a.anio || 0) - (b.anio || 0));

            case "episodios-desc":
                return copia.sort((a, b) => (b.num_episodios || 0) - (a.num_episodios || 0));

            case "titulo-asc":
            default:
                return copia.sort((a, b) => a.titulo.localeCompare(b.titulo));
        }
    },

    /**
     * Filtra por texto desde la barra de búsqueda (search.js
     * llama a este método) y refresca el grid.
     */
    buscarTexto(texto) {

        this.filtrosActuales.texto = texto;

        if (texto) {
            this.mostrar();
        }

        this.aplicarFiltros();
    },

    render(lista) {

        const grid = document.getElementById("directorioGrid");
        const contador = document.getElementById("directorioResultados");

        if (!grid) return;

        grid.innerHTML = "";

        lista.forEach(item => {
            grid.appendChild(Library.createCard(item));
        });

        if (contador) {
            contador.textContent = lista.length === 0
                ? "No se encontraron resultados."
                : `${lista.length} título${lista.length === 1 ? "" : "s"} encontrado${lista.length === 1 ? "" : "s"}`;
        }
    },

    mostrar() {

        document.getElementById("hero")?.classList.add("hidden");
        document.getElementById("library")?.classList.add("hidden");
        document.getElementById("detailsPage")?.classList.add("hidden");
        document.getElementById("directorio")?.classList.remove("hidden");

        document.getElementById("navInicio")?.classList.remove("active");
        document.getElementById("navDirectorio")?.classList.add("active");
    },

    ocultar() {

        document.getElementById("directorio")?.classList.add("hidden");
    }

};

window.Directorio = Directorio;
