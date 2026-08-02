from pathlib import Path

BASE_DIR = Path(__file__).parent

MEDIA_FOLDER = BASE_DIR / "media"

HOST = "0.0.0.0"

PORT = 5000

# IMPORTANTE: pon esto en False antes de exponer el sitio fuera de tu
# red local (ver docs/ACCESO_REMOTO_HTTPS.md). El modo debug permite
# ejecutar código arbitrario desde el navegador si ocurre un error.
DEBUG = True