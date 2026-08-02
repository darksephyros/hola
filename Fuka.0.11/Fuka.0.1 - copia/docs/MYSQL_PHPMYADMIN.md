# Conectar el proyecto a MySQL + phpMyAdmin

## ¿Es posible?

Sí, pero con una precisión importante: **phpMyAdmin solo administra bases
de datos MySQL/MariaDB, no SQLite.** Ahora mismo `services/database.py`
usa `sqlite3`, así que el primer paso no es "conectar phpMyAdmin", sino
migrar el proyecto de SQLite a MySQL. Una vez ahí, phpMyAdmin funciona
sin problema como panel visual para ver/editar `contenidos` y `archivos`
(por ejemplo, para rellenar a mano el año, género, temporada o estado de
cada serie, algo que la app aún no tiene como formulario propio).

Los **archivos de video en sí NO se guardan dentro de la base de datos**
(eso sería muy ineficiente); lo que se guarda es la ruta al archivo en
disco. Eso no cambia al migrar a MySQL.

## Lo que ya te dejé listo

- `docker-compose.yml`: levanta un contenedor de MySQL 8.4 y otro de
  phpMyAdmin, ya configurados para tu proyecto.
- `docs/schema_mysql.sql`: el mismo esquema de tablas que usa SQLite,
  traducido a sintaxis MySQL. Se ejecuta solo al crear el contenedor.

### Para levantarlo cuando quieras probarlo

```bash
docker compose up -d
```

Luego abre `http://localhost:8081` (usuario `fukas`, contraseña la que
pongas en `docker-compose.yml`) y ya deberías ver las tablas `contenidos`
y `archivos` vacías, listas para usar.

**Importante:** cambia `cambia_esta_clave` y `cambia_esta_clave_tambien`
en `docker-compose.yml` antes de usarlo en un servidor expuesto a
internet.

## Lo que falta para que la app *use* esa base de datos

Este paso no lo apliqué todavía porque cambia el comportamiento del
proyecto (dejaría de depender de SQLite) y quería que lo decidieras tú
primero. Si quieres seguir adelante, los cambios son:

1. **Agregar el driver de MySQL** a `requirements.txt`:
   ```
   PyMySQL==1.1.1
   ```

2. **Adaptar `services/database.py`** para conectarse a MySQL en vez de
   a un archivo `.db`. La lógica es la misma, cambia la conexión:
   ```python
   import pymysql

   def get_connection():
       conn = pymysql.connect(
           host="localhost",
           user="fukas",
           password="cambia_esta_clave_tambien",
           database="fukasproject",
           cursorclass=pymysql.cursors.DictCursor
       )
       return conn
   ```

3. **Cambiar los placeholders de las consultas**: SQLite usa `?` y
   PyMySQL usa `%s`. Es un find & replace en `services/database.py`,
   `services/scanner.py` y `app.py` en cada `cursor.execute(...)`.

4. **Quitar `AUTOINCREMENT`** del `CREATE TABLE` (ya no aplica, MySQL usa
   `AUTO_INCREMENT`, que es justo lo que tiene `schema_mysql.sql`).

Te recomiendo hacer esto en un momento en que puedas probar con calma
(idealmente con una copia de la carpeta del proyecto), porque toca el
corazón de la app. Si quieres, en otro momento te ayudo a aplicarlo
directamente.
