# Especificación funcional — App "¿Qué hay en Ferias?" (Alcalá de Henares)

> PWA consultable desde el móvil: mapa de actividades en tiempo real ("qué hay cerca de mí ahora") + consulta por ubicación y fecha. Basada en el análisis del programa oficial de Ferias y Fiestas Alcalá de Henares 2026.

---

## 0. Resumen ejecutivo (lo importante antes de leer el resto)

1. **No existe una fuente de datos estructurada que puedas consumir.** Ni el portal de datos abiertos del Ayuntamiento ni la web "actualizada" de festejos sirven como origen automatizable (la segunda, además, bloquea scraping por robots.txt). Tu única fuente real es el PDF/HTML del programa, curado a mano o con ayuda de un LLM.
2. **Ya existe una app municipal general con mapas** ("Alcalá de Henares - Tu Ciudad"). No estás inventando la categoría; estás cubriendo un hueco muy concreto que esa app no cubre (el programa de ferias, geolocalizado y filtrable).
3. El programa tiene **~300 actividades en 9-10 días**, con un desorden de formato considerable (fechas, horas, ubicaciones y organizadores en texto libre, sin campos consistentes). Ese desorden es el verdadero problema de ingeniería del proyecto, no el mapa.
4. **Recomendación de alcance por defecto** (dímelo si no es lo que quieres): incluir TODAS las actividades, también las de peñas — para "explorar la ciudad" excluirlas dejaría fuera la mayoría de lo que ocurre cada noche en el recinto ferial. El filtro "sin peñas" tenía sentido para tu petición anterior (un listado editorial), no para una app de descubrimiento.
5. **Recomendación técnica por defecto**: PWA, no apps nativas; backend serverless (Cloud Run + Cloud SQL/PostGIS), no Kubernetes. Lo justifico en la sección 8 — es una desviación deliberada de tu stack habitual de trabajo, porque aquí no encaja.

---

## 1. Modelo de datos — inventario exhaustivo de lo que muestra el programa

### 1.1 Metadatos del documento (no son actividades, pero condicionan el producto)

| Elemento | Contenido en el programa | Implicación para la app |
|---|---|---|
| Rango de fechas (portada) | "Del 22 al 30 de agosto" | El contenido interior incluye el viernes 21 (pregón infantil, teatro, apertura de peñas) — **discrepancia entre portada y contenido** |
| Aviso legal recurrente | "Programa sujeto a modificaciones que se informarán en la página web de la Concejalía..." | El documento se autodeclara no definitivo. Cualquier app necesita mostrar "última actualización" y gestionar expectativas de frescura |
| QR "descarga aquí el programa con las últimas actualizaciones" | Apunta a la versión web viva | Confirma que existe una fuente "verdadera" distinta del PDF estático, pero no es scrapeable (ver §0) |
| Editor / Diseño / Depósito Legal (M-19964-2026) / web oficial | Créditos del documento | Sin uso funcional; posible pie de página "fuente" |
| Patrocinadores (8 logos + agradecimiento) | Edison Next, Enalta, Kia T. de las Heras, Licuas, FCC Medio Ambiente, El Olivar, La Terraza del Mercado | Dato estático, no ligado a actividades — pantalla "créditos", prioridad baja |
| Cartas institucionales (Alcaldesa, Concejal) | Contenido editorial | Sin datos estructurados explotables, salvo dos cifras: "~300 actividades" y "nueve días de fiesta" |
| Damas de Ferias | 12 personas: foto + nombre + rol/casa regional representada | Contenido "quién es quién", no itinerario — opcional, prioridad baja |
| Juego del cartel (22 avatares de peñas de "Pinty") | Ilustraciones sin nombre asociado (es un juego de adivinar) | Sin valor de agenda; posible gamificación futura, no MVP |

### 1.2 Información "de marco" (reglas del recinto/entorno, no actividades puntuales)

Estos bloques no tienen "organizador" ni encajan como evento suelto — son **condiciones de servicio** que la app debe modelar aparte (como ficha de "info del recinto", no como pin de actividad):

