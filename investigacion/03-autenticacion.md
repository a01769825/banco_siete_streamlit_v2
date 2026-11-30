# Investigación 3 — Autenticación y acceso (Equipo 2)

| Decisión de diseño | Fuente que la respalda |
|---|---|
| Guardar solo un hash con sal y algoritmo lento: PBKDF2-HMAC-SHA256 con 600 000 iteraciones (valor recomendado por OWASP desde 2023; OWASP prefiere Argon2id si la plataforma lo permite). | OWASP, *Password Storage Cheat Sheet*: https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html |
| Sal aleatoria de al menos 16 bytes, distinta por usuario. | Mismo cheat sheet de OWASP. |
| No guardar secretos sin cifrar en el repositorio; usar los secretos del host. | Streamlit, «Secrets management»: https://docs.streamlit.io/develop/concepts/connections/secrets-management |
| Cuentas en Settings › Secrets de Community Cloud; en local, `.streamlit/secrets.toml`. | https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/secrets-management |
| Comparar con `hmac.compare_digest` y limitar intentos. | Práctica estándar de la biblioteca de Python; la limitación (contador por sesión) está declarada en `acceso.md`. |

**Límite honesto:** no encontramos documentación oficial que confirme qué roles ofrece Community Cloud en su plan gratuito; la afirmación de que no tiene autorización por rol viene del enunciado del entregable.
