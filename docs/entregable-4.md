https://a01769825.github.io/banco_siete_streamlit_v2/
[PEGAR AQUÍ el enlace a la corrida VERDE del cierre (Actions › el último run de «Contraste de la paleta» en main, el lunes 30 de noviembre)]

# Entregable 4 · Banco Siete: sostener lo que existe y medirlo

Equipo 2 · TI3008C · Estado del repositorio y de la URL publicada: lunes 30 de noviembre de 2026. Tablero: la URL de la primera línea del `README.md`. Todo lo que se afirma aquí se puede comprobar en el repositorio.

## 1. Métricas de producto, contra la línea base y la meta del Entregable 1

Línea base y meta: `negocio.md` (tasa de incumplimiento de la cartera 19.95 %; meta: ≥ 70 % de los incumplimientos en ≤ 25 % de las solicitudes; modelo con AUC ≥ 0.85 y recall ≥ 0.70).

| Métrica | Línea base / meta | Valor medido | Ventana de medición | Qué implica |
|---|---|---|---|---|
| Concentración de incumplimientos en perfiles prioritarios | Meta: ≥ 70 % de incumplimientos con ≤ 25 % de las solicitudes. Al azar: ~24 % con 24 % | **73.8 %** de los incumplimientos (877 de 1,189) en **24.2 %** de las solicitudes (1,443 de 5,960), en 9 perfiles | CSV del repositorio, 5,960 solicitudes, medido el 29/11/2026 (reproducible con las pruebas) | Revisando una de cada cuatro solicitudes, empezando por esos 9 perfiles, se alcanzan unos tres de cada cuatro incumplimientos, frente a uno de cada cuatro al azar (3.05 veces). Meta cumplida. |
| Tasa dentro de los perfiles prioritarios | Cartera: 19.95 % | **60.8 %** contra **6.9 %** en el resto | Igual | Un perfil prioritario incumple casi nueve veces más que el resto; por eso se revisa primero. |
| AUC del modelo de apoyo (SAS, Gradient Boosting) | Meta ≥ 0.85 | **0.9652** | Conjunto de validación, n = 1,788, umbral 0.50 | Supera la meta. Ver advertencias abajo. |
| Recall del modelo | Meta ≥ 0.70 | **76.75 %** (274 de 357 incumplimientos detectados) | Igual | De cada 100 clientes que incumplen detecta unos 77 y deja unos 23 sin detectar: por eso solo apoya la decisión. |
| Precisión del modelo | — | **87.54 %** (274 de 313 alertas) | Igual | De cada 100 alertas del modelo, unas 12 son falsas alarmas. |

**Advertencias (declaradas por el equipo):**
- La matriz de confusión **no se leyó de SAS**: se reconstruyó de exactitud, tasa de falsos positivos, FDR, F1 y KS (ver `modelo_sas.json`); precisión y recall salen de ella.
- No tenemos un conjunto de prueba independiente; el KS en entrenamiento es 1, señal de sobreajuste.
- La pantalla «Nueva solicitud» usa una regresión logística propia (AUC 0.902), distinta del campeón de SAS; lo indica la propia pantalla.
- Es una sola medición sobre un archivo fijo (HMEQ); la base no tiene fechas, así que no hay serie en el tiempo.

## 2. Las cuatro métricas del pipeline

Salen del historial de GitHub Actions (`actions/runs`, 46 corridas), no se estiman. **Ventana: del 15/11/2026 20:52 al 25/11/2026 19:20 (hora de CDMX), 9.9 días.** [EQUIPO: el lunes 30, volver a exportar el historial (`https://api.github.com/repos/a01769825/banco_siete_streamlit_v2/actions/runs?per_page=100`) y actualizar esta tabla; la ventana habrá crecido.]

