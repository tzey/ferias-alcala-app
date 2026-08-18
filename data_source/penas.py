# -*- coding: utf-8 -*-
"""
Peñas festivas — Ferias y Fiestas Alcalá de Henares 2026
Fuente 1: nombres tal como aparecen en el programa oficial (PDF)
Fuente 2: Registro de Asociaciones del Ayuntamiento (Portal de Datos Abiertos,
          categoría "PEÑAS (FESTIVA)") — opendata.ayto-alcaladehenares.es
          dataset: registro-asociaciones.csv (consultado agosto 2026)

Campos:
  id                    -> slug interno estable
  nombre_programa       -> tal como aparece en el PDF de ferias
  nombre_registro       -> nombre oficial en el Registro de Asociaciones (si hay match)
  registro_encontrado   -> bool, si hubo match fiable en el registro municipal
  telefono              -> del registro municipal (verificado, no del PDF)
  email                 -> del registro municipal si existe, si no del PDF
  direccion_registro    -> domicilio social/fiscal registrado (NO es necesariamente
                           el local donde ocurren las actividades)
  local_actividades     -> sede física donde ocurren actividades según el PDF
                           (ej. "Bar La Paloma"), cuando el programa la menciona
  instagram / facebook / web -> PENDIENTE DE INVESTIGAR (no están en ninguna
                           de las dos fuentes oficiales usadas)
  notas                 -> discrepancias, ambigüedades, decisiones tomadas
"""

