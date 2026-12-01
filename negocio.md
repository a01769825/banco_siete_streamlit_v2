# Objetivo de negocio — Banco Siete (Equipo 2)

## Para quién y para qué
Plataforma de apoyo para créditos hipotecarios sobre el conjunto HMEQ (5,960 solicitudes con garantía hipotecaria). El tablero **apoya** la decisión de quién revisa qué; **no aprueba ni rechaza** solicitudes.

## Línea base
Tasa de incumplimiento de la cartera: **19.95 %** (1,189 de 5,960 solicitudes). Sin priorización, revisar al azar el 24 % de las solicitudes capturaría solo ~24 % de los incumplimientos.

## Meta
1. Que los perfiles prioritarios concentren **≥ 70 % de los incumplimientos con ≤ 25 % de las solicitudes.**
2. Modelo de apoyo con **AUC ≥ 0.85 y recall ≥ 0.70** (hipótesis H4a).

## Decisión que habilita
| Rol | Decisión |
|---|---|
| Analista | Qué perfiles pasan a evaluación detallada, y cómo se compara una solicitud nueva con la cartera. |
| Gerente | A qué segmentos dirigir la atención. |
| Supervisor | Qué grupos marcar para seguimiento. |

## Dónde se mide
La medición contra esta línea base y esta meta está en `docs/entregable-4.md`, sección 1. Las cifras de control (5,960 · 1,189 · 19.95 % · 9 perfiles prioritarios con 1,443 solicitudes) se verifican con `validar_datos.py` y con las pruebas de `tests/`.