| Métrica | Valor | Cómo se calculó | Qué implica |
|---|---|---|---|
| Frecuencia de despliegue | **29** corridas exitosas del workflow «Validar datos» sobre `main` en 9.9 días (≈ 2.9 por día), pero concentradas en **3 días**: 25 el 15/11, 1 el 17/11 y 3 el 25/11 | Una corrida exitosa en `main` = un cambio que llegó a la URL (Streamlit Cloud redespliega al hacer push a `main`) | Los cambios llegan en ráfagas de trabajo, no de forma continua; con tan pocos días no se puede hablar de un ritmo estable. |
| Tiempo del commit al despliegue | Mediana **21 s** (mínimo 16 s, máximo 125 s) | Marca de tiempo del commit contra el fin de la corrida | Un cambio queda revisado en menos de medio minuto. **Límite declarado:** no medimos el tiempo de reconstrucción de Streamlit Cloud, porque Actions no lo registra. |
| Tasa de fallo del cambio | **3 de 46** corridas en rojo (6.5 %); en `main`: **0 de 32**; en «Validar datos»: **0 de 37** | Corridas rojas entre el total | Las tres rojas fueron al montar el workflow de contraste en una rama (no llegaron a `main`). El 30/11 se añadió una corrida roja deliberada en la rama `prueba-tipo-loan` (ver el README y la última fila de la sección 5); no cuenta contra `main`, y esta tabla se calculó antes de esa prueba. |
| Tiempo de restauración | **18 min** desde la primera corrida roja (18:43) hasta la primera verde (19:01) del 25/11; **6 min** desde la última roja | De la corrida roja a la verde siguiente del mismo workflow | El fallo de contraste se resolvió en menos de media hora, en una rama. |

Observación honesta: «Validar datos» **nunca** había fallado en 37 corridas, por lo que hasta la prueba deliberada no teníamos evidencia de que detuviera un cambio malo (ver README: corrida roja y verde).

## 3. Design thinking: qué cambió del mockup al producto y por qué

**Evidencia (con fecha donde la hay):**
| Etapa | Artefacto | Fecha |
|---|---|---|
| Entender y definir (usuario, decisión, preguntas, matriz de evidencia) | `docs/design-thinking/lienzo-equipo2.pdf`: lienzo de diseño de solución analítica, firmado por los 7 integrantes presentes | Sin fecha registrada: el lienzo se completó a mano y el documento no la trae |
| Prototipar | `docs/design-thinking/mockup-banco-siete.pdf`: login y las pantallas de Analista, Gerente y Supervisor | Fecha de actualización mostrada en el mockup: 02/11/2026 |
| Probar con el profesor | Exposición del 21 de octubre y retroalimentación del 4 de noviembre | Ver la tabla de observaciones del `README.md` |
| Probar con un usuario externo | `docs/prueba-usuario.md` | 30/11/2026 |
| Construir y volver a probar | Commits de `main` (primer commit de la versión 2: 05/11/2026) | Historial del repositorio |
| Iterar | Entregables 2 (15/11) y 3 (25/11) | Historial del repositorio y `docs/entregable-3.md` |

**Del lienzo a la pantalla (qué se mantuvo y qué cambió):**
| En el lienzo | En el producto | Por qué |
|---|---|---|
| P1 tasa de incumplimiento; P2 deuda sobre ingreso; P3 morosidad; P4 monto | Indicadores con semáforo, mapa de calor deuda × morosidad, barras por grupo, filtro de monto | Las mismas preguntas, mostradas contra la cartera como referencia |
| Filtro «Periodo de solicitud» | Eliminado | El conjunto de datos no tiene fechas |
| Filtro «BAD» (la variable objetivo) | Eliminado | Filtrar por el resultado distorsiona la tasa que se quiere medir |
| Filtro «Años en el empleo» | Reemplazado por monto, valor de la propiedad, motivo y ocupación | Cada filtro debe estar amarrado a una decisión (Entregable 3) |
| Riesgo: «se apruebe automáticamente un préstamo» → «no tomar decisiones automáticas» | Cada pantalla dice que el tablero apoya la decisión y no aprueba ni rechaza | Es el riesgo que el propio lienzo identificó |

**Del mockup a la versión construida:**
| En el mockup | En el producto | Por qué |
|---|---|---|
| 5,123 solicitudes y 19.8 % (cifras de ejemplo) | 5,960 solicitudes y 19.95 % (datos reales) | El mockup usaba cifras de prueba; los datos de HMEQ dan otras |
| 8 perfiles prioritarios, 625 solicitudes | 9 perfiles, 1,443 solicitudes | Consecuencia de las cifras reales y de la regla (≥ 30 solicitudes y ≥ 1.5×) |
| Cuatro filtros siempre visibles | Un botón «Filtros» con el número de filtros activos | Retroalimentación del 21/10: los filtros no deben ser tan visibles |
| Alerta solo con un punto de color | Símbolos ▲ ◆ ● ○ además del color, con contraste calculado | Entregable 3: la identidad de la categoría no debe depender solo del color |
| Inicio de sesión sin mecanismo | Cuentas por persona, hash y matriz de acceso por rol | Entregable 3: acceso por persona |
| Tres pantallas | Además «Nueva solicitud» y «Desempeño del modelo» | Observación del 21/10: el analista debe ver el desempeño del modelo y pensar en el solicitante |

