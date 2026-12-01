# Fichas por gráfica — Banco Siete (Equipo 2)

Cada gráfica declara su pregunta, la decisión que habilita y dónde está. La pregunta también aparece en la app («Pregunta que responde: …»; diccionario `PREGUNTA` en `app.py`). Una gráfica sin pregunta no habilita ninguna decisión.

| # | Gráfica | Pantalla | Pregunta que responde | Decisión que habilita |
|---|---|---|---|---|
| 1 | Incumplimiento por líneas morosas y reportes negativos | Hallazgos | ¿Sube el incumplimiento cuando el cliente tiene más líneas morosas o más reportes negativos? | Respalda la regla del semáforo para morosidad. |
| 2 | Incumplimiento por deuda sobre ingreso | Hallazgos | ¿En qué rangos de deuda sobre ingreso se concentra el incumplimiento y qué pasa cuando falta el dato? | Respalda tratar «Sin dato» como categoría propia. |
| 3 | Incumplimiento por antigüedad crediticia | Hallazgos | ¿Incumplen menos los clientes con un historial de crédito más antiguo? | Respalda (o no) la antigüedad como señal de riesgo. |
| 4 | Dato faltante de deuda sobre ingreso | Hallazgos | ¿La falta del dato de deuda sobre ingreso concentra incumplimientos o es aleatoria? | Decide pedir información adicional cuando falta el dato. |
| 5 | Mapa de calor | Mapa de riesgo (Analista) | ¿Qué combinaciones de deuda sobre ingreso y líneas morosas incumplen más que la cartera? | Qué combinación requiere evaluación detallada. |
| 6 | Comparación del perfil | Nueva solicitud (Analista) | ¿Cuánto por encima de la cartera está este perfil y cómo se compara con grupos parecidos? | Cuánta revisión necesita una solicitud nueva. |
| 7 | Matriz de confusión | Desempeño del modelo (Analista) | ¿Cuántos clientes que incumplen detecta el modelo y cuántas falsas alertas genera? | Cuánto confiar en el modelo como apoyo (no aprueba ni rechaza). |
| 8 | Burbujas de grupos | Perfiles a revisar | ¿Qué grupos de clientes incumplen más que el resto y qué tan grandes son? | Qué grupos pasan a evaluación detallada o seguimiento. |

Sin pregunta no hay gráfica: las gráficas de exploración por variable que no respondían a una decisión se eliminaron en la versión 2.
