# CLAUDE.md — convenciones del repositorio (Banco Siete, Equipo 2)

Tablero Streamlit de riesgo hipotecario sobre HMEQ. Lee esto antes de tocar el código. Máximo una página; si un error se repite, se agrega aquí.

## Comandos (y qué debe salir)
- `streamlit run app.py` — abre el tablero (necesita `.streamlit/secrets.toml` local; ver `LEEME.md`).
- `python validar_datos.py` — debe imprimir «✓ … 26 columnas cumplen el contrato de datos» y terminar sin error. Si falla, el CSV no cumple `contrato-datos.md`.
- `python scripts/verificar_contraste.py` — debe terminar con «OK» (23 pares de contraste y 24 comparaciones de daltonismo).
- `python -m pytest -q tests` — todas las pruebas en verde (roles, estado vacío, sin contraseñas en el repo, archivos requeridos).

## Cifras de control (cartera completa, sin filtros)
5,960 solicitudes · 1,189 incumplimientos (19.95 %) · 9 perfiles prioritarios con 1,443 solicitudes · 1,267 sin dato de deuda sobre ingreso (62.0 % de incumplimiento). Si sale otra cifra, algo está mal.

## Significado de los datos (lo que la IA no puede deducir del código)
- `DELINQ`, `DEROG` y `NINQ` vacíos vienen como **0**; solo `*_FALTANTE = 1` dice que no había dato.
- Todos los `JOB_*` en 0 significa «Gerencia», no falta de dato.
- «Sin dato» es una categoría propia: no se imputa ni se mezcla con 0.
- Hay dos bases (`hmeq_preparado_1` y `PREPPED_2`): no son iguales. La app usa `hmeq_preparado_1_con_motivo.csv`.
- Semáforo: Prioritario ≥ 1.5× la cartera, Vigilar 1.15–1.5×, Normal < 1.15×, «Pocos datos» con menos de 30 solicitudes.

## Reglas del repositorio
1. **Los colores viven en `estilos.py`** (fuente única). Si cambias uno, corre `scripts/verificar_contraste.py`: debe seguir en verde.
2. **Nada de contraseñas ni datos personales reales en el repositorio.** Las cuentas viven en los secretos del host; `.streamlit/secrets.toml` está en `.gitignore`.
3. **Cada gráfica declara su pregunta** (diccionario `PREGUNTA` en `app.py`, y su ficha en `graficas.md`).
4. **Si los filtros dejan cero solicitudes, la app se detiene con `st.stop()`** — no quitar ese bloque.
5. **Cambios al CSV:** primero se cambia `contrato-datos.md`, luego el archivo; `validar_datos.py` los compara.
6. **No agregar pantallas nuevas sin una pregunta y una decisión** en `graficas.md`. La etapa actual es mantener, no agregar.
7. Cada cambio se sube con commit propio de quien lo hizo (si trabajan en pareja, `Co-authored-by:` en el mensaje).

## Errores que ya cometimos
- La app desplegada mostraba 5,953 solicitudes en vez de 5,960 (el control de valor excluía casos): hay prueba para evitarlo.
- La IA confundió las dos bases y dijo que eran iguales.
- La paleta original no cumplía WCAG (ámbar 2.44:1, verde 4.25:1, gris 3.06:1 sobre blanco).
- Una contraseña de demostración quedó en el historial de git.
