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



    conn.commit()

    conn.close()