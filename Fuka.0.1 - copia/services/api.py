from flask import Blueprint, jsonify
from services.database import get_connection

api = Blueprint("api", __name__)


@api.route("/api/biblioteca")
def biblioteca():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            id,
            titulo,
            poster,
            descripcion,
            tipo
        FROM contenidos
        ORDER BY titulo
    """)

    contenidos = [dict(row) for row in cursor.fetchall()]

    conn.close()

    return jsonify(contenidos)


@api.route("/api/contenido/<int:contenido_id>")
def obtener_contenido(contenido_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM contenidos
        WHERE id = ?
    """, (contenido_id,))

    contenido = cursor.fetchone()

    if contenido is None:
        conn.close()
        return jsonify({"error": "Contenido no encontrado"}), 404

    cursor.execute("""
        SELECT
            id,
            nombre,
            ruta,
            extension,
            tamano
        FROM archivos
        WHERE contenido_id = ?
        ORDER BY nombre
    """, (contenido_id,))

    archivos = [dict(row) for row in cursor.fetchall()]

    conn.close()

    respuesta = dict(contenido)
    respuesta["archivos"] = archivos

    return jsonify(respuesta)