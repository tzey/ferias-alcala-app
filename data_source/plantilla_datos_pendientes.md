# Plantilla de datos pendientes — qué falta y cómo conseguirlo

Esto es lo que pediste como "plantilla de datos a buscar": para cada tipo de hueco,
qué falta exactamente, dónde buscarlo primero, y qué hacer si esa fuente falla.

---

## 1. Coordenadas GPS (lat/lng) de cada venue

**Qué falta**: `lat`/`lng` en los 58 registros de `venues.json` (todos están a `null`).

**Por qué no se ha rellenado por búsqueda manual**: la búsqueda web devuelve
direcciones y descripciones, no pares de coordenadas fiables de forma sistemática.
Intentarlo dirección a dirección a mano es lento y poco fiable — es un trabajo para
una API de geocodificación, no para una búsqueda genérica.

**Cómo completarlo (en orden de preferencia)**:
1. Pasar el campo `direccion_geocodificable` de cada venue por la **Google
   Geocoding API** (o Nominatim/OSM si prefieres coste cero) en un script batch.
   Es literalmente una llamada por fila — trivial de automatizar.
2. Para los venues con `confianza_direccion: "baja"` (plazas de barrio sin número,
   parques pequeños), verificar el resultado a mano en un mapa antes de confiar en él:
   el geocoder puede devolver el centroide del distrito entero si la dirección es
   demasiado vaga.
3. Para `recinto_ferial` (zona genérica): no geocodificar como punto. Dibujar un
   polígono aproximado sobre el mapa (a mano, una vez) y usarlo para "está dentro
   del recinto" en vez de "está a X metros de un punto".
4. Para `ruta_gigantes_diaria`: geocodificar cada calle de cada recorrido (ya están
   en `activities.json`, campo `venue_texto` cuando lleva "Recorrido:") y unir los
   puntos en una polilínea por fecha.

---

## 2. Redes sociales de las peñas (Instagram / Facebook / web)

**Qué hay ya, sin necesidad de buscar nada más**:

| Peña | Dato confirmado | Fuente |
|---|---|---|
| Los Reincidentes | Instagram @reincidentesadh, web reincidentesadh.com | Mencionado directamente en el programa |
| El Golpe | Instagram @esegolpealcala | Mencionado directamente en el programa (usado como canal de avisos) |
| Los Doblones | Web losdoblonesdealcala.com | Mencionada en el programa |

**Qué falta**: Instagram/Facebook de las 19 peñas restantes. **El Registro de
Asociaciones municipal NO incluye redes sociales** (solo teléfono, email y
dirección fiscal) — no sigas buscando ahí.

**Cómo completarlo**:
1. **Primera opción, más eficiente**: escribir a la Coordinadora de Peñas
   Festivas de Alcalá de Henares — `coordinadorapennasalcala@gmail.com` — y pedir
   el listado de redes sociales oficiales de las 22 peñas de una vez. Es la entidad
   paraguas, tiene incentivo para que su directorio esté completo y es una sola
   gestión en vez de 19 búsquedas dispersas.
2. Si no responden, buscar cada Instagram individualmente **usando el email o
   teléfono del registro como término de búsqueda** (ej. buscar el email
   `los.grillaos@gmail.com` junto con "instagram"), no solo el nombre de la
   peña — los nombres son genéricos ("Los Vikingos", "El Nido") y dan muchos
   falsos positivos si buscas solo el nombre.
3. Verificar cada cuenta encontrada contra un dato ya confirmado (el email o
   teléfono del registro debería coincidir con el que la cuenta de Instagram
   muestre en su biografía) antes de darla por buena.

---

## 3. Las dos peñas sin match en el registro municipal: El Nido y El Encierro

**Qué falta**: nombre oficial de registro, teléfono, email, dirección.

**Cómo completarlo**:
1. Mismo contacto que el punto 2: `coordinadorapennasalcala@gmail.com`.
2. Alternativa: en el programa, "El Cazo" organiza "Atrapa al Bufón" cerca de
   donde actúa "El Nido" varios días — las peñas suelen conocerse entre sí;
   si tienes contacto con cualquier otra peña, puedes preguntar directamente.
3. Puede que estén registradas con un nombre distinto al usado en el programa
   (como pasó con "Puerta Alcalá" → sin "de", o "El Quijote" → "Peña Complutense
   El Quijote" en el registro). Antes de asumir que no existen, revisar
   `registro-asociaciones.csv` buscando por palabras sueltas ("nido", "encierro")
   en vez de por el nombre completo.

---

## 4. Plano del Recinto Ferial (para geolocalizar carpas de peña individualmente)

**Qué falta**: posición de cada una de las ~20 carpas de peña dentro del recinto
"Isla del Colegio". Afecta al 25 % de las actividades del dataset.

**Cómo completarlo**:
1. Preguntar directamente a la Concejalía de Fiestas y Tradiciones Populares si
   existe un plano de adjudicación de casetas (tiene que existir internamente,
   porque son ellos quienes asignan el espacio a cada peña cada año).
2. Si no lo facilitan, la alternativa es ir físicamente el primer día del recinto
   abierto y anotar la posición aproximada de cada carpa con el móvil — trabajo
   manual de una tarde, pero solo hay que hacerlo una vez por año (o incluso
   reutilizable si las posiciones no cambian mucho de una edición a otra).

---

## 5. Verificación de las series recurrentes de mayor volumen

**Qué falta**: no es un dato ausente, es un dato que reconstruí con más riesgo de
error por su volumen y repetitividad (ya until encontré y corregí dos errores
reales míos durante la construcción: la rotación de hinchables por barrio, y las
rutas que faltaban en los pasacalles de "Los Pequeñantes").

**Qué revisar antes de dar el dataset por bueno**:
- `parque_hinchables_rotativo` (14 instancias, la serie con más combinaciones fecha+turno+barrio)
- `taller_corresponsabilidad` (15 instancias)
- `baile_mayores` (marcado como "no confirmado más allá del 27" — revisar si continúa hasta el 29-30)
- `patrimonio_luz_luna` (solo 3 fechas confirmadas — el programa podría incluir más)

**Cómo verificarlo**: releer directamente esas franjas del PDF fuente
(`PROGRAMA-pagina-extra.pdf`) y comparar campo a campo contra `recurring_series.py`
antes de publicar. Es releer, no volver a extraer desde cero.

---

## 6. Confirmación oficial del rango de fechas real (21 vs. 22 de agosto)

**Qué falta**: una confirmación explícita de si el día 21 de agosto cuenta como
"día de Ferias" a todos los efectos (aforos, seguridad, recinto ferial abierto) o
es solo un preámbulo.

**Ya tienes evidencia parcial**: las bases municipales de adjudicación de casetas
fijan el periodo operativo del recinto en 21-30 de agosto (10 días), lo que
contradice el "22-30" de la portada del programa. Este dataset ya usa 21-30 como
rango real. Si quieres cerrarlo del todo, una llamada a la Concejalía de Fiestas
lo resuelve en un minuto.
