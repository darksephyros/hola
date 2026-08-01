/* ==========================
   BUSCADOR
   ========================== */


const Search = {


    videos: [],



    setData(biblioteca) {


        this.videos = [];


        Object.values(biblioteca).forEach(
            categoria => {

                this.videos.push(
                    ...categoria
                );

            }
        );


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

            video.nombre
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


                const resultados =
                    this.filter(
                        input.value
                    );


                Library.renderSearch(
                    resultados
                );


            }
        );


    }


};