https://a01769825-banco-siete-streamlit-v2-app-nefmr1.streamlit.app/

# Banco Siete · Plataforma de Créditos Hipotecarios (Equipo 2)

Dashboard en Streamlit sobre el conjunto HMEQ (5,960 solicitudes de crédito con garantía hipotecaria). Proyecto TI3008C, socio formador SAS Data and AI Solutions.

## Versiones

| Versión | URL | Qué es |
|---|---|---|
| **v2 (entrega)** | https://a01769825-banco-siete-streamlit-v2-app-nefmr1.streamlit.app/ | Incorpora las observaciones del profesor Juan Vélez. Es la que se evalúa. |
| v1 (exposición del 21 de octubre) | https://banco-siete.streamlit.app/ | Versión presentada; se conserva como punto de comparación. |

Lo que cambió de v1 a v2: nombres claros en lugar de códigos (glosario en el menú lateral); cada tasa con «1 de cada N» y «× la cartera»; semáforo con referencia en todos los indicadores; identidad visual azul y blanca con títulos en serif; analista en cinco pantallas (Portafolio, Mapa de riesgo, Perfiles a revisar, Nueva solicitud, Desempeño del modelo); filtros en un botón discreto; gerente simplificado (3 indicadores, un gráfico de puntos y una tabla); casos en tablas sin scroll; supervisor con tabla de selección múltiple. Se mantienen los datos, las reglas (mínimo 30 solicitudes; prioritario ≥ 1.5×; vigilar 1.15–1.5×) y n = 5,960.

## Entregable 3: lectura y acceso

Documento completo con las seis secciones: [docs/entregable-3.md](docs/entregable-3.md). Resumen:

- **Paleta verificada por el CI:** el contraste WCAG 2.2 AA y la distinción para daltonismo se calculan en cada push (`scripts/verificar_contraste.py`, workflow `contraste.yml`).
- **El nivel no depende solo del color:** ▲ Prioritario, ◆ Vigilar, ● Normal, ○ Pocos datos.
- **Cada gráfica declara su pregunta** («Pregunta que responde: …»).
- **Estado vacío:** si los filtros no dejan solicitudes, la app lo declara y se detiene con `st.stop()`.
- **Filtros con conteo visible** («Estás viendo N de M solicitudes · Filtros activos…»).
- **Acceso por persona:** cuentas en los secretos del host, contraseñas guardadas como hash (PBKDF2-SHA256), matriz de pantallas por rol aplicada en el servidor.

## Entregable 4: sostener y medir

Documento principal: [docs/entregable-4.md](docs/entregable-4.md) (métricas de producto y de pipeline, design thinking, análisis de prompts y guía para calificar los cuatro entregables).

