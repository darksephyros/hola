/* ==========================
   BIBLIOTECA DE CONTENIDOS
   ========================== */


const Library = {
    render(contenidos) {
    const container = document.getElementById("library");
    if (!container) return;
    container.innerHTML = "";
    const secciones = [
        {
            titulo: "Popular",
            datos: contenidos
        }
    ];
    secciones.forEach(seccion => {
        const section = document.createElement("section");
        section.className = "library-section";
        const titulo = document.createElement("h2");
        titulo.className = "library-title";
        titulo.textContent = seccion.titulo;
        const row = document.createElement("div");
        row.className = "row";
        seccion.datos.forEach(contenido => {
            row.appendChild(
                this.createCard(contenido)
            );
        });

        section.appendChild(titulo);
        section.appendChild(row);
        container.appendChild(section);
    });
    },
    createCard(contenido) {
        const card =
            document.createElement(
                "div"
            );

        card.className =
            "card card-enter";
        card.innerHTML = `
            <img
                src="${
                    contenido.poster ||
                    '/static/img/default-poster.jpg'
                }"

                alt="${contenido.titulo}"
            >
            <div class="card-info">


                <div class="card-title" title="${contenido.titulo}">

                    ${contenido.titulo}

                </div>


                <div class="card-actions">


                    <button class="info-button">

                        ℹ

                    </button>


                </div>


            </div>

        `;



        const info =
            card.querySelector(
                ".info-button"
            );



        info.onclick = (e)=>{


            e.stopPropagation();


            Modal.open(
                contenido
            );


        };



    card.onclick = async () => {
        try {
            // Obtener detalles del contenido por su ID
            const detalle = await API.getContenido(contenido.id);
            // Renderizar los detalles
            Details.render(detalle);
        } catch (error) {
            console.error('Error al cargar detalles:', error);
            // Fallback: mostrar el contenido básico si falla la API
            Details.render(contenido);
        }
    };

        return card;
    }

};

window.Library = Library;