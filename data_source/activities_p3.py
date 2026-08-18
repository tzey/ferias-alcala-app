# -*- coding: utf-8 -*-
"""Actividades únicas — Parte 3: Viernes 28 a Domingo 30 (fin de fiestas)."""
from activities_p1 import A

ACTIVITIES_P3 = [

    # ---------- VIERNES 28 ----------
    A("2026-08-28", "8:00 h.", "Love Parade Vikinga: The Last Dance", "fiesta_nocturna",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_vikingos",
      desc="Fiesta temática años 70-80, disfraz recomendado, premio a mejor disfraz y mejor novato.",
      edad="Mayores de 18 años", tags=["solo_peñistas"]),

    A("2026-08-28", "10:00 h.", "Suelta de reses", "taurino", venue_id="plaza_toros", precio_tipo="pago",
      entradas="www.loyjor.com y www.bacantix.com"),

    A("2026-08-28", "11:00 h.", "Maratón fotográfico", "tradicion",
      venue_texto="Local Peña El Woky, Ronda Pescadería 36", org_tipo="pena", org="el_woky",
      inscripcion="woky.asociacion@gmail.com", desc="Tema a determinar; premios a los 3 ganadores."),

    A("2026-08-28", "13:30 h.", "Paella Solidaria", "gastronomia_solidario", venue_id="plaza_cervantes",
      org_tipo="pena", org="los_pichis", precio_tipo="pago", precio_monto=3,
      desc="Recaudación para una asociación local de Alcalá de Henares.", tags=["benefico"]),

    A("2026-08-28", "13:30 h.", "Vermut (Peñas El Pito, Los Doblones, Los Pichis y El Encierro)",
      "gastronomia_solidario", venue_id="plaza_cervantes",
      org_tipo="pena", org="el_pito, los_doblones, los_pichis, el_encierro"),

    A("2026-08-28", "17:00 h.", "Poker Texas Golden", "tradicion",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_grillaos",
      inscripcion="QR en carteles / Instagram, hasta completar aforo"),

    A("2026-08-28", "18:00 h.", "Pasacalles con Charanga 69's Band (3 peñas)", "musica",
      venue_texto="Salida en local Peña Los Reincidentes, C/ Santa María la Rica 6; recorrido por "
                   "el centro pasando por Peña El Nido hasta la carpa de Peña Los Sepultureros en el Recinto Ferial",
      org_tipo="pena", org="los_reincidentes, el_nido, los_sepultureros"),

    A("2026-08-28", "18:00 h.", "Dardoblones (concurso de dardos, modalidad 301 y 501)", "tradicion",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_doblones",
      inscripcion="30 min antes"),

    A("2026-08-28", "19:00 h.", "Corrida de toros — Daniel Luque, Emilio de Justo y Fernando Adrián "
      "(Ganadería Luis Albarrán)", "taurino", venue_id="plaza_toros", precio_tipo="pago",
      entradas="www.loyjor.com y www.bacantix.com"),

    A("2026-08-28", "19:00 h.", "Pasacalles 'Los Pequeñantes'", "tradicion",
      org_tipo="club_asociacion", org="Asociación Jóvenes Giganteros y Cabezudos 'Los Pequeñantes'",
      venue_texto="Recorrido: Plaza Cervantes, C/Tinte, C/ Talamanca, C/ Cánovas del Castillo, "
                   "Paseo de la Estación, Plaza de los Mártires, C/ San Diego, Plaza San Diego, Plaza Cervantes"),

    A("2026-08-28", "19:00 h.", "I Campeonato del tradicional juego de cartas 'Chinchón'", "tradicion",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="puerta_alcala",
      edad="Mayores de 18 años", inscripcion="30 min antes"),

    A("2026-08-28", "19:00 h.", "Discoteca Infantil", "infantil",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_gladiadores"),

    A("2026-08-28", "19:00 h.", "Historias de la Feria (taller de teatro y memoria)", "tradicion",
      venue_id="salon_actos_cultura", org_tipo="club_asociacion", org="Los Sueños de Fausto",
      desc="Taller de teatro, memoria y relato personal sobre las ferias y la ciudad. "
           "Actividad del proceso participativo de propuestas 2026.",
      inscripcion="WhatsApp 622 92 05 39"),

    A("2026-08-28", "19:30 h.", "V Campeonato juego de cartas 'El Uno'", "tradicion",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="el_hormigon",
      edad="Mayores de 6 años", inscripcion="30 min antes"),

    A("2026-08-28", "19:30 h.", "XXXII Certamen Internacional de Lanzamiento de Hueso de Aceituna",
      "tradicion", venue_id="calle_libreros", org_tipo="pena", org="los_vikingos",
      edad="Mayores de 18 años", inscripcion="30 min antes"),

    A("2026-08-28", "20:00 h.", "II Certamen 'La Mejor Croqueta de Alcalá'", "gastronomia_solidario",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_presidiarios",
      desc="En colaboración con el restaurante 'Plademunt'."),

    A("2026-08-28", "20:00 h.", "Bingo Solidario", "gastronomia_solidario",
      venue_texto="Local de la peña, C/ Siete Esquinas 13", org_tipo="pena", org="el_cazo",
      tags=["benefico"]),

    A("2026-08-28", "20:00 h.", "Bailes de Salón (salsa, bachata, pasodoble)", "danza",
      venue_texto="Plaza de los Irlandeses", org_tipo="pena", org="el_pito",
      inscripcion="30 min antes"),

    A("2026-08-28", "20:00 h.", "Los Conciertos de la Muralla: La Muralla Camp", "musica",
      venue_id="recinto_amurallado", precio_tipo="pago",
      desc="Fangoria, Chenoa, Nancys Rubias, Raúl, Coyote Dax, Zapato Veloz y Bingo Party by Drag "
           "Brunch. Apertura de puertas: 19:00 h.",
      entradas="www.losconciertosdelamuralla.com"),

    A("2026-08-28", "21:00 h.", "Concierto de la Banda Sinfónica Complutense 'Viva el Pasodoble'",
      "musica", venue_id="plaza_cervantes", org_tipo="club_asociacion",
      org="Asociación Cultural Banda Sinfónica Complutense",
      desc="Concierto homenaje a nuestros mayores."),

    A("2026-08-28", "21:30 h.", "V Concurso DJs Homenaje David DJ", "fiesta_nocturna",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_bufones",
      desc="Concurso de DJs amateur en honor a David DJ.", inscripcion="plosbufones@gmail.com"),

    A("2026-08-28", "22:00 h.", "Concierto de Edu Anchuelo", "musica",
      venue_texto="Sede Peña Los Pichis, C/ Trinidad 10", org_tipo="pena", org="los_pichis"),

    A("2026-08-28", "22:00 h.", "Concierto de Flamenco (Óscar Moral y Edu Muñoz)", "musica",
      venue_texto="Sede Peña El Quijote, C.C. Boisan, Paseo del Val 16, Local 3",
      org_tipo="pena", org="el_quijote"),

    A("2026-08-28", "22:00 h.", "Concierto con 'New Caravels' y 'La Ley de Murphy'", "musica",
      venue_texto="Sede Peña Los Jardineros, Bar La Paloma", org_tipo="pena", org="los_jardineros"),

    A("2026-08-28", "22:30 h.", "Noche de tributos con Estoparte (tributo a Estopa) + Dj Blue", "musica",
      venue_id="plaza_cervantes"),

    A("2026-08-28", "23:00 h.", "Fiesta Remember Rockon (tributo al rock local de Alcalá)", "fiesta_nocturna",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_presidiarios"),

    A("2026-08-28", "23:00 h.", "'Hoy no me lío Party' by DJ Isaac", "fiesta_nocturna",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_gladiadores"),

    A("2026-08-28", "23:30 h.", "Fiesta Remember con Victor DJ", "fiesta_nocturna",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_grillaos"),

    A("2026-08-28", "23:30 h.", "Fiesta Remember. All Night Long Demon", "fiesta_nocturna",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_bufones"),

    A("2026-08-28", "23:30 h.", "Noche 20 de Abril", "fiesta_nocturna",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="el_desbarajuste"),

    A("2026-08-29", "0:00 h.", "Disco Móvil", "fiesta_nocturna",
      venue_texto="C.C. El Boisan, C/ Fernán Falcón — local Peña El Juglar", org_tipo="pena", org="el_juglar",
      notas="Listado en el programa bajo 'viernes 28' pero corresponde ya a la "
            "madrugada del sábado 29 — reasignado."),

    A("2026-08-29", "1:00 h.", "DJ Sergio Blasco", "fiesta_nocturna",
      venue_texto="Sede Peña El Pito, Ronda Pescadería 31", org_tipo="pena", org="el_pito",
      notas="Idem: cruza medianoche desde el viernes 28, reasignado al sábado 29."),

    # ---------- SÁBADO 29 ----------
    A("2026-08-29", "10:00 h.", "Exhibición de las Fuerzas Armadas, Cuerpos de Seguridad y Bomberos",
      "institucional", venue_texto="Ciudad Deportiva Municipal del Val",
      desc="Bripac, Policía Nacional, Guardia Civil, Summa 112, Bomberos, Policía Local y "
           "Protección Civil de Alcalá."),

    A("2026-08-29", "10:00 h.", "Suelta de reses", "taurino", venue_id="plaza_toros", precio_tipo="pago",
      entradas="www.loyjor.com y www.bacantix.com"),

    A("2026-08-29", "10:30 h.", "VIII Torneo de Catán", "tradicion",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_presidiarios",
      aforo="Máximo 60 plazas", inscripcion="Confirmación de preinscripciones a las 9:30 h"),

    A("2026-08-29", "11:00 h.", "Visita guiada 'La Medicina del Siglo de Oro en Alcalá de Henares'",
      "visita_guiada", venue_id="hospital_antezana", precio_tipo="pago", precio_monto=10,
      desc="Menores de 10 años: 6 €. Menores de 6: gratis. Grupo máx. 30 personas.",
      inscripcion="visitas@fundacionantezana.es / turismo@fundacionantezana.es"),

    A("2026-08-29", "12:00 h.", "Gran Encierro Especial de Jarditoros (toros de cartón) + pasacalles",
      "tradicion", venue_texto="Del Corral de la Sinagoga a la Puerta del Ayuntamiento",
      desc="Encierro apto para todos los públicos con charanga Patxaran; lidia posterior en la "
           "explanada de la Capilla del Oidor."),

    A("2026-08-29", "13:30 h.", "Vermut (Peñas El Juglar, El Golpe, Los Reincidentes y El Nido)",
      "gastronomia_solidario", venue_id="plaza_cervantes",
      org_tipo="pena", org="el_juglar, el_golpe, los_reincidentes, el_nido"),

    A("2026-08-29", "19:00 h.", "Novillada con picadores — Nacho Torrejón, Pepe Burdiel y Samuel "
      "Castrejón (Ganadería Luis Albarrán)", "taurino", venue_id="plaza_toros", precio_tipo="pago",
      entradas="www.loyjor.com y www.bacantix.com"),

    A("2026-08-29", "19:00 h.", "Torneo Reincidente de Pocha", "tradicion",
      venue_texto="Local Peña Los Reincidentes, C/ Santa María la Rica 6", org_tipo="pena", org="los_reincidentes",
      edad="Adultos y menores desde 13 años (con autorización)",
      inscripcion="www.reincidentesadh.com hasta 24h antes"),

    A("2026-08-29", "19:00 h.", "Historias de la Feria (función)", "tradicion",
      venue_texto="Plaza de los Irlandeses", org_tipo="club_asociacion", org="Los Sueños de Fausto",
      desc="Relatos breves surgidos del taller de teatro y memoria sobre las ferias de Alcalá."),

    A("2026-08-29", "20:00 h.", "Fútbol — LIX Torneo Cervantes: RSD Alcalá vs Real Ávila", "deporte",
      venue_id="estadio_el_val", org_tipo="club_asociacion", org="RSD Alcalá"),

    A("2026-08-29", "20:00 h.", "Pasacalles, Batucada Bloco Virado", "musica",
      desc="Recorre las calles del Casco Histórico. Actividad del proceso participativo de "
           "propuestas 2026.", venue_texto="Inicio en Plaza de San Diego, marcha por Calle Mayor"),

    A("2026-08-29", "20:30 h.", "Actuación de la Tuna de Alcalá", "musica",
      venue_id="plaza_cervantes", org_tipo="club_asociacion", org="Tuna Universitaria de Alcalá de Henares"),

    A("2026-08-29", "22:00 h.", "Los Conciertos de la Muralla: Vanesa Martín", "musica",
      venue_id="recinto_amurallado", precio_tipo="pago", desc="Apertura de puertas: 20:00 h.",
      entradas="www.losconciertosdelamuralla.com"),

    A("2026-08-29", "22:30 h.", "Bingo para señoras", "fiesta_nocturna",
      venue_texto="C.C. El Boisan, C/ Fernán Falcón — local Peña El Juglar", org_tipo="pena", org="el_juglar"),

    A("2026-08-29", "23:00 h.", "Fiesta Classixx (Raúl Cremona y Demon)", "fiesta_nocturna",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_bufones"),

    A("2026-08-29", "23:00 h.", "Fiesta 20 Aniversario Remember (DJ Alex RMB, 6h All Night Long)",
      "fiesta_nocturna", venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="puerta_alcala"),

    A("2026-08-29", "23:30 h.", "Fiesta Desbaremember", "fiesta_nocturna",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="el_desbarajuste"),

    A("2026-08-29", "23:30 h.", "Punto de encuentro Indie-Pop 'Hakuna Matata'", "fiesta_nocturna",
      venue_texto="Carpa de la peña en el Recinto Ferial", org_tipo="pena", org="los_doblones",
      desc="Con DJ invitado Pedro Fabre, DJ Jesús y DJ White."),

    A("2026-08-29", "23:30 h.", "Concierto de Rosa López + sesión DJ Xtinson", "musica",
      venue_id="plaza_cervantes"),

    A("2026-08-30", "0:00 h.", "DJ Martos", "fiesta_nocturna",
      venue_texto="Sede Peña El Pito, Ronda Pescadería 31", org_tipo="pena", org="el_pito",
      notas="Listado bajo 'sábado 29' pero corresponde ya a la madrugada del "
            "domingo 30 — reasignado."),

    # ---------- DOMINGO 30 (FIN DE FIESTAS) ----------
    A("2026-08-30", "9:00 h.", "Torneo Ciudad de Alcalá de Tiro con Arco y Trofeo Presidente", "deporte",
      venue_id="tiro_arco", org_tipo="club_asociacion", org="Club Sagitta",
      desc="Requiere licencia federativa.",
      inscripcion="www.clubsagitta.com / avaibooksports.com; plazo hasta el 27 de agosto"),

    A("2026-08-30", "9:45 h.", "Torneo de Ajedrez de Partidas Rápidas", "deporte", venue_id="plaza_san_diego",
      org_tipo="club_asociacion", org="Club Municipal de Ajedrez Alcalá", aforo="Plazas limitadas",
      inscripcion="vestebanlopez@gmail.com (nombre, fecha nacimiento, ELO, club)"),

    A("2026-08-30", "10:00 h.", "Suelta de reses", "taurino", venue_id="plaza_toros", precio_tipo="pago",
      entradas="www.loyjor.com y www.bacantix.com"),

    A("2026-08-30", "19:00 h.", "Corrida de toros — Diego Urdiales, Alejandro Talavante y Víctor "
      "Hernández (Ganadería Julio de la Puerta)", "taurino", venue_id="plaza_toros", precio_tipo="pago",
      entradas="www.loyjor.com y www.bacantix.com"),

    A("2026-08-30", "20:00 h.", "Gran Desfile de Carrozas — Fin de Fiesta", "tradicion",
      venue_texto="Rotonda C/ Luis de Medina con Vía Complutense hasta Glorieta de San Jerónimo "
                   "de Sola, C/ Sebastián de la Plaza, Puerta de Mártires, Libreros, hasta Plaza de Cervantes",
      desc="Al finalizar, retirada del estandarte de las peñas del balcón del Ayuntamiento."),

    A("2026-08-30", "21:00 h.", "Sueño y defensa del ojo del c...", "teatro",
      venue_id="patio_santo_tomas", org_tipo="club_asociacion",
      org="Teatro Independiente Alcalaíno (TIA), dir. Luis Alonso",
      desc="Duración 75 minutos.", precio_tipo="gratis", aforo="Aforo limitado"),

    A("2026-08-30", "23:59 h.", "Castillo de Fuegos Artificiales — Fin de Fiestas", "tradicion",
      venue_id="recinto_amurallado", precio_tipo="gratis"),
]

if __name__ == "__main__":
    print(f"Actividades P3 (28-30 agosto): {len(ACTIVITIES_P3)}")
