import pymysql
import pymysql.cursors

import config


def get_connection():
    """
    Abre una conexión a MySQL usando los datos de config.py
    (que a su vez vienen de tu archivo .env). Cada fila se
    devuelve como diccionario (DictCursor), igual que se
    comportaba antes sqlite3.Row.
    """

    return pymysql.connect(
        host=config.DB_HOST,
        port=config.DB_PORT,
        user=config.DB_USER,
        password=config.DB_PASSWORD,
        database=config.DB_NAME,
        charset="utf8mb4",
        cursorclass=pymysql.cursors.DictCursor,
        autocommit=False,
    )


def query_all(conn, sql, params=()):
    """Ejecuta un SELECT y devuelve todas las filas (lista de dicts)."""

    with conn.cursor() as cursor:

        cursor.execute(sql, params)

        return cursor.fetchall()


def query_one(conn, sql, params=()):
    """Ejecuta un SELECT y devuelve una sola fila (dict) o None."""

    with conn.cursor() as cursor:

        cursor.execute(sql, params)

        return cursor.fetchone()


def execute(conn, sql, params=()):
    """
    Ejecuta un INSERT/UPDATE/DELETE. No hace commit por sí
    mismo (el llamador decide cuándo confirmar), devuelve el
    id autogenerado si aplica.
    """

    with conn.cursor() as cursor:

        cursor.execute(sql, params)

        return cursor.lastrowid


def crear_bd():

    conn = get_connection()

    with conn.cursor() as cursor:

        # Tabla de series/películas/contenidos

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS contenidos(

            id INT AUTO_INCREMENT PRIMARY KEY,

            titulo VARCHAR(255) NOT NULL UNIQUE,

            carpeta VARCHAR(500) NOT NULL,

            poster VARCHAR(500),

            descripcion TEXT,

            tipo VARCHAR(50) DEFAULT 'serie'

        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
        """)


        # Tabla de archivos asociados

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS archivos(

            id INT AUTO_INCREMENT PRIMARY KEY,

            contenido_id INT NOT NULL,

            nombre VARCHAR(255) NOT NULL,

            ruta VARCHAR(500) NOT NULL UNIQUE,

            extension VARCHAR(20),

            tamano BIGINT DEFAULT 0,

            FOREIGN KEY(contenido_id)
            REFERENCES contenidos(id)
            ON DELETE CASCADE

        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
        """)


    migrar_columnas(conn)

    conn.commit()

    conn.close()


# Columnas nuevas usadas por los filtros del Directorio.
# Se agregan con ALTER TABLE de forma segura (solo si faltan),
# para no romper bases de datos ya existentes.
COLUMNAS_NUEVAS = {
    "anio": "INT",
    "temporada": "VARCHAR(100)",
    "genero": "VARCHAR(255)",
    "estado": "VARCHAR(50) DEFAULT 'Desconocido'"
}


def migrar_columnas(conn):

    with conn.cursor() as cursor:

        cursor.execute(
            """
            SELECT COLUMN_NAME
            FROM INFORMATION_SCHEMA.COLUMNS
            WHERE TABLE_SCHEMA = %s
              AND TABLE_NAME = 'contenidos'
            """,
            (config.DB_NAME,)
        )

        columnas_actuales = {
            fila["COLUMN_NAME"]
            for fila in cursor.fetchall()
        }

    for columna, tipo in COLUMNAS_NUEVAS.items():

        if columna not in columnas_actuales:

            with conn.cursor() as cursor:

                cursor.execute(
                    f"ALTER TABLE contenidos ADD COLUMN {columna} {tipo}"
                )


def obtener_metadata_existente(conn, titulo):
    """
    Devuelve un dict {anio, temporada, genero, estado} del
    contenido ya guardado con ese título, o None si todavía
    no existe en la base de datos.

    Se usa para no volver a llamar a la API externa de metadata
    en cada escaneo si el contenido ya tiene los datos completos
    (por metadata.json, por la API, o porque se editaron a mano
    en phpMyAdmin).
    """

    return query_one(
        conn,
        """
        SELECT anio, temporada, genero, estado
        FROM contenidos
        WHERE titulo = %s
        """,
        (titulo,)
    )
