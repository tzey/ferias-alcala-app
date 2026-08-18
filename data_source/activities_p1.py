# -*- coding: utf-8 -*-
"""
Actividades únicas / no recurrentes — Parte 1: Viernes 21 a Lunes 24.
Se excluyen aquí las actividades ya cubiertas por recurring_series.py
(Aldonza, Teatro en Ferias, Noches en el Parque/Patio, pasacalles diario de
gigantes, Fiesta de la Espuma, Juegos Desenchufados, hinchables rotativo,
Cigoñinos/Cuidadores del Agua, Baile para mayores, Taller de corresponsabilidad,
Splash tobogán).
"""

def A(fecha, hora, titulo, categoria, venue_id=None, venue_texto=None,
      org_tipo="ayuntamiento", org=None, desc="", precio_tipo="no_especificado",
      precio_monto=None, edad=None, aforo=None, inscripcion=None, entradas=None,
      tags=None, fecha_fin=None, notas=None):
    return dict(fecha=fecha, fecha_fin=fecha_fin, hora_texto=hora, titulo=titulo,
                categoria=categoria, venue_id=venue_id, venue_texto=venue_texto,
                organizador_tipo=org_tipo, organizador_nombre=org, descripcion=desc,
                precio_tipo=precio_tipo, precio_monto=precio_monto, edad=edad,
                aforo=aforo, inscripcion=inscripcion, venta_entradas=entradas,
                tags=tags or [], notas=notas)

