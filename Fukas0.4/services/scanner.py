import os
import json
import time

import config
from services.database import get_connection, obtener_metadata_existente
from services.metadata_fetcher import buscar_metadata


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





CAMPOS_FILTRABLES = ("anio", "temporada", "genero", "estado")


def campos_faltantes(metadata_manual, metadata_existente):
    """
    Devuelve la lista de campos (anio/temporada/genero/estado) que
    todavía no tienen un valor útil, ni en el metadata.json de la
    carpeta ni en lo que ya había guardado en la base de datos.
    """

    faltantes = []

    for campo in CAMPOS_FILTRABLES:

        valor_manual = metadata_manual.get(campo)

        valor_existente = (
            metadata_existente.get(campo)
            if metadata_existente else None
        )

        # "Desconocido" es el valor por defecto de estado,
        # no cuenta como un dato real ya obtenido.
        if valor_existente == "Desconocido":
            valor_existente = None

        if not valor_manual and not valor_existente:
            faltantes.append(campo)

    return faltantes


def completar_metadata_automatica(conn, titulo, metadata_manual):
    """
    Si config.AUTO_METADATA está activo, busca en Jikan los
    campos (año/temporada/género/estado) que sigan faltando
    después del metadata.json manual y de lo que ya hubiera en
    la base de datos. Nunca pisa un dato manual ya definido.

    Si ya está todo completo, no hace ninguna llamada a la API
    (para no gastar cuota ni tiempo en cada re-escaneo).
    """

    if not getattr(config, "AUTO_METADATA", False):
        return metadata_manual

    existente = obtener_metadata_existente(conn, titulo)

    if not campos_faltantes(metadata_manual, existente):
        return metadata_manual

    resultado = buscar_metadata(titulo)

    # Pausa breve para respetar el límite de Jikan
    # (recomiendan no pasar de ~3 solicitudes por segundo).
    time.sleep(0.4)

    if not resultado:
        return metadata_manual

    metadata_final = dict(metadata_manual)

    for campo in CAMPOS_FILTRABLES:

        if not metadata_final.get(campo) and resultado.get(campo):
            metadata_final[campo] = resultado[campo]

    if not metadata_final.get("descripcion") and resultado.get("descripcion"):
        metadata_final["descripcion"] = resultado["descripcion"]

    return metadata_final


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

        metadata = completar_metadata_automatica(
            conn, titulo, metadata
        )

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

        VALUES(%s,%s,%s,%s,%s,%s,%s,%s)

        ON DUPLICATE KEY UPDATE
            carpeta = VALUES(carpeta),
            poster = VALUES(poster),
            descripcion = COALESCE(VALUES(descripcion), descripcion),
            anio = COALESCE(VALUES(anio), anio),
            temporada = COALESCE(VALUES(temporada), temporada),
            genero = COALESCE(VALUES(genero), genero),
            estado = COALESCE(VALUES(estado), estado)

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

        WHERE titulo = %s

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
            INSERT IGNORE INTO archivos
            (
                contenido_id,
                nombre,
                ruta,
                extension,
                tamano
            )

            VALUES(%s,%s,%s,%s,%s)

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