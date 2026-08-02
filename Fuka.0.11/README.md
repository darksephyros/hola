# FukasProject

Servidor de streaming personal (Flask + SQLite) para ver tu colección de
series/películas desde el navegador.

## Cómo correrlo

```bash
cd "Fuka.0.1 - copia"
pip install -r requirements.txt
python app.py
```

Abre `http://localhost:5000`. Para escanear de nuevo la carpeta `media/`
después de añadir contenido, visita `http://localhost:5000/actualizar`.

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
- Se corrigieron varios bugs que ya traía el proyecto: rutas de API
  duplicadas y en conflicto, `modal.js` faltante, y el buscador que
  nunca llegó a conectarse con los datos.

### Metadatos (año, temporada, género, estado)

Estos campos no se detectan automáticamente (no hay forma de saber el
género de una carpeta de video). Puedes definirlos por serie creando un
archivo `metadata.json` dentro de la carpeta correspondiente en `media/`:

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

## Próximos pasos que dejé preparados (no aplicados aún)

- **MySQL + phpMyAdmin**: ver [`docs/MYSQL_PHPMYADMIN.md`](Fuka.0.1%20-%20copia/docs/MYSQL_PHPMYADMIN.md)
  y `docker-compose.yml`. Explica qué tan viable es y los pasos exactos
  para migrar cuando quieras.
- **Acceso remoto + HTTPS**: ver [`docs/ACCESO_REMOTO_HTTPS.md`](Fuka.0.1%20-%20copia/docs/ACCESO_REMOTO_HTTPS.md).
