/* ==========================
   HERO BANNER
   ========================== */


const Hero = {


    load(contenidos) {


        const videos = contenidos || [];


        if(videos.length === 0){

            return;

        }


        const destacado =
            videos[
                Math.floor(
                    Math.random() * videos.length
                )
            ];



        const hero =
            document.getElementById(
                "hero"
            );


        const title =
            document.getElementById(
                "heroTitle"
            );


        const description =
            document.getElementById(
                "heroDescription"
            );



        if(destacado.poster){


            hero.style.backgroundImage = `

                linear-gradient(
                    to top,
                    #101014,
                    transparent 60%
                ),

                linear-gradient(
                    to right,
                    #101014,
                    transparent 70%
                ),

                url('${destacado.poster}')

            `;

        }



        title.textContent =
            destacado.titulo;



        description.textContent =
            destacado.descripcion ||
            "Contenido de tu biblioteca multimedia";



        const play =
            document.getElementById(
                "playHero"
            );


        if(play){


            play.onclick = async () => {

                try {
                    const detalle = await API.getContenido(destacado.id);
                    Details.render(detalle);
                } catch (error) {
                    console.error("Error al cargar detalles:", error);
                }

            };

        }


        const info =
            document.getElementById(
                "infoHero"
            );


        if(info){


            info.onclick = () => {


                Modal.open(
                    destacado
                );


            };

        }


    }


};

window.Hero = Hero;
