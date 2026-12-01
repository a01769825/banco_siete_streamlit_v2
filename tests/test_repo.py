"""Regresión del repositorio: que no falte nada de lo que la rúbrica busca y que lo ya logrado siga en pie."""
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent

REQUERIDOS = [
    "README.md", "app.py", "requirements.txt", "hmeq_preparado_1_con_motivo.csv", "negocio.md",
    "contrato-prompt.md", "contrato-datos.md", "graficas.md", "acceso.md", "estilos.py", "CLAUDE.md",
    "prompts/B1.md", "prompts/B2.md", "prompts/B3.md", "prompts/B4.md",
    "investigacion/00-sdlc-genai.md", "investigacion/01-jerarquia.md", "investigacion/02-contraste-daltonismo.md",
    "investigacion/03-autenticacion.md", "investigacion/04-metricas.md",
    "docs/entregable-3.md", "docs/entregable-4.md", ".github/workflows/contraste.yml",
    ".github/workflows/validar-datos.yml", ".github/workflows/docs.yml", "scripts/generar_docs.py",
]


def test_archivos_requeridos():
    faltan = [r for r in REQUERIDOS if not (RAIZ / r).exists()]
    assert not faltan, faltan


def test_readme_primera_linea_es_la_url():
    assert (RAIZ / "README.md").read_text(encoding="utf-8").splitlines()[0].startswith("https://")


def test_fichas_primera_linea():
    e3 = (RAIZ / "docs/entregable-3.md").read_text(encoding="utf-8").splitlines()[0]
    assert e3.startswith("https://github.com/") and "/actions/runs/" in e3
    e4 = (RAIZ / "docs/entregable-4.md").read_text(encoding="utf-8").splitlines()[0]
    assert e4.startswith("https://") and "github.io" in e4


def test_estilos_es_fuente_unica():
    assert not (RAIZ / "paleta.py").exists()
    assert "from estilos import" in (RAIZ / "app.py").read_text(encoding="utf-8")


def test_cada_grafica_tiene_ficha():
    import re
    app = (RAIZ / "app.py").read_text(encoding="utf-8")
    claves = re.findall(r'^\s+"(\w+)": "¿', app, flags=re.M)
    assert len(claves) >= 8
    fichas = (RAIZ / "graficas.md").read_text(encoding="utf-8")
    for pregunta in re.findall(r'^\s+"\w+": "(¿[^"]+)"', app, flags=re.M):
        assert pregunta in fichas, f"Falta en graficas.md: {pregunta}"
