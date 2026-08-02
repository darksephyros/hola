const Details = {

    vistaAnterior: "home",

    render(contenido){

    // Recordar desde dónde se abrió, para poder volver al
    // cerrar (Inicio o Directorio).
    const directorioVisible =
        !document.getElementById("directorio").classList.contains("hidden");

    this.vistaAnterior = directorioVisible ? "directorio" : "home";

    document.getElementById("hero")?.classList.add("hidden");
    document.getElementById("library").classList.add("hidden");
    document.getElementById("directorio")?.classList.add("hidden");
    document.getElementById("detailsPage").classList.remove("hidden");

    document.getElementById("detailsBanner").style.backgroundImage =
        `linear-gradient(to top,#101014 5%,transparent 60%), url('${contenido.poster}')`;

    let episodios = "";

    contenido.archivos.forEach((archivo, index)=>{

        episodios += `

            <div class="episode-card">

                <div class="episode-number">

                    ${index + 1}

                </div>

                <div class="episode-info">

                    <h3>${archivo.nombre}</h3>

                </div>

                <button
                    class="episode-play"
                    data-ruta="${archivo.ruta}">

                    ▶

                </button>

            </div>

        `;

    });


    document.getElementById("detailsContent").innerHTML = `

        <h1 class="details-title" title="${contenido.titulo}">

            ${contenido.titulo}

        </h1>

        <p class="details-description">

            ${contenido.descripcion || ""}

        </p>

        <div class="episode-container">

            ${episodios}

        </div>

    `;


    document
        .querySelectorAll(".episode-play")
        .forEach(btn=>{

            btn.onclick=()=>{

                Player.play({

                    ruta:btn.dataset.ruta

                });

            };

        });

},

    close(){

        document.getElementById("detailsPage")
            .classList.add("hidden");

        if (this.vistaAnterior === "directorio") {
            Directorio.mostrar();
        } else {
            document.getElementById("hero")?.classList.remove("hidden");
            document.getElementById("library")
                .classList.remove("hidden");
            document.getElementById("navDirectorio")?.classList.remove("active");
            document.getElementById("navInicio")?.classList.add("active");
        }

        window.scrollTo({

            top:0,

            behavior:"smooth"

        });
    },

    init(){

        document
            .getElementById("backButton")
            .onclick=()=>{

                this.close();

            };

    }
};

window.Details = Details;
