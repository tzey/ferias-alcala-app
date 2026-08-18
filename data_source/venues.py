# -*- coding: utf-8 -*-
"""
Ubicaciones (venues) — Ferias y Fiestas Alcalá de Henares 2026
Extraídas y deduplicadas del programa oficial.

IMPORTANTE sobre lat/lng: NO se han rellenado con coordenadas inventadas o
de baja confianza. La búsqueda web no devuelve pares lat/lng fiables de forma
sistemática (da direcciones, no coordenadas máquina). La decisión correcta es
dejar `lat`/`lng` en None y `direccion_geocodificable` con el texto limpio,
listo para pasarlo en lote por una API de geocodificación real
(Google Geocoding API o Nominatim/OSM) como parte del pipeline de ingesta.

tipo:
  "punto_fijo"           -> dirección concreta, geocodificable directamente
  "zona_generica_ferial" -> "Recinto Ferial" sin más precisión; requiere un
                            polígono (no un punto) o un plano del recinto
  "zona_rotativa"        -> se repite la actividad-tipo pero cambia de sitio
                            cada día (ej. hinchables por barrio)
  "ruta"                 -> no es un punto, es un recorrido (pasacalles)
  "sede_pena"            -> local propio de una peña fuera del recinto ferial
"""

VENUES = [
    # --- Núcleo institucional / cultural fijo ---
    {"id": "teatro_salon_cervantes", "nombre": "Teatro Salón Cervantes",
     "direccion_geocodificable": "Calle de Cervantes 7, 28801 Alcalá de Henares",
     "tipo": "punto_fijo", "lat": None, "lng": None,
     "confianza_direccion": "alta"},
    {"id": "plaza_cervantes", "nombre": "Plaza de Cervantes",
     "direccion_geocodificable": "Plaza de Cervantes, 28801 Alcalá de Henares",
     "tipo": "punto_fijo", "lat": None, "lng": None,
     "confianza_direccion": "alta"},
    {"id": "plaza_toros", "nombre": "Plaza de Toros",
     "direccion_geocodificable": "Avenida Miguel de Unamuno 64, 28805 Alcalá de Henares",
     "tipo": "punto_fijo", "lat": None, "lng": None,
     "confianza_direccion": "alta"},
    {"id": "escalera_escolapias", "nombre": "Escalera Monumental de las Escolapias",
     "direccion_geocodificable": "Calle Santiago 29, 28801 Alcalá de Henares",
     "tipo": "punto_fijo", "lat": None, "lng": None,
     "confianza_direccion": "alta"},
    {"id": "capilla_oidor_exposiciones", "nombre": "Sala de Exposiciones Capilla del Oidor",
     "direccion_geocodificable": "Plaza Rodríguez Marín, 28801 Alcalá de Henares",
     "tipo": "punto_fijo", "lat": None, "lng": None,
     "confianza_direccion": "media"},
    {"id": "ruinas_santa_maria", "nombre": "Ruinas de Santa María (Capilla del Oidor)",
     "direccion_geocodificable": "Plaza de los Santos Niños, 28801 Alcalá de Henares (Ruinas de Santa María)",
     "tipo": "punto_fijo", "lat": None, "lng": None,
     "confianza_direccion": "media"},
    {"id": "quinta_cervantes", "nombre": "Sala de Exposiciones de la Quinta de Cervantes",
     "direccion_geocodificable": "Calle Navarro y Ledesma 1-3, 28801 Alcalá de Henares",
     "tipo": "punto_fijo", "lat": None, "lng": None,
     "confianza_direccion": "alta"},
    {"id": "oficina_turismo_oidor", "nombre": "Oficina de Turismo Capilla del Oidor",
     "direccion_geocodificable": "Plaza de Cervantes (Capilla del Oidor), 28801 Alcalá de Henares",
     "tipo": "punto_fijo", "lat": None, "lng": None,
     "confianza_direccion": "media"},
    {"id": "patio_santo_tomas", "nombre": "Patio de Santo Tomás de Villanueva",
     "direccion_geocodificable": "Plaza de San Diego, 28801 Alcalá de Henares",
     "tipo": "punto_fijo", "lat": None, "lng": None,
     "confianza_direccion": "media"},
    {"id": "recinto_amurallado", "nombre": "Recinto Amurallado / Huerta del Obispo",
     "direccion_geocodificable": "Calle Cardenal Sandoval y Rojas, 28801 Alcalá de Henares",
     "tipo": "punto_fijo", "lat": None, "lng": None,
     "confianza_direccion": "media"},
    {"id": "hospital_antezana", "nombre": "Hospital de Antezana",
     "direccion_geocodificable": "Calle Mayor 46, 28801 Alcalá de Henares",
     "tipo": "punto_fijo", "lat": None, "lng": None,
     "confianza_direccion": "alta"},
    {"id": "casa_hippolytus", "nombre": "Casa de Hippolytus",
     "direccion_geocodificable": "Avenida de Madrid s/n, 28805 Alcalá de Henares",
     "tipo": "punto_fijo", "lat": None, "lng": None,
     "confianza_direccion": "media"},
    {"id": "ayuntamiento", "nombre": "Ayuntamiento (Palacio Consistorial / Salón de Plenos)",
     "direccion_geocodificable": "Plaza de Cervantes 12, 28801 Alcalá de Henares",
     "tipo": "punto_fijo", "lat": None, "lng": None,
     "confianza_direccion": "alta"},
    {"id": "circulo_contribuyentes", "nombre": "Círculo de Contribuyentes (Salón de Tapices)",
     "direccion_geocodificable": "Plaza de Cervantes 9, 28801 Alcalá de Henares",
     "tipo": "punto_fijo", "lat": None, "lng": None,
     "confianza_direccion": "alta",
     "notas": "Dirección confirmada en el Registro de Asociaciones municipal."},

    # --- Deportivo ---
    {"id": "boulodromo", "nombre": "Boulódromo Municipal",
     "direccion_geocodificable": "Calle Serracines, 28803 Alcalá de Henares",
     "tipo": "punto_fijo", "lat": None, "lng": None, "confianza_direccion": "media"},
    {"id": "tiro_arco", "nombre": "Campo Municipal de Tiro con Arco",
     "direccion_geocodificable": "Calle Belvis del Jarama 10, 28806 Alcalá de Henares",
     "tipo": "punto_fijo", "lat": None, "lng": None, "confianza_direccion": "alta"},
    {"id": "estadio_el_val", "nombre": "Estadio Municipal El Val",
     "direccion_geocodificable": "Avenida Virgen del Val, 28804 Alcalá de Henares",
     "tipo": "punto_fijo", "lat": None, "lng": None, "confianza_direccion": "media"},
    {"id": "padel_indoor_cisneros", "nombre": "Pádel Indoor Alcalá Cisneros",
     "direccion_geocodificable": "Cuesta de Teatinos, Alcalá de Henares",
     "tipo": "punto_fijo", "lat": None, "lng": None, "confianza_direccion": "baja"},
    {"id": "padel_indoor_argentina", "nombre": "Club Pádel Indoor Alcalá",
     "direccion_geocodificable": "Calle Argentina 11, Alcalá de Henares",
     "tipo": "punto_fijo", "lat": None, "lng": None, "confianza_direccion": "media"},
    {"id": "pabellon_espartales", "nombre": "Pabellón C.D. Espartales",
     "direccion_geocodificable": "Espartales, 28806 Alcalá de Henares (pabellón deportivo)",
     "tipo": "punto_fijo", "lat": None, "lng": None, "confianza_direccion": "baja"},
    {"id": "polideportivo_el_val", "nombre": "Polideportivo El Val",
     "direccion_geocodificable": "El Val, 28804 Alcalá de Henares (polideportivo)",
     "tipo": "punto_fijo", "lat": None, "lng": None, "confianza_direccion": "baja"},
    {"id": "ciudad_deportiva_val", "nombre": "Ciudad Deportiva Municipal del Val",
     "direccion_geocodificable": "El Val, 28804 Alcalá de Henares (ciudad deportiva)",
     "tipo": "punto_fijo", "lat": None, "lng": None, "confianza_direccion": "baja"},

    # --- Parques centrales de uso diario ---
    {"id": "parque_odonnell", "nombre": "Parque O'Donnell",
     "direccion_geocodificable": "Parque O'Donnell, 28801 Alcalá de Henares",
     "tipo": "punto_fijo", "lat": None, "lng": None, "confianza_direccion": "media"},
    {"id": "casita_odonnell", "nombre": "La Casita del O'Donnell",
     "direccion_geocodificable": "Parque O'Donnell, 28801 Alcalá de Henares (caseta ambiental)",
     "tipo": "punto_fijo", "lat": None, "lng": None, "confianza_direccion": "baja"},
    {"id": "plaza_palacio", "nombre": "Plaza de Palacio",
     "direccion_geocodificable": "Plaza de Palacio, 28801 Alcalá de Henares",
     "tipo": "punto_fijo", "lat": None, "lng": None, "confianza_direccion": "media"},
    {"id": "plaza_paloma", "nombre": "Plaza de la Paloma",
     "direccion_geocodificable": "Plaza de la Paloma, Alcalá de Henares",
     "tipo": "punto_fijo", "lat": None, "lng": None, "confianza_direccion": "baja"},
    {"id": "plaza_san_diego", "nombre": "Plaza de San Diego",
     "direccion_geocodificable": "Plaza de San Diego, 28801 Alcalá de Henares",
     "tipo": "punto_fijo", "lat": None, "lng": None, "confianza_direccion": "alta"},
    {"id": "parque_sementales", "nombre": "Parque de Sementales",
     "direccion_geocodificable": "Calle Montauban 2, Alcalá de Henares",
     "tipo": "punto_fijo", "lat": None, "lng": None, "confianza_direccion": "media"},
    {"id": "calle_padre_llanos", "nombre": "Calle del Padre Llanos (junto Centro Cultural Gilitos)",
     "direccion_geocodificable": "Calle del Padre Llanos, Alcalá de Henares",
     "tipo": "punto_fijo", "lat": None, "lng": None, "confianza_direccion": "media"},
    {"id": "salon_actos_cultura", "nombre": "Salón de Actos de la Concejalía de Cultura",
     "direccion_geocodificable": "Calle Santa María la Rica 3, 28801 Alcalá de Henares",
     "tipo": "punto_fijo", "lat": None, "lng": None, "confianza_direccion": "alta"},
    {"id": "residencia_francisco_vitoria", "nombre": "Residencia Francisco de Vitoria",
     "direccion_geocodificable": "Calle Villamalea, Alcalá de Henares",
     "tipo": "punto_fijo", "lat": None, "lng": None, "confianza_direccion": "media"},
    {"id": "calle_libreros", "nombre": "Calle Libreros (tramo de pruebas)",
     "direccion_geocodificable": "Calle Libreros, 28801 Alcalá de Henares",
     "tipo": "punto_fijo", "lat": None, "lng": None, "confianza_direccion": "media"},
    {"id": "parking_recinto_ferial", "nombre": "Parking frente al Recinto Ferial",
     "direccion_geocodificable": "Ronda del Henares (parking junto Recinto Ferial), Alcalá de Henares",
     "tipo": "punto_fijo", "lat": None, "lng": None, "confianza_direccion": "baja"},

    # --- Zona genérica del recinto ferial (el gran punto ciego del dataset) ---
    {"id": "recinto_ferial", "nombre": "Recinto Ferial 'Isla del Colegio'",
     "direccion_geocodificable": "Ronda del Henares, 28806 Alcalá de Henares (Recinto Ferial Isla del Colegio)",
     "tipo": "zona_generica_ferial", "lat": None, "lng": None,
     "confianza_direccion": "media_pero_es_una_zona_no_un_punto",
     "notas": "Todas las 'carpas de peña en el recinto ferial' comparten esta "
              "ubicación genérica. Sin plano del recinto no se puede dar precisión "
              "por caseta individual. Recomendación: geocodificar como polígono, "
              "no como punto, y tratar la posición de cada carpa como "
              "'aproximada dentro de esta zona'."},

    # --- Zonas rotativas (parque infantil con hinchables / talleres — cambian de barrio cada día) ---
    {"id": "rot_olivar", "nombre": "Barrio del Olivar (junto parque infantil Av. Pasionistas, DIII)",
     "direccion_geocodificable": "Avenida de Pasionistas, Distrito III, Alcalá de Henares",
     "tipo": "zona_rotativa", "lat": None, "lng": None, "confianza_direccion": "media"},
    {"id": "rot_huerto_leones", "nombre": "Huerto de los Leones (Distrito I)",
     "direccion_geocodificable": "Huerto de los Leones, Distrito I, Alcalá de Henares",
     "tipo": "zona_rotativa", "lat": None, "lng": None, "confianza_direccion": "baja"},
    {"id": "rot_plaza_barro", "nombre": "Plaza del Barro (Distrito II)",
     "direccion_geocodificable": "Plaza del Barro, Distrito II, Alcalá de Henares",
     "tipo": "zona_rotativa", "lat": None, "lng": None, "confianza_direccion": "baja"},
    {"id": "rot_plaza_viento", "nombre": "Plaza del Viento, Espartales (Distrito IV)",
     "direccion_geocodificable": "Plaza del Viento, Espartales, Distrito IV, Alcalá de Henares",
     "tipo": "zona_rotativa", "lat": None, "lng": None, "confianza_direccion": "baja"},
    {"id": "rot_parque_juan_austria", "nombre": "Parque Juan de Austria (Distrito V)",
     "direccion_geocodificable": "Parque Juan de Austria, Distrito V, Alcalá de Henares",
     "tipo": "zona_rotativa", "lat": None, "lng": None, "confianza_direccion": "media"},
    {"id": "rot_jesus_guridi", "nombre": "Plaza de Jesús Guridi (Garena, Distrito III)",
     "direccion_geocodificable": "Calle Manuel Iradier, Garena, Distrito III, Alcalá de Henares",
     "tipo": "zona_rotativa", "lat": None, "lng": None, "confianza_direccion": "baja"},
    {"id": "rot_octavio_paz", "nombre": "Calle Octavio Paz (sede Junta Municipal Distrito IV)",
     "direccion_geocodificable": "Calle Octavio Paz, Distrito IV, Alcalá de Henares",
     "tipo": "zona_rotativa", "lat": None, "lng": None, "confianza_direccion": "media"},
    {"id": "rot_ciudad_aire", "nombre": "Ciudad de Aire (Distrito V)",
     "direccion_geocodificable": "Ciudad de Aire, Distrito V, Alcalá de Henares",
     "tipo": "zona_rotativa", "lat": None, "lng": None, "confianza_direccion": "baja"},
    {"id": "rot_manuel_azana", "nombre": "Parque Manuel Azaña (Distrito II)",
     "direccion_geocodificable": "Parque Manuel Azaña, Distrito II, Alcalá de Henares",
     "tipo": "zona_rotativa", "lat": None, "lng": None, "confianza_direccion": "media"},
    {"id": "rot_san_isidro", "nombre": "Parque de San Isidro (Distrito I)",
     "direccion_geocodificable": "Parque de San Isidro, Distrito I, Alcalá de Henares",
     "tipo": "zona_rotativa", "lat": None, "lng": None, "confianza_direccion": "media"},
    {"id": "rot_sepulveda", "nombre": "Plaza de Sepúlveda (Distrito V)",
     "direccion_geocodificable": "Plaza de Sepúlveda, Distrito V, Alcalá de Henares",
     "tipo": "zona_rotativa", "lat": None, "lng": None, "confianza_direccion": "baja"},
    {"id": "rot_andalucia", "nombre": "Parque Andalucía (Distrito V)",
     "direccion_geocodificable": "Parque Andalucía, Distrito V, Alcalá de Henares",
     "tipo": "zona_rotativa", "lat": None, "lng": None, "confianza_direccion": "baja"},
    {"id": "rot_tierno_galvan", "nombre": "Parque Tierno Galván (Distrito II)",
     "direccion_geocodificable": "Parque Tierno Galván, Distrito II, Alcalá de Henares",
     "tipo": "zona_rotativa", "lat": None, "lng": None, "confianza_direccion": "media"},
    {"id": "rot_magallanes", "nombre": "Parque de Magallanes (Distrito II)",
     "direccion_geocodificable": "Parque de Magallanes, Distrito II, Alcalá de Henares",
     "tipo": "zona_rotativa", "lat": None, "lng": None, "confianza_direccion": "baja"},
    {"id": "rot_chorrillo", "nombre": "Parque del Chorrillo (Distrito III)",
     "direccion_geocodificable": "Parque del Chorrillo, Distrito III, Alcalá de Henares",
     "tipo": "zona_rotativa", "lat": None, "lng": None, "confianza_direccion": "media"},

    # --- Sedes/locales propios de peñas fuera del recinto (según el PDF, no el registro) ---
    {"id": "sede_jardineros", "nombre": "Sede Peña Los Jardineros (Bar La Paloma)",
     "direccion_geocodificable": "Calle Cid Campeador 2, Alcalá de Henares",
     "tipo": "sede_pena", "lat": None, "lng": None, "confianza_direccion": "alta"},
    {"id": "sede_el_pito", "nombre": "Sede Peña El Pito",
     "direccion_geocodificable": "Ronda Pescadería 31, 28801 Alcalá de Henares",
     "tipo": "sede_pena", "lat": None, "lng": None, "confianza_direccion": "alta"},
    {"id": "sede_los_pichis", "nombre": "Sede Peña Los Pichis",
     "direccion_geocodificable": "Calle Trinidad 10, 28801 Alcalá de Henares",
     "tipo": "sede_pena", "lat": None, "lng": None, "confianza_direccion": "alta"},
    {"id": "sede_el_cazo", "nombre": "Sede Peña El Cazo",
     "direccion_geocodificable": "Calle Siete Esquinas 13, 28801 Alcalá de Henares",
     "tipo": "sede_pena", "lat": None, "lng": None, "confianza_direccion": "alta"},
    {"id": "sede_el_quijote", "nombre": "Sede Peña El Quijote (C.C. Boisan)",
     "direccion_geocodificable": "Paseo del Val 16, Local 3, Alcalá de Henares",
     "tipo": "sede_pena", "lat": None, "lng": None, "confianza_direccion": "alta"},
    {"id": "sede_el_juglar", "nombre": "Sede Peña El Juglar (C.C. El Boisan)",
     "direccion_geocodificable": "Calle Fernán Falcón, Alcalá de Henares (C.C. El Boisan)",
     "tipo": "sede_pena", "lat": None, "lng": None, "confianza_direccion": "media"},
    {"id": "sede_el_woky", "nombre": "Sede Peña El Woky",
     "direccion_geocodificable": "Ronda Pescadería 36, 28801 Alcalá de Henares",
     "tipo": "sede_pena", "lat": None, "lng": None, "confianza_direccion": "alta"},
    {"id": "sede_reincidentes", "nombre": "Local Peña Los Reincidentes (antigua sala Winchester Bar Rock)",
     "direccion_geocodificable": "Calle Santa María la Rica 6, 28801 Alcalá de Henares",
     "tipo": "sede_pena", "lat": None, "lng": None, "confianza_direccion": "alta"},

    # --- Rutas (no son puntos) ---
    {"id": "ruta_gigantes_diaria", "nombre": "Recorrido diario Pasacalles Gigantes y Cabezudos",
     "direccion_geocodificable": None,
     "tipo": "ruta", "lat": None, "lng": None, "confianza_direccion": "no_aplica",
     "notas": "Distinta cada día (10 recorridos distintos, uno por jornada). "
              "Cada recorrido es una lista ordenada de calles ya transcrita en "
              "activities.json (campo 'ruta'); requiere geocodificar cada calle "
              "y unir los puntos en una polilínea, no un único punto."},
]

if __name__ == "__main__":
    from collections import Counter
    tipos = Counter(v["tipo"] for v in VENUES)
    print(f"Total venues: {len(VENUES)}")
    for t, n in tipos.items():
        print(f"  {t}: {n}")
    sin_direccion = [v["id"] for v in VENUES if not v.get("direccion_geocodificable")]
    print(f"Sin dirección geocodificable (rutas): {sin_direccion}")
