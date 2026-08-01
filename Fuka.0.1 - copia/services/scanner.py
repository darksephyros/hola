import os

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



        # Crear contenido

        cursor.execute("""
        INSERT OR IGNORE INTO contenidos
        (
            titulo,
            carpeta,
            poster
        )

        VALUES(?,?,?)

        """,
        (
            titulo,
            root,
            poster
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