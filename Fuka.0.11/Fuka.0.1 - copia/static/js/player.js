const Player = {

    video: null,
    container: null,

    init() {

        this.video = document.getElementById("player");
        this.container = document.getElementById("playerContainer");

        document
            .getElementById("closePlayer")
            .addEventListener(
                "click",
                () => this.close()
            );

        this.video.addEventListener("ended", () => {
            console.log("Reproducción terminada");
        });

    },

    play(archivo) {

        if (!archivo || !archivo.ruta)
            return;

        this.video.src = archivo.ruta;

        this.container.classList.add("active");

        this.video.load();

        this.video.play();

    },

    close() {

        this.video.pause();

        this.video.removeAttribute("src");

        this.video.load();

        this.container.classList.remove("active");

    }

};

window.Player = Player;
