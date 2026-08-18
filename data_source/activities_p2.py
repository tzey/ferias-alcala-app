# -*- coding: utf-8 -*-
"""Actividades únicas — Parte 2: Martes 25 a Jueves 27."""
from activities_p1 import A

ACTIVITIES_P2 = [

    # ---------- MARTES 25 ----------
    A("2026-08-25", "11:00 h.", "Gran Torneo Multitudinario de Mus", "tradicion",
      venue_id="plaza_palacio", org_tipo="club_asociacion", org="Asociación Madrileña de Mus",
      inscripcion="Del 1 al 23 de agosto (o hasta cupo) en la Oficina de Turismo de la Capilla del Oidor"),

    A("2026-08-25", "11:00 h.", "Mini Olimpiadas con almuerzo solidario", "deporte",
      venue_texto="Barrio Venecia, plaza esquina C/ Gran Canal con C/ Río Miño",
      org_tipo="pena", org="el_encierro",
      desc="Salto de longitud, salto de altura, lanzamiento, obstáculos, velocidad. Almuerzo "
           "solidario a 2 € a favor de la Fundación Astier Centro San José.",
      edad="A partir de 6 años", precio_tipo="donativo", precio_monto=2,
      inscripcion="30 min antes en el lugar", tags=["benefico"]),

    A("2026-08-25", "11:30 h.", "Tintapañuelos", "infantil", venue_texto="Parque de la Juventud",
      org_tipo="pena", org="el_golpe", desc="Decorar pañuelos de forma creativa."),

    A("2026-08-25", "11:30 h.", "Gymkana Infantil 'El Hormiguero'", "infantil",
      venue_texto="Plaza de San Diego, frente a la Universidad",
      org_tipo="pena", org="el_hormigon", edad="0-12 años con adultos",
      precio_tipo="gratis", desc="Chuches para todos, no requiere inscripción."),

    A("2026-08-25", "13:30 h.", "Vermut (Peñas El Hormigón, Jardineros, El Cazo y Los Gladiadores)",
      "gastronomia_solidario", venue_id="plaza_cervantes",
      org_tipo="pena", org="el_hormigon, los_jardineros, el_cazo, los_gladiadores"),

    A("2026-08-25", "13:30 h.", "Migas benéficas y sangría", "gastronomia_solidario",
      venue_id="plaza_cervantes", org_tipo="pena", org="los_jardineros",
      precio_tipo="donativo", precio_monto=2, tags=["benefico"]),

    A("2026-08-25", "18:00 h.", "Visita a Residencia Francisco de Vitoria (merienda con mayores)",
      "gastronomia_solidario", venue_id="residencia_francisco_vitoria",
      org_tipo="pena", org="todas las peñas festivas"),

    A("2026-08-25", "18:00 h.", "II Campeonato de Brisca", "tradicion",
      venue_texto="Sede Peña Los Jardineros, Bar La Paloma", org_tipo="pena", org="los_jardineros",
      desc="Por parejas, máximo 64 jugadores, eliminatorias por sorteo.",
      inscripcion="1 hora antes en la sede de la peña"),

    A("2026-08-25", "18:00 a 20:00 h.", "Baloncesto 3x3 (Benjamín y Alevín)", "deporte",
      venue_id="pabellon_espartales", org_tipo="club_asociacion", org="Baloncesto Alcalá"),

    A("2026-08-25", "18:30 h.", "Frikigol", "infantil", venue_id="plaza_cervantes",
      org_tipo="pena", org="puerta_alcala", edad="A partir de 5 años",
      desc="Meter el balón por uno de los agujeros de la portería.",
      inscripcion="30 min antes en el lugar"),

    A("2026-08-25", "19:00 h.", "VI Torneo de Tute", "tradicion",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_gladiadores",
      edad="Mayores de 15 años"),

    A("2026-08-25", "19:00 h.", "Pasacalles con Charanga Iplacea", "musica", venue_id="plaza_cervantes",
      org_tipo="pena", org="los_doblones, el_encierro"),

    A("2026-08-25", "19:00 h.", "Concurso de Tiros Libres", "deporte",
      venue_texto="Pistas de baloncesto del Barrio Venecia", org_tipo="pena", org="los_abejorros",
      desc="3 categorías: infantil (hasta 10), junior (11-16), senior (17+). Cupo 25 por categoría.",
      inscripcion="Hasta 15 min antes"),

    A("2026-08-25", "19:00 h.", "Grillarcilla (escultura en arcilla)", "infantil",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_grillaos",
      edad="3-12 años"),

    A("2026-08-25", "19:00 h.", "Pasacalles 'Los Pequeñantes'", "tradicion",
      org_tipo="club_asociacion", org="Asociación Jóvenes Giganteros y Cabezudos 'Los Pequeñantes'",
      venue_texto="Recorrido: Plaza Cervantes, C/ Portilla, Paseo de Pastrana, C/ Luis Vives, "
                   "C/ Ronda Fiscal, C/ Gran Canal, C/ Carmen Descalzo, C/ Colegios, Plaza Cervantes"),

    A("2026-08-25", "19:15 h.", "V Campeonato de Parchís por parejas", "tradicion",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="el_hormigon",
      desc="Hasta 32 parejas.", edad="Mayores de 6 años",
      inscripcion="Desde las 18:15 h en la puerta del recinto ferial de la Plaza de la Juventud"),

    A("2026-08-25", "19:30 h.", "Cervecharanga (charanga Xplosion)", "musica",
      venue_texto="Recorrido por el Casco Histórico hasta el Recinto Ferial",
      org_tipo="pena", org="los_bufones, los_vikingos, los_presidiarios"),

    A("2026-08-25", "20:00 h.", "Taller y exhibición de Cheerleading", "deporte",
      venue_id="plaza_cervantes", org_tipo="pena", org="el_cazo",
      inscripcion="Desde las 19:30 h", desc="Diplomas y chuches para todos, todas las edades."),

    A("2026-08-25", "20:30 a 0:00 h.", "Baloncesto 3x3 (Infantil, Cadete, Junior)", "deporte",
      venue_id="pabellon_espartales", org_tipo="club_asociacion", org="Baloncesto Alcalá"),

    A("2026-08-25", "20:30 h.", "Espectáculo de danzas orientales y tribales", "danza",
      venue_texto="Sede Peña Los Jardineros, Bar La Paloma", org_tipo="pena", org="los_jardineros",
      desc="Escuela de danza Espiral."),

    A("2026-08-25", "22:00 h.", "Baile con la Orquesta Chicas de la Habana", "musica",
      venue_id="plaza_cervantes", desc="Noche de ritmos latinos, master class con DJ y animador."),

    A("2026-08-25", "23:00 h.", "Música de ayer y de hoy, con Fran DJ", "fiesta_nocturna",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_bufones"),

    A("2026-08-25", "23:30 h.", "Fiesta Remember 'Doblón-Remember' (DJ Christian White y DJ Pocholo)",
      "fiesta_nocturna", venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_doblones"),

    A("2026-08-25", "23:30 h.", "Noche Techno & Reggaeton (Arzadous)", "fiesta_nocturna",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="el_desbarajuste"),

    # ---------- MIÉRCOLES 26 ----------
    A("2026-08-26", "11:00 h.", "Finales Torneo Multitudinario de Mus", "tradicion",
      venue_texto="Salón de Tapices del Círculo de Contribuyentes, Plaza de Cervantes"),

    A("2026-08-26", "11:00 h.", "Entrenamiento Pirata", "infantil", venue_id="plaza_cervantes",
      org_tipo="pena", org="los_doblones", edad="1-12 años",
      inscripcion="Desde las 10:30 h en Plaza de Cervantes", precio_tipo="gratis",
      desc="Obsequio para todos los participantes."),

    A("2026-08-26", "11:00 h.", "Juegos infantiles tradicionales", "infantil", venue_id="plaza_cervantes",
      org_tipo="pena", org="los_gladiadores",
      desc="Carrera de sacos, pañuelo, carrera de triciclos... con 'Una misión de vida llamada Amaia'.",
      edad="4-12 años"),

    A("2026-08-26", "11:30 h.", "Comilona de flanes", "gastronomia_solidario", venue_id="plaza_cervantes",
      org_tipo="pena", org="los_abejorros",
      desc="3 categorías por edad. Cupo 25 por categoría.", inscripcion="Hasta 15 min antes"),

    A("2026-08-26", "13:30 h.", "Vermut (Peñas El Desbarajuste, Los Abejorros y El Quijote)",
      "gastronomia_solidario", venue_id="plaza_cervantes",
      org_tipo="pena", org="el_desbarajuste, los_abejorros, el_quijote"),

    A("2026-08-26", "17:00 h.", "Mus Grillao", "tradicion",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_grillaos",
      inscripcion="QR en carteles / Instagram, hasta completar aforo"),

    A("2026-08-26", "18:00 h.", "Taller de manualidades y pintacaras", "infantil",
      venue_texto="Sede Peña El Pito, Ronda Pescadería 31", org_tipo="pena", org="el_pito",
      edad="3-12 años", inscripcion="30 min antes"),

    A("2026-08-26", "18:30 h.", "Rugby Bufón: el Rey del Pase", "deporte", venue_id="plaza_cervantes",
      org_tipo="pena", org="los_bufones", desc="Con el Club de Rugby Alcalá.",
      edad="Mayores de 6 años", inscripcion="15 min antes"),

    A("2026-08-26", "18:30 h.", "Tradicional juego de los Chinos", "tradicion",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="el_hormigon",
      edad="Mayores de 18 años", inscripcion="30 min antes"),

    A("2026-08-26", "18:30 h.", "Cubo de Rubik (concurso de velocidad)", "infantil",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="puerta_alcala",
      desc="Categoría infantil 5-15 años, adulto 16+.", inscripcion="Desde las 18:00 h"),

    A("2026-08-26", "19:00 h.", "Pasacalles amenizado con charanga 'Los Elegidos'", "musica",
      venue_texto="Sede Peña Los Jardineros, C/ Cid Campeador 2 (Bar La Paloma) — recorrido peatonal, "
                   "termina en el local a las 22:00 h",
      org_tipo="pena", org="los_jardineros",
      desc="Incluye visita a mayores de la Fundación Antezana."),

    A("2026-08-26", "19:00 h.", "Arrastrafurgonetas", "deporte", venue_id="parking_recinto_ferial",
      org_tipo="pena", org="los_presidiarios", desc="Arrastrar una furgoneta de 2000 kg con arnés.",
      edad="Mayores de 18 años"),

    A("2026-08-26", "19:00 h.", "Rey del Penalti", "deporte", venue_id="plaza_cervantes",
      org_tipo="pena", org="los_pichis", inscripcion="18:30 h", desc="Sin límite de participantes."),

    A("2026-08-26", "19:00 h.", "Homenaje a nuestros mayores (barbacoa)", "gastronomia_solidario",
      venue_texto="Plaza de los Irlandeses", org_tipo="pena", org="el_woky"),

    A("2026-08-26", "19:00 h.", "Gymkhana Reincidente", "infantil",
      venue_texto="Plaza de las Bernardas", org_tipo="pena", org="los_reincidentes",
      edad="8-16 años", inscripcion="web www.reincidentesadh.com hasta 24h antes, "
      "o hasta 30 min antes en el lugar"),

    A("2026-08-26", "19:00 h.", "Cuentacuentos + concurso infantil 'Los Gorros Locos'", "infantil",
      venue_texto="Local de la peña, C/ Siete Esquinas 13", org_tipo="pena", org="el_cazo",
      desc="Traer gorro hecho de casa; merienda posterior para todos."),

    A("2026-08-26", "19:00 h.", "Pasacalles 'Los Pequeñantes'", "tradicion",
      org_tipo="club_asociacion", org="Asociación Jóvenes Giganteros y Cabezudos 'Los Pequeñantes'",
      venue_texto="Recorrido: Plaza Cervantes, C/ Colegios, Plaza Aguadores, Paseo del Val, "
                   "Paseo de la Alameda, C/ Teniente Ruiz, Plaza de los Mártires, C/ San Diego, "
                   "Plaza San Diego, Plaza Cervantes"),

    A("2026-08-26", "19:15 h.", "Water Battle (gymkana de agua)", "infantil",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_sepultureros",
      edad="Hasta 12 años, acompañados de adulto", inscripcion="15 min antes"),

    A("2026-08-26", "20:00 h.", "Concurso de Pulsos (lucha de brazos)", "deporte",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="el_desbarajuste",
      edad="Mayores de edad", inscripcion="1 hora antes"),

    A("2026-08-26", "20:30 h.", "Fútbol Sala — Memorial Cecilio Rodríguez", "deporte",
      venue_id="pabellon_espartales", org_tipo="club_asociacion", org="Club Inter Fútbol Sala",
      desc="Inter Fútbol Sala vs Ciudad de Móstoles, 2ª división."),

    A("2026-08-26", "21:00 h.", "VIII Campeonato de Street Fighter", "fiesta_nocturna",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_vikingos",
      edad="Mayores de 18 años", inscripcion="30 min antes, hasta completar aforo"),

    A("2026-08-26", "21:00 h.", "Clase de baile urbano", "danza",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_presidiarios",
      desc="A cargo de Dance Flow Studio.", aforo="Plazas limitadas",
      inscripcion="Media hora antes"),

    A("2026-08-26", "21:00 h.", "Concierto 'Recuerdos Locos' — Tributo a El Canto del Loco", "musica",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_bufones"),

    A("2026-08-26", "22:30 h.", "Noche de tributos con Camélame (tributo a Camela) + Dj Vitin", "musica",
      venue_id="plaza_cervantes"),

    A("2026-08-26", "22:30 h.", "Concurso de Bachata", "musica",
      venue_texto="C.C. El Boisan, C/ Fernán Falcón — local Peña El Juglar", org_tipo="pena", org="el_juglar",
      desc="Clases previas (Vibrarte Dance Studio, 360 Studio Danza) y concurso amateur/semiprofesional.",
      inscripcion="Desde las 20:30 h en el local"),

    A("2026-08-26", "23:00 h.", "Noche 20 de Abril", "fiesta_nocturna",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_bufones"),

    A("2026-08-26", "23:30 h.", "DJ Bellot", "fiesta_nocturna",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="el_desbarajuste"),

    # ---------- JUEVES 27 ----------
    A("2026-08-27", "11:00 h.", "Moldear arcilla", "infantil", venue_id="plaza_cervantes",
      org_tipo="pena", org="el_quijote", edad="3-12 años con adulto",
      inscripcion="10:00-11:00 h en el lugar"),

    A("2026-08-27", "11:00 h.", "Juegos populares", "infantil", venue_id="plaza_cervantes",
      org_tipo="pena", org="el_pito", edad="3-12 años", inscripcion="30 min antes"),

    A("2026-08-27", "11:30 h.", "Taller infantil de máscaras", "infantil",
      venue_texto="Plaza de San Diego, frente a la Universidad", org_tipo="pena", org="el_hormigon",
      precio_tipo="gratis", edad="0-12 años con adultos"),

    A("2026-08-27", "13:30 h.", "Vermut (Peñas El Woky, Puerta Alcalá, Los Sepultureros y El Nido)",
      "gastronomia_solidario", venue_id="plaza_cervantes",
      org_tipo="pena", org="el_woky, puerta_alcala, los_sepultureros, el_nido"),

    A("2026-08-27", "18:30 h.", "Lanzamiento de la alpargata", "infantil", venue_id="plaza_cervantes",
      org_tipo="pena", org="los_bufones", desc="Dos niveles: 6-12 años y 13+.",
      inscripcion="15 min antes"),

    A("2026-08-27", "18:30 h.", "Tardeo Juglar Beach", "fiesta_nocturna",
      venue_texto="C.C. El Boisan, C/ Fernán Falcón — local Peña El Juglar", org_tipo="pena", org="el_juglar"),

    A("2026-08-27", "19:00 h.", "Tardeo 'Con un Golpe al Pasado'", "fiesta_nocturna",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="el_golpe"),

    A("2026-08-27", "19:00 h.", "VIII Torneo de Futbolín", "deporte",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_gladiadores",
      edad="Mayores de 15 años", inscripcion="19:00 h, comienzo 19:15 h"),

    A("2026-08-27", "19:00 h.", "Fiesta infantil Presidiaria", "infantil",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_presidiarios"),

    A("2026-08-27", "19:00 h.", "Tardeo Indie, con Fran DJ", "fiesta_nocturna",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_bufones"),

    A("2026-08-27", "19:00 h.", "Wokybowling", "infantil", venue_id="plaza_cervantes",
      org_tipo="pena", org="el_woky", edad="3-12 años con adulto", inscripcion="18:30 h"),

    A("2026-08-27", "19:00 h.", "Concurso Press-Banca", "deporte",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_doblones",
      desc="Patrocinado por el gimnasio Wellness 2000.", edad="Mayores de edad",
      inscripcion="30 min antes"),

    A("2026-08-27", "19:00 h.", "Fiesta 'Yo salía por la zona'", "fiesta_nocturna",
      venue_texto="Jardín de las Palabras, antiguo Huerto de los Leones", org_tipo="pena", org="los_reincidentes",
      desc="Fiesta nostálgica años 90. Evento benéfico a favor de la Fundación Astier Centro San José.",
      tags=["benefico"]),

    A("2026-08-27", "19:00 h.", "Comilona de sandías", "gastronomia_solidario",
      venue_id="ruinas_santa_maria", org_tipo="pena", org="el_cazo",
      desc="Morder y tragar sandía sin usar las manos, por edades."),

    A("2026-08-27", "19:00 h.", "Pasacalles 'Los Pequeñantes'", "tradicion",
      org_tipo="club_asociacion", org="Asociación Jóvenes Giganteros y Cabezudos 'Los Pequeñantes'",
      venue_texto="Recorridos: Plaza de los Santos Niños, Cardenal Cisneros, Plaza Puerta de Madrid, "
                   "C/ Demetrio Ducar, Av. Reyes Católicos, C/ Era Honda, Paseo de los Curas, "
                   "C/ Postigo, C/ Victoria, Plaza de los Santos Niños"),

    A("2026-08-27", "19:00 h.", "Batalla de Gallos (freestyle)", "musica",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="el_desbarajuste",
      edad="Mayores de edad", inscripcion="2 horas antes del concurso"),

    A("2026-08-27", "19:30 h.", "Concurso 'Chisnido' de chistes malos", "tradicion",
      venue_texto="Plaza de San Diego", org_tipo="pena", org="el_nido",
      inscripcion="30 min antes", desc="Rondas eliminatorias por temáticas."),

    A("2026-08-27", "19:30 h.", "Guateque infantil", "infantil",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="el_hormigon",
      edad="0-12 años con adultos"),

    A("2026-08-27", "19:30 a 20:30 h.", "Gynkana Popular en Bicicleta", "deporte",
      venue_id="plaza_paloma", org_tipo="club_asociacion", org="Escuela de ciclismo Jesús Rodríguez Magro",
      edad="5-14 años", desc="Requiere bicicleta y casco propios. Sorteos y regalos."),

    A("2026-08-27", "20:00 h.", "The Vikingbeast (lanzar barril de cerveza / rueda de tractor)", "deporte",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_vikingos",
      edad="Mayores de 18 años", inscripcion="1 hora antes"),

    A("2026-08-27", "20:00 h.", "Masterclass de Zumba y Salsation (Natalia Beriguete)", "deporte",
      venue_id="plaza_cervantes", org_tipo="pena", org="los_grillaos"),

    A("2026-08-27", "20:00 h.", "Okalimotxo (juego de la oca con retos)", "tradicion",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_sepultureros",
      edad="Mayores de 18 años", inscripcion="15 min antes"),

    A("2026-08-27", "20:00 h.", "Los Conciertos de la Muralla: Muralla Pop Fest", "musica",
      venue_id="recinto_amurallado", precio_tipo="pago",
      desc="Tributos a Estopa, El Canto del Loco, Pereza y Leiva + DJ Pop Español 90/2000. "
           "Apertura de puertas: 19:00 h.",
      entradas="www.losconciertosdelamuralla.com"),

    A("2026-08-27", "22:00 h.", "Actuación de Edu Anchuelo", "musica",
      venue_texto="Sede Peña Los Jardineros, Bar La Paloma", org_tipo="pena", org="los_jardineros"),

    A("2026-08-27", "22:30 h.", "Baile con la Orquesta Erosión", "musica", venue_id="plaza_cervantes"),

    A("2026-08-27", "22:30 h.", "Concierto David Dcano", "musica",
      venue_texto="Sede Peña El Pito, Ronda Pescadería 31", org_tipo="pena", org="el_pito"),

    A("2026-08-27", "22:30 h.", "Toros: Concurso de Recortes", "taurino", venue_id="plaza_toros",
      precio_tipo="pago",
      desc="Venta de abonos/entradas en taquilla desde el 18 de agosto (10:30-13:30 h y 17:30-20:30 h) "
           "y el día del festejo desde las 10:00 h.",
      entradas="www.loyjor.com y www.bacantix.com"),

    A("2026-08-27", "23:00 h.", "Fiesta '20 de Abril'", "fiesta_nocturna",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_presidiarios"),

    A("2026-08-27", "23:00 h.", "Fiesta 20 Aniversario Techno Flamenco (DJ Alex RMB)", "fiesta_nocturna",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="puerta_alcala",
      notas="20 aniversario de la peña."),

    A("2026-08-27", "23:00 h.", "Fiesta Techno-Flamenco con DJ Moon", "fiesta_nocturna",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_abejorros"),

    A("2026-08-27", "23:30 h.", "Fiesta 'Alicia en el País de las Maravillas'", "fiesta_nocturna",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="el_desbarajuste"),

    A("2026-08-27", "23:55 h.", "La noche en Los Vikingos... Jesús Elices All Night Remember", "fiesta_nocturna",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_vikingos",
      edad="Mayores de 18 años"),

    A("2026-08-28", "2:00 h.", "White Night: con Christian White", "fiesta_nocturna",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_bufones",
      notas="El programa lo lista bajo 'jueves 27' pero las 2:00 h corresponden ya "
            "a la madrugada del viernes 28 — reasignado a fecha real. Ver nota de "
            "modelo de datos sobre eventos que cruzan medianoche."),
]

if __name__ == "__main__":
    print(f"Actividades P2 (25-27 agosto): {len(ACTIVITIES_P2)}")