ACTIVITIES_P1 = [

    # ---------- VIERNES 21 ----------
    A("2026-08-21", "19:00 h.", "Pregón Infantil", "institucional",
      venue_texto="Carpa de la Peña El Desbarajuste, Recinto Ferial",
      org_tipo="pena", org="el_desbarajuste",
      desc="Inicio de las fiestas con el pregonero infantil. Recomendable traer botella de agua."),

    A("2026-08-21", "22:00 h.", "Open Party — apertura de ferias", "fiesta_nocturna",
      venue_texto="Carpa de la Peña Los Bufones, Recinto Ferial",
      org_tipo="pena", org="los_bufones",
      desc="Fiesta de apertura con 'Bufons Brother' animando el ambiente.",
      tags=["solo_peñistas"]),

    # ---------- SÁBADO 22 ----------
    A("2026-08-22", "9:00 h.", "II Circuito de Marcha Nórdica al Casco Histórico", "deporte",
      venue_texto="Salida: Parque O'Donnell (estatua del pato Donald)",
      org_tipo="pena", org="los_jardineros",
      desc="Deporte cardiosaludable apto para cualquier edad y condición física. "
           "Recorrido por el casco histórico, foto de grupo final en la estatua de Cervantes."),

    A("2026-08-22", "17:00 h.", "Charanga 'Patxaran'", "musica",
      venue_texto="Salida desde Ronda Pescadería 31, recorrido por el centro",
      org_tipo="pena", org="el_pito"),

    A("2026-08-22", "18:00 a 21:00 h.", "Pasacalles con charanga IPLACEA", "musica",
      venue_texto="Recorrido por el Casco Histórico",
      org_tipo="pena", org="los_pichis"),

    A("2026-08-22", "19:15 h.", "Ofrenda floral al Cristo de las Peñas", "religioso",
      venue_texto="Iglesia del Convento de las Carmelitas Descalzas, Calle Imagen",
      org_tipo="sin_especificar"),

    A("2026-08-22", "19:30 h.", "XXXIX Elección de Míster Damo Ferias 2026", "fiesta_nocturna",
      venue_id="plaza_cervantes", org_tipo="pena", org="el_hormigon",
      edad="Mayores de 18 años", inscripcion="Desde las 19:00 h en el lugar"),

    A("2026-08-22", "20:30 h.", "Presentación de las Damas de Ferias", "institucional",
      venue_id="ayuntamiento"),

    A("2026-08-22", "21:15 h.", "Colocación del estandarte de las peñas en el balcón del Ayuntamiento",
      "institucional", venue_id="ayuntamiento"),

    A("2026-08-22", "21:30 h.", "Pregón de las Ferias 2026", "institucional",
      venue_id="plaza_cervantes", org_tipo="club_asociacion",
      org="APHISA (Asociación de Alcalá de Henares para la Discapacidad Intelectual)"),

    A("2026-08-22", "22:45 h.", "Concierto a cargo de Gizzard", "musica", venue_id="plaza_cervantes"),

    A("2026-08-22", "23:00 h.", "Los Conciertos de la Muralla: Loquillo", "musica",
      venue_id="recinto_amurallado", precio_tipo="pago",
      desc="Apertura de puertas 20:30 h. Ciclonautas 21:30 h. Loquillo 23:00 h.",
      entradas="www.losconciertosdelamuralla.com"),

    A("2026-08-22", "23:00 h.", "Fiesta Pop Rock Indie 20 de Abril", "fiesta_nocturna",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_gladiadores",
      desc="En colaboración con Bar de Copas 20 de Abril."),

    A("2026-08-22", "23:00 h.", "Fiesta Remember (Demon y Michael Lapp)", "fiesta_nocturna",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_bufones"),

    A("2026-08-22", "23:45 h.", "Gran Concierto de Efecto Pasillo + sesión DJ Xtinson", "musica",
      venue_id="plaza_cervantes"),

    A("2026-08-22", "0:00 h.", "Retro by DJ Xavy", "fiesta_nocturna",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_doblones",
      desc="Set especial de 5 horas de música Remember."),

    A("2026-08-22", "0:00 h.", "DJ Mi Menda", "fiesta_nocturna",
      venue_texto="C.C. Boisan, C/ Fernán Falcón — local Peña El Juglar",
      org_tipo="pena", org="el_juglar"),

    # ---------- DOMINGO 23 ----------
    A("2026-08-23", "9:00 h.", "Petanca — Torneo Ferias y Fiestas 2026", "deporte",
      venue_id="boulodromo", org_tipo="club_asociacion", org="C.P. y B. Complutense",
      inscripcion="Hasta el 22 de agosto al tel. 608 780 085; hasta las 8:30 h del día 23 en la sede del club"),

    A("2026-08-23", "10:00 h.", "7ª Edición Doblon Classic 2026 (coches clásicos)", "tradicion",
      venue_id="plaza_paloma", org_tipo="pena", org="los_doblones",
      desc="Exposición de coches clásicos 10:00-16:00 h, visita cultural guiada 'Rimas y Leyendas' "
           "y almuerzo en el Hotel Complutum a las 14:00 h. Beneficios a la Fundación Blas Méndez "
           "Ponce (Ayuda al Niño Oncológico).",
      precio_tipo="pago", precio_monto=15,
      inscripcion="Hasta el 18 de agosto en losdoblonesdealcala.com; el día del evento hasta las 9:30 h",
      tags=["benefico"]),

    A("2026-08-23", "10:00 a 13:00 h.", "Tiro con arco (puertas abiertas)", "deporte",
      venue_id="tiro_arco", org_tipo="club_asociacion", org="Club Sagitta",
      edad="Mínimo 8 años"),

    A("2026-08-23", "10:30 h.", "Motoalmuerzo", "tradicion",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_presidiarios",
      desc="9:30 h inscripciones y desayuno; 10:30 h ruta moto-turística por Alcalá y "
           "pueblos de alrededor; a la vuelta, barbacoa XXL.",
      edad="Requiere carnet de conducir motocicleta (según legislación vigente)"),

    A("2026-08-23", "11:00 h.", "Concurso de disfraces", "infantil", venue_id="plaza_cervantes",
      org_tipo="pena", org="el_quijote", edad="0-12 años acompañados de adultos",
      inscripcion="10:00-11:00 h en el lugar", desc="Premios para ganadores, chuches para todos."),

    A("2026-08-23", "12:00 h.", "Concurso de dibujo infantil", "infantil", venue_id="plaza_cervantes",
      org_tipo="pena", org="los_vikingos", inscripcion="30 min antes en el lugar",
      edad="Desde infantil hasta primeros cursos de ESO"),

    A("2026-08-23", "13:30 h.", "Vermut benéfico (peñas festivas)", "gastronomia_solidario",
      venue_id="plaza_cervantes", org_tipo="pena", org="varias (coordinadas)",
      desc="A beneficio de APHISA. Donativo 2 €; sorteo de cestas de productos gastronómicos.",
      precio_tipo="donativo", precio_monto=2, tags=["benefico"]),

    A("2026-08-23", "17:30 h.", "El Golpetazo", "infantil", venue_id="plaza_paloma",
      org_tipo="pena", org="el_golpe",
      desc="Carrera sobre lona deslizante con agua.", edad="A partir de 5 años",
      inscripcion="30 min antes en el lugar"),

    A("2026-08-23", "18:00 h.", "Torneo de Mus", "tradicion", venue_texto="Sede Peña El Cazo, C/ Siete Esquinas 13",
      org_tipo="pena", org="el_cazo", edad="Mayores de 18 años",
      desc="Premios a las dos parejas finalistas; partidas al mejor de 3, a 30 puntos.",
      inscripcion="Desde 30 min antes"),

    A("2026-08-23", "18:00 h.", "Carrera del Euro", "tradicion", venue_id="plaza_cervantes",
      org_tipo="pena", org="el_woky", desc="A beneficio de la Hermandad del Carmen de Alcalá.",
      tags=["benefico"]),

    A("2026-08-23", "18:30 h.", "Grillifutbol 3x3", "deporte", venue_id="polideportivo_el_val",
      org_tipo="pena", org="los_grillaos", edad="Mayores de 16 años",
      desc="Partidos rápidos de 3 contra 3, 5 minutos por partido.",
      inscripcion="QR en carteles / Instagram de la peña, hasta completar aforo"),

    A("2026-08-23", "19:00 h.", "V Torneo Aviones de Papel", "infantil",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_gladiadores",
      desc="Categoría infantil (menores de 18) y adultos. Avión hecho de casa, tamaño A4 de 80 g. "
           "Premios a tiempo de vuelo, distancia y diseño más original."),

    A("2026-08-23", "19:00 h.", "Pasacalles con charanga", "musica",
      venue_texto="Desde Plaza de los Santos Niños hasta la carpa de la peña en el Recinto Ferial",
      org_tipo="pena", org="los_abejorros"),

    A("2026-08-23", "19:00 h.", "Bocadillos para todos (merienda solidaria)", "gastronomia_solidario",
      venue_id="plaza_cervantes", org_tipo="pena", org="los_vikingos",
      desc="Venta a 2 € a beneficio de la Asociación ASTEA Henares (familias con TEA).",
      precio_tipo="pago", precio_monto=2, tags=["benefico"]),

    A("2026-08-23", "19:00 h.", "Pasacalles por el casco histórico", "tradicion",
      org_tipo="club_asociacion", org="Asociación Jóvenes Giganteros y Cabezudos 'Los Pequeñantes'",
      notas="GAP REAL DEL PROGRAMA: a diferencia de los demás días, aquí el PDF no detalla "
            "el recorrido calle a calle, solo dice 'por el casco histórico'."),

    A("2026-08-23", "20:00 h.", "Quedada de ritmos latinos y concurso de Salsa&Bachata (sorteo de parejas)",
      "musica", venue_id="plaza_paloma", org_tipo="club_asociacion", org="Taller de Danza de Alcalá",
      desc="Con Esperanza&Rodrigo y amigos."),

    A("2026-08-23", "20:00 h.", "Pasacalles con charanga 'Los de la Cruz'", "musica",
      venue_texto="Recorrido por el casco histórico", org_tipo="pena", org="el_hormigon, puerta_alcala"),

    A("2026-08-23", "20:00 h.", "Pasacalles con Batucada 'En Clave de Samba'", "musica",
      venue_texto="Desde Plaza de los Santos Niños hasta Plaza de Cervantes (Calle Mayor)",
      org_tipo="pena", org="los_jardineros"),

    A("2026-08-23", "20:00 h.", "Concierto en directo de rumba y flamenco (Óscar Moral y Edu Muñoz)",
      "musica", venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_doblones"),

    A("2026-08-23", "20:30 h.", "Bingo Show", "fiesta_nocturna",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_bufones"),

    A("2026-08-23", "22:00 h.", "Concierto 'The T4 Band'", "musica",
      venue_texto="Sede Peña Los Jardineros, Bar La Paloma", org_tipo="pena", org="los_jardineros",
      desc="Pop-rock 'desde la época de los dinosaurios'."),

    A("2026-08-23", "22:30 h.", "Baile con la Orquesta Cougar", "musica", venue_id="plaza_cervantes"),

    A("2026-08-23", "23:00 h.", "Música de ayer y de hoy, con Fran DJ", "fiesta_nocturna",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_bufones"),

    A("2026-08-23", "23:30 h.", "Fiesta Techno Flamencon con Julio Vega", "fiesta_nocturna",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_grillaos"),

    # ---------- LUNES 24 ----------
    A("2026-08-24", "10:00 h.", "Descubre el Jardín del Hospital de Antezana", "visita_guiada",
      venue_id="hospital_antezana", precio_tipo="pago", precio_monto=4,
      desc="Pases cada 20 min, máx. 25 personas por pase. Recorrido: patio mudéjar (s.XV), "
           "jardín del Hospital, jardín del Boticario y Huerto de los Aromas.",
      inscripcion="visitas@fundacionantezana.es / turismo@fundacionantezana.es"),

    A("2026-08-24", "11:00 h.", "Taller RCP (reanimación cardiopulmonar y desfibrilador)", "institucional",
      venue_id="salon_actos_cultura", org_tipo="club_asociacion",
      org="Centros de Salud Luis Vives y Manuel Merino, con Protección Civil de Alcalá",
      desc="Actividad del proceso participativo de propuestas ciudadanas 2026.",
      edad="Mayores de edad", aforo="Plazas limitadas",
      inscripcion="eduduedominguez@gmail.com"),

    A("2026-08-24", "11:00 h.", "Acto de reconocimiento al torero Héctor Gutiérrez (Copa Chenel 2026)",
      "institucional", venue_id="ayuntamiento", precio_tipo="gratis", aforo="Entrada libre hasta completar aforo"),

    A("2026-08-24", "11:00 h.", "Juego de las sillas", "infantil", venue_id="plaza_cervantes",
      org_tipo="pena", org="el_quijote", edad="4-12 años con adulto",
      inscripcion="10:00-11:00 h en el lugar"),

    A("2026-08-24", "11:30 h.", "Pañuelo (juego tradicional)", "infantil",
      venue_texto="Barrio Venecia, esquina C/ Gran Canal con C/ Río Miño",
      org_tipo="pena", org="el_encierro", edad="A partir de 5 años",
      inscripcion="30 min antes en el lugar"),

    A("2026-08-24", "11:30 h.", "Atrapa al Bufón", "infantil",
      venue_texto="Calle Pedro Gumiel, de Plaza de Cervantes a Plaza San Diego",
      org_tipo="pena", org="el_cazo", edad="Hasta 12 años",
      inscripcion="Desde las 11:00 h", desc="Diplomas y chuches para todos."),

    A("2026-08-24", "13:30 h.", "Vermut (Peñas Los Vikingos, Los Presidiarios y Los Bufones)",
      "gastronomia_solidario", venue_id="plaza_cervantes",
      org_tipo="pena", org="los_vikingos, los_presidiarios, los_bufones"),

    A("2026-08-24", "16:30 h.", "XVI Torneo de Pádel Ferias y Fiestas de Alcalá 2026 Renault Autocarpe",
      "deporte", venue_id="padel_indoor_argentina", org_tipo="club_asociacion", org="Padel Indoor Alcalá",
      desc="Del 24 al 29 de agosto, 16:30-24:00 h, en Pádel Indoor Alcalá Cisneros y Pádel Indoor "
           "Alcalá. Finales el sábado 29 en Pádel Indoor Alcalá.",
      fecha_fin="2026-08-29", inscripcion="info@padelindooralcala.es"),

    A("2026-08-24", "18:00 h.", "Fútbol Tenis", "deporte", venue_id="plaza_paloma",
      org_tipo="pena", org="el_juglar", inscripcion="Desde las 17:30 h, hasta completar aforo"),

    A("2026-08-24", "18:30 h.", "Tragabolas", "infantil", venue_id="plaza_cervantes",
      org_tipo="pena", org="puerta_alcala",
      desc="Tumbado en un patín, coger tantas bolas como puedas de los barreños.",
      edad="Infantil 5-14 años y adulto desde 15 años", inscripcion="Desde las 18:00 h"),

    A("2026-08-24", "18:30 h.", "Gymkana acuática", "infantil",
      venue_texto="Jardín de las Palabras, Huerto de los Leones",
      org_tipo="pena", org="los_pichis", edad="4-12 años",
      inscripcion="Media hora antes", desc="Imprescindible calzado cerrado."),

    A("2026-08-24", "19:00 h.", "Canta y juega con nosotros", "infantil",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_abejorros",
      desc="Canciones infantiles (Cantajuegos, Pica Pica, Lulí Pampín...)."),

    A("2026-08-24", "19:00 h.", "Taller de Sevillanas", "tradicion",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="el_hormigon",
      desc="En colaboración con Casa de Andalucía.", edad="A partir de 12 años"),

    A("2026-08-24", "19:00 h.", "Fiesta de las Asociaciones", "gastronomia_solidario",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_vikingos",
      desc="Merienda con familias de asociaciones de diversidad funcional.", tags=["benefico"]),

    A("2026-08-24", "19:00 h.", "Carrera de Correpasillos", "infantil", venue_id="plaza_cervantes",
      org_tipo="pena", org="el_pito", edad="3-8 años",
      inscripcion="30 min antes", desc="Necesario llevar correpasillos propio."),

    A("2026-08-24", "19:00 h.", "Juego de la tiza", "infantil",
      venue_id="capilla_oidor_exposiciones", org_tipo="pena", org="los_grillaos",
      edad="3-12 años", desc="Pintar con tizas sobre cartulinas."),

    A("2026-08-24", "19:00 h.", "Torneo de Sitting Voley", "deporte", venue_id="plaza_cervantes",
      org_tipo="pena", org="los_reincidentes",
      desc="Con el Club Voleibol Alcalá: exhibición de deporte inclusivo y torneo 'Rey de la Pista' "
           "por equipos de 4.", edad="A partir de 6 años", tags=["deporte_inclusivo"]),

    A("2026-08-24", "19:00 h.", "Grilligrafitis (final concurso de grafitis)", "tradicion",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_grillaos",
      edad="Mayores de 18 años"),

    A("2026-08-24", "19:00 h.", "Castillo Bufón (hinchable)", "infantil",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_bufones",
      edad="3-12 años"),

    A("2026-08-24", "19:00 h.", "Concurso Tiro al Nido", "infantil", venue_id="plaza_cervantes",
      org_tipo="pena", org="el_nido", edad="4-10 años", inscripcion="30 min antes"),

    A("2026-08-24", "19:00 h.", "XXII Carrera de Velocidad sobre 90 Varas Castellanas", "deporte",
      venue_texto="C/ Libreros, desde C/ Nebrija hasta C/ Tinte", org_tipo="pena", org="los_jardineros",
      desc="Categorías Senior M/F, Infantil Mixta (hasta 11 años), Juvenil (12-15) y Especial Peñista. "
           "Premios gastronómicos.", inscripcion="17:30-18:30 h en el lugar de la prueba"),

    A("2026-08-24", "19:00 h.", "Pasacalles 'Los Pequeñantes'", "tradicion",
      org_tipo="club_asociacion", org="Asociación Jóvenes Giganteros y Cabezudos 'Los Pequeñantes'",
      venue_texto="Recorrido: Plaza Cervantes, C/ San Julián, Ronda de Pescadería, Puerta del Vado, "
                   "C/ Damas, C/ Tercia, Plaza de los Santos Niños, C/ Escritorios, C/ Santa Úrsula, Plaza Cervantes"),

    A("2026-08-24", "19:30 h.", "Friki hasta la tumba (trivial por equipos)", "tradicion",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_sepultureros",
      desc="Cine, series, videojuegos, cómics y música rock.", inscripcion="15 min antes"),

    A("2026-08-24", "19:30 h.", "Teatro infantil: 'Los Tres Mosqueteros'", "teatro",
      venue_id="plaza_palacio", org_tipo="pena", org="el_desbarajuste",
      desc="En colaboración con la compañía Duelos y Quebrantos. Termina con juego de agua.",
      edad="2-12 años"),

    A("2026-08-24", "19:30 h.", "Concurso de Tartas", "gastronomia_solidario",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="el_golpe",
      edad="A partir de 5 años", inscripcion="30 min antes"),

    A("2026-08-24", "20:00 h.", "Tardeo Flamenco con Adán Carrón", "musica",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_gladiadores",
      desc="Concierto de 90 minutos de flamenco en directo."),

    A("2026-08-24", "20:00 h.", "Presi›n›Catch", "fiesta_nocturna",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_presidiarios",
      desc="Torneo de guerreros/as americanos en lona de piscina mojada. Premio: 3 litros de cubata.",
      edad="Mayores de 18 años", inscripcion="19:30 h en la carpa"),

    A("2026-08-24", "21.30 h.", "Concurso de Bachata (con clases previas)", "musica",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_abejorros",
      desc="Clases de Vibrarte Dance Studio y 360 Studio Danza, después concurso con premios."),

    A("2026-08-24", "23:00 h.", "Fiesta Reggaeton Old School (Mambo Brothers)", "fiesta_nocturna",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_bufones"),

    A("2026-08-24", "23:00 h.", "Fiesta Techno-Flamenco by Alejandro Elices", "fiesta_nocturna",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_gladiadores"),

    A("2026-08-24", "0:00 h.", "DJ Sergio Blasco", "fiesta_nocturna",
      venue_texto="Sede Peña El Pito, Ronda Pescadería 31", org_tipo="pena", org="el_pito"),
]

if __name__ == "__main__":
    print(f"Actividades P1 (21-24 agosto): {len(ACTIVITIES_P1)}")
