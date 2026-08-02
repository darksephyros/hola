# FukasProject

Servidor de streaming personal (Flask + MySQL) para ver tu colección de
series/películas desde el navegador.

## Cómo correrlo

1. Copia `Fuka.0.1 - copia/.env.example` a `Fuka.0.1 - copia/.env` y
   define tus contraseñas (ver detalle en
   [`docs/MYSQL_PHPMYADMIN.md`](Fuka.0.1%20-%20copia/docs/MYSQL_PHPMYADMIN.md)).
2. Levanta MySQL:
   ```bash
   cd "Fuka.0.1 - copia"
   docker compose up -d mysql
   ```
3. Instala dependencias y corre la app:
   ```bash
   pip install -r requirements.txt
   python app.py
   ```

Abre `http://localhost:5000`. Para escanear de nuevo la carpeta `media/`
después de añadir contenido, visita `http://localhost:5000/actualizar`.

**Para producción** (sitio accesible fuera de tu red local), no uses
`python app.py` — ver [`docs/SEGURIDAD.md`](Fuka.0.1%20-%20copia/docs/SEGURIDAD.md)
y [`docs/ACCESO_REMOTO_HTTPS.md`](Fuka.0.1%20-%20copia/docs/ACCESO_REMOTO_HTTPS.md).

## Novedades de esta actualización

- Renombrado de "MediaServer" a **FukasProject** en toda la interfaz.
- Los nombres de carpeta/título muy largos ahora se truncan con "..."
  en las tarjetas y en la página de detalles (con tooltip mostrando el
  nombre completo al pasar el mouse).
- Nueva sección **Directorio** (antes "Biblioteca") con todas las series
  disponibles y filtros por **Año, Temporada, Género, Estado** y
  **Ordenar por**.
- Se quitaron los enlaces "Series" y "Películas" del menú superior.
- La **barra de búsqueda ahora funciona**: busca por título o género y
  te lleva al Directorio con los resultados filtrados en vivo.
- **Migración completa de SQLite a MySQL**, con phpMyAdmin para
  administrar la base de datos visualmente. Ver
  [`docs/MYSQL_PHPMYADMIN.md`](Fuka.0.1%20-%20copia/docs/MYSQL_PHPMYADMIN.md).
- **Reproductor con controles propios**: botones de adelantar/retroceder
  10s, sin opción de descarga ni de cambiar la velocidad de
  reproducción (detalle y limitaciones honestas en
  [`docs/SEGURIDAD.md`](Fuka.0.1%20-%20copia/docs/SEGURIDAD.md)).
- **Túnel de Cloudflare** listo en `docker-compose.yml`, para acceder
  con tu propio dominio y HTTPS sin abrir puertos. Ver
  [`docs/ACCESO_REMOTO_HTTPS.md`](Fuka.0.1%20-%20copia/docs/ACCESO_REMOTO_HTTPS.md).
- **Medidas de seguridad** para exponerlo a internet (autenticación,
  modo debug desactivado por defecto, corrección de una vulnerabilidad
  de path traversal, cabeceras de seguridad, rate limiting). Todo el
  detalle en [`docs/SEGURIDAD.md`](Fuka.0.1%20-%20copia/docs/SEGURIDAD.md).
- Se corrigieron varios bugs que ya traía el proyecto: rutas de API
  duplicadas y en conflicto, `modal.js` faltante, y el buscador que
  nunca llegó a conectarse con los datos.

## Reproductor de video

Los controles ahora son propios (no los del navegador):

- ⏪ 10 / 10 ⏩ para retroceder/adelantar, también con las flechas del
  teclado.
- Barra de progreso, volumen y pantalla completa.
- **Sin botón de descarga** y **sin opción de velocidad de
  reproducción** en ningún menú.
- Espacio o `k` para reproducir/pausar, `Esc` para cerrar.

Honestidad importante: esto evita la descarga/cambio de velocidad
*casuales*, desde la interfaz normal. No es DRM — alguien con
conocimientos técnicos (devtools del navegador, inspeccionar la
petición de red) siempre podría acceder al archivo directamente. Si
necesitas protección real contra eso, es un problema distinto (streaming
cifrado/DRM), fuera del alcance de estos cambios.

### Metadatos (año, temporada, género, estado)

Hay dos formas, y se pueden combinar:

1. **Automática**: al escanear, la app busca el título en Jikan (API
   pública de MyAnimeList) y completa lo que falte. Ver
   [`docs/METADATA_AUTOMATICA.md`](Fuka.0.1%20-%20copia/docs/METADATA_AUTOMATICA.md)
   para el detalle de cómo funciona y sus límites. Se puede desactivar
   con `AUTO_METADATA=0` en tu `.env`.

2. **Manual**: crea un archivo `metadata.json` dentro de la carpeta de
   la serie en `media/` — esto siempre tiene prioridad sobre lo que
   traiga la búsqueda automática:

```json
{
    "descripcion": "Sinopsis de la serie...",
    "anio": 2024,
    "temporada": "Invierno",
    "genero": "Accion, Fantasia",
    "estado": "En emision"
}
```

Luego visita `/actualizar` para que se apliquen los cambios (también
sirve para actualizar metadata de series ya escaneadas antes).

## Documentación

- [`docs/MYSQL_PHPMYADMIN.md`](Fuka.0.1%20-%20copia/docs/MYSQL_PHPMYADMIN.md) — base de datos, agregar/eliminar contenido
- [`docs/SEGURIDAD.md`](Fuka.0.1%20-%20copia/docs/SEGURIDAD.md) — checklist antes de exponer el sitio
- [`docs/ACCESO_REMOTO_HTTPS.md`](Fuka.0.1%20-%20copia/docs/ACCESO_REMOTO_HTTPS.md) — túnel de Cloudflare + HTTPS
- [`docs/METADATA_AUTOMATICA.md`](Fuka.0.1%20-%20copia/docs/METADATA_AUTOMATICA.md) — búsqueda automática de metadata
