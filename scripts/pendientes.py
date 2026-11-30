"""Lista los campos que el equipo todavía debe completar ([EQUIPO …], [PEGAR …], [PENDIENTE …]).
Uso:  python scripts/pendientes.py     (informativo: siempre termina bien; en el CI solo avisa)
"""
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PATRON = re.compile(r"\[(EQUIPO|PEGAR|PENDIENTE)[^\]]*\]?")
total = 0
for f in sorted(RAIZ.rglob("*.md")):
    if any(p in f.parts for p in ("site_src", "site", "ideas", ".git")):
        continue
    for n, linea in enumerate(f.read_text(encoding="utf-8", errors="ignore").splitlines(), 1):
        if PATRON.search(linea):
            total += 1
            print(f"{f.relative_to(RAIZ).as_posix()}:{n}: {PATRON.search(linea).group(0)[:90]}")
print(f"\n{total} campo(s) por completar." if total else "\nNo quedan campos por completar.")