- Horario del Recinto Ferial por bloques de días (con excepción los días 21 y 30, y con horario distinto jueves-sábado vs domingo-miércoles)
- Días del Niño (2 fechas, descuento en atracciones, importe no especificado)
- Días sin ruido (2 fechas, franja horaria, motivo: sensibilidad acústica)
- Sala de Lactancia (ubicación + horario)
- Bendición del recinto ferial (fecha/hora/oficiante + restricción de acceso por una puerta concreta)
- Horario de casetas de hostelería de Plaza de Cervantes (varía por bloques de días, **distinto** del horario del recinto ferial — son dos relojes distintos para dos zonas distintas)
- Punto Seguro de Atención y Prevención de la Violencia Sexual: rango de fechas + horario + **dos ubicaciones alternas según el día de la semana**, con notación abreviada ("S-22, D-23, L-24, M-25...") + aviso explícito de "puede modificarse, consultar diariamente en @concejaliaigualdadalcala". Es el campo con más volatilidad declarada de todo el programa.

### 1.3 Campos de cada actividad individual (el núcleo del modelo)

| Campo | Formatos observados | Ejemplo real del programa | Problema para modelar |
|---|---|---|---|
| **Fecha** | Día único (agrupado bajo cabecera de día) / rango explícito | "Del 22 al 30 de agosto" (exposición) vs. bajo cabecera "SÁBADO 22" | Hay que decidir si un rango genera N instancias o 1 registro con fecha_inicio/fecha_fin |
| **Hora** | Hora única / rango / múltiples pases / hora de inscripción + hora de inicio | "19:00 h." / "10:00 a 13:00 h." / "19:00 y 21:00 h." / "9:30 h: inscripciones... 10:30 h: salida" | Formato libre, sin normalizar; eventos que cruzan medianoche ("2:00 h." bajo cabecera del día anterior) rompen el agrupado por "día natural" |
| **Título** | Texto libre, mayúsculas | "ALDONZA, LA ENCARADA" | — |
| **Organizador** | Peña / Ayuntamiento-Concejalía (a menudo implícito, no nombrado) / club o asociación externa / compañía artística / artista individual / ninguno explícito | "Peña Los Bufones" / "Club Sagitta" / "Cía. A Scena Teatro" / (sin organizador en "Baile para nuestros mayores") | Sin campo dedicado; hay que inferirlo del texto o dejarlo en blanco |
| **Descripción libre** | Mezcla en el mismo párrafo de: normas del juego, causa benéfica, requisitos, precio, contacto | Ver desglose abajo | Es el campo que más información estructurada esconde sin estarlo |
| ⤷ Edad mínima/rango | Dentro de la descripción | "mayores de 18 años" / "de 0 a 12 años acompañados" / "a partir de 5 años" | Sin campo propio — requiere extracción (NLP o manual) |
| ⤷ Precio/donativo | Dentro de la descripción | "Entrada donativo: 6 €" / "gratuito" (implícito) / "15 €" | Sin campo propio; "gratis" casi nunca se dice explícitamente, se infiere por ausencia de precio |
| ⤷ Aforo/capacidad | Dentro de la descripción | "máximo 60 plazas" / "mínimo 15 personas" / "cupo de 25 participantes" | Sin campo propio |
| ⤷ Inscripción | Teléfono / email / web / WhatsApp / QR / in situ / sin inscripción | "608 780 085" / "visitas@fundacionantezana.es" / "www.reincidentesadh.com" / "622 92 05 39" (WhatsApp) | Canales heterogéneos; para que sea útil hay que tipificarlos (tel: / mailto: / https:) para hacerlos accionables (toca y llama) |
| ⤷ Venta de entradas | Plataforma + taquilla física | "Taquilla Teatro Salón Cervantes y www.culturalcala.es" / "www.loyjor.com y www.bacantix.com" | Varias plataformas distintas según el tipo de espectáculo (teatro, toros, conciertos de la muralla) |
| ⤷ Requisitos materiales | Texto libre | "traer bicicleta y casco" / "imprescindible calzado cerrado" | Sin campo propio |
| **Ubicación** | Venue + dirección / plaza sin dirección / descripción informal / **ruta completa (lista de calles)** / "carpa de la peña en el recinto ferial" (sin coordenada) | "TEATRO SALÓN CERVANTES, C/ CERVANTES 7" / "BARRIO VENECIA, ESQUINA C/ GRAN CANAL CON C/ RÍO MIÑO" / recorrido de 15 calles para el pasacalles | **El problema más serio del dataset**: ni las rutas son puntos, ni las carpas de peña dentro del recinto tienen posición individual documentada |
| **Categoría** | No existe como campo — es inferible por el texto | — | Requiere una taxonomía propia (ver §3.4) construida a mano |
| **Distintivos especiales** | Accesibilidad, causa benéfica, deporte inclusivo | "Días sin ruido" / "a beneficio de la Fundación Blas Méndez Ponce" / "sitting voley" | Sin campo propio |

