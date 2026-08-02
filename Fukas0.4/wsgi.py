"""
Punto de entrada para producción.

NUNCA uses el servidor de desarrollo de Flask (`python app.py`) si el
sitio es accesible fuera de tu red local — no está pensado para eso
(sin límite de conexiones concurrentes, sin protección extra).

Uso:
    pip install -r requirements.txt
    waitress-serve --host=127.0.0.1 --port=5000 wsgi:app

Después pon Nginx/Cloudflare Tunnel apuntando a ese 127.0.0.1:5000.
"""

from app import app, crear_bd, escanear_carpeta, MEDIA_FOLDER

# Se asegura de que la base de datos y el escaneo inicial ya
# estén listos antes de que Waitress empiece a aceptar tráfico.
crear_bd()
escanear_carpeta(MEDIA_FOLDER)
