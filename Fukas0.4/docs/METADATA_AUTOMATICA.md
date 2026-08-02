# Metadata automática (año, temporada, género, estado)

Al escanear `media/` (arrancar la app o visitar `/actualizar`), si a un
contenido le faltan datos, la app busca el título en **Jikan**
(`api.jikan.moe`), la API pública y gratuita de MyAnimeList. No necesita
API key.

## Orden de prioridad (nada se pisa sin querer)

1. **`metadata.json`** dentro de la carpeta de la serie (manual, gana
   siempre).
2. **Lo que ya había en la base de datos** (si lo editaste a mano en
   phpMyAdmin después de migrar a MySQL, por ejemplo).
3. **Jikan**, solo para los campos que sigan vacíos después de 1 y 2.

Esto significa que si ya tienes todo completo (por `metadata.json` o
porque ya se buscó antes), **no se vuelve a llamar a la API** en cada
re-escaneo — ni gasta tiempo ni golpea el límite de peticiones de Jikan.

## Qué trae Jikan

- `anio`: año de emisión.
- `temporada`: la mapeo directo a las 4 estaciones tipo anime que usan
  los filtros del Directorio → `Invierno / Primavera / Verano / Otoño`.
- `genero`: todos los géneros que reporta MyAnimeList, separados por
  coma.
- `estado`: `En emision`, `Finalizado` o `Proximamente`.
- `descripcion`: la sinopsis, solo si no habías puesto una en
  `metadata.json`.

## Cómo activarla/desactivarla

En `config.py`:

```python
AUTO_METADATA = True   # False para desactivarla por completo
```

## Limitaciones importantes (para que no te sorprenda)

- **Busca por título exacto de la carpeta.** Si tu carpeta se llama
  `frieren 2` en vez de `Frieren: Beyond Journey's End`, el match puede
  fallar o traer el anime equivocado. Carpetas con nombres muy libres
  (viste el ejemplo `shuuunnnkashuutoudaikoushaharunomaisss` en tu
  biblioteca) casi seguro no van a encontrar nada — no pasa nada, se
  deja como estaba y puedes completarlo a mano.
- **Solo cubre anime.** Si algún día agregas contenido que no sea
  anime, Jikan no lo va a encontrar (tendrías que usar `metadata.json`
  para eso).
- **Requiere internet** en el servidor al momento de escanear. Si no
  hay conexión, el escaneo sigue funcionando normal, simplemente no
  completa esos campos (no rompe nada).
- Jikan pide no pasar de ~3 peticiones por segundo; por eso el scanner
  espera un poco entre cada búsqueda. Si tienes muchísimas series sin
  metadata la primera vez, el escaneo inicial puede tardar más de lo
  normal — las siguientes veces será instantáneo porque ya no vuelve a
  preguntar.

## Si el match sale mal

Simplemente crea (o corrige) el `metadata.json` de esa carpeta a mano
con el dato correcto (ver README) y vuelve a escanear — como el
`metadata.json` tiene prioridad 1, sobreescribe lo que haya traído
Jikan.