- **Documentación viva:** https://a01769825.github.io/banco_siete_streamlit_v2/ — se genera del repositorio (`scripts/generar_docs.py`) y la publica el workflow `docs.yml` en cada push a `main`.
- **Prueba del pipeline (corrida roja):** el 30/11/2026 se rompió a propósito el tipo de `LOAN` (se escribió «sin dato» en la fila 2 del CSV) en la rama `prueba-tipo-loan` y el pipeline lo detectó: [corrida roja de «Validar datos»](https://github.com/a01769825/banco_siete_streamlit_v2/actions/runs/46519863901). Al revertir el cambio volvió a verde: [corrida verde](https://github.com/a01769825/banco_siete_streamlit_v2/actions/runs/46524461185). La rama de prueba no se fusionó con `main`.
- **Evidencia de design thinking:** `docs/design-thinking/` (lienzo y mockup).
- **Historial:** este repositorio (versión 2) conserva el historial de commits desde el 5 de noviembre. La versión 1 (`banco_siete_streamlit`, exposición del 21 de octubre) está en otro repositorio con un solo commit y se conserva como punto de comparación.

## Cómo entrar

El acceso es por persona y por rol. Las cuentas (usuario, rol y hash de la contraseña) se configuran en los secretos del host (Streamlit Cloud › Settings › Secrets); **no hay contraseñas en este repositorio**. Las credenciales se piden al equipo responsable.

| Usuario | Rol | Pantallas |
|---|---|---|
| `ana` | Analista | Portafolio · Mapa de riesgo · Perfiles a revisar · Nueva solicitud · Desempeño del modelo |
| `gerardo` | Gerente | Comparativo de cartera |
| `sofia` | Supervisor | Seguimiento de cartera |

Limitaciones del acceso: ver [docs/entregable-3.md](docs/entregable-3.md), sección 6.

## Cómo correrlo en local

```
pip install -r requirements.txt
streamlit run app.py
```

Para correrlo en local hace falta un archivo `.streamlit/secrets.toml` con las cuentas (ver `LEEME.md`; ese archivo está en `.gitignore` y nunca se sube).

## Objetivo de negocio

| | |
|---|---|
| **Línea base** | Tasa de incumplimiento de la cartera: **19.95 %** (1,189 de 5,960). Sin priorización, revisar el 24 % de las solicitudes al azar capturaría solo ~24 % de los incumplimientos. |
| **Meta** | (1) Que los perfiles prioritarios concentren **≥ 70 % de los incumplimientos con ≤ 25 % de las solicitudes** (hoy: 9 perfiles, 1,443 solicitudes = 24.2 %, que contienen 877 incumplimientos = 73.8 %; su tasa es 60.8 % contra 6.9 % en el resto). (2) Modelo de apoyo con **AUC ≥ 0.85 y recall ≥ 0.70** (hipótesis H4a; Gradient Boosting en validación: AUC 0.965). |
| **Decisión que habilita** | Analista: qué perfiles pasan a evaluación detallada. Gerente: a qué segmentos dirigir la atención. Supervisor: qué grupos marcar para seguimiento. El tablero no aprueba ni rechaza solicitudes. |

## Observaciones de la exposición del 21 de octubre: qué cambió y dónde quedó

| Observación recibida | Estado | Qué cambió | Dónde quedó |
|---|---|---|---|
| Las gráficas se confundían con el EDA; el EDA no era lo esencial. | Cerrada | Se eliminaron las gráficas de exploración por variable. Cada gráfica responde a una pregunta y a una decisión. | Analista › Mapa de riesgo (mapa de calor deuda sobre ingreso × líneas morosas); Gerente › gráfico de puntos por grupo. |
| Faltaba el flujo de los datos. | Parcial | Cadena solicitudes → incumplen → tasa, línea de referencia «Cartera», leyenda del semáforo con las reglas de alerta, fecha de actualización en cada pantalla y fuente al pie. El diagrama completo del flujo está en el documento de diseño. | Analista › Portafolio; encabezado de todas las pantallas; `app.py` (`cargar`, `segmentos`, `leyenda`). |
| Flujo de pantallas no constante. | Cerrada | Un solo recorrido: inicio de sesión → pantalla del rol → detalle y regreso. Los filtros aplican igual en todas las pantallas. | Menú lateral y botón «Filtros» (arriba a la derecha). |
| El analista debe ver el desempeño del modelo. | Cerrada | Pantalla con AUC, recall, precisión, umbral y matriz de confusión, con una frase que explica cada métrica y la meta del equipo. Alcance: apoyo, no aprueba ni rechaza. | Analista › Desempeño del modelo; valores en `modelo_sas.json`. La matriz de confusión se reconstruyó a partir de las métricas del reporte de SAS (no se leyó directamente); se confirma con la matriz de SAS cuando el equipo la comparta. |
| Faltaba el recorrido del gerente. | Parcial | KPIs → gráfico de puntos con la cartera como referencia → tabla de segmentos ordenada por casos de más → descarga CSV. Sin créditos individuales. El detalle por segmento se ve en el tooltip y en las barras desplegables. | Gerente › Comparativo de cartera. |
| Faltaba el recorrido del supervisor. | Cerrada | Tabla con tasa contra la cartera, solicitudes y alerta; selección múltiple; marcar o quitar de seguimiento; descarga CSV. Sin gráficas en el tiempo (la base no tiene fechas). | Supervisor › Seguimiento de cartera. |

Observaciones adicionales de la retro y de la revisión del 4 de noviembre:

| Observación | Estado | Qué cambió / dónde |
|---|---|---|
| Filtros arriba, no tan visibles. | Cerrada | Botón «Filtros» discreto, arriba a la derecha, con el número de filtros activos. |
| Arriba siempre va lo más importante. | Cerrada | Indicadores (KPI) en la parte superior de cada pantalla. |
| Preguntas clave. | Cerrada | Cada pantalla tiene su pregunta bajo el título. |
| No incluir títulos en grande. | Cerrada | Títulos de sección de tamaño moderado. |
| Dashboard dinámico, botones a la granularidad. | Parcial | Clic en una fila de «Perfiles a revisar» abre su detalle. |
| No mezclar snapshots con gráficas en el tiempo. | Cerrada | No hay series de tiempo. |
| ¿Por qué no pensar en el solicitante? | Cerrada | Analista › Nueva solicitud: se captura una solicitud y un modelo preliminar (regresión logística, AUC 0.902 en validación) estima la probabilidad y los factores que pesan; no aprueba ni rechaza. El modelo campeón de SAS aún no está conectado. |
| Cambiar los nombres de variables para quien no los conoce. | Cerrada | «Deuda sobre ingreso», «Líneas de crédito morosas», etc., más glosario en el menú lateral. |
| Un ratio para los datos. | Cerrada | «1 de cada N» y «× la cartera». |
| Identidad visual. | Cerrada | Paleta azul y blanca, tipografía serif en títulos, sin emojis. |
| Cada KPI contra un benchmark, con semáforo. | Cerrada | Punto de color y referencia en cada indicador. |
| Cifras que se explican solas; relaciones de un vistazo. | Cerrada | Subtítulo con la pregunta, leyenda del semáforo, cadena solicitudes → incumplen → tasa. |
| Analista en varias pantallas. | Cerrada | Cinco pantallas. |
| Gerente simplificado. | Cerrada | Tres KPIs, un gráfico y una tabla. |
| Casos en tabla en lugar de scroll. | Cerrada | Tablas con todas las filas visibles. |

## Archivos

- `app.py`: aplicación Streamlit.
- `estilos.py`: hoja de estilos, fuente única de colores y símbolos del tablero (verificados por el CI).
- `scripts/verificar_contraste.py`: calcula el contraste WCAG y la distinción para daltonismo.
- `scripts/generar_hash.py`: genera el hash de una contraseña para los secretos.
- `tests/`: pruebas automáticas (acceso por rol, estado vacío, sin contraseñas en el repositorio).
- `docs/entregable-3.md` y `docs/entregable-4.md`: documentos de los entregables 3 y 4.
- `negocio.md`, `graficas.md`, `acceso.md`, `CLAUDE.md`: objetivo de negocio, fichas por gráfica, matriz de acceso y convenciones del repositorio.
- `investigacion/`: investigaciones 00 a 04. `prompts/`: registro de prompts B1 a B4.
- `scripts/generar_docs.py`, `scripts/pendientes.py`: documentación viva y lista de campos por completar.
- `hmeq_preparado_1_con_motivo.csv`: datos (HMEQ preparado, con `REASON_FALTANTE`).
- `modelo_sas.json`: resultados del modelo de SAS que se muestran en la pantalla del analista.
- `contrato-prompt.md`: especificación del producto (qué muestra y qué forma tiene la salida).
- `prompts/B1.md`: registro de prompts por etapa.
- `.streamlit/config.toml`, `requirements.txt`, `logo.png`, `LEEME.md`.

## Límites

El acceso por persona usa cuentas con contraseña guardada como hash en los secretos del host, no en el repositorio. El repositorio es público (incluye los datos, que son el conjunto público HMEQ). Limitaciones del acceso: ver docs/entregable-3.md, sección 6. Las decisiones y el seguimiento solo viven en la sesión del navegador.
