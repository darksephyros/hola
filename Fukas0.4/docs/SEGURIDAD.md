# Seguridad — qué se implementó y qué te falta hacer

## Lo que ya está en el código (no tienes que hacer nada más)

- **`DEBUG = False` por defecto.** Antes estaba fijo en `True` en el
  código. Ahora se lee de `.env` (`FLASK_DEBUG`) y por defecto es
  `False`. El modo debug de Flask permite ejecutar código arbitrario
  desde el navegador si ocurre un error — nunca debe estar activo si
  el sitio es accesible desde fuera de tu red.
- **`/debug/datos` bloqueado en producción.** Este endpoint exponía
  toda tu base de datos (títulos, rutas de archivos, todo) sin pedir
  nada. Ahora solo responde si `DEBUG=True`; en cualquier otro caso da
  404, como si no existiera.
- **Path traversal corregido en `/video/<ruta>`.** Antes se podía pedir
  algo como `/video/../../../../etc/passwd` y el servidor lo hubiera
  servido tal cual — cualquier archivo legible del sistema. Ahora se
  valida que la ruta resuelta siga dentro de `media/`; si no, da 404.
- **Contraseñas fuera del código.** Todo (contraseña de MySQL,
  usuario/contraseña del sitio, credenciales del túnel) vive en `.env`
  o en `cloudflared/*.json`, ambos excluidos del repo por
  `.gitignore`. Antes las contraseñas de ejemplo estaban escritas
  directo en `docker-compose.yml`.
- **MySQL y phpMyAdmin solo en `127.0.0.1`.** En `docker-compose.yml`
  los puertos 3306 y 8081 están mapeados a `127.0.0.1:puerto`, no a
  `0.0.0.0:puerto` — así, aunque tu servidor tenga IP pública o el
  túnel esté activo, nadie de internet puede llegar directo a la base
  de datos o a phpMyAdmin. Solo procesos del propio servidor (como tu
  Flask) pueden conectarse.
- **Rate limiting global** (Flask-Limiter): 200 peticiones por minuto
  por IP por defecto, para amortiguar abuso automatizado o fuerza
  bruta contra la autenticación.
- **Cabeceras de seguridad** en cada respuesta: `X-Content-Type-Options:
  nosniff`, `X-Frame-Options: DENY`, `Referrer-Policy:
  no-referrer-when-downgrade`.

## Lo que tienes que activar tú (son 2 minutos)

### 1. Autenticación del sitio

Sin esto, **cualquiera con tu URL puede ver y reproducir todo tu
contenido**, sin login. Para activarla, en tu `.env`:

```
AUTH_USER=el_usuario_que_quieras
AUTH_PASSWORD=una_clave_fuerte
```

Con eso, todo el sitio (no solo el login) pide usuario/contraseña vía
HTTP Basic Auth antes de mostrar nada. Si dejas ambas vacías, el sitio
sigue funcionando sin pedir nada (útil mientras es solo local).

### 2. Revisa que `FLASK_DEBUG` esté en `0`

Ya es el valor por defecto, pero si en algún momento lo pusiste en `1`
para desarrollar, recuerda volver a ponerlo en `0` (o quitarlo del
`.env`) antes de exponer el sitio.

### 3. No corras el servidor de desarrollo de Flask en producción

`python app.py` usa el servidor de desarrollo de Flask, que no está
pensado para tráfico real de internet (sin límite de conexiones
concurrentes, entre otras cosas). Para producción, usa Waitress (ya
incluido en `requirements.txt`):

```bash
waitress-serve --host=127.0.0.1 --port=5000 wsgi:app
```

Y deja que Cloudflare Tunnel (ver `docs/ACCESO_REMOTO_HTTPS.md`) sea
lo único expuesto hacia afuera, apuntando a ese `127.0.0.1:5000`.

## Checklist rápido antes de compartir la URL con el mundo

- [ ] `.env` tiene `AUTH_USER` y `AUTH_PASSWORD` configurados
- [ ] `FLASK_DEBUG=0` (o ausente) en `.env`
- [ ] Corriendo con Waitress, no con `python app.py`
- [ ] `.env`, `cloudflared/config.yml` y `cloudflared/*.json` NO están
      en tu repo de GitHub (verifica con `git status`)
- [ ] Cambiaste las contraseñas de ejemplo (`cambia_esta_clave...`) en
      tu `.env` por unas reales

## Lo que NO cubre esto (para que lo sepas, no porque tengas que hacerlo ya)

- **HTTPS**: lo da Cloudflare Tunnel automáticamente (ver
  `docs/ACCESO_REMOTO_HTTPS.md`), no es algo que el código de Flask
  resuelva por sí mismo.
- **Backups de la base de datos**: migrar a MySQL no te da backups
  automáticos. Si te importa no perder tu catálogo, considera un
  `mysqldump` periódico (`docker exec fukasproject_mysql mysqldump -u
  fukas -p fukasproject > backup.sql`).
- **Múltiples usuarios con permisos distintos**: la autenticación que
  agregué es un solo usuario/contraseña para todo el sitio (como una
  "llave de casa"), no un sistema de cuentas. Si más adelante quieres
  varios usuarios con roles distintos, es un cambio más grande.
