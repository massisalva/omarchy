#!/usr/bin/env python3
"""Lleva a manual/es-AR los cambios que upstream hizo en el manual en inglés.

Los capítulos de es-AR tienen las mismas líneas que el inglés que traducen.
Así, cada cambio del inglés entre BASE (el inglés que ya estaba traducido) y
el working tree (el inglés nuevo, después del merge) cae en las mismas líneas
de es-AR, y se reemplazan solo esas: el resto de la traducción no se toca.

BASE es el punto en común del fork y upstream antes del merge. Con el merge ya
commiteado en HEAD:

    BASE=$(git merge-base HEAD^1 HEAD^2)

Uso, desde la raíz del repo:

    python3 scripts/es-ar-manual-hunks.py show  --base "$BASE" 17-ai.md
    python3 scripts/es-ar-manual-hunks.py apply --base "$BASE" 17-ai.md 17-ai.json

Si upstream renumeró el capítulo, primero se renombra el de es-AR al nombre
nuevo (git mv) y se indica el nombre viejo con --from:

    python3 scripts/es-ar-manual-hunks.py show --base "$BASE" --from 17-ai.md 32-ai.md

`show` lista cada hunk numerado: las líneas de es-AR que reemplaza (ES-) y el
inglés nuevo (EN+). `apply` toma un JSON {"<n>": ["línea", ...]} con la
traducción de cada hunk; cada lista tiene que tener tantas líneas como el EN+
de su hunk ([] para un hunk que solo borra). Se aplica todo o nada, y al final
comprueba que el capítulo quede con las mismas líneas que el inglés nuevo.

Después hay que registrar los capítulos con `scripts/i18n-sync.py manifest`
(paso 6 de agents/skills/es-ar-upstream-sync.md).
"""
import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path


def git(*args):
    return subprocess.check_output(["git", *args], text=True)


def hunks(base, chapter, old_chapter):
    """Hunks entre manual/<old_chapter> en BASE y manual/<chapter> del working tree, sin contexto."""
    if old_chapter == chapter:
        diff = git("diff", "-U0", base, "--", f"manual/{chapter}")
    else:
        # El capítulo cambió de número: se compara el texto viejo, guardado aparte, con el nuevo.
        with tempfile.NamedTemporaryFile("w", suffix=".md") as old:
            old.write(git("show", f"{base}:manual/{old_chapter}"))
            old.flush()
            # --no-index sale con 1 cuando hay diferencias.
            run = subprocess.run(["git", "diff", "--no-index", "-U0", old.name, f"manual/{chapter}"], capture_output=True, text=True)
            if run.returncode not in (0, 1):
                sys.exit(run.stderr)
            diff = run.stdout
    out = []
    for line in diff.splitlines():
        m = re.match(r"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@", line)
        if m:
            start, count = int(m.group(1)), int(m.group(2) or 1)
            # Con count 0 (inserción pura), git da la línea anterior al punto de inserción.
            out.append({"start": start if count else start + 1, "count": count, "new": []})
        elif out and line.startswith("+") and not line.startswith("+++"):
            out[-1]["new"].append(line[1:])
    return out


def lines(text):
    return text.split("\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=["show", "apply"])
    parser.add_argument("--base", required=True, help="commit con el inglés que ya estaba traducido")
    parser.add_argument("chapter", help="nombre del capítulo, por ejemplo 17-ai.md")
    parser.add_argument("--from", dest="old_chapter", help="nombre que tenía el capítulo en BASE, si upstream lo renumeró (por ejemplo 17-ai.md para el 32-ai.md de hoy)")
    parser.add_argument("translations", nargs="?", help="JSON con la traducción de cada hunk (para apply)")
    args = parser.parse_args()

    chapter = args.chapter
    path = Path("manual/es-AR") / chapter
    if not path.exists():
        sys.exit(f"{chapter}: no existe en es-AR. Es un capítulo nuevo: traducilo entero a partir de manual/{chapter}.")
    es = lines(path.read_text())
    old_chapter = args.old_chapter or chapter
    old_en = lines(git("show", f"{args.base}:manual/{old_chapter}"))
    if len(es) != len(old_en):
        sys.exit(
            f"{chapter}: es-AR tiene {len(es)} líneas y el inglés de BASE {len(old_en)}. "
            "Sin la misma estructura no se puede aplicar por líneas: traducí este capítulo a mano."
        )
    hs = hunks(args.base, chapter, old_chapter)

    if args.command == "show":
        for i, h in enumerate(hs):
            print(f"=== hunk {i}  (líneas {h['start']}..{h['start'] + h['count'] - 1})")
            for line in es[h["start"] - 1 : h["start"] - 1 + h["count"]]:
                print(f"  ES- {line}")
            for line in h["new"]:
                print(f"  EN+ {line}")
        return

    if not args.translations:
        sys.exit("apply necesita el JSON con las traducciones")
    tr = json.loads(Path(args.translations).read_text())
    expected = {str(i) for i in range(len(hs))}
    if set(tr) != expected:
        sys.exit(f"{chapter}: el JSON tiene los hunks {sorted(tr, key=int)}, se esperaban 0..{len(hs) - 1}")
    for i, h in enumerate(hs):
        if len(tr[str(i)]) != len(h["new"]):
            sys.exit(f"{chapter}: el hunk {i} tiene {len(tr[str(i)])} líneas y el inglés {len(h['new'])}")
    # De abajo hacia arriba, para que los números de línea de BASE sigan valiendo.
    for i in reversed(range(len(hs))):
        h = hs[i]
        es[h["start"] - 1 : h["start"] - 1 + h["count"]] = tr[str(i)]
    new_en = lines(Path("manual", chapter).read_text())
    if len(es) != len(new_en):
        sys.exit(f"{chapter}: quedaría con {len(es)} líneas y el inglés nuevo tiene {len(new_en)}; no se escribió nada")
    path.write_text("\n".join(es))
    print(f"{chapter}: {len(hs)} hunks aplicados")


main()
