import os
import json

from services.database import get_connection


VIDEO_EXTENSIONS = (
    ".mp4",
    ".mkv",
    ".avi",
    ".mov"
)


POSTER_EXTENSIONS = (
    ".jpg",
    ".jpeg",
    ".png",
    ".webp"
)



def buscar_poster(carpeta):
    # Buscar en la carpeta de la serie
    for ext in POSTER_EXTENSIONS:
        archivo = "poster" + ext
        ruta = os.path.join(carpeta, archivo)
        
        if os.path.exists(ruta):
            nombre = os.path.basename(carpeta)
            # La ruta ahora apunta a media/serieA/poster.jpg
            return f"/media/{nombre}/poster{ext}"
    
    # Si no encuentra "poster.*", buscar cualquier imagen
    for archivo in os.listdir(carpeta):
        nombre_archivo, ext = os.path.splitext(archivo)
        if ext.lower() in POSTER_EXTENSIONS:
            nombre = os.path.basename(carpeta)
            # Usar el nombre del archivo encontrado
            return f"/media/{nombre}/{archivo}"
    
    # Si no encuentra nada, retorna un valor por defecto
    return "/static/posters/default.jpg"


def obtener_titulo(carpeta):

    return os.path.basename(
        carpeta
    )


def leer_metadata(carpeta):
    """
    Busca un archivo metadata.json dentro de la carpeta del
    contenido para poder asignar año, temporada, género,
    estado y descripción sin necesidad de tocar la base de
    datos a mano. Ejemplo de metadata.json:

    {
        "descripcion": "...",
        "anio": 2024,
        "temporada": "Invierno",
        "genero": "Accion, Fantasia",
        "estado": "En emision"
    }

    Si el archivo no existe, o tiene algún dato inválido,
    simplemente se ignora y se usan los valores por defecto.
    """

    ruta = os.path.join(carpeta, "metadata.json")

    if not os.path.exists(ruta):
        return {}

    try:
        with open(ruta, "r", encoding="utf-8") as f:
            datos = json.load(f)
    except (json.JSONDecodeError, OSError):
        return {}

    genero = datos.get("genero")

    if isinstance(genero, list):
        genero = ", ".join(str(g) for g in genero)

    return {
        "descripcion": datos.get("descripcion"),
        "anio": datos.get("anio"),
        "temporada": datos.get("temporada"),
        "genero": genero,
        "estado": datos.get("estado"),
    }





def escanear_carpeta(media_folder):


    conn = get_connection()

    cursor = conn.cursor()



    for root, dirs, files in os.walk(media_folder):


        videos = []


        for archivo in files:


            if archivo.lower().endswith(
                VIDEO_EXTENSIONS
            ):

                videos.append(
                    archivo
                )



        # Si la carpeta no tiene videos
        # no es un contenido

        if len(videos) == 0:

            continue



        titulo = obtener_titulo(
            root
        )


        poster = buscar_poster(
            root
        )

        metadata = leer_metadata(root)

        # Crear o actualizar contenido.
        # Se usa UPSERT para que, si ya existía, se refresquen
        # los metadatos (año, temporada, género, estado) al
        # volver a escanear la carpeta.

        cursor.execute("""
        INSERT INTO contenidos
        (
            titulo,
            carpeta,
            poster,
            descripcion,
            anio,
            temporada,
            genero,
            estado
        )

        VALUES(?,?,?,?,?,?,?,?)

        ON CONFLICT(titulo) DO UPDATE SET
            carpeta = excluded.carpeta,
            poster = excluded.poster,
            descripcion = COALESCE(excluded.descripcion, contenidos.descripcion),
            anio = COALESCE(excluded.anio, contenidos.anio),
            temporada = COALESCE(excluded.temporada, contenidos.temporada),
            genero = COALESCE(excluded.genero, contenidos.genero),
            estado = COALESCE(excluded.estado, contenidos.estado)

        """,
        (
            titulo,
            root,
            poster,
            metadata.get("descripcion") or "",
            metadata.get("anio"),
            metadata.get("temporada"),
            metadata.get("genero"),
            metadata.get("estado") or "Desconocido"
        ))



        cursor.execute("""
        SELECT id

        FROM contenidos

        WHERE titulo = ?

        """,
        (titulo,))


        contenido = cursor.fetchone()



        if not contenido:

            continue



        contenido_id = contenido["id"]




        # Registrar videos

        for video in videos:


            ruta = os.path.join(
                root,
                video
            )

            ruta_web = f"/media/{titulo}/{video}"


            extension = os.path.splitext(
                video
            )[1].replace(".","")



            tamano = os.path.getsize(
                ruta
            )



            cursor.execute("""
            INSERT OR IGNORE INTO archivos
            (
                contenido_id,
                nombre,
                ruta,
                extension,
                tamano
            )

            VALUES(?,?,?,?,?)

            """,
            (
                contenido_id,
                video,
                ruta_web,
                extension,
                tamano
            ))



    conn.commit()

    conn.close()