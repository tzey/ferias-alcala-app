# Ferias Alcalá — datos y despliegue

## Qué es cada cosa

```
data_source/              ← FUENTE DE VERDAD, editable. Todo lo demás se genera desde aquí.
  penas.py                   22 peñas + datos del registro municipal
  venues.py                  58 ubicaciones únicas (direcciones, sin coordenadas)
  activities_p1/p2/p3.py     ~215 actividades únicas, por tramos de fecha
  recurring_series.py        14 patrones recurrentes (pasacalles, hinchables, etc.)
  build_dataset.py           ENSAMBLA todo lo anterior y genera public/data/*
  geocode_venues.py          script LOCAL (no corre en CI) que rellena lat/lng
  geocode_cache.json         resultado de geocode_venues.py — SÍ se commitea

public/                   ← lo que Cloudflare Pages sirve (build output directory)
  index.html                 placeholder — aquí irá la PWA
  data/                      GENERADO por build_dataset.py, no se edita a mano
    dataset_completo.json      todo junto (para cargar de una vez en el cliente)
    activities.json / .csv
    venues.json / .csv
    penas.json / .csv
    informe_calidad.md         huecos y advertencias, se regenera en cada build
```

## La pregunta del millón: ¿edito el CSV, el JSON o el .py?

**El `.py`. Siempre el `.py`.**

Los `.json` y `.csv` dentro de `public/data/` son una **fotografía generada**,
no una fuente editable. Si editas `venues.csv` a mano y luego alguien (o tú
mismo dentro de un mes) ejecuta `build_dataset.py`, tu edición desaparece sin
avisar porque el script no lee esos ficheros de vuelta — solo los escribe.

Usa los CSV solo para **mirar** los datos cómodamente en una hoja de cálculo
(revisar errores, contar cuántas actividades hay por categoría, etc.). Cuando
encuentres algo que corregir, la corrección se hace en el `.py` correspondiente.

## Operativa paso a paso

### Corregir un dato puntual (ej. una hora mal puesta, una peña mal asignada)
1. Abre el fichero que corresponda (`activities_p1.py`, `venues.py`, `penas.py`
   o `recurring_series.py`) y busca la línea. Son literales de Python (diccionarios/listas),
   se editan como texto normal.
2. `cd data_source && python3 build_dataset.py`
3. Revisa `public/data/informe_calidad.md` — si tu cambio rompió una referencia
   (ej. pusiste un `venue_id` que no existe), el script te lo dice ahí y por
   consola. No hace falta que lo revises tú a ojo, ya está validado.
4. `git add -A && git commit -m "corrige hora de X" && git push`

### Rellenar coordenadas GPS
1. Una sola vez, edita `geocode_venues.py` y pon tu email real en `HEADERS`
   (Nominatim lo exige).
2. `pip install requests`
3. `python3 geocode_venues.py` — tarda ~1 min por cada 60 venues (1 req/seg,
   política de uso de Nominatim). Va guardando en `geocode_cache.json` según
   avanza, así que si se corta a mitad no pierdes lo ya hecho: vuelve a
   ejecutarlo y solo pedirá lo que falte.
4. Revisa a mano los que salgan marcados como fallo, o los venues con
   `confianza_direccion: "baja"` en `venues.py` — Nominatim puede acertar el
   distrito pero no el punto exacto en direcciones informales.
5. `python3 build_dataset.py` (fusiona `geocode_cache.json` en el JSON final)
6. Commit de **ambos** ficheros: `geocode_cache.json` (para que Cloudflare
   tenga las coordenadas sin tener que volver a llamar a Nominatim en cada
   build) y los `public/data/*.json` regenerados.

### Investigar redes sociales / datos que faltan de las peñas
Ver `plantilla_datos_pendientes.md`. Es trabajo de investigación manual (no
automatizable): cuando tengas un dato confirmado, edítalo directamente en
`penas.py` (son solo 22 filas, no hace falta pasar por una hoja de cálculo
intermedia) y repite el ciclo build → commit → push.

### Desplegar
En el dashboard de Cloudflare Pages, al conectar el repositorio:
- **Build command**: `python3 data_source/build_dataset.py`
- **Build output directory**: `public`

Con esto, cada `git push` a la rama de producción dispara un build que
regenera `public/data/*` en el momento del despliegue, a partir de los `.py`.
Nunca hace falta acordarse de "regenerar y subir el JSON" a mano — es parte
del pipeline. El build de Cloudflare usa solo librería estándar de Python
(no necesita `requests` ni red), así que no falla por eso.

## Por qué esta separación (y no editar el JSON directamente)

Con una única fuente editable (`data_source/*.py`) y una validación automática
en cada build (`informe_calidad.md`), es imposible que el JSON servido y el
dato "real" diverjan — porque el JSON servido *es* literalmente la salida de
ejecutar el `.py`. Editar el JSON/CSV directamente crearía dos fuentes de
verdad que se pueden desincronizar sin que nadie se dé cuenta hasta que un
usuario vea un dato incorrecto en la app.
