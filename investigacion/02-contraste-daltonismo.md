# Investigación 2 — Contraste y daltonismo (Equipo 2)

> [EQUIPO: confirmar que esta es la investigación 2 del curso; si la suya trata otro tema, reemplazar este archivo por la suya.]

**Pregunta:** ¿qué razón de contraste exige WCAG 2.2 AA y cómo se verifica sin «ojo»?

- WCAG 2.2 SC 1.4.3: texto normal 4.5:1; texto grande (18 pt, o 14 pt en negrita) 3:1. https://www.w3.org/wai/wcag22/understanding/contrast-minimum.html
- WCAG 2.2 SC 1.4.11: elementos gráficos significativos 3:1 contra el color adyacente. https://w3.org/WAI/WCAG22/Understanding/non-text-contrast
- SC 1.4.1 (uso del color): la información no debe transmitirse solo con color; por eso cada nivel lleva símbolo (▲ ◆ ● ○).

**Aplicación:** `estilos.py` define los pares y `scripts/verificar_contraste.py` los calcula (razón = (L1+0.05)/(L2+0.05)) y simula protanopía, deuteranopía y tritanopía (matrices de Machado) exigiendo ΔE ≥ 15 entre niveles. El pipeline lo ejecuta en cada push (`.github/workflows/contraste.yml`).