### 1.4 Patrones recurrentes que complican el modelo (son "series", no eventos sueltos)

Esto es tan importante como los campos anteriores, porque afecta directamente al diseño de la base de datos:

- **Pasacalles de Gigantes y Cabezudos**: ocurre casi todos los días a las 10:00 h, pero **la ruta (lista de calles) cambia cada día**. Es la misma "actividad tipo" con geometría distinta a diario — necesita modelarse como polilínea por fecha, no como punto fijo.
- **Parque infantil con hinchables**: se repite casi a diario, pero **rota por un barrio/distrito distinto cada vez** (Barrio del Olivar, Huerto de los Leones, Plaza de Sepúlveda, Parque Andalucía, Parque Tierno Galván, Ciudad de Aire, Parque Manuel Azaña, Parque de San Isidro...). Mismo nombre de actividad ≠ misma ubicación.
- **"Las Noches del Patio" / "Las Noches en el Parque"**: franja fija (22:00 h, mismo venue cada noche) pero con **compañía/artista distinto cada día** — cada noche es un evento genuinamente distinto con su propio cartel y, en el caso del Patio, venta de entradas independiente.
- **ALDONZA, LA ENCARADA**: se repite casi a diario en el mismo sitio y horario — esta sí es un caso simple (una función recurrente idéntica).
- **"Patrimonio a la Luz de la Luna"**: misma franja horaria, pero **monumento distinto cada noche** (Recinto Amurallado, Palacio Consistorial, Casa de Hippolytus...).
- **Vermuts, meriendas y actos benéficos de peñas**: rotan de anfitrión día a día en la misma Plaza de Cervantes a la misma hora.
- **Corridas/novilladas/sueltas de reses**: fechas sueltas dentro del rango, venta por dos plataformas externas (loyjor.com, bacantix.com), en un único venue fijo (Plaza de Toros).

### 1.5 Ambigüedades y huecos de datos que hay que resolver antes de programar nada

- La portada dice "22-30 agosto" pero hay actividades el 21 (pregón infantil, apertura de peñas). Hay que decidir si el 21 se muestra como "Día 0 / Previa" en el selector de fecha.
- Ninguna carpa de peña dentro del Recinto Ferial tiene coordenadas propias — todas comparten la ubicación genérica "Recinto Ferial". Sin un plano del recinto (que probablemente exista en papel/panel físico pero no está en este PDF), no podrás dar precisión de "cerca de mí" dentro del propio recinto, que es justo donde más densidad de actividades hay.
- Eventos que cruzan medianoche (p. ej. "2:00 h." listado bajo el día anterior) — decidir la regla de negocio para "qué es hoy" a la 1 de la madrugada.
- No hay un campo de precio explícito para la mayoría de actividades gratuitas — "gratis" se infiere por ausencia de dato, lo cual no es fiable al 100 %.

---

## 2. Visión de producto

**Problema real**: la única forma de consultar el programa hoy es un PDF de 40 páginas sin buscador, sin mapa y sin filtros, más varios blogs de terceros que lo retranscriben a mano (Dream Alcalá, La Calle Mayor, CIDAJ) sin ofrecer nada interactivo.

**Propuesta**: una PWA que responde a dos preguntas que el PDF no puede responder: *"¿qué hay cerca de mí ahora mismo?"* y *"¿qué hay en tal sitio, tal día?"* — con filtros que sí importan de verdad dado el contenido real (con niños, gratis, requiere reserva, accesible).

**No es** una app nativa, no requiere cuenta de usuario para el uso básico, no depende de que el Ayuntamiento te dé datos — puedes construirla y validarla en solitario, igual que Idealisto.

---

## 3. Casos de uso reales (ligados a patrones concretos del programa, no genéricos)

