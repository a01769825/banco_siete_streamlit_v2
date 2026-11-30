"""Genera el sitio de documentación a partir del repositorio (no se escribe a mano).

Uso:  python scripts/generar_docs.py   → crea site_src/ y mkdocs.yml; luego `mkdocs build`.
Incluye: README, contratos, fichas, investigaciones, registros de prompts y la referencia de funciones,
que sale de los docstrings de app.py, estilos.py y scripts/ (módulo `ast`).
"""
import ast
import re
import shutil
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SALIDA = RAIZ / "site_src"

PAGINAS = [  # (origen, destino, título)
    ("README.md", "index.md", "Inicio"),
    ("negocio.md", "negocio.md", "Objetivo de negocio"),
    ("contrato-prompt.md", "contrato-prompt.md", "Contrato del prompt"),
    ("contrato-datos.md", "contrato-datos.md", "Contrato de datos"),
    ("graficas.md", "graficas.md", "Fichas por gráfica"),
    ("acceso.md", "acceso.md", "Acceso y dato sensible"),
    ("CLAUDE.md", "claude.md", "Convenciones del repositorio"),
    ("docs/entregable-3.md", "entregable-3.md", "Entregable 3"),
    ("docs/entregable-4.md", "entregable-4.md", "Entregable 4"),
    ("docs/prueba-usuario.md", "prueba-usuario.md", "Prueba con usuario externo"),
]


def resumen_modulo(ruta: Path) -> str:
    arbol = ast.parse(ruta.read_text(encoding="utf-8"))
    lineas = [f"## `{ruta.relative_to(RAIZ).as_posix()}`", ""]
    doc = ast.get_docstring(arbol)
    if doc:
        lineas += [doc, ""]
    for nodo in arbol.body:
        if isinstance(nodo, ast.FunctionDef) and not nodo.name.startswith("_"):
            firma = ", ".join(a.arg for a in nodo.args.args)
            d = (ast.get_docstring(nodo) or "(sin docstring)").splitlines()[0]
            lineas.append(f"- `{nodo.name}({firma})` — {d}")
    lineas.append("")
    return "\n".join(lineas)


def main():
    if SALIDA.exists():
        shutil.rmtree(SALIDA)
    SALIDA.mkdir()
    nav = []
    for origen, destino, titulo in PAGINAS:
        ruta = RAIZ / origen
        if ruta.exists():
            texto = ruta.read_text(encoding="utf-8")
            # Los enlaces del repositorio (docs/x.md, investigacion/x.md) apuntan a otra ruta dentro del sitio.
            texto = re.sub(r"\]\(docs/([^)#]+)", r"](\1", texto)
            texto = re.sub(r"\]\((investigacion|prompts)/([^)#]+)", r"](\1-\2", texto)
            (SALIDA / destino).write_text(texto, encoding="utf-8")
            nav.append((titulo, destino))
    for carpeta, titulo in (("investigacion", "Investigación"), ("prompts", "Registro de prompts")):
        for f in sorted((RAIZ / carpeta).glob("*.md")):
            shutil.copy(f, SALIDA / f"{carpeta}-{f.name}")
            nav.append((f"{titulo}: {f.stem}", f"{carpeta}-{f.name}"))
    ref = ["# Referencia de funciones", "", "Generada del código con `scripts/generar_docs.py` (docstrings).", ""]
    for r in ("app.py", "estilos.py", "validacion.py", "validar_datos.py", "scripts/verificar_contraste.py",
              "scripts/generar_hash.py", "scripts/generar_docs.py"):
        if (RAIZ / r).exists():
            ref.append(resumen_modulo(RAIZ / r))
    (SALIDA / "referencia.md").write_text("\n".join(ref), encoding="utf-8")
    nav.append(("Referencia de funciones", "referencia.md"))
    (RAIZ / "mkdocs.yml").write_text(
        "site_name: Banco Siete · Documentación\nsite_url: https://a01769825.github.io/banco_siete_streamlit_v2/\n"
        "docs_dir: site_src\nsite_dir: site\nnav:\n" + "\n".join(f"  - '{t}': {d}" for t, d in nav) + "\n",
        encoding="utf-8")
    print(f"Documentación generada: {len(nav)} páginas en {SALIDA.name}/")


if __name__ == "__main__":
    main()
