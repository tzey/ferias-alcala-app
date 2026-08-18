# -*- coding: utf-8 -*-
"""
Series recurrentes — actividades que se repiten casi a diario variando fecha,
hora, ubicación o cartel. Se modelan como SERIE + lista de instancias, no como
filas sueltas casi-duplicadas, porque es el modelo correcto para algo que
"cambia solo el parámetro que varía" día a día (ver spec_app_ferias_alcala.md,
sección 1.4). El frontend expande esto a "instancias" en tiempo de carga.
"""

RECURRING_SERIES = [
    {
        "id": "pasacalles_gigantes",
        "titulo": "Pasacalles Gigantes y Cabezudos",
        "categoria": "tradicion",
        "organizador_tipo": "ayuntamiento",
        "hora_texto": "10:00 h.",
        "instancias": [
            {"fecha": "2026-08-23", "ruta": [
                "Plaza de Cervantes", "Trinidad", "San Julián", "Ronda Pescadería",
                "Puerta del Vado", "Paseo de Pastrana", "Escultor Claudio", "Luis Vives",
                "Beatriz Galindo", "Obispo Acuña", "Era Honda", "Reyes Católicos",
                "San Fructuoso", "Núñez de Guzmán", "Av. Reyes Católicos", "Andrés Saborit",
                "Almazán", "Cardenal Cisneros", "Plaza Santos Niños", "Mayor", "Plaza de Cervantes"]},
            {"fecha": "2026-08-24", "ruta": [
                "Plaza de Cervantes", "Trinidad", "San Julián", "Río Sil", "Río Miño",
                "Gran Canal", "Ronda Fiscal", "Río Guadarrama", "Río Cifuentes",
                "Río Manzanares", "Río Salado", "Ronda Fiscal", "Paseo de Pastrana",
                "Glorieta Manuel Azaña", "Puerta del Vado", "Paseo de los Curas", "Postigo",
                "Plaza de la Victoria", "Plaza Santos Niños", "Mayor", "Plaza de Cervantes"]},
            {"fecha": "2026-08-25", "ruta": [
                "Plaza de Cervantes", "Libreros", "Azucena", "Paseo de la Alameda",
                "Plaza de la Juventud", "Av. Virgen del Val", "Salamanca", "Felipe II",
                "Juan de Austria", "Ronda Ancha", "Teniente Ruiz", "Libreros", "Plaza de Cervantes"]},
            {"fecha": "2026-08-26", "ruta": [
                "Plaza de Cervantes", "Libreros", "Av. de Guadalajara", "Caballería Española",
                "Lanza", "Heliodoro Castro", "Leandro Fernández de Moratín", "Plaza Alonso Carrillo",
                "Juan de Borgoña", "Luis de Medina", "Celada", "Dulcinea", "Escudo", "Lope de Rueda",
                "Plaza Santo Tomás de Villanueva", "Lope de Vega", "Caballería Española", "Ferraz",
                "Isabel del Guzmán", "Marcos Martínez", "Paseo de la Estación", "Sebastián de la Plaza",
                "Libreros", "Plaza de Cervantes"]},
            {"fecha": "2026-08-27", "ruta": [
                "Octavio Paz (JMD IV)", "Calle Guillermo Cabrera Infante", "Calle Gonzalo Torrente Ballester",
                "Plaza Carlos Arniches", "Calle José María Pereda", "Plaza José de Espronceda",
                "Calle Octavio Paz", "Calle Terciopelo", "Calle Barbados", "Calle México",
                "Glorieta de Guatemala"], "notas": "Recorrido por Ensanche y Barrio Las Sedas/El Olivar, no vuelve a Plaza de Cervantes"},
            {"fecha": "2026-08-28", "ruta": [
                "Plaza Reina María Cristina", "Av. Benito Pérez Galdós", "Federico García Lorca",
                "José Martínez Ruiz Azorín", "Pío Baroja", "Av. Gustavo Adolfo Bécquer",
                "Plaza Conde de Barcelona", "Miguel Ángel Blanco", "Glorieta Enrique II",
                "Av. Víctimas del Terrorismo", "José Ortega y Gasset", "Juan Ramón Jiménez",
                "Parquecillo Ciudad 10"], "notas": "No vuelve a Plaza de Cervantes"},
            {"fecha": "2026-08-29", "ruta": [
                "Plaza de Cervantes", "Tinte", "Ángel", "Talamanca", "Torrelaguna", "Av. Daganzo",
                "Parque del Chorrillo", "San Ignacio de Loyola", "San Juan del Viso", "Alalpardo",
                "Camino de Santiago", "Valverde de Alcalá", "Valdilecha", "Valdetorres",
                "Isabel de Guzmán", "Marcos Martínez", "Paseo de la Estación", "Sebastián de la Plaza",
                "Libreros", "Plaza de Cervantes"]},
            {"fecha": "2026-08-30", "ruta": [
                "Plaza de Cervantes", "Plaza de San Diego", "Libreros", "Calle Mayor",
                "Plaza de Los Santos Niños"], "notas": "Recorrido corto; acompañamiento musical grupo de dulzainas Pliego de Cordel"},
        ],
        "notas_serie": "No hay pasacalles el 21 (pregón infantil) ni el 22 (día del pregón oficial, "
                        "aunque sí hay comparsa estática en exposición desde el 22). Cada instancia "
                        "es una RUTA (polilínea), no un punto — ver venues.ruta_gigantes_diaria.",
    },
    {
        "id": "fiesta_espuma",
        "titulo": "Fiesta de la Espuma",
        "categoria": "infantil",
        "organizador_tipo": "ayuntamiento",
        "venue_id": "ruinas_santa_maria",
        "instancias": [
            {"fecha": d, "hora_texto": "13:00 h."} for d in
            ["2026-08-23", "2026-08-24", "2026-08-25", "2026-08-26", "2026-08-27", "2026-08-28"]
        ] + [
            {"fecha": "2026-08-29", "hora_texto": "13:30 h."},
            {"fecha": "2026-08-30", "hora_texto": "13:00 h."},
        ],
    },
    {
        "id": "juegos_desenchufados_manana",
        "titulo": "Juegos Desenchufados (turno mañana)",
        "categoria": "infantil",
        "organizador_tipo": "ayuntamiento",
        "venue_id": "parque_odonnell",
        "hora_texto": "11:00 a 14:00 h.",
        "instancias": [{"fecha": d} for d in
            ["2026-08-23", "2026-08-24", "2026-08-25", "2026-08-26",
             "2026-08-27", "2026-08-28", "2026-08-29", "2026-08-30"]],
    },
    {
        "id": "juegos_desenchufados_tarde",
        "titulo": "Juegos Desenchufados (turno tarde)",
        "categoria": "infantil",
        "organizador_tipo": "ayuntamiento",
        "venue_id": "plaza_palacio",
        "hora_texto": "18:00 a 21:00 h.",
        "instancias": [{"fecha": d} for d in
            ["2026-08-23", "2026-08-24", "2026-08-25", "2026-08-26",
             "2026-08-27", "2026-08-28", "2026-08-29"]],
        "notas_serie": "No hay turno de tarde el día 30 (cierre de fiestas).",
    },
    {
        "id": "splash_tobogan",
        "titulo": "Splash. Tobogán acuático",
        "categoria": "infantil",
        "organizador_tipo": "ayuntamiento",
        "venue_id": "calle_padre_llanos",
        "hora_texto": "11:00 a 13:00 h. (fiesta de la espuma incluida a las 13:00 h.)",
        "instancias": [{"fecha": d} for d in
            ["2026-08-24", "2026-08-25", "2026-08-26", "2026-08-27",
             "2026-08-28", "2026-08-29"]],
    },
    {
        "id": "parque_hinchables_rotativo",
        "titulo": "Parque infantil con hinchables",
        "categoria": "infantil",
        "organizador_tipo": "ayuntamiento",
        "instancias": [
            {"fecha": "2026-08-23", "hora_texto": "11:00 a 13:00 h.", "venue_id": "rot_olivar"},
            {"fecha": "2026-08-23", "hora_texto": "19:00 a 21:00 h.", "venue_id": "rot_huerto_leones"},
            {"fecha": "2026-08-24", "hora_texto": "11:00 a 13:00 h.", "venue_id": "rot_plaza_barro"},
            {"fecha": "2026-08-24", "hora_texto": "19:00 a 21:00 h.", "venue_id": "rot_sepulveda"},
            {"fecha": "2026-08-25", "hora_texto": "11:00 a 13:00 h.", "venue_id": "rot_plaza_viento"},
            {"fecha": "2026-08-25", "hora_texto": "19:00 a 21:00 h.", "venue_id": "rot_magallanes"},
            {"fecha": "2026-08-26", "hora_texto": "11:00 a 13:00 h.", "venue_id": "rot_parque_juan_austria"},
            {"fecha": "2026-08-26", "hora_texto": "19:00 a 21:00 h.", "venue_id": "rot_andalucia"},
            {"fecha": "2026-08-27", "hora_texto": "11:00 a 13:00 h.", "venue_id": "rot_jesus_guridi"},
            {"fecha": "2026-08-27", "hora_texto": "19:00 a 21:00 h.", "venue_id": "rot_tierno_galvan"},
            {"fecha": "2026-08-28", "hora_texto": "11:00 a 13:00 h.", "venue_id": "rot_octavio_paz"},
            {"fecha": "2026-08-28", "hora_texto": "19:00 a 21:00 h.", "venue_id": "rot_ciudad_aire"},
            {"fecha": "2026-08-29", "hora_texto": "11:00 a 13:00 h.", "venue_id": "rot_chorrillo"},
            {"fecha": "2026-08-29", "hora_texto": "19:00 a 21:00 h.", "venue_id": "rot_manuel_azana"},
            {"fecha": "2026-08-30", "hora_texto": "11:00 a 13:00 h.", "venue_id": "rot_san_isidro"},
        ],
        "notas_serie": "Reconstruida y verificada línea a línea contra el programa (no de memoria). "
                        "El domingo 30 no tiene turno de tarde (día de cierre). Aun así, antes de "
                        "publicar, recontrastar contra el PDF fuente — es la serie con más "
                        "combinaciones fecha+turno+barrio del documento.",
    },
    {
        "id": "cigoninos_cuidadores_agua",
        "titulo": "Taller infantil ambiental (Cigoñinos de Alcalá / Cuidadores del Agua, alternando)",
        "categoria": "infantil",
        "organizador_tipo": "ayuntamiento",
        "venue_id": "casita_odonnell",
        "hora_texto": "11:30-12:30 y 12:30-13:30 h. (dos turnos)",
        "instancias": [
            {"fecha": "2026-08-23", "titulo_instancia": "Cigoñinos de Alcalá"},
            {"fecha": "2026-08-25", "titulo_instancia": "Cuidadores del Agua"},
            {"fecha": "2026-08-26", "titulo_instancia": "Cigoñinos de Alcalá"},
            {"fecha": "2026-08-27", "titulo_instancia": "Cuidadores del Agua"},
            {"fecha": "2026-08-28", "titulo_instancia": "Cigoñinos de Alcalá"},
            {"fecha": "2026-08-29", "titulo_instancia": "Cuidadores del Agua"},
            {"fecha": "2026-08-30", "titulo_instancia": "Cigoñinos de Alcalá"},
        ],
    },
    {
        "id": "baile_mayores",
        "titulo": "Baile para nuestros mayores",
        "categoria": "tradicion",
        "organizador_tipo": "ayuntamiento",
        "venue_id": "plaza_cervantes",
        "hora_texto": "21:00 h.",
        "instancias": [{"fecha": d} for d in
            ["2026-08-23", "2026-08-24", "2026-08-25", "2026-08-26", "2026-08-27"]],
        "notas_serie": "No confirmado más allá del 27 en el texto disponible; revisar días 28-30.",
    },
    {
        "id": "las_noches_en_el_parque",
        "titulo": "Las Noches en el Parque",
        "categoria": "musica",
        "organizador_tipo": "ayuntamiento",
        "venue_id": "parque_sementales",
        "hora_texto": "22:00 h.",
        "instancias": [
            {"fecha": "2026-08-23", "titulo_instancia": "Agrupación de Zarzuela Alcalá de Henares — 'Zarzuela y más'"},
            {"fecha": "2026-08-24", "titulo_instancia": "Juanjo Espinosa — Tributo a los 2000 'Generación Milenial'"},
            {"fecha": "2026-08-25", "titulo_instancia": "Manuel Alejandro presenta 'Vuelve' (homenaje a Nino Bravo)"},
            {"fecha": "2026-08-26", "titulo_instancia": "Diego Larrea presenta 'Despierta'"},
            {"fecha": "2026-08-27", "titulo_instancia": "Sonia Andrade presenta 'Así canto yo'"},
            {"fecha": "2026-08-28", "titulo_instancia": "Patricia Velasco presenta 'Noches de Copla'"},
            {"fecha": "2026-08-29", "titulo_instancia": "Concierto de The Fábula", "hora_texto": "22:00 h."},
            {"fecha": "2026-08-29", "titulo_instancia": "Concierto de Formula Pop", "hora_texto": "23:45 h."},
        ],
    },
    {
        "id": "las_noches_del_patio",
        "titulo": "Las Noches del Patio",
        "categoria": "danza",
        "organizador_tipo": "ayuntamiento",
        "venue_id": "patio_santo_tomas",
        "hora_texto": "22:00 h.",
        "precio_tipo": "pago",
        "venta_entradas": "Teatro Salón Cervantes (taquilla) y culturalcala.com desde el 18 de agosto; máx. 5 entradas por persona",
        "instancias": [
            {"fecha": "2026-08-23", "titulo_instancia": "Ballet Flamenco Cristian Pérez — 'Flamencos'"},
            {"fecha": "2026-08-24", "titulo_instancia": "Cía. de Danza Española Camino de Vuelta — 'Danza y Palabra'"},
            {"fecha": "2026-08-25", "titulo_instancia": "Esquivel presenta 'En un lugar de la danza'"},
            {"fecha": "2026-08-26", "titulo_instancia": "Ballet Albéniz — 'El Quijote en clave de mujer – Suite Flamenco'"},
            {"fecha": "2026-08-27", "titulo_instancia": "Cía. de Danza Azucena Rodríguez — 'Raíces en movimiento'"},
            {"fecha": "2026-08-28", "titulo_instancia": "Ensemble Sapere Aude (Juventudes Musicales de Alcalá) — 'España Pintoresca'"},
            {"fecha": "2026-08-29", "titulo_instancia": "Cía. de Danza Pilar Barbancho — 'El vestidor del maestro'"},
        ],
    },
    {
        "id": "aldonza_la_encarada",
        "titulo": "Aldonza, la Encarada",
        "categoria": "teatro",
        "organizador_tipo": "compania_artistica",
        "organizador_nombre": "Cía. A Scena Teatro (dir. Miguel Ángel Simal)",
        "venue_id": "escalera_escolapias",
        "precio_tipo": "donativo",
        "precio_monto": 6,
        "descripcion": "A beneficio de la restauración de la Escalera Monumental de las Escolapias "
                       "y futuro museo del fotógrafo del s. XIX Jean Laurent. Venta desde las 18:00 h "
                       "en el propio espacio y reservas en 626 418 082 / 680 524 385.",
        "instancias": [
            {"fecha": "2026-08-22", "hora_texto": "19:00 y 21:00 h."},
            {"fecha": "2026-08-23", "hora_texto": "19:00 y 21:00 h."},
            {"fecha": "2026-08-24", "hora_texto": "19:00 h."},
            {"fecha": "2026-08-25", "hora_texto": "19:00 h."},
            {"fecha": "2026-08-26", "hora_texto": "19:00 h."},
            {"fecha": "2026-08-27", "hora_texto": "19:00 y 21:00 h."},
            {"fecha": "2026-08-28", "hora_texto": "19:00 y 21:00 h."},
            {"fecha": "2026-08-29", "hora_texto": "19:00 y 21:00 h."},
            {"fecha": "2026-08-30", "hora_texto": "19:00 h."},
        ],
        "notas_serie": "Función diaria del 22 al 30 excepto que el 24 y 25 son pase único a las 19:00 h.",
    },
    {
        "id": "patrimonio_luz_luna",
        "titulo": "Patrimonio a la Luz de la Luna (visita guiada nocturna)",
        "categoria": "visita_guiada",
        "organizador_tipo": "ayuntamiento",
        "descripcion": "Plazas limitadas. Reserva previa en la Oficina de Turismo de la Capilla del "
                       "Oidor a partir del 20 de agosto. Tel.: 91 889 26 94 y 91 881 06 34.",
        "precio_tipo": "no_especificado",
        "instancias": [
            {"fecha": "2026-08-24", "hora_texto": "22:00 h.", "venue_id": "recinto_amurallado",
             "titulo_instancia": "Recinto Amurallado"},
            {"fecha": "2026-08-25", "hora_texto": "22:00 h.", "venue_id": "ayuntamiento",
             "titulo_instancia": "Palacio Consistorial"},
            {"fecha": "2026-08-26", "hora_texto": "22:00 h.", "venue_id": "casa_hippolytus",
             "titulo_instancia": "Casa de Hippolytus"},
        ],
        "notas_serie": "Solo confirmadas 3 fechas en el texto disponible; el programa podría "
                        "incluir más monumentos en días no cubiertos por este extracto.",
    },
    {
        "id": "taller_corresponsabilidad",
        "titulo": "Taller infantil en familia para fomentar la corresponsabilidad",
        "categoria": "infantil",
        "organizador_tipo": "ayuntamiento",
        "organizador_nombre": "Concejalía de Igualdad (Plan Corresponsable)",
        "instancias": [
            {"fecha": "2026-08-22", "hora_texto": "19:30 h.", "venue_id": "recinto_ferial"},
            {"fecha": "2026-08-23", "hora_texto": "11:30 h.", "venue_id": "parque_odonnell"},
            {"fecha": "2026-08-23", "hora_texto": "19:30 h.", "venue_id": "recinto_ferial"},
            {"fecha": "2026-08-24", "hora_texto": "11:30 h.", "venue_id": "parque_odonnell"},
            {"fecha": "2026-08-24", "hora_texto": "19:30 h.", "venue_id": "recinto_ferial"},
            {"fecha": "2026-08-25", "hora_texto": "11:30 h.", "venue_id": "parque_odonnell"},
            {"fecha": "2026-08-25", "hora_texto": "19:30 h.", "venue_id": "recinto_ferial"},
            {"fecha": "2026-08-26", "hora_texto": "11:30 h.", "venue_id": "parque_odonnell"},
            {"fecha": "2026-08-26", "hora_texto": "19:30 h.", "venue_id": "recinto_ferial"},
            {"fecha": "2026-08-27", "hora_texto": "11:30 h.", "venue_id": "parque_odonnell"},
            {"fecha": "2026-08-27", "hora_texto": "19:30 h.", "venue_id": "recinto_ferial"},
            {"fecha": "2026-08-28", "hora_texto": "11:30 h.", "venue_id": "parque_odonnell"},
            {"fecha": "2026-08-28", "hora_texto": "19:30 h.", "venue_id": "recinto_ferial"},
            {"fecha": "2026-08-29", "hora_texto": "11:30 h.", "venue_id": "parque_odonnell"},
            {"fecha": "2026-08-29", "hora_texto": "19:30 h.", "venue_id": "recinto_ferial"},
            {"fecha": "2026-08-30", "hora_texto": "11:30 h.", "venue_id": "parque_odonnell"},
        ],
    },
    {
        "id": "teatro_en_ferias",
        "titulo": "Teatro en Ferias",
        "categoria": "teatro",
        "organizador_tipo": "ayuntamiento",
        "venue_id": "teatro_salon_cervantes",
        "precio_tipo": "pago",
        "venta_entradas": "Taquilla Teatro Salón Cervantes y www.culturalcala.es",
        "instancias": [
            {"fecha": "2026-08-21", "hora_texto": "21:00 h.",
             "titulo_instancia": "La Pasión Infinita (dir. Jose Troncoso; Pepón Nieto, Claudio Tolcachir, "
                                  "Ana Labordeta, Avelino Piedad; pianista Lola Barroso)"},
            {"fecha": "2026-08-22", "hora_texto": "21:00 h.", "titulo_instancia": "La Pasión Infinita"},
            {"fecha": "2026-08-23", "hora_texto": "19:00 y 21:30 h.", "titulo_instancia": "Alcalá Comedy Show"},
            {"fecha": "2026-08-26", "hora_texto": "21:00 h.",
             "titulo_instancia": "GOOL (dir. David Ottone y Fidel Fernández, autor YLLANA)"},
            {"fecha": "2026-08-27", "hora_texto": "21:00 h.", "titulo_instancia": "GOOL"},
            {"fecha": "2026-08-28", "hora_texto": "21:00 h.",
             "titulo_instancia": "Canadá (dir. Borja Rodríguez; Santiago Molero, Alberto Amarilla, "
                                  "Anabel Maurín, Mario Alberto Díez)"},
            {"fecha": "2026-08-29", "hora_texto": "19:00 y 21:30 h.",
             "titulo_instancia": "Mejor no decirlo (dir. Claudio Tolcachir; Imanol Arias, María Barranco)"},
            {"fecha": "2026-08-30", "hora_texto": "19:00 h.", "titulo_instancia": "Mejor no decirlo"},
        ],
    },
]

if __name__ == "__main__":
    total_instancias = sum(len(s["instancias"]) for s in RECURRING_SERIES)
    print(f"Series recurrentes: {len(RECURRING_SERIES)}")
    print(f"Total instancias generadas: {total_instancias}")
