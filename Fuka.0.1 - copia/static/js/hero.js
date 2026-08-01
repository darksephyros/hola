/* ==========================
   HERO BANNER
   ========================== */


const Hero = {


    load(biblioteca) {


        let videos = [];


        Object.values(biblioteca).forEach(
            categoria => {

                videos.push(
                    ...categoria
                );

            }
        );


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
            destacado.nombre;



        description.textContent =
            destacado.descripcion ||
            "Contenido de tu biblioteca multimedia";



        const play =
            document.getElementById(
                "playHero"
            );


        if(play){


            play.onclick = () => {


                Player.play(
                    destacado
                );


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