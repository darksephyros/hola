# Acceder a FukasProject fuera de tu red local, con HTTPS

Ahora mismo Flask corre con `debug=True` y sin certificado, solo pensado
para tu red local. Para exponerlo a internet de forma segura hay dos
caminos razonables. Elige uno según cuánto quieras complicarte.

## Opción A (recomendada para empezar): Cloudflare Tunnel

No necesitas abrir puertos en tu router, ni tener IP pública fija, ni
comprar un dominio (Cloudflare te puede dar uno gratis tipo
`algo.trycloudflare.com`, o usar uno tuyo). Te da HTTPS automático.

1. Instala `cloudflared` (Windows/Linux/Mac, ver
   https://developers.cloudflare.com/cloudflare-one/connections/connect-networks/downloads/).
2. Con tu Flask corriendo en `localhost:5000`, ejecuta:
   ```bash
   cloudflared tunnel --url http://localhost:5000
   ```
3. Te da una URL pública `https://algo-random.trycloudflare.com` que
   redirige a tu Flask local, ya en HTTPS. Perfecta para probar rápido.
4. Para algo permanente (URL fija, tu propio dominio), se crea un túnel
   con cuenta gratuita de Cloudflare y se deja corriendo como servicio.

**Ventaja:** cero configuración de red, cero certificados que renovar.
**Desventaja:** el tráfico pasa por Cloudflare (para uso personal no
suele ser un problema).

## Opción B: Dominio propio + Nginx + Let's Encrypt

Si prefieres tener control total y ya tienes un dominio:

1. Configura **redirección de puertos** en tu router (443 y 80 hacia la
   IP de tu servidor).
2. Pon Flask detrás de un servidor WSGI real (nunca el servidor de
   desarrollo de Flask en producción):
   ```bash
   pip install waitress
   waitress-serve --host=127.0.0.1 --port=5000 app:app
   ```
3. Usa Nginx como proxy inverso y Certbot para el certificado
   automático (gratis, se renueva solo):
   ```bash
   sudo certbot --nginx -d tu-dominio.com
   ```
   Nginx recibe en el puerto 443 (HTTPS) y reenvía internamente a
   `127.0.0.1:5000`.

**Ventaja:** control total, tu propio dominio.
**Desventaja:** necesitas IP fija o un servicio de DNS dinámico, y
mantener el certificado/servidor.

## Antes de exponer nada a internet

- Cambia `DEBUG = True` a `DEBUG = False` en `config.py`. El modo debug
  de Flask permite ejecutar código arbitrario desde el navegador si
  alguien encuentra un error — es un riesgo serio en producción.
- Considera agregar autenticación (usuario/contraseña) antes de tener
  esto accesible desde cualquier parte del mundo, ya que ahora mismo
  cualquiera con la URL puede ver y reproducir tu contenido.