PENAS = [
    {
        "id": "el_desbarajuste",
        "nombre_programa": "Peña El Desbarajuste",
        "nombre_registro": "ASOCIACION CULTURAL PEÑA EL DESBARAJUSTE",
        "registro_encontrado": True,
        "telefono": None,
        "email": "juan_desbarajuste@hotmail.com",
        "direccion_registro": "SIN SEDE",
        "local_actividades": "Carpa de la peña en el Recinto Ferial",
        "instagram": None, "facebook": None, "web": None,
        "notas": "",
    },
    {
        "id": "el_pito",
        "nombre_programa": "Peña El Pito",
        "nombre_registro": "ASOCIACION CULTURAL PEÑA EL PITO",
        "registro_encontrado": True,
        "telefono": None,
        "email": "elpitoalcala@gmail.com",
        "direccion_registro": "SIN SEDE",
        "local_actividades": "Ronda Pescadería, 31 (sede física distinta de la carpa del recinto)",
        "instagram": None, "facebook": None, "web": None,
        "notas": "",
    },
    {
        "id": "los_grillaos",
        "nombre_programa": "Peña Los Grillaos",
        "nombre_registro": "ASOCIACION CULTURAL PEÑA LOS GRILLAOS",
        "registro_encontrado": True,
        "telefono": "622755317",
        "email": "los.grillaos@gmail.com",
        "direccion_registro": "C/ Río Alberche (sin número en el registro)",
        "local_actividades": "Carpa de la peña en el Recinto Ferial",
        "instagram": None, "facebook": None, "web": None,
        "notas": "",
    },
    {
        "id": "los_reincidentes",
        "nombre_programa": "Peña Los Reincidentes",
        "nombre_registro": "ASOCIACION CULTURAL PEÑA LOS REINCIDENTES",
        "registro_encontrado": True,
        "telefono": "649814345",
        "email": "reincidentes.adh@gmail.com",
        "direccion_registro": "C/ Granados 6, 4º G",
        "local_actividades": "C/ Santa María la Rica 6 (antigua sala 'Winchester Bar Rock')",
        "instagram": "@reincidentesadh (mencionado en el propio PDF)",
        "facebook": None,
        "web": "www.reincidentesadh.com (mencionado en el propio PDF)",
        "notas": "Única peña con web propia confirmada directamente en el programa.",
    },
    {
        "id": "los_sepultureros",
        "nombre_programa": "Peña Los Sepultureros",
        "nombre_registro": "ASOCIACION CULTURAL PEÑA LOS SEPULTUREROS",
        "registro_encontrado": True,
        "telefono": "687017924",
        "email": "directiva@sepultureros.com",
        "direccion_registro": "C/ José Martínez Ruiz Azorín 47, Local",
        "local_actividades": "Carpa de la peña en el Recinto Ferial",
        "instagram": None, "facebook": None, "web": None,
        "notas": "",
    },
    {
        "id": "los_vikingos",
        "nombre_programa": "Peña Los Vikingos",
        "nombre_registro": "ASOCIACION CULTURAL PEÑA LOS VIKINGOS",
        "registro_encontrado": True,
        "telefono": "606655068",
        "email": "vikingos@vikingos.net",
        "direccion_registro": "SIN SEDE",
        "local_actividades": "Carpa de la peña en el Recinto Ferial",
        "instagram": None, "facebook": None, "web": None,
        "notas": "",
    },
    {
        "id": "el_quijote",
        "nombre_programa": "Peña El Quijote",
        "nombre_registro": "PEÑA COMPLUTENSE EL QUIJOTE",
        "registro_encontrado": True,
        "telefono": "630477090",
        "email": "pinte.katu@hotmail.com",
        "direccion_registro": "SIN SEDE",
        "local_actividades": "Sede en C.C. Boisan, Paseo del Val 16, Local 3",
        "instagram": None, "facebook": None, "web": None,
        "notas": "El nombre oficial de registro es 'PEÑA COMPLUTENSE EL QUIJOTE', "
                 "más largo que como aparece en el programa.",
    },
    {
        "id": "el_cazo",
        "nombre_programa": "Peña El Cazo",
        "nombre_registro": "PEÑA CAZO",
        "registro_encontrado": True,
        "telefono": "646684362",
        "email": "kikoavi@hotmail.com",
        "direccion_registro": "SIN SEDE",
        "local_actividades": "Local de la peña, C/ Siete Esquinas 13",
        "instagram": None, "facebook": None, "web": None,
        "notas": "Registrada como 'PEÑA CAZO' (sin artículo 'El').",
    },
    {
        "id": "el_golpe",
        "nombre_programa": "Peña El Golpe",
        "nombre_registro": "PEÑA EL GOLPE",
        "registro_encontrado": True,
        "telefono": "672357454",
        "email": "elgolpeadh@hotmail.com",
        "direccion_registro": "C/ Finlandia (sin número en el registro)",
        "local_actividades": "Carpa de la peña en el Recinto Ferial",
        "instagram": "@esegolpealcala (mencionado en el propio PDF)",
        "facebook": None, "web": None,
        "notas": "Instagram confirmado directamente en el programa (usado como canal "
                 "de aviso de cambios de horario/ubicación).",
    },
    {
        "id": "puerta_alcala",
        "nombre_programa": "Peña Puerta Alcalá",
        "nombre_registro": "ASOCIACION CULTURAL PEÑA PUERTA ALCALA",
        "registro_encontrado": True,
        "telefono": "605092967",
        "email": "puerta.alcala17@gmail.com",
        "direccion_registro": "C/ Juan de Vergara 21",
        "local_actividades": "Carpa de la peña en el Recinto Ferial",
        "instagram": None, "facebook": None, "web": None,
        "notas": "AMBIGÜEDAD RESUELTA: el programa escribe indistintamente "
                 "'Puerta Alcalá' y 'Puerta de Alcalá'. El registro oficial confirma "
                 "'PEÑA PUERTA ALCALA' (sin 'de'). Usar esta forma como canónica.",
    },
    {
        "id": "el_hormigon",
        "nombre_programa": "Peña El Hormigón",
        "nombre_registro": "PEÑA EL HORMIGON",
        "registro_encontrado": True,
        "telefono": "697447812",
        "email": "elhormigonalcala@gmail.com",
        "direccion_registro": "C/ Ramón y Cajal 3",
        "local_actividades": "Carpa de la peña en el Recinto Ferial",
        "instagram": None, "facebook": None, "web": None,
        "notas": "",
    },
    {
        "id": "el_juglar",
        "nombre_programa": "Peña El Juglar",
        "nombre_registro": "PEÑA EL JUGLAR",
        "registro_encontrado": True,
        "telefono": "651840666",
        "email": "p.eljuglar@gmail.com",
        "direccion_registro": "Avda. Víctimas del Terrorismo 5",
        "local_actividades": "C.C. El Boisan, C/ Fernán Falcón (local propio de la peña)",
        "instagram": None, "facebook": None, "web": None,
        "notas": "",
    },
    {
        "id": "los_jardineros",
        "nombre_programa": "Peña Los Jardineros",
        "nombre_registro": "PEÑA JARDINEROS",
        "registro_encontrado": True,
        "telefono": "626490772",
        "email": "anaviana@hotmail.es",
        "direccion_registro": "SIN SEDE",
        "local_actividades": "Sede de la peña, C/ Cid Campeador 2 (Bar La Paloma)",
        "instagram": None, "facebook": None, "web": None,
        "notas": "El registro la nombra 'PEÑA JARDINEROS' (sin 'Los').",
    },
    {
        "id": "los_abejorros",
        "nombre_programa": "Peña Los Abejorros",
        "nombre_registro": "PEÑA LOS ABEJORROS",
        "registro_encontrado": True,
        "telefono": "607119328",
        "email": "david_alvarez6@hotmail.com",
        "direccion_registro": "C/ Góndola 2, 3º B",
        "local_actividades": "Carpa de la peña en el Recinto Ferial",
        "instagram": None, "facebook": None, "web": None,
        "notas": "",
    },
    {
        "id": "los_bufones",
        "nombre_programa": "Peña Los Bufones",
        "nombre_registro": "PEÑA LOS BUFONES",
        "registro_encontrado": True,
        "telefono": "687594941",
        "email": "plosbufones@gmail.com",
        "direccion_registro": "Recinto Ferial",
        "local_actividades": "Carpa de la peña en el Recinto Ferial",
        "instagram": None, "facebook": None, "web": None,
        "notas": "Email coincide exactamente con el que aparece en el PDF "
                 "('V Concurso DJs Homenaje David DJ') — alta confianza.",
    },
    {
        "id": "los_doblones",
        "nombre_programa": "Peña Los Doblones",
        "nombre_registro": "PEÑA LOS DOBLONES",
        "registro_encontrado": True,
        "telefono": "679785240",
        "email": "losdoblones@hotmail.com",
        "direccion_registro": "SIN SEDE",
        "local_actividades": "Carpa de la peña en el Recinto Ferial; eventos también en Plaza de la Paloma",
        "instagram": None, "facebook": None,
        "web": "losdoblonesdealcala.com (mencionada en el propio PDF)",
        "notas": "",
    },
    {
        "id": "los_gladiadores",
        "nombre_programa": "Peña Los Gladiadores",
        "nombre_registro": "PEÑA LOS GLADIADORES",
        "registro_encontrado": True,
        "telefono": "675976899",
        "email": "irene_ggam@hotmail.com",
        "direccion_registro": "C/ Luis de Torres 4, 2º B",
        "local_actividades": "Carpa de la peña en el Recinto Ferial",
        "instagram": None, "facebook": None, "web": None,
        "notas": "",
    },
    {
        "id": "los_pichis",
        "nombre_programa": "Peña Los Pichis",
        "nombre_registro": "PEÑA PICHIS",
        "registro_encontrado": True,
        "telefono": "679091776",
        "email": "aj.pitgus@hotmail.com",
        "direccion_registro": "SIN SEDE",
        "local_actividades": "Sede de la peña, C/ Trinidad 10",
        "instagram": None, "facebook": None, "web": None,
        "notas": "Registrada como 'PEÑA PICHIS' (sin 'Los').",
    },
    {
        "id": "los_presidiarios",
        "nombre_programa": "Peña Los Presidiarios",
        "nombre_registro": "PEÑA PRESIDIARIOS",
        "registro_encontrado": True,
        "telefono": "699677440",
        "email": "presis.alcala@gmail.com",
        "direccion_registro": "SIN SEDE",
        "local_actividades": "Carpa de la peña en el Recinto Ferial",
        "instagram": None, "facebook": None, "web": None,
        "notas": "Registrada como 'PEÑA PRESIDIARIOS' (sin 'Los').",
    },
    {
        "id": "el_woky",
        "nombre_programa": "Peña El Woky",
        "nombre_registro": "PEÑA WOKY",
        "registro_encontrado": True,
        "telefono": "605365705",
        "email": "luisyjosealcalas@hotmail.com",
        "direccion_registro": "SIN SEDE",
        "local_actividades": "Local de la peña, Ronda Pescadería 36; eventos también en Plaza de Cervantes / Plaza de los Irlandeses",
        "instagram": None, "facebook": None, "web": None,
        "notas": "El PDF también da un email de contacto propio para el maratón "
                 "fotográfico: woky.asociacion@gmail.com (distinto del registro; "
                 "posible cuenta de actividad puntual, no la oficial de la asociación).",
    },
    {
        "id": "el_encierro",
        "nombre_programa": "Peña El Encierro",
        "nombre_registro": None,
        "registro_encontrado": False,
        "telefono": None,
        "email": None,
        "direccion_registro": None,
        "local_actividades": "Carpa de la peña en el Recinto Ferial",
        "instagram": None, "facebook": None, "web": None,
        "notas": "SIN MATCH en el Registro de Asociaciones descargado. Puede figurar "
                 "con otro nombre, ser de alta reciente, o requerir consulta directa "
                 "a la Coordinadora de Peñas Festivas.",
    },
    {
        "id": "el_nido",
        "nombre_programa": "Peña El Nido",
        "nombre_registro": None,
        "registro_encontrado": False,
        "telefono": None,
        "email": None,
        "direccion_registro": None,
        "local_actividades": "Carpa de la peña en el Recinto Ferial",
        "instagram": None, "facebook": None, "web": None,
        "notas": "SIN MATCH en el Registro de Asociaciones descargado. Mismo caso que "
                 "El Encierro — verificar con la Coordinadora de Peñas Festivas.",
    },
]

# Contacto de la entidad paraguas de todas las peñas — útil como fallback
# y como canal para resolver los 2 casos sin match.
COORDINADORA_PENAS = {
    "nombre_registro": "COORDINADORA PEÑAS FESTIVAS ALCALA DE HENARES",
    "email": "coordinadorapennasalcala@gmail.com",
    "direccion_registro": "SIN SEDE",
    "notas": "Contacto recomendado para verificar El Nido y El Encierro, y para "
             "solicitar redes sociales oficiales de las 22 peñas si existen "
             "de forma centralizada.",
}

if __name__ == "__main__":
    print(f"Total peñas: {len(PENAS)}")
    print(f"Con match en registro municipal: {sum(1 for p in PENAS if p['registro_encontrado'])}")
    print(f"Sin match: {sum(1 for p in PENAS if not p['registro_encontrado'])}")
