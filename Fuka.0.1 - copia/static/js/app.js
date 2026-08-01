/* ==========================
   APLICACIÓN PRINCIPAL
   ========================== */


const App = {


    async init() {


        console.log(
            "MediaServer iniciado"
        );

        Details.init();

        Player.init();

        Search.init();

        await this.cargarBiblioteca();

        this.configurarEventos();


    },



    async cargarBiblioteca() {

    const contenidos = await API.getBiblioteca();

    Library.render(contenidos);

    },



    configurarEventos() {




    }


};



document.addEventListener(
    "DOMContentLoaded",
    () => {

        App.init();

    }
);