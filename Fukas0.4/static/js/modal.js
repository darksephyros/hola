/* ==========================
   MODAL DE INFORMACIÓN RÁPIDA
   ========================== */

const Modal = {

    open(contenido) {

        const fondo = document.getElementById("modalBackground");
        const contenedor = document.getElementById("modalContent");

        if (!fondo || !contenedor) return;

        const titulo = contenido.titulo || contenido.nombre || "";
        const poster = contenido.poster || "/static/img/default-poster.jpg";
        const descripcion = contenido.descripcion || "Sin descripción disponible.";

        contenedor.innerHTML = `
            <img class="modal-poster" src="${poster}" alt="${titulo}">
            <div class="modal-info">
                <h2 title="${titulo}">${titulo}</h2>
                <p>${descripcion}</p>
                <button class="modal-play" id="modalPlayBtn">▶ Ver detalles</button>
            </div>
        `;

        const btnPlay = contenedor.querySelector("#modalPlayBtn");

        if (btnPlay) {
            btnPlay.onclick = async () => {
                this.close();
                try {
                    const detalle = await API.getContenido(contenido.id);
                    Details.render(detalle);
                } catch (error) {
                    console.error("Error al cargar detalles:", error);
                    Details.render(contenido);
                }
            };
        }

        fondo.classList.add("active");
    },

    close() {

        const fondo = document.getElementById("modalBackground");

        if (fondo) fondo.classList.remove("active");
    },

    init() {

        const fondo = document.getElementById("modalBackground");
        const btnCerrar = document.getElementById("closeModal");

        if (btnCerrar) {
            btnCerrar.onclick = () => this.close();
        }

        if (fondo) {
            fondo.addEventListener("click", (e) => {
                if (e.target === fondo) this.close();
            });
        }
    }

};

window.Modal = Modal;
