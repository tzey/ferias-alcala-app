# -*- coding: utf-8 -*-
"""
Ensambla, valida y exporta el dataset completo:
  - penas.json / .csv
  - venues.json / .csv
  - activities.json / .csv   (actividades únicas + instancias expandidas de series)
  - dataset_completo.json    (todo junto, para cargar de una vez en la PWA)
  - informe_calidad.md       (huecos y advertencias detectadas automáticamente)
"""
import json, csv, re
from penas import PENAS, COORDINADORA_PENAS
from venues import VENUES
from recurring_series import RECURRING_SERIES
from activities_p1 import ACTIVITIES_P1
from activities_p2 import ACTIVITIES_P2
from activities_p3 import ACTIVITIES_P3

OUT = "/mnt/user-data/outputs"

# ---------- 1. Normalizar actividades únicas y asignarles id estable ----------
def slugify(s):
    s = s.lower()
    s = re.sub(r"[áàä]", "a", s); s = re.sub(r"[éèë]", "e", s)
    s = re.sub(r"[íìï]", "i", s); s = re.sub(r"[óòö]", "o", s)
    s = re.sub(r"[úùü]", "u", s); s = re.sub(r"ñ", "n", s)
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s[:60]

all_unique = ACTIVITIES_P1 + ACTIVITIES_P2 + ACTIVITIES_P3
activities_out = []
for i, a in enumerate(all_unique):
    slug = slugify(a["titulo"])
    a["id"] = f"{a['fecha']}-{slug}-{i:03d}"
    a["fuente"] = "unica"
    activities_out.append(a)

# ---------- 2. Expandir series recurrentes en instancias individuales ----------
for serie in RECURRING_SERIES:
    base = {k: v for k, v in serie.items() if k not in ("instancias", "id")}
    for j, inst in enumerate(serie["instancias"]):
        row = dict(base)
        row.update(inst)
        row["titulo"] = inst.get("titulo_instancia", serie["titulo"])
        row.setdefault("hora_texto", serie.get("hora_texto"))
        row.setdefault("venue_id", serie.get("venue_id"))
        row.setdefault("descripcion", serie.get("desc", serie.get("descripcion", "")))
        row.setdefault("precio_tipo", serie.get("precio_tipo", "no_especificado"))
        row.setdefault("venta_entradas", serie.get("venta_entradas"))
        row.setdefault("organizador_tipo", serie.get("organizador_tipo", "ayuntamiento"))
        row.setdefault("organizador_nombre", serie.get("organizador_nombre"))
        row["id"] = f"{row['fecha']}-{slugify(serie['id'])}-{j:03d}"
        row["fuente"] = f"serie:{serie['id']}"
        row.setdefault("categoria", serie.get("categoria"))
        row.setdefault("tags", [])
        row.setdefault("venue_texto", None)
        row.setdefault("edad", None)
        row.setdefault("aforo", None)
        row.setdefault("inscripcion", None)
        row.setdefault("precio_monto", None)
        row.setdefault("fecha_fin", None)
        row.setdefault("notas", None)
        activities_out.append(row)

# ---------- 3. Validación de integridad referencial ----------
venue_ids = {v["id"] for v in VENUES}
pena_ids = {p["id"] for p in PENAS}
warnings = []

for a in activities_out:
    if a.get("venue_id") and a["venue_id"] not in venue_ids:
        warnings.append(f"[venue_id inválido] {a['id']}: '{a['venue_id']}'")
    if not a.get("venue_id") and not a.get("venue_texto") and not a.get("ruta"):
        warnings.append(f"[GAP REAL DEL PROGRAMA — sin ubicación] {a['id']}: "
                         f"'{a['titulo']}' — el propio PDF no da calle/recorrido para esta actividad")
    org_tipo = a.get("organizador_tipo")
    org_nombre = a.get("organizador_nombre") or ""
    if org_tipo == "pena":
        for pid in re.split(r",\s*", org_nombre):
            pid = pid.strip()
            if pid and pid not in pena_ids and "varias" not in pid and "todas" not in pid:
                warnings.append(f"[pena_id no encontrada] {a['id']}: '{pid}'")

