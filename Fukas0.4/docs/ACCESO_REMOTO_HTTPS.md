# Acceder a FukasProject fuera de tu red local, con HTTPS

Ya tienes un dominio en Cloudflare, así que vamos con la opción del
**túnel nombrado**, corriendo en Docker junto a MySQL/phpMyAdmin (ya
está declarado en `docker-compose.yml`). No necesitas abrir puertos en
tu router ni tener IP fija; Cloudflare te da HTTPS automático.

## 1. Crear el túnel (una sola vez, fuera de Docker)

Necesitas `cloudflared` instalado en tu máquina para este paso único de
configuración (después, quien corre el túnel es el contenedor Docker).

- Descárgalo: https://developers.cloudflare.com/cloudflare-one/connections/connect-networks/downloads/

```bash
# Vincula cloudflared a tu cuenta de Cloudflare (abre el navegador)
cloudflared tunnel login

# Crea el túnel con nombre (elige el nombre que quieras)
cloudflared tunnel create fukasproject
```

Esto genera un `<TUNNEL_ID>.json` (credenciales) en tu carpeta de
usuario (`~/.cloudflared/` en Linux/Mac, `%USERPROFILE%\.cloudflared\`
en Windows), y te muestra el `TUNNEL_ID` en la terminal.

## 2. Configurar el proyecto con esos datos

1. Copia ese `<TUNNEL_ID>.json` a la carpeta `cloudflared/` del
   proyecto (la que ya te dejé creada).
2. Renombra `cloudflared/config.yml.example` a `cloudflared/config.yml`.
3. Edita `cloudflared/config.yml` y reemplaza:
   - `TUNNEL_ID` (dos veces) por tu ID real.
   - `tu-dominio.com` por tu dominio o subdominio real (ej.
     `fukasproject.tudominio.com`).

## 3. Apuntar el DNS al túnel

```bash
cloudflared tunnel route dns fukasproject tu-dominio.com
```

Esto crea automáticamente el registro DNS en Cloudflare — no hay que
tocar nada manualmente en el panel.

## 4. Levantar todo

```bash
# Producción: con Waitress, no con "python app.py" (ver docs/SEGURIDAD.md)
waitress-serve --host=127.0.0.1 --port=5000 wsgi:app

# El túnel (y mysql/phpmyadmin, que ya deberías tener corriendo):
docker compose up -d cloudflared
```

Con eso, `https://tu-dominio.com` ya debería mostrar tu FukasProject,
con HTTPS válido y sin haber tocado el router.

## Antes de dejarlo así, expuesto a internet

Ver el checklist completo en [`docs/SEGURIDAD.md`](SEGURIDAD.md). Lo
mínimo indispensable:

- `AUTH_USER` y `AUTH_PASSWORD` configurados en tu `.env` (si no, el
  sitio queda visible para cualquiera con la URL, sin pedir nada).
- `FLASK_DEBUG=0` en tu `.env` (ya es el valor por defecto).
- El `.gitignore` que agregué ya excluye `.env`, `cloudflared/config.yml`
  y los `.json` de credenciales — no deberían terminar en tu repo de
  GitHub bajo ninguna circunstancia (son las llaves de entrada a tu
  túnel y tu base de datos).

## Verificar que el túnel está vivo

```bash
docker compose logs -f cloudflared
```

Deberías ver líneas tipo `Registered tunnel connection` sin errores.
