import requests


JIKAN_BASE = "https://api.jikan.moe/v4"


# Jikan devuelve la temporada en inglés; los filtros del
# Directorio usan las etiquetas en español tipo anime.
TEMPORADA_ES = {
    "winter": "Invierno",
    "spring": "Primavera",
    "summer": "Verano",
    "fall": "Otoño",
}

ESTADO_ES = {
    "Currently Airing": "En emision",
    "Finished Airing": "Finalizado",
    "Not yet aired": "Proximamente",
}


def buscar_metadata(titulo, timeout=8):
    """
    Busca metadata de un anime por título en Jikan (API pública y
    gratuita de MyAnimeList, no requiere API key).

    Devuelve un diccionario con:
        anio, temporada, genero, estado, descripcion, poster

    Si no encuentra nada, o hay un error de red/formato, devuelve
    un diccionario vacío (nunca lanza una excepción hacia arriba,
    para que un escaneo nunca falle por un problema de internet).
    """

    try:
        respuesta = requests.get(
            f"{JIKAN_BASE}/anime",
            params={"q": titulo, "limit": 1},
            timeout=timeout
        )

        respuesta.raise_for_status()

        resultados = respuesta.json().get("data", [])

    except (requests.RequestException, ValueError):

        return {}

    if not resultados:

        return {}

    anime = resultados[0]

    genero = ", ".join(
        g["name"] for g in anime.get("genres", [])
    )

    temporada_original = (anime.get("season") or "").lower()

    return {
        "anio": anime.get("year"),
        "temporada": TEMPORADA_ES.get(temporada_original),
        "genero": genero or None,
        "estado": ESTADO_ES.get(anime.get("status"), "Desconocido"),
        "descripcion": anime.get("synopsis"),
        "poster": (
            anime.get("images", {})
            .get("jpg", {})
            .get("large_image_url")
        ),
    }
