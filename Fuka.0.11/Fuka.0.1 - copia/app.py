from pathlib import Path
from flask import jsonify
import mimetypes
import re
from services.database import crear_bd, get_connection
from services.scanner import escanear_carpeta
from flask import redirect
from collections import defaultdict
from flask import send_from_directory
from pathlib import Path
from config import MEDIA_FOLDER
from flask import (
    Flask,
    render_template,
    request,
    Response,
    abort
)

import config

app = Flask(__name__)

MEDIA_FOLDER = config.MEDIA_FOLDER


def obtener_videos():
    conn = get_connection()
    
    # Unir ambas tablas para obtener los datos completos
    filas = conn.execute("""
        SELECT 
            c.id,
            c.titulo as nombre,
            c.carpeta,
            c.poster,
            c.descripcion,
            c.tipo,
            a.id as archivo_id,
            a.nombre as archivo_nombre,
            a.ruta,
            a.extension,
            a.tamano
        FROM contenidos c
        LEFT JOIN archivos a ON c.id = a.contenido_id
        ORDER BY c.titulo, a.nombre
    """).fetchall()
    
    conn.close()
    return filas


@app.route("/")
def index():

    return render_template(
        "index.html",
        videos=obtener_videos()
    )

@app.route("/actualizar")
def actualizar():

    escanear_carpeta(MEDIA_FOLDER)

    return redirect("/")

@app.route("/api/biblioteca")
def api_biblioteca():
    """
    Devuelve la biblioteca completa como una lista plana,
    con el conteo de episodios y los campos usados por los
    filtros del Directorio (anio, temporada, genero, estado).
    """

    conn = get_connection()

    filas = conn.execute("""
        SELECT
            c.id,
            c.titulo,
            c.carpeta,
            c.poster,
            c.descripcion,
            c.tipo,
            c.anio,
            c.temporada,
            c.genero,
            c.estado,
            COUNT(a.id) as num_episodios
        FROM contenidos c
        LEFT JOIN archivos a ON c.id = a.contenido_id
        GROUP BY c.id
        ORDER BY c.titulo
    """).fetchall()

    conn.close()

    return jsonify([dict(fila) for fila in filas])


@app.route("/api/buscar")
def api_buscar():
    """
    Búsqueda simple por título o género. Se usa desde la
    barra de búsqueda de la barra superior.
    """

    texto = request.args.get("q", "").strip()

    conn = get_connection()

    if texto:
        filas = conn.execute("""
            SELECT
                c.id,
                c.titulo,
                c.poster,
                c.descripcion,
                c.tipo,
                c.anio,
                c.temporada,
                c.genero,
                c.estado,
                COUNT(a.id) as num_episodios
            FROM contenidos c
            LEFT JOIN archivos a ON c.id = a.contenido_id
            WHERE c.titulo LIKE ? OR c.genero LIKE ?
            GROUP BY c.id
            ORDER BY c.titulo
        """, (f"%{texto}%", f"%{texto}%")).fetchall()
    else:
        filas = []

    conn.close()

    return jsonify([dict(fila) for fila in filas])

@app.route("/api/contenido/<int:id>")
def api_contenido(id):
    conn = get_connection()
    
    # Obtener el contenido
    contenido = conn.execute("""
        SELECT c.*
        FROM contenidos c
        WHERE c.id = ?
    """, (id,)).fetchone()
    
    if not contenido:
        conn.close()
        return jsonify({"error": "Contenido no encontrado"}), 404
    
    # Obtener los archivos asociados
    archivos = conn.execute("""
        SELECT *
        FROM archivos
        WHERE contenido_id = ?
        ORDER BY nombre
    """, (id,)).fetchall()
    
    conn.close()
    
    # Convertir a diccionario
    resultado = dict(contenido)
    resultado["archivos"] = [dict(archivo) for archivo in archivos]
    
    return jsonify(resultado)

@app.route("/debug/datos")
def debug_datos():
    conn = get_connection()
    
    contenidos = conn.execute("SELECT * FROM contenidos").fetchall()
    archivos = conn.execute("SELECT * FROM archivos").fetchall()
    
    conn.close()
    
    return jsonify({
        "contenidos": [dict(c) for c in contenidos],
        "archivos": [dict(a) for a in archivos]
    })

@app.route("/media/<path:archivo>")
def media(archivo):

    return send_from_directory(
        MEDIA_FOLDER,
        archivo,
        conditional=True
    )

@app.route("/poster/<path:archivo>")
def poster(archivo):

    return send_from_directory(
        MEDIA_FOLDER,
        archivo
    )


@app.route("/video/<path:nombre>")
def video(nombre):

    archivo = MEDIA_FOLDER / nombre

    if not archivo.exists():
        abort(404)

    tamaño = archivo.stat().st_size

    range_header = request.headers.get("Range")

    if not range_header:

        def generar():

            with open(archivo, "rb") as f:

                while True:

                    datos = f.read(1024 * 1024)

                    if not datos:
                        break

                    yield datos

        return Response(

            generar(),

            mimetype=mimetypes.guess_type(str(archivo))[0],

            headers={

                "Content-Length": str(tamaño),

                "Accept-Ranges": "bytes"

            }

        )

    coincidencia = re.search(r"bytes=(\d+)-(\d*)", range_header)

    if coincidencia is None:

        abort(416)

    inicio = int(coincidencia.group(1))

    fin = coincidencia.group(2)

    if fin:

        fin = int(fin)

    else:

        fin = tamaño - 1

    longitud = fin - inicio + 1

    def generar():

        with open(archivo, "rb") as f:

            f.seek(inicio)

            restante = longitud

            while restante > 0:

                bloque = f.read(min(1024 * 1024, restante))

                if not bloque:
                    break

                restante -= len(bloque)

                yield bloque

    return Response(

        generar(),

        206,

        mimetype=mimetypes.guess_type(str(archivo))[0],

        headers={

            "Content-Range": f"bytes {inicio}-{fin}/{tamaño}",

            "Accept-Ranges": "bytes",

            "Content-Length": str(longitud)

        }

    )


if __name__ == "__main__":

    crear_bd()

    escanear_carpeta(MEDIA_FOLDER)

    app.run(

        host=config.HOST,

        port=config.PORT,

        debug=config.DEBUG

    )