**Prueba con una persona ajena al proyecto** (rol Analista, unos 5 minutos): detalle, citas textuales y decisiones en `docs/prueba-usuario.md`. Lo que validó: el semáforo y las expresiones como «1 de cada 5» se entienden sin ayuda. Dónde se trabó: no sabía cómo entrar sin credenciales, no sabía por dónde empezar en Portafolio, y no entendió términos como AUC y Recall; además notó que el nombre de la plataforma cambia entre pantallas. Decisión: no se publica una cuenta de demostración (el acceso por persona es deliberado); los demás cambios (bloque «Empieza aquí», ayuda en los términos técnicos y un solo nombre de la plataforma) quedan en el backlog, porque esta etapa es de mantenimiento. **Lo que no probamos:** una sola persona no es una muestra representativa; no se probaron Gerente ni Supervisor con usuarios externos; no medimos tiempo de tarea ni accesibilidad.

## 4. Análisis del registro de prompts por etapa del SDLC

Etapas del curso *AI-Native SDLC Playbook*: Plan, Design, Build, Test, Deploy, Maintain.

| Etapa | B1 (bloque 1) | B2 (semana 2) | B3 (Entregable 3) | B4 (esta semana) |
|---|---|---|---|---|
| Plan | 1 | 8 | 1 | 3 |
| Design | 3 | 0 | 2 | 1 |
| Build | 0 | 4 | 4 | 0 |
| Test | 1 | 2 | 0 | 2 |
| Deploy | 1 | 11 | 0 | 0 |
| Maintain | 2 | 0 | 0 | 1 |
| **Total** | 8 | 25 | 7 | 7 |

(B1 y B2 vienen de `investigacion/00-sdlc-genai.md` §1. B3 y B4 son reconstrucciones del registro: ver las notas de transparencia en `prompts/B3.md` y `prompts/B4.md`; la conversación real tuvo además muchos mensajes operativos de Deploy que el registro resume.)

**Qué delegamos a la IA:** borradores de documentos, el contrato de datos y su validación, el script de contraste y el workflow, la migración a cuentas con hash, las pruebas automáticas, el cálculo de métricas y la búsqueda de fuentes.

**Qué no delegamos:** las decisiones de negocio (reglas de alerta, mínimo de 30 solicitudes, qué es un perfil prioritario, la línea base y las metas); mantener «Sin dato» como categoría; que el tablero apoye y no apruebe; las contraseñas reales; quién hace cada commit; y subir y verificar todo en GitHub y en la URL.

**Lo que muestra el registro:** casi no hubo prompts de Design en las semanas de construcción (las decisiones de diseño las propuso la IA y el equipo las confirmó), y casi no hubo prompts de Test: probamos con capturas. En esta semana la etapa Maintain apareció por primera vez como trabajo propio.

## 5. Guía para calificar los cuatro entregables

Corrida verde del 30 de noviembre: la de la línea 2 de este archivo. La URL del tablero es la primera línea del `README.md`. Las filas que dependen de un enlace las completa el equipo antes del cierre.

### Entregable 1
| Criterio | Dónde está la evidencia |
|---|---|
| La URL abre en ventana privada y muestra el dataset | `README.md` línea 1; al abrir se ven las 5,960 solicitudes. |
| Observaciones del 21 de octubre cerradas, con qué cambió y dónde quedó | `README.md`, tablas «Observaciones de la exposición…» y «Observaciones adicionales…» |
| El prompt: qué debe mostrar, diseño de la salida, prompt literal, qué cambiamos | `contrato-prompt.md` (el primer mensaje está marcado como reconstrucción: el original, en francés, no se conserva) |
| Objetivo de negocio con línea base, meta y decisión | `negocio.md` y `README.md` («Objetivo de negocio») |
| Registro de prompts completo, con la etapa | `prompts/B1.md` (un mensaje marcado como reconstrucción), `prompts/B2.md`, `prompts/B3.md`, `prompts/B4.md` |

