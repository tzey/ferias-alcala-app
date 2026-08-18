# Informe de calidad del dataset — Ferias y Fiestas Alcalá de Henares 2026

Generado automáticamente a partir de `build_dataset.py`.

## Totales

- Actividades totales: **330** (215 únicas + 115 instancias expandidas de 14 series recurrentes)
- Peñas: **22** (20 con match verificado en el registro municipal, 2 sin match: El Nido, El Encierro)
- Ubicaciones (venues): **58**
- Actividades sin ubicación precisa (carpa genérica del recinto ferial): **81** de 330 (**25%**)

## Por categoría

- infantil: 100
- tradicion: 48
- musica: 45
- fiesta_nocturna: 44
- deporte: 26
- teatro: 19
- gastronomia_solidario: 18
- danza: 10
- institucional: 7
- taurino: 7
- visita_guiada: 5
- religioso: 1

## Por tipo de organizador

- pena: 159
- ayuntamiento: 136
- club_asociacion: 25
- compania_artistica: 9
- sin_especificar: 1

## Advertencias de integridad referencial (1)

- [GAP REAL DEL PROGRAMA — sin ubicación] 2026-08-23-pasacalles-por-el-casco-historico-031: 'Pasacalles por el casco histórico' — el propio PDF no da calle/recorrido para esta actividad

## Huecos de datos conocidos (no resueltos por falta de fuente, no por omisión)

1. **Coordenadas GPS**: ningún venue tiene `lat`/`lng` relleno. Las direcciones están limpias y listas para pasar por una API de geocodificación real (Google Geocoding / Nominatim) — ver `venues.json`, campo `direccion_geocodificable`.
2. **Carpas de peña dentro del Recinto Ferial**: sin plano del recinto, todas comparten la ubicación genérica `recinto_ferial`. Afecta a 81 actividades (25% del total).
3. **Redes sociales de peñas**: el registro municipal no incluye Instagram/Facebook. Solo 2 peñas (Los Reincidentes, El Golpe) tienen redes confirmadas directamente en el propio programa. Ver plantilla de investigación en `plantilla_datos_pendientes.md`.
4. **Peñas sin match en el registro**: El Nido y El Encierro no aparecen en el Registro de Asociaciones descargado — requiere contacto directo con la Coordinadora de Peñas Festivas (coordinadorapennasalcala@gmail.com).
5. **Rango de fechas del evento**: discrepancia entre el cartel de portada ('22-30 agosto') y las bases municipales de adjudicación de casetas del recinto ferial, que fijan el periodo operativo en 21-30 de agosto. Se ha modelado usando 21-30 como rango real porque hay actividades documentadas el día 21.
6. **Series recurrentes de menor criticidad** (`taller_corresponsabilidad`, `parque_hinchables_rotativo`) fueron reconstruidas y verificadas línea a línea, pero por su volumen y repetitividad tienen más riesgo de error de transcripción que las actividades únicas — recontrastar contra el PDF antes de publicar.
