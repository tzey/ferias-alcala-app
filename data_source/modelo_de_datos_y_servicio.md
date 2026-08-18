# Modelo de datos y cómo servirlo en la web app

## 0. Corrección respecto a la spec anterior

En `spec_app_ferias_alcala.md` recomendé Cloud SQL + PostGIS para las consultas
espaciales. Con el dato que me das ahora — **no es dinámico, no se modifica en
producción, solo hay correcciones puntuales** — esa recomendación queda
sobredimensionada. Con ~330 actividades y 58 ubicaciones, la base de datos
completa cabe en un JSON de ~250 KB. Eso cambia la arquitectura de raíz:

**No necesitas backend ni base de datos para servir esto.** Con este volumen,
"cerca de mí" se calcula perfectamente bien en el propio navegador (fórmula de
Haversine sobre un array de 330 objetos ya cargado en memoria) sin tocar un
servidor. Un smartphone de gama media hace ese cálculo en milisegundos.

## 1. Qué se entrega en esta conversación

| Archivo | Contenido | Filas |
|---|---|---|
| `penas.json` / `.csv` | Las 22 peñas, cruzadas con el registro municipal | 22 |
| `venues.json` / `.csv` | Ubicaciones únicas deduplicadas, con dirección lista para geocodificar | 58 |
| `activities.json` / `.csv` | Todas las actividades (únicas + series expandidas) | 330 |
| `dataset_completo.json` | Todo lo anterior en un único archivo, con metadatos | — |
| `informe_calidad.md` | Huecos y advertencias generadas automáticamente en cada build | — |
| `plantilla_datos_pendientes.md` | Qué falta, dónde buscarlo, con qué prioridad | — |

## 2. Esquema de `activities.json` (campo por campo)

```
id                  string   único, generado (fecha + slug del título + índice)
fecha               string   ISO 8601 (YYYY-MM-DD)
fecha_fin           string?  solo si es un rango (exposiciones, etc.)
hora_texto          string   tal como aparece en el programa (sin normalizar del todo
                              a propósito — normalizar mal "19:00 y 21:00" es peor
                              que dejarlo en texto y parsearlo en el cliente)
titulo              string
categoria           enum     infantil | musica | teatro | danza | deporte |
                              gastronomia_solidario | taurino | tradicion |
                              fiesta_nocturna | institucional | religioso | visita_guiada
organizador_tipo    enum     ayuntamiento | pena | club_asociacion | compania_artistica | sin_especificar
organizador_nombre  string?  si es una peña, referencia a penas.json por id (o varios, separados por coma)
descripcion         string
precio_tipo         enum     gratis | donativo | pago | no_especificado
precio_monto        number?
edad                string?  texto libre (no forzado a min/max estructurado, hay demasiada variedad de formato)
aforo               string?
inscripcion         string?  texto libre con el método (puede incluir tel/email/web)
venta_entradas      string?  plataforma o taquilla
venue_id            string?  referencia a venues.json
venue_texto         string?  cuando no hay venue_id (dirección informal o recorrido)
tags                array    benefico | deporte_inclusivo | solo_peñistas | ...
notas               string?  advertencias de calidad de dato específicas de esa fila
fuente              string   "unica" o "serie:<id_de_la_serie>" — trazabilidad
```

**Por qué `hora_texto` en vez de `hora_inicio`/`hora_fin` estructuradas**: el
programa mezcla horas únicas, rangos, pases múltiples y horas de inscripción
distintas de la de inicio en la misma celda. Forzar esto a un formato rígido en
el momento de extracción introduce más errores de los que resuelve. La
normalización a `HH:MM` se hace mejor con una función de parseo en el cliente
(o en un paso de build posterior) que se pueda corregir centralizadamente si
falla, en vez de en 330 transcripciones manuales.

## 3. Cómo servir esto en la PWA (sin backend)

```
build time (una vez, o cuando haya correcciones)
  dataset_completo.json  ──►  se sube tal cual a un CDN/hosting estático
                               (Firebase Hosting, Cloud Storage + CDN, GitHub Pages,
                               Netlify — cualquiera vale, es un fichero estático)

runtime (cada visita)
  navegador descarga dataset_completo.json UNA vez (~250 KB, cachea con
  Service Worker) ──► todo el filtrado, orden por distancia, filtro por fecha/
  categoría/precio ocurre en JavaScript, en el cliente, sin ida y vuelta al servidor
```

**Ventajas concretas de este enfoque frente a lo que propuse antes**:
- Coste de hosting: prácticamente cero (es un fichero estático servido por CDN).
- No hay superficie de ataque de backend que mantener.
- Funciona offline después de la primera carga (Service Worker cachea el JSON).
- Desplegar una corrección = subir un JSON nuevo, no un despliegue de backend.

**Cuándo dejaría de valer este enfoque** (para que sepas el límite, no por
proponerlo ahora): si algún día quieres que el programa cambie en directo varias
veces al día sin republicar el sitio, o pasas de unos pocos miles de actividades,
ahí sí empezaría a justificarse una API. Con 330 filas y actualizaciones
puntuales, sería resolver un problema que no tienes.

## 4. Flujo de corrección de datos (dado que "solo se corrige, no se reescribe")

1. Editar el `.py` correspondiente (`activities_p1/p2/p3.py`, `venues.py`,
   `penas.py`, `recurring_series.py`) — son la fuente de verdad editable, no el
   JSON final.
2. Ejecutar `build_dataset.py` — regenera JSON/CSV y el informe de calidad,
   validando automáticamente que no se rompan referencias (`venue_id`, peñas).
3. Subir los archivos de `outputs/` al hosting estático.

Esto te da control de versiones real (los `.py` son texto, van bien en git) y
una validación automática que ya ha cazado dos errores reales míos durante esta
misma conversación — consérvala, es barata y ya ha demostrado que funciona.
