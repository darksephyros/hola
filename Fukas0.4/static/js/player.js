/* ==========================
   REPRODUCTOR (controles personalizados)
   ========================== */

const Player = {

    video: null,
    container: null,
    wrapper: null,

    // Nunca se expone ningún control para cambiar esto. Si algo
    // externo llega a modificarlo (ej. una extensión del navegador),
    // el listener de "ratechange" lo regresa a 1 automáticamente.
    velocidadFija: 1,

    ocultarControlesTimeout: null,


    init() {

        this.video = document.getElementById("player");
        this.container = document.getElementById("playerContainer");
        this.wrapper = document.getElementById("videoWrapper");

        this.btnPlayPause = document.getElementById("btnPlayPause");
        this.btnRewind = document.getElementById("btnRewind");
        this.btnForward = document.getElementById("btnForward");
        this.btnMute = document.getElementById("btnMute");
        this.btnFullscreen = document.getElementById("btnFullscreen");
        this.progressBar = document.getElementById("progressBar");
        this.volumeBar = document.getElementById("volumeBar");
        this.timeDisplay = document.getElementById("timeDisplay");
        this.customControls = document.getElementById("customControls");

        this.overlay = document.getElementById("playerOverlay");

        document
            .getElementById("closePlayer")
            .addEventListener("click", () => this.close());


        // ---- Bloquear descarga y velocidad ----

        // Sin el atributo "controls" no existe ningún menú nativo
        // (ni el botón de descarga ni el de velocidad); esto es un
        // refuerzo extra por si el navegador expone algo igual.
        this.video.addEventListener("contextmenu", (e) => {
            e.preventDefault();
        });

        this.video.addEventListener("ratechange", () => {
            if (this.video.playbackRate !== this.velocidadFija) {
                this.video.playbackRate = this.velocidadFija;
            }
        });


        // ---- Reproducir / pausar ----

        this.btnPlayPause.addEventListener("click", () => this.togglePlay());

        this.overlay.addEventListener("click", () => this.togglePlay());

        this.video.addEventListener("play", () => {
            this.btnPlayPause.textContent = "⏸";
        });

        this.video.addEventListener("pause", () => {
            this.btnPlayPause.textContent = "▶";
        });

        this.video.addEventListener("ended", () => {
            this.btnPlayPause.textContent = "▶";
        });


        // ---- Adelantar / retroceder 10s ----

        this.btnRewind.addEventListener("click", () => {
            this.video.currentTime = Math.max(0, this.video.currentTime - 10);
        });

        this.btnForward.addEventListener("click", () => {
            this.video.currentTime = Math.min(
                this.video.duration || Infinity,
                this.video.currentTime + 10
            );
        });


        // ---- Barra de progreso ----

        this.video.addEventListener("timeupdate", () => this.actualizarProgreso());

        this.video.addEventListener("loadedmetadata", () => this.actualizarProgreso());

        this.progressBar.addEventListener("input", () => {

            if (!this.video.duration) return;

            const nuevoTiempo = (this.progressBar.value / 100) * this.video.duration;

            this.video.currentTime = nuevoTiempo;

        });


        // ---- Volumen ----

        this.volumeBar.addEventListener("input", () => {
            this.video.volume = this.volumeBar.value;
            this.video.muted = this.volumeBar.value == 0;
            this.actualizarIconoVolumen();
        });

        this.btnMute.addEventListener("click", () => {
            this.video.muted = !this.video.muted;
            this.volumeBar.value = this.video.muted ? 0 : this.video.volume;
            this.actualizarIconoVolumen();
        });


        // ---- Pantalla completa ----

        this.btnFullscreen.addEventListener("click", () => {

            if (document.fullscreenElement) {
                document.exitFullscreen();
            } else {
                this.wrapper.requestFullscreen?.();
            }

        });


        // ---- Atajos de teclado (solo con el reproductor abierto) ----

        document.addEventListener("keydown", (e) => {

            if (!this.container.classList.contains("active")) return;

            switch (e.key) {

                case " ":
                case "k":
                    e.preventDefault();
                    this.togglePlay();
                    break;

                case "ArrowRight":
                    this.video.currentTime = Math.min(
                        this.video.duration || Infinity,
                        this.video.currentTime + 10
                    );
                    break;

                case "ArrowLeft":
                    this.video.currentTime = Math.max(0, this.video.currentTime - 10);
                    break;

                case "Escape":
                    this.close();
                    break;

            }

        });


        // ---- Ocultar controles tras inactividad ----

        this.wrapper.addEventListener("mousemove", () => this.mostrarControles());
        this.wrapper.addEventListener("mouseleave", () => this.ocultarControles());

    },


    togglePlay() {

        if (this.video.paused) {
            this.video.play();
        } else {
            this.video.pause();
        }

    },


    actualizarProgreso() {

        if (this.video.duration) {

            this.progressBar.value =
                (this.video.currentTime / this.video.duration) * 100;

        }

        this.timeDisplay.textContent =
            `${this.formatearTiempo(this.video.currentTime)} / ${this.formatearTiempo(this.video.duration)}`;

    },


    formatearTiempo(segundos) {

        if (!segundos || isNaN(segundos)) return "00:00";

        const horas = Math.floor(segundos / 3600);
        const minutos = Math.floor((segundos % 3600) / 60);
        const segs = Math.floor(segundos % 60);

        const mm = String(minutos).padStart(2, "0");
        const ss = String(segs).padStart(2, "0");

        return horas > 0
            ? `${horas}:${mm}:${ss}`
            : `${mm}:${ss}`;

    },


    actualizarIconoVolumen() {

        this.btnMute.textContent =
            (this.video.muted || this.video.volume == 0) ? "🔇" : "🔊";

    },


    mostrarControles() {

        this.customControls.classList.remove("oculto");

        clearTimeout(this.ocultarControlesTimeout);

        this.ocultarControlesTimeout = setTimeout(
            () => this.ocultarControles(),
            3000
        );

    },


    ocultarControles() {

        if (!this.video.paused) {
            this.customControls.classList.add("oculto");
        }

    },


    play(archivo) {

        if (!archivo || !archivo.ruta)
            return;

        this.video.src = archivo.ruta;

        this.video.playbackRate = this.velocidadFija;

        this.container.classList.add("active");

        this.video.load();

        this.video.play();

        this.mostrarControles();

    },


    close() {

        this.video.pause();

        this.video.removeAttribute("src");

        this.video.load();

        this.container.classList.remove("active");

        if (document.fullscreenElement) {
            document.exitFullscreen();
        }

    }

};


window.Player = Player;
