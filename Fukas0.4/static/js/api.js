const API = {

    async getBiblioteca() {

        const response = await fetch("/api/biblioteca");

        if (!response.ok)
            throw new Error("Error al cargar biblioteca");

        return await response.json();
    },


    async getContenido(id) {

        const response = await fetch(`/api/contenido/${id}`);

        if (!response.ok)
            throw new Error("Contenido no encontrado");

        return await response.json();
    }

};

window.API = API;
