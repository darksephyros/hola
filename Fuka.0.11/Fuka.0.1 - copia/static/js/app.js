/* ==========================
   APLICACIÓN PRINCIPAL
   ========================== */


const App = {

    contenidos: [],


    async init() {


        console.log(
            "FukasProject iniciado"
        );

        Details.init();

        Player.init();

        Modal.init();

        await this.cargarBiblioteca();

        Search.init();

        this.configurarEventos();


    },



    async cargarBiblioteca() {

        this.contenidos = await API.getBiblioteca();

        Library.render(this.contenidos);

        Hero.load(this.contenidos);

        Search.setData(this.contenidos);

        Directorio.init(this.contenidos);

    },



    configurarEventos() {

        const navInicio = document.getElementById("navInicio");
        const navDirectorio = document.getElementById("navDirectorio");

        if (navInicio) {
            navInicio.onclick = (e) => {
                e.preventDefault();
                this.mostrarInicio();
            };
        }

        if (navDirectorio) {
            navDirectorio.onclick = (e) => {
                e.preventDefault();
                Directorio.mostrar();
            };
        }

        const logo = document.querySelector(".logo");

        if (logo) {
            logo.style.cursor = "pointer";
            logo.onclick = () => this.mostrarInicio();
        }

    },


    mostrarInicio() {

        document.getElementById("detailsPage")?.classList.add("hidden");
        document.getElementById("directorio")?.classList.add("hidden");
        document.getElementById("hero")?.classList.remove("hidden");
        document.getElementById("library")?.classList.remove("hidden");

        document.getElementById("navDirectorio")?.classList.remove("active");
        document.getElementById("navInicio")?.classList.add("active");

        const searchBox = document.getElementById("searchBox");
        if (searchBox) searchBox.value = "";

        window.scrollTo({ top: 0, behavior: "smooth" });
    }


};



document.addEventListener(
    "DOMContentLoaded",
    () => {

        App.init();

    }
);

window.App = App;
