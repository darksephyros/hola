/* ==========================
   BUSCADOR
   ========================== */


const Search = {


    videos: [],



    setData(contenidos) {

        this.videos = contenidos || [];

    },



    filter(texto) {


        texto =
            texto.toLowerCase()
            .trim();



        if(texto === ""){

            return this.videos;

        }



        return this.videos.filter(
            video =>

            (video.titulo || "")
            .toLowerCase()
            .includes(texto) ||

            (video.genero || "")
            .toLowerCase()
            .includes(texto)

        );


    },



    init() {


        const input =
            document.getElementById(
                "searchBox"
            );


        if(!input)
            return;



        input.addEventListener(
            "input",
            () => {

                const texto = input.value.trim();

                if (texto === "") {
                    // Si borran la búsqueda, no forzamos
                    // ningún cambio de vista.
                    Directorio.buscarTexto("");
                    return;
                }

                // Escribir en el buscador siempre lleva
                // al Directorio para ver todos los resultados.
                Directorio.buscarTexto(texto);

            }
        );


        input.addEventListener(
            "keydown",
            (e) => {

                if (e.key === "Enter") {
                    Directorio.buscarTexto(input.value.trim());
                }

            }
        );


    }


};

window.Search = Search;