| # | Caso de uso | Por qué es un caso real (no genérico) |
|---|---|---|
| 1 | Estoy en el recinto ferial ahora mismo y quiero ver qué está pasando ya o en los próximos 30 min, ordenado por distancia | Con >20 carpas de peña activas simultáneamente cada noche, el PDF es inutilizable in situ |
| 2 | Voy a estar en Plaza de Cervantes esta noche, quiero ver todo lo que pasa ahí de un tirón | La Plaza de Cervantes concentra 4-6 actos distintos por noche en cadena (pregón/baile/orquesta/tributo) — hoy hay que rastrear 40 páginas para reconstruirlo |
| 3 | Voy con niños y quiero saber si los hinchables/talleres infantiles pasan por mi barrio hoy | Esta actividad rota de distrito en distrito a diario — es literalmente imposible de responder sin tabular las 10 fechas |
| 4 | Quiero saber si el pasacalles de Gigantes y Cabezudos pasará cerca de mi calle hoy | La ruta cambia cada día; hoy solo se puede comprobar leyendo 15 nombres de calle en texto plano |
| 5 | Quiero decidir entre los conciertos gratuitos (Noches en el Parque) y los de pago (Conciertos de la Muralla) antes de que se agoten las entradas | Son dos circuitos con lógica de venta distinta que el programa no compara entre sí |
| 6 | Quiero ver qué visitas guiadas o exposiciones requieren reserva y con cuánta antelación | Varias tienen plazo de inscripción que cierra días antes (torneo de mus: hasta el 23; tiro con arco: hasta el 27) — sin aviso, se pierden |
| 7 | No voy a estar en Alcalá pero decido qué día merece la pena ir | Consulta por fecha sin geolocalización — vista "agenda completa de un día" |
| 8 | Voy con alguien con sensibilidad auditiva y quiero saber cuándo el recinto reduce el ruido | Dato específico y accionable ya presente en el programa, hoy enterrado en la página 5 |
| 9 | Guardo 5 actividades que me interesan y quiero un recordatorio antes de cada una | Con 300 actividades en 9 días, nadie recuerda su propio plan sin ayuda |
| 10 | Quiero saber qué pasa en un venue concreto esta semana entera (p. ej. Teatro Salón Cervantes) sin mirar día a día | El teatro tiene programación distinta cada noche repartida por todo el documento |

---

## 4. Requisitos funcionales

### A. Descubrimiento y mapa
- **RF-01**: Mapa interactivo con pines por actividad, centrado en la ubicación del usuario (con permiso).
- **RF-02**: Agrupación de pines (clustering) en zonas de alta densidad (recinto ferial).
- **RF-03**: Distinción visual entre punto exacto, zona aproximada (carpa de peña sin coordenada propia) y ruta/recorrido (representado como línea, no como punto).
- **RF-04**: Vista "Ahora" por defecto — filtra a lo que está en curso o empieza en los próximos N minutos, ordenado por distancia.
- **RF-05**: Ficha resumen al tocar un pin (bottom sheet), sin abandonar el mapa.

### B. Filtros y búsqueda
- **RF-06**: Selector de fecha (con "hoy" preseleccionado si se usa durante las fiestas).
- **RF-07**: Selector de ubicación/zona distinta a la del usuario — responde directamente a "consultar en una ubicación y una fecha".
- **RF-08**: Filtro por categoría (infantil, música, teatro/danza, deporte, gastronomía/solidario, taurino, tradición/religioso, fiesta nocturna).
- **RF-09**: Filtro por coste (gratis / donativo / pago) y por "requiere reserva previa".
- **RF-10**: Filtro por rango de edad.
- **RF-11**: Filtro de accesibilidad ("días sin ruido", deporte inclusivo).
- **RF-12**: Búsqueda libre (actividad, artista, peña, calle).

### C. Ficha de actividad
- **RF-13**: Todos los campos normalizados de la tabla §1.3, con enlaces accionables (tel:, mailto:, https:) para inscripción/venta de entradas.
- **RF-14**: Indicar explícitamente cuándo la ubicación es aproximada.
- **RF-15**: "Qué más hay cerca a esta hora" — actividades relacionadas por zona y franja horaria.

