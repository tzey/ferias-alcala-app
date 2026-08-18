# -*- coding: utf-8 -*-
"""
Geocodifica en lote las direcciones de venues.py contra Nominatim (OpenStreetMap).

IMPORTANTE — por qué esto NO se ha ejecutado dentro de la conversación de Claude:
El entorno de ejecución de Claude solo tiene salida de red permitida hacia un
listado cerrado de dominios (PyPI, GitHub, npm...) por razones de seguridad;
nominatim.openstreetmap.org no está en esa lista. Este script está listo para
que TÚ lo ejecutes en tu propio equipo o en CI (GitHub Actions), donde no hay
esa restricción.

Uso:
    pip install requests
    python3 geocode_venues.py

Qué hace:
  1. Lee venues.py
  2. Salta los venues sin dirección geocodificable (type "ruta") y los que ya
     estén en geocode_cache.json (para no re-consultar lo ya resuelto)
  3. Llama a Nominatim respetando su política de uso: máx. 1 req/seg y un
     User-Agent identificable (OBLIGATORIO, Nominatim banea sin él)
  4. Escribe geocode_cache.json — build_dataset.py lo fusiona automáticamente
     en el siguiente build, SIN tocar venues.py

Nota sobre calidad: Nominatim no tiene tan buena cobertura de direcciones
españolas informales como Google Geocoding API. Para los venues marcados con
confianza_direccion "baja", revisa el resultado a mano en un mapa antes de
confiar en él — puede devolver el centroide del distrito entero en vez del
punto exacto. Si más adelante quieres más precisión, cambia BASE_URL y la
lógica de request por la de Google Geocoding API (de pago, pero mejor con
direcciones ambiguas tipo "esquina de calle X con calle Y").
"""
import json, time, os, sys
import requests
from venues import VENUES

CACHE_PATH = os.path.join(os.path.dirname(__file__), "geocode_cache.json")
NOMINATIM_URL = "https://nominatim.openstreetmap.org/search"
# Nominatim EXIGE un User-Agent identificable (con contacto real). Cambia el
# email por el tuyo antes de ejecutar — si no, corres el riesgo de que te
# bloqueen la IP.
HEADERS = {"User-Agent": "ferias-alcala-app/1.0 (tu-email@ejemplo.com)"}
RATE_LIMIT_SECONDS = 1.1  # Nominatim pide máximo 1 req/seg; dejamos margen


def load_cache():
    if os.path.exists(CACHE_PATH):
        with open(CACHE_PATH, encoding="utf-8") as f:
            return json.load(f)
    return {}


def save_cache(cache):
    with open(CACHE_PATH, "w", encoding="utf-8") as f:
        json.dump(cache, f, ensure_ascii=False, indent=2)


def geocode_one(direccion):
    params = {"q": direccion, "format": "json", "limit": 1, "countrycodes": "es"}
    r = requests.get(NOMINATIM_URL, params=params, headers=HEADERS, timeout=10)
    r.raise_for_status()
    results = r.json()
    if not results:
        return None
    return {"lat": float(results[0]["lat"]), "lng": float(results[0]["lon"]),
            "display_name_nominatim": results[0].get("display_name")}


def main():
    cache = load_cache()
    pendientes = [v for v in VENUES
                  if v.get("direccion_geocodificable") and v["id"] not in cache]

    if not pendientes:
        print("Nada que geocodificar: todos los venues con dirección ya están en cache, "
              "o no quedan direcciones geocodificables (las 'rutas' nunca lo son, se "
              "geocodifican calle a calle aparte, no como un único punto).")
        return

    print(f"Geocodificando {len(pendientes)} venues contra Nominatim "
          f"(~{len(pendientes)*RATE_LIMIT_SECONDS:.0f} segundos, 1 req/seg)...")

    fallos = []
    for i, v in enumerate(pendientes, 1):
        direccion = v["direccion_geocodificable"]
        print(f"[{i}/{len(pendientes)}] {v['id']}: {direccion}")
        try:
            resultado = geocode_one(direccion)
        except Exception as e:
            print(f"   ERROR: {e}")
            fallos.append(v["id"])
            time.sleep(RATE_LIMIT_SECONDS)
            continue

        if resultado is None:
            print(f"   SIN RESULTADO — revisar dirección a mano")
            fallos.append(v["id"])
        else:
            cache[v["id"]] = {
                "lat": resultado["lat"], "lng": resultado["lng"],
                "fuente": "nominatim", "fecha": time.strftime("%Y-%m-%d"),
                "confianza_direccion_original": v.get("confianza_direccion"),
                "nominatim_display_name": resultado["display_name_nominatim"],
            }
            print(f"   OK: {resultado['lat']}, {resultado['lng']}")
            save_cache(cache)  # guardar tras cada acierto: si algo falla a mitad, no se pierde el progreso

        time.sleep(RATE_LIMIT_SECONDS)

    print(f"\nHecho. {len(pendientes) - len(fallos)} geocodificados, {len(fallos)} sin resultado.")
    if fallos:
        print("Revisar a mano (probablemente confianza_direccion 'baja' en venues.py):")
        for fid in fallos:
            print(" -", fid)
    print(f"\nEjecuta ahora: python3 build_dataset.py")
    print("(fusiona geocode_cache.json en venues.json/dataset_completo.json automáticamente)")


if __name__ == "__main__":
    if "--help" in sys.argv:
        print(__doc__)
    else:
        main()
