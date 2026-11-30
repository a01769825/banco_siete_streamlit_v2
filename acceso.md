# Acceso y dato sensible — Banco Siete (Equipo 2)

## Qué dato es sensible y qué no
| Dato | ¿Sensible? | Dónde vive | Cómo se protege |
|---|---|---|---|
| Solicitudes HMEQ (`hmeq_preparado_1_con_motivo.csv`) | No: conjunto público, sin nombres ni datos de contacto de personas reales | Repositorio (público) | No contiene datos personales reales |
| Contraseñas de las cuentas | **Sí** | Nunca en el código ni en el repositorio | Solo se guarda un hash PBKDF2-SHA256 con sal, en los secretos del host (Streamlit Cloud › Settings › Secrets) |
| Decisiones y seguimiento marcados en la app | Operativo | Solo en la sesión del navegador | No se guardan en disco ni en base de datos |

## Matriz de acceso por rol
| Pantalla | Analista | Gerente | Supervisor |
|---|---|---|---|
| Portafolio | ✔ | | |
| Mapa de riesgo | ✔ | | |
| Perfiles a revisar | ✔ | | |
| Nueva solicitud | ✔ | | |
| Desempeño del modelo | ✔ | | |
| Comparativo de cartera | | ✔ | |
| Seguimiento de cartera | | | ✔ |

El gerente y el supervisor no ven créditos individuales.

## Mecanismo
- Cada persona tiene su cuenta (usuario, rol y hash). El rol sale de la cuenta, no de un selector.
- La matriz se aplica en el servidor (`PANTALLAS` en `app.py`): el menú solo muestra las pantallas del rol y, además, la app se detiene (`st.stop()`) si la pantalla pedida no es del rol.
- Hasta 5 intentos fallidos por sesión.
- Comparación de hashes con `hmac.compare_digest`; sin cuentas configuradas, la app se detiene.
- Generar un hash: `python scripts/generar_hash.py`. Formato de las cuentas: `.streamlit/secrets.toml.example`.

## Limitaciones (escritas, no escondidas)
- El plan gratuito de Streamlit Community Cloud no tiene autorización por rol propia: el control es el de la aplicación, no el de la plataforma.
- El contador de intentos es por sesión: recargar la página lo reinicia.
- La URL es pública: quien la tenga llega a la pantalla de inicio de sesión. Una liga difícil de adivinar no es control de acceso.
- Las cuentas se administran a mano en los secretos; no hay recuperación de contraseña, expiración ni doble factor.
- Una contraseña de demostración anterior sigue en el historial de git; por eso las cuentas actuales usan contraseñas distintas.

Evidencia: `tests/test_app.py` (`test_roles_ven_menus_distintos`, `test_login_mal`, `test_bloqueo_por_intentos`, `test_no_hay_contrasenas_en_el_repo`).
