import sqlite3


DB_PATH = "database/media.db"



def get_connection():

    conn = sqlite3.connect(DB_PATH)

    conn.row_factory = sqlite3.Row

    return conn



def crear_bd():

    conn = get_connection()



    # Tabla de series/películas/contenidos

    conn.execute("""
    CREATE TABLE IF NOT EXISTS contenidos(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        titulo TEXT NOT NULL UNIQUE,

        carpeta TEXT NOT NULL,

        poster TEXT,

        descripcion TEXT DEFAULT '',

        tipo TEXT DEFAULT 'serie'

    )
    """)



    # Tabla de archivos asociados

    conn.execute("""
    CREATE TABLE IF NOT EXISTS archivos(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        contenido_id INTEGER NOT NULL,

        nombre TEXT NOT NULL,

        ruta TEXT NOT NULL UNIQUE,

        extension TEXT,

        tamano INTEGER DEFAULT 0,

        FOREIGN KEY(contenido_id)
        REFERENCES contenidos(id)

    )
    """)


    migrar_columnas(conn)


    conn.commit()

    conn.close()


# Columnas nuevas usadas por los filtros del Directorio.
# Se agregan con ALTER TABLE de forma segura (solo si faltan),
# para no romper bases de datos ya existentes.
COLUMNAS_NUEVAS = {
    "anio": "INTEGER",
    "temporada": "TEXT",
    "genero": "TEXT",
    "estado": "TEXT DEFAULT 'Desconocido'"
}


def migrar_columnas(conn):

    columnas_actuales = {
        fila["name"]
        for fila in conn.execute(
            "PRAGMA table_info(contenidos)"
        ).fetchall()
    }

    for columna, tipo in COLUMNAS_NUEVAS.items():

        if columna not in columnas_actuales:

            conn.execute(
                f"ALTER TABLE contenidos ADD COLUMN {columna} {tipo}"
            )