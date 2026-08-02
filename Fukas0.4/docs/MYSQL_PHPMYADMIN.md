# MySQL + phpMyAdmin

El proyecto ya usa MySQL (antes usaba SQLite). `services/database.py`
se conecta con PyMySQL usando los datos de tu archivo `.env`.

## Puesta en marcha

1. Copia `.env.example` a `.env` y define tus contraseñas:
   ```
   DB_HOST=127.0.0.1
   DB_PORT=3306
   DB_NAME=fukasproject
   DB_USER=fukas
   DB_PASSWORD=tu_clave_aqui
   DB_ROOT_PASSWORD=otra_clave_para_root
   ```
2. Levanta MySQL + phpMyAdmin:
   ```bash
   docker compose up -d mysql phpmyadmin
   ```
3. Instala las dependencias nuevas (`PyMySQL`, `python-dotenv`, etc.):
   ```bash
   pip install -r requirements.txt
   ```
4. Corre la app normalmente:
   ```bash
   python app.py
   ```
   Al arrancar, `crear_bd()` crea las tablas `contenidos` y `archivos`
   en MySQL si no existen (y agrega columnas nuevas a bases ya creadas
   con una versión anterior, vía `ALTER TABLE`).

phpMyAdmin queda en `http://127.0.0.1:8081` — **solo accesible desde el
propio servidor** (así lo dejé configurado en `docker-compose.yml`,
por seguridad). Para administrarlo remotamente, conéctate por SSH con
[reenvío de puerto](https://www.ssh.com/academy/ssh/tunneling-example)
(`ssh -L 8081:localhost:8081 usuario@tu-servidor`) en vez de exponerlo
directo a internet.

## Agregar y eliminar contenido

Una aclaración importante: **phpMyAdmin solo edita la base de datos,
no toca archivos en disco.** El video en sí siempre vive en tu carpeta
`media/`, la base de datos solo guarda la ruta hacia él.

### Agregar contenido nuevo

**Forma normal (recomendada):**
1. Copia la carpeta de la serie con sus videos dentro de `media/`.
2. Visita `http://tu-servidor:5000/actualizar` (o reinicia la app). El
   `scanner.py` detecta la carpeta nueva y crea las filas en
   `contenidos` y `archivos` automáticamente — no necesitas tocar
   phpMyAdmin para nada.

**Forma manual en phpMyAdmin (avanzada, solo si sabes lo que haces):**
1. Abre la tabla `contenidos` → pestaña "Insertar" → llena `titulo`,
   `carpeta`, `poster`, `descripcion`, `anio`, `temporada`, `genero`,
   `estado`.
2. Copia el `id` que te generó esa fila.
3. Abre la tabla `archivos` → "Insertar" → `contenido_id` = ese `id`,
   `nombre` = nombre exacto del archivo, y **`ruta` tiene que ser
   exactamente** `/media/<carpeta>/<archivo>` (el mismo formato que usa
   `scanner.py`), o el reproductor te va a dar 404 al intentar verlo.

### Eliminar contenido

1. En phpMyAdmin, abre la tabla `contenidos`, busca la fila y dale
   "Eliminar" (o `DELETE FROM contenidos WHERE id = X;` en la pestaña
   SQL).
2. La tabla `archivos` tiene `ON DELETE CASCADE` hacia `contenidos`,
   así que sus filas se borran solas — no hace falta borrarlas a mano.
3. **Esto solo lo saca del catálogo**, el video sigue en tu disco en
   `media/`. Si no borras también la carpeta física, la próxima vez que
   visites `/actualizar` el scanner la va a volver a encontrar y a
   re-agregar. Para un borrado permanente: borra la fila en phpMyAdmin
   **y** la carpeta en `media/`.

## Qué cambió técnicamente (por si te interesa)

- `services/database.py`: conexión con `pymysql`, ya no `sqlite3`.
  Ahora expone `query_all()`, `query_one()` y `execute()` como
  helpers, y `crear_bd()` usa sintaxis MySQL (`AUTO_INCREMENT`,
  `ENGINE=InnoDB`, etc.).
- `services/scanner.py`: el UPSERT usa
  `INSERT ... ON DUPLICATE KEY UPDATE` (equivalente MySQL de lo que
  antes era `ON CONFLICT` en SQLite), y los placeholders pasaron de
  `?` a `%s`.
- `app.py`: todas las consultas usan los helpers nuevos y `%s` en vez
  de `?`.
- `docker-compose.yml`: el servicio `mysql` inicializa el esquema
  automáticamente con `docs/schema_mysql.sql` la primera vez que se
  crea el volumen (por si prefieres no depender de que la app cree las
  tablas).