### D. Planificación personal
- **RF-16**: Guardar actividades como favoritas.
- **RF-17**: Vista "mi agenda de fiestas", ordenada cronológicamente.
- **RF-18**: Exportar a calendario (.ics).
- **RF-19**: Compartir actividad (enlace directo).

### E. Notificaciones
- **RF-20**: Aviso configurable antes de una actividad guardada.
- **RF-21**: Aviso de cierre próximo de inscripción para actividades con aforo limitado guardadas.
- **RF-22** *(opcional, v2)*: Aviso de proximidad con consentimiento explícito.

### F. Recorridos (pasacalles)
- **RF-23**: Recorrido representado como línea sobre el mapa.
- **RF-24**: Mostrar solo la información horaria que el programa realmente da (inicio + duración aproximada) — **no inventar horarios por tramo de calle** que la fuente no proporciona.

### G. Accesibilidad
- **RF-25**: WCAG 2.1 AA como mínimo.
- **RF-26**: Modo que resalta "días sin ruido" y actividades de deporte inclusivo.

### H. Administración / curación de contenido
- **RF-27**: Panel interno para alta/edición/baja de actividades sin tocar código — imprescindible porque el programa está "sujeto a modificaciones".
- **RF-28**: Marca de "última actualización" visible al usuario final.
- **RF-29**: Mecanismo de reporte de error por el usuario, con revisión humana antes de publicar (no autopublicación directa).

---

## 5. Requisitos no funcionales

| ID | Requisito | Motivo específico |
|---|---|---|
| RNF-01 | Rendimiento del mapa con cientos de pines simultáneos | Clustering + carga por viewport, no cargar las 300 actividades de golpe |
| RNF-02 | Tolerancia a red móvil saturada | Miles de personas concentradas en el recinto ferial degradan el 4G — cachear el programa del día vía Service Worker |
| RNF-03 | Autoescalado sin gestión manual | Tráfico concentrado en 10 días/año y en franja 20:00-01:00; el resto del año, casi sin uso |
| RNF-04 | Privacidad de geolocalización | Permiso explícito del navegador, sin histórico de ubicación persistente; RGPD/LOPDGDD |
| RNF-05 | Multi-idioma (es/en) | Perfil turístico (ciudad Patrimonio de la Humanidad) |
| RNF-06 | Coste operativo casi nulo fuera de temporada | Proyecto estacional — la arquitectura debe poder escalar a (casi) cero el resto del año |
| RNF-07 | Reutilizable año a año | ~80 % del contenido cambia cada edición (peñas, artistas, fechas) — el pipeline de ingesta no puede reescribirse cada agosto |

---

## 6. Arquitectura de datos (el verdadero cuello de botella del proyecto)

```
[PDF/HTML oficial del programa]
        |
        v
[Extracción de texto]  (el PDF ya tiene texto seleccionable, no hace falta OCR)
        |
        v
[Parsing asistido por LLM]  -> JSON estructurado por actividad, siguiendo el
        |                       esquema de §1.3 (con nivel de confianza por campo)
        v
[Cola de revisión humana]  -> panel simple para validar/corregir lo que el LLM
        |                       no pudo extraer con seguridad (precio, edad, aforo)
        v
[Geocodificación]  -> API de geocoding para direcciones reales;
        |               mapeo MANUAL para "carpa de la peña en el recinto ferial"
        |               (requiere conseguir un plano del recinto, no está en el PDF)
        v
[Base de datos con soporte espacial]
        |
        v
[API]  ->  [PWA: mapa + filtros + notificaciones]
```

**Punto crítico de proceso, no solo de tecnología**: dado que el programa "está sujeto a modificaciones" y esa información circula por Instagram de cada peña y de la Concejalía, necesitas decidir *quién* revisa y actualiza el dato maestro cada día de fiestas. Ninguna arquitectura resuelve esto por sí sola.

**Recomendación concreta**: antes de construir el pipeline automatizado, contacta con la Concejalía de Transparencia (ya tienen cultura de datos abiertos — han publicado geolocalización de zonas infantiles y biosaludables) y pregunta si pueden facilitarte el programa en bruto (Excel/CSV interno) en lugar de partir del PDF público. Es la opción más eficiente si la consigues, y evita por completo el problema del robots.txt en la web "actualizada".

---

## 7. Arquitectura técnica sugerida