### Entregable 2
| Criterio | Dónde está la evidencia |
|---|---|
| Tres cambios al flujo de trabajo, uno dentro y uno fuera del pipeline | `investigacion/00-sdlc-genai.md` §4 |
| Resumen de la investigación con tres preguntas contestadas | `investigacion/00-sdlc-genai.md` §1–3 |
| La revisión de tipos pasa | `validar_datos.py`, `validacion.py`; corrida verde de «Validar datos» en la línea 2 |
| Contrato de datos completo | `contrato-datos.md` (columnas, tipos, unidades, origen y significado del vacío) |
| El pipeline detiene el cambio que rompe el dato | `README.md`: [corrida roja deliberada (tipo de LOAN)](https://github.com/a01769825/banco_siete_streamlit_v2/actions/runs/46519863901) y [corrida verde posterior](https://github.com/a01769825/banco_siete_streamlit_v2/actions/runs/46524461185), ambas en la rama `prueba-tipo-loan` el 30/11/2026 |
| Tabla declarada: procedencia, `column_order`, `hide_index` | `app.py` (tablas del tablero; commit `f00371e`) |
| Individual: compromiso de la semana | `ideas/A0….md` y los commits de cada integrante |
| Individual: idea para el tablero con su usuario y decisión | `ideas/A0….md` (un archivo por integrante) |

### Entregable 3
| Criterio | Dónde está la evidencia |
|---|---|
| Cada gráfica declara su pregunta | `graficas.md`; en la app («Pregunta que responde»); `PREGUNTA` en `app.py` |
| Contraste WCAG 2.2 AA verificado por el pipeline, con corrida verde y roja | `estilos.py`, `scripts/verificar_contraste.py`, `.github/workflows/contraste.yml`; corridas rojas: [#1](https://github.com/a01769825/banco_siete_streamlit_v2/actions/runs/45730716329), [#2](https://github.com/a01769825/banco_siete_streamlit_v2/actions/runs/45730951887), [#3](https://github.com/a01769825/banco_siete_streamlit_v2/actions/runs/45732145401); primera verde: [#4](https://github.com/a01769825/banco_siete_streamlit_v2/actions/runs/45732855574) |
| Jerarquía visual justificada con la investigación 1 | `docs/entregable-3.md` §3 y `investigacion/01-jerarquia.md` |
| Paleta inclusiva; la identidad no depende solo del color | `estilos.py` (símbolos ▲ ◆ ● ○) y la simulación de daltonismo del script |
| «Nada seleccionado» declarado y detenido con `st.stop()` | `app.py`, bloque `if d.empty:` seguido de `st.stop()`; prueba `test_estado_vacio_se_declara_y_se_detiene` |
| Dos controles amarrados a una decisión, con el filtro activo y su conteo | `docs/entregable-3.md` §5; `lectura_filtros()` en `app.py` |
| Autenticación por persona: matriz, mecanismo con su limitación, rebanada con dos roles | `acceso.md`; `test_roles_ven_menus_distintos` |
| `prompts/B3.md` y la investigación 3 | `prompts/B3.md`, `investigacion/03-autenticacion.md` |

### Entregable 4
| Criterio | Dónde está la evidencia |
|---|---|
| Métricas de producto y del pipeline, con ventana e implicación | Secciones 1 y 2 de este documento |
| Los cuatro entregables completos y los seis binarios pasan juntos sobre la URL publicada | Pruebas de `tests/` (incluyen los archivos requeridos y la primera línea del README) y la corrida verde de la línea 2 |
| Design thinking con evidencia real | Sección 3 y `docs/design-thinking/` |
| Documentación viva generada del repositorio y publicada por el pipeline | Sitio de la línea 1; workflow `.github/workflows/docs.yml`; `scripts/generar_docs.py` |
| Análisis del registro de prompts por etapa | Sección 4 |
| Presentación y defensa | La presentación se entrega en Canvas; la defensa es el 2 de diciembre |

## 6. Documentación publicada

Sitio: https://a01769825.github.io/banco_siete_streamlit_v2/ (primera línea de este archivo). Se genera del repositorio con `scripts/generar_docs.py` (README, contratos, fichas, investigaciones, registros de prompts y la referencia de funciones que sale de los docstrings de `app.py`, `estilos.py` y los scripts) y lo publica el workflow `docs.yml` en cada push a `main`.
