import os
from pathlib import Path
from dotenv import load_dotenv


BASE_DIR = Path(__file__).parent

# Carga las variables definidas en ".env" (si existe). Si no existe
# (por ejemplo, en un checkout limpio del repo sin configurar), cada
# variable simplemente usa el valor por defecto de abajo.
load_dotenv(BASE_DIR / ".env")


MEDIA_FOLDER = BASE_DIR / "media"

HOST = "0.0.0.0"

PORT = int(os.getenv("PORT", "5000"))

# IMPORTANTE: por defecto está en False. Solo actívalo (FLASK_DEBUG=1
# en tu .env) mientras desarrollas en tu propia red local. El modo
# debug de Flask permite ejecutar código arbitrario desde el navegador
# si ocurre un error — nunca debe estar activo si el sitio es
# accesible desde fuera de tu red (ver docs/SEGURIDAD.md).
DEBUG = os.getenv("FLASK_DEBUG", "0") == "1"


# ---- Base de datos MySQL ----
# Los valores por defecto coinciden con docker-compose.yml, para que
# "funcione solo" si usas ese docker-compose sin tocar nada más.
DB_HOST = os.getenv("DB_HOST", "127.0.0.1")
DB_PORT = int(os.getenv("DB_PORT", "3306"))
DB_NAME = os.getenv("DB_NAME", "fukasproject")
DB_USER = os.getenv("DB_USER", "fukas")
DB_PASSWORD = os.getenv("DB_PASSWORD", "cambia_esta_clave_tambien")


# ---- Autenticación del sitio ----
# Si ambas quedan vacías, el sitio NO pide contraseña (igual que
# antes). Rellena AUTH_USER y AUTH_PASSWORD en tu .env antes de
# exponer el sitio fuera de tu red local. Ver docs/SEGURIDAD.md
AUTH_USER = os.getenv("AUTH_USER", "")
AUTH_PASSWORD = os.getenv("AUTH_PASSWORD", "")

AUTH_HABILITADA = bool(AUTH_USER and AUTH_PASSWORD)


# Si está en True, al escanear la carpeta media/ se intenta
# completar año/temporada/género/estado buscando el título en
# Jikan (API pública de MyAnimeList), solo para los contenidos
# que todavía no tengan esos datos. Requiere internet en el
# servidor. Ver docs/METADATA_AUTOMATICA.md
AUTO_METADATA = os.getenv("AUTO_METADATA", "1") == "1"