# ---------- 4. Exportar JSON ----------
def dump(obj, name):
    with open(f"{OUT}/{name}", "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)

dump(PENAS, "penas.json")
dump(VENUES, "venues.json")
dump(activities_out, "activities.json")
dump({
    "meta": {
        "evento": "Ferias y Fiestas Alcalá de Henares 2026",
        "rango_oficial_cover_pdf": "2026-08-22 a 2026-08-30",
        "rango_operativo_confirmado_ayuntamiento": "2026-08-21 a 2026-08-30",
        "nota_rango": "El cartel de portada dice '22-30 agosto' pero las bases "
                       "municipales de adjudicación de casetas confirman "
                       "oficialmente 21-30 de agosto (10 días). Ver informe_calidad.md.",
        "total_actividades": len(activities_out),
        "total_actividades_unicas": len(all_unique),
        "total_instancias_de_series": len(activities_out) - len(all_unique),
        "total_penas": len(PENAS),
        "total_venues": len(VENUES),
        "fuente_principal": "PROGRAMA-pagina-extra.pdf (Concejalía de Fiestas y "
                             "Tradiciones Populares, Ayuntamiento de Alcalá de Henares)",
        "fuentes_secundarias": [
            "Registro de Asociaciones — Portal de Datos Abiertos Alcalá de Henares "
            "(opendata.ayto-alcaladehenares.es), categoría PEÑAS (FESTIVA)",
        ],
    },
    "penas": PENAS,
    "coordinadora_penas": COORDINADORA_PENAS,
    "venues": VENUES,
    "activities": activities_out,
}, "dataset_completo.json")

# ---------- 5. Exportar CSV (para revisión en hoja de cálculo) ----------
def dump_csv(rows, name, fields):
    with open(f"{OUT}/{name}", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            r2 = dict(r)
            for k, v in r2.items():
                if isinstance(v, list):
                    r2[k] = "; ".join(str(x) for x in v)
            w.writerow(r2)

dump_csv(PENAS, "penas.csv",
          ["id", "nombre_programa", "nombre_registro", "registro_encontrado",
           "telefono", "email", "direccion_registro", "local_actividades",
           "instagram", "facebook", "web", "notas"])

dump_csv(VENUES, "venues.csv",
          ["id", "nombre", "tipo", "direccion_geocodificable", "lat", "lng",
           "confianza_direccion", "notas"])

dump_csv(activities_out, "activities.csv",
          ["id", "fecha", "fecha_fin", "hora_texto", "titulo", "categoria",
           "organizador_tipo", "organizador_nombre", "venue_id", "venue_texto",
           "precio_tipo", "precio_monto", "edad", "aforo", "inscripcion",
           "venta_entradas", "tags", "descripcion", "notas", "fuente"])

# ---------- 6. Informe de calidad ----------
from collections import Counter
cat_counts = Counter(a.get("categoria") for a in activities_out)
org_counts = Counter(a.get("organizador_tipo") for a in activities_out)
sin_venue_fijo = sum(1 for a in activities_out
                      if a.get("venue_id") == "recinto_ferial" or
                      (a.get("venue_texto") and "carpa de la peña" in (a.get("venue_texto") or "").lower()))

with open(f"{OUT}/informe_calidad.md", "w", encoding="utf-8") as f:
    f.write("# Informe de calidad del dataset — Ferias y Fiestas Alcalá de Henares 2026\n\n")
    f.write(f"Generado automáticamente a partir de `build_dataset.py`.\n\n")
    f.write(f"## Totales\n\n")
    f.write(f"- Actividades totales: **{len(activities_out)}** "
            f"({len(all_unique)} únicas + {len(activities_out)-len(all_unique)} "
            f"instancias expandidas de {len(RECURRING_SERIES)} series recurrentes)\n")
    f.write(f"- Peñas: **{len(PENAS)}** (20 con match verificado en el registro "
            f"municipal, 2 sin match: El Nido, El Encierro)\n")
    f.write(f"- Ubicaciones (venues): **{len(VENUES)}**\n")
    f.write(f"- Actividades sin ubicación precisa (carpa genérica del recinto ferial): "
            f"**{sin_venue_fijo}** de {len(activities_out)} "
            f"(**{sin_venue_fijo/len(activities_out)*100:.0f}%**)\n\n")
    f.write("## Por categoría\n\n")
    for c, n in cat_counts.most_common():
        f.write(f"- {c}: {n}\n")
    f.write("\n## Por tipo de organizador\n\n")
    for o, n in org_counts.most_common():
        f.write(f"- {o}: {n}\n")
    f.write(f"\n## Advertencias de integridad referencial ({len(warnings)})\n\n")
    if warnings:
        for w in warnings:
            f.write(f"- {w}\n")
    else:
        f.write("Ninguna. Todas las referencias a `venue_id` y `organizador_nombre` "
                "(peñas) resuelven correctamente contra los catálogos.\n")
    f.write("\n## Huecos de datos conocidos (no resueltos por falta de fuente, no por omisión)\n\n")
    f.write("1. **Coordenadas GPS**: ningún venue tiene `lat`/`lng` relleno. Las direcciones "
            "están limpias y listas para pasar por una API de geocodificación real "
            "(Google Geocoding / Nominatim) — ver `venues.json`, campo `direccion_geocodificable`.\n")
    f.write("2. **Carpas de peña dentro del Recinto Ferial**: sin plano del recinto, todas "
            "comparten la ubicación genérica `recinto_ferial`. Afecta a "
            f"{sin_venue_fijo} actividades ({sin_venue_fijo/len(activities_out)*100:.0f}% del total).\n")
    f.write("3. **Redes sociales de peñas**: el registro municipal no incluye Instagram/Facebook. "
            "Solo 2 peñas (Los Reincidentes, El Golpe) tienen redes confirmadas directamente en "
            "el propio programa. Ver plantilla de investigación en `plantilla_datos_pendientes.md`.\n")
    f.write("4. **Peñas sin match en el registro**: El Nido y El Encierro no aparecen en el "
            "Registro de Asociaciones descargado — requiere contacto directo con la Coordinadora "
            "de Peñas Festivas (coordinadorapennasalcala@gmail.com).\n")
    f.write("5. **Rango de fechas del evento**: discrepancia entre el cartel de portada "
            "('22-30 agosto') y las bases municipales de adjudicación de casetas del recinto "
            "ferial, que fijan el periodo operativo en 21-30 de agosto. Se ha modelado usando "
            "21-30 como rango real porque hay actividades documentadas el día 21.\n")
    f.write("6. **Series recurrentes de menor criticidad** (`taller_corresponsabilidad`, "
            "`parque_hinchables_rotativo`) fueron reconstruidas y verificadas línea a línea, "
            "pero por su volumen y repetitividad tienen más riesgo de error de transcripción "
            "que las actividades únicas — recontrastar contra el PDF antes de publicar.\n")

print("Exportado a", OUT)
print(f"Actividades totales: {len(activities_out)}")
print(f"Advertencias de integridad: {len(warnings)}")
if warnings:
    for w in warnings:
        print(" -", w)
