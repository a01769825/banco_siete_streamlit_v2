# Investigación 1 — Jerarquía visual (Equipo 2)

**Pregunta:** ¿qué debe ver primero quien decide, y por qué?

## Fuentes consultadas (25/11/2026)
- Nielsen Norman Group, vía Interaction Design Foundation, «Visual Hierarchy»: si cuesta trabajo saber dónde mirar en una página, probablemente al diseño le falta una jerarquía visual clara (cita de Kelley Gordon, NN/g). https://ixdf.org/literature/topics/visual-hierarchy
- Estudios de seguimiento ocular de NN/g (2006): se escanea en patrón F en contenido denso, y los encabezados funcionan como mapa («layer-cake»). Resumen: https://www.designyourway.net/blog/visual-hierarchy/
- Principios de jerarquía (tamaño, color, proximidad; origen en la Gestalt): https://thedecisionlab.com/reference-guide/design/visual-hierarchy y https://www.toptal.com/designers/ui/golden-ratio-in-design
- W3C WCAG 2.2, SC 1.4.3 (contraste mínimo): https://www.w3.org/wai/wcag22/understanding/contrast-minimum.html y SC 1.4.11 (contraste no textual): https://w3.org/WAI/WCAG22/Understanding/non-text-contrast

## Decisión de diseño que sale de cada fuente
| Fuente | Decisión aplicada en el tablero |
|---|---|
| NN/g: dónde mirar | Cada pantalla abre con el hallazgo o el indicador principal; lo secundario va en texto menor. |
| Patrones de lectura | Títulos de hallazgo en negrita; la lectura de filtros («Estás viendo N de M») siempre al inicio. |
| Énfasis y proximidad | El rojo se reserva al nivel Prioritario; tarjetas agrupadas por tema. |
| WCAG 1.4.3 / 1.4.11 | Contraste calculado en el pipeline (`scripts/verificar_contraste.py`). |

Ver también `docs/entregable-3.md`, sección 3.
