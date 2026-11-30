# Investigación 4 — Métricas de entrega (DORA) (Equipo 2)

**Pregunta:** ¿qué métricas dicen si un pipeline sostiene los cambios, y cómo se leen con una ventana corta?

## Las cuatro métricas (DORA, «Four Keys»)
Frecuencia de despliegue, tiempo de entrega de los cambios (lead time), tasa de fallo del cambio y tiempo de restauración. Las dos primeras miden velocidad y las dos últimas estabilidad.
- Lead time: tiempo desde que se confirma (commit) un cambio hasta que está desplegado. https://www.atlassian.com/devops/frameworks/dora-metrics
- Tasa de fallo del cambio: porcentaje de despliegues que causan un fallo. Misma fuente.
- Velocidad (frecuencia y lead time) y estabilidad (fallos y restauración): https://www.splunk.com/en_us/observability/resources/measuring-software-delivery-success-with-pipeline-analytics.html
- Referencias de nivel «elite»: varios despliegues por día; lead time menor de una hora; tasa de fallo de 0 a 15 %; restauración menor de una hora. https://www.splunk.com/en_us/blog/learn/ci-cd-devops-analytics.html y https://www.splunk.com/en_us/blog/learn/devops-metrics
- Las métricas de rendimiento se leen en conjunto: aumentar la frecuencia sin mejorar la fiabilidad no es una mejora. https://www.ibm.com/think/topics/dora-metrics

## Cómo las medimos
Salen del historial de GitHub Actions del repositorio (API pública `actions/runs`), no se estiman. Resultados y ventana: `docs/entregable-4.md`, sección 2.

## Límites
- La ventana es corta (unos 10 días): no se pueden comparar con los puntos de referencia de equipos que miden trimestres.
- GitHub Actions no registra el despliegue de Streamlit Cloud: usamos la corrida del workflow como aproximación y lo declaramos.
- Un pipeline que nunca ha fallado no demuestra que detenga nada: por eso se agregó una corrida roja deliberada (ver README).