Dado tu stack habitual (GKE, Kubernetes, GCP), hago una corrección deliberada aquí:

> **No uses GKE para esto.** Sé que es tu terreno natural, pero un cluster de Kubernetes para una app de lectura mayoritaria, con tráfico concentrado en 10 días al año, es sobre-ingeniería: pagarías en complejidad operativa (node pools, autoscaling, actualizaciones) una capacidad de orquestación que no vas a necesitar el resto del año. Aquí "escalable y eficiente" significa lo contrario de lo que sueles construir en tu trabajo.

| Componente | Recomendación | Justificación específica |
|---|---|---|
| Backend/API | **Cloud Run** | Contenedores serverless, autoescala a cero, mismo Docker que ya conoces, sin gestión de cluster |
| Base de datos | **Cloud SQL for PostgreSQL + PostGIS** | La consulta núcleo de todo el producto es espacial ("cerca de mí" = `ST_DWithin` + índice GiST). No es capricho: es la elección técnicamente correcta para este caso de uso, no una NoSQL genérica |
| Geocodificación | Google Geocoding API, **cacheada en tiempo de ingesta, nunca en tiempo de consulta** | El coste se dispara si geocodificas en cada request; geocodifica una vez al curar el dato |
| ⚠️ Alerta de presupuesto | Activar desde el día 1 en Google Maps Platform | Dado que ya trabajas con convenciones de alertas de presupuesto, aplícalo aquí también — Maps/Geocoding es la partida más fácil de disparar sin darte cuenta |
| Alternativa sin coste | MapLibre GL + tiles OpenStreetMap + Nominatim | Gratis, pero peor geocodificando direcciones informales en español ("esquina de calle X con calle Y") — trade-off real, no automático |
| Notificaciones push | **Firebase Cloud Messaging** | Integra bien con PWA, capa gratuita generosa |
| Hosting frontend | Firebase Hosting o Cloud Storage + CDN | Coste casi nulo con cache agresivo del bundle estático |
| CI/CD | GitHub Actions | Coherente con lo que ya usas |
| Panel de administración v1 | **Una hoja de cálculo curada a mano**, no un CMS | Con ~300 actividades y una edición al año, construir un CRUD completo antes de validar demanda es esfuerzo mal invertido |

---

## 8. MVP vs. V2 (prioriza validar antes de invertir en el pipeline)

**MVP** (objetivo: validar si alguien lo usa, antes de automatizar nada):
- PWA con MapLibre + OSM (gratis).
- Datos extraídos **a mano** a JSON/hoja de cálculo — para una sola edición, currarlo manualmente en 2-3 tardes es más rentable que construir parsing + revisión LLM que solo usarás una vez al año.
- Funciones: mapa + filtro fecha + filtro categoría + "cerca de mí ahora" + ficha de detalle.
- Favoritos en `localStorage` del navegador (sin cuentas de usuario).
- Sin notificaciones push todavía.

**V2** (si el MVP demuestra uso real):
- Pipeline semi-automatizado (LLM + revisión) para reducir el trabajo manual el año siguiente.
- Notificaciones push, multi-idioma, panel de administración real.
- Conversación con el Ayuntamiento para conseguir el dato en bruto en vez de parsear el PDF.
- Plano del recinto ferial para geolocalizar carpas de peña individualmente.

---

## 9. Riesgos y siguiente paso concreto

- **Adopción**: ¿por qué alguien instalaría esto en vez de mirar el Instagram de su peña? Mitígalo distribuyendo donde ya hay audiencia (el mismo QR del cartel, canales de WhatsApp que ya existen tipo "Dream Alcalá"), no compitiendo por atención desde cero.
- **Legal**: no saltes técnicamente el robots.txt de festejos.ayto-alcaladehenares.es. Pide acceso o trabaja solo desde el PDF público, que no tiene esa restricción por ser un documento descargable.
- **Mantenimiento en directo**: sin un proceso humano de actualización diaria durante las fiestas, tu app quedará tan desactualizada como el propio PDF.
- **Paso recomendado antes de programar nada**: replica este ejercicio para un único día (p. ej. el 22) en Google My Maps. Si en un fin de semana ves que el concepto genera interés real, entonces justifica construir el pipeline y la PWA completos.
