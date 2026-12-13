#!/usr/bin/env python3
"""Ciclo de trabajo del equipo en 3 comandos: issue -> rama -> commit/PR -> fusión.

Automatiza el flujo de CONTRIBUTING.md con git y GitHub CLI (gh). Solo usa la librería estándar.

    python scripts/tarea.py nueva "Preparar notebook 03" --tipo research
    python scripts/tarea.py subir "feat(research): agregar notebook 03" research/notebooks/03_hibrido_selectivo.ipynb
    python scripts/tarea.py terminar

Otros:
    python scripts/tarea.py estado          # rama, issue y PR actuales
    python scripts/tarea.py <comando> -h    # ayuda de cada comando
    --simular                               # muestra los comandos sin ejecutarlos

Requisitos (una vez): git, GitHub CLI (`winget install --id GitHub.cli`) y `gh auth login`.
"""
from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
import unicodedata

TIPOS_RAMA = ["feat", "fix", "docs", "research", "chore"]
TIPOS_COMMIT = ["feat", "fix", "docs", "refactor", "test", "chore", "perf", "build", "ci", "style", "revert"]
RE_COMMIT = re.compile(rf"^({'|'.join(TIPOS_COMMIT)})(\([a-z0-9-]+\))?!?: \S.*$")
RE_RAMA = re.compile(rf"^({'|'.join(TIPOS_RAMA)})/(\d+-)?[a-z0-9-]+$")
SIMULAR = False

PLANTILLA_ISSUE = """## Qué hay que hacer

{descripcion}

## Cuándo está terminado

{criterios}

## Notas

Creado con `scripts/tarea.py`.
"""

PLANTILLA_PR = """## Qué cambia

{resumen}

## Por qué

{porque}

{cierre}

## Cómo probarlo

{probar}

## Checklist del autor

- [ ] Mi rama está al día con `main`
- [ ] Probé el cambio (corrí el notebook o abrí la app)
- [ ] Actualicé la documentación afectada (README, bitácora, evidencia del hackathon)
- [ ] No incluyo secretos (`.env`, llaves de AWS, contraseñas) ni datos originales del dataset
- [ ] El PR es pequeño y hace una sola cosa
"""


# ---------------------------------------------------------------- utilidades

def fallar(msg: str) -> None:
    print(f"\n✗ {msg}", file=sys.stderr)
    sys.exit(1)


def paso(msg: str) -> None:
    print(f"→ {msg}")


def correr(args: list[str], capturar: bool = False, permitir_error: bool = False, modifica: bool = True) -> str:
    """Ejecuta un comando. En --simular solo imprime los que modifican algo."""
    if SIMULAR and modifica:
        print("  [simulado] " + " ".join(f'"{a}"' if " " in a else a for a in args))
        return ""
    r = subprocess.run(args, capture_output=capturar, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        detalle = ((r.stderr or "") + (r.stdout or "")).strip() if capturar else ""
        if not permitir_error:
            fallar(f"Falló: {' '.join(args)}" + (f"\n{detalle}" if detalle else ""))
        return detalle
    return (r.stdout or "").strip() if capturar else ""


def leer(args: list[str]) -> str:
    return correr(args, capturar=True, modifica=False)


def requisitos(necesita_gh: bool = True) -> None:
    if not shutil.which("git"):
        fallar("No encuentro git.")
    if leer(["git", "rev-parse", "--is-inside-work-tree"]) != "true":
        fallar("Ejecuta el script dentro del repositorio.")
    if necesita_gh and SIMULAR and not shutil.which("gh"):
        print("  (simulación: gh no está instalado; se omite la comprobación)")
        return
    if necesita_gh:
        if not shutil.which("gh"):
            fallar("No encuentro GitHub CLI (gh). Instálalo una vez:\n"
                   "  Windows: winget install --id GitHub.cli\n"
                   "  macOS:   brew install gh\n"
                   "Luego cierra y abre la terminal y ejecuta: gh auth login")
        r = subprocess.run(["gh", "auth", "status"], capture_output=True, text=True)
        if r.returncode != 0:
            fallar("gh no tiene sesión iniciada. Ejecuta: gh auth login")


def rama_actual() -> str:
    return leer(["git", "branch", "--show-current"])


def rama_principal() -> str:
    ref = correr(["git", "symbolic-ref", "--short", "refs/remotes/origin/HEAD"],
                 capturar=True, permitir_error=True, modifica=False)
    return ref.split("/", 1)[1] if ref.startswith("origin/") else "main"


def numero_issue(rama: str) -> int | None:
    m = re.match(r"^[a-z]+/(\d+)-", rama)
    return int(m.group(1)) if m else None


def slug(texto: str, largo: int = 40) -> str:
    t = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode().lower()
    t = re.sub(r"[^a-z0-9]+", "-", t).strip("-")
    if len(t) > largo:  # cortar en el último guion para no partir palabras
        t = t[:largo + 1].rsplit("-", 1)[0]
    return t or "cambio"


def hay_cambios_preparados() -> bool:
    return subprocess.run(["git", "diff", "--cached", "--quiet"]).returncode != 0


def pr_de_rama(rama: str) -> str:
    """URL del PR abierto para la rama, o cadena vacía."""
    return correr(["gh", "pr", "list", "--head", rama, "--state", "open", "--json", "url", "--jq", ".[0].url"],
                  capturar=True, permitir_error=True, modifica=False)


# ---------------------------------------------------------------- comandos

def cmd_nueva(a: argparse.Namespace) -> None:
    requisitos(necesita_gh=not a.sin_issue)
    principal = rama_principal()

    paso(f"Actualizando {principal}")
    if rama_actual() != principal:
        correr(["git", "switch", principal])
    correr(["git", "pull", "--ff-only"])

    numero = None
    if a.sin_issue:
        paso("Sin issue (cambio menor)")
    else:
        criterios = "\n".join(f"- [ ] {c}" for c in (a.hecho or ["(definir)"]))
        cuerpo = PLANTILLA_ISSUE.format(descripcion=a.descripcion or a.titulo, criterios=criterios)
        paso(f'Creando issue "{a.titulo}"')
        url = correr(["gh", "issue", "create", "--title", a.titulo, "--body", cuerpo,
                      "--label", a.etiqueta, "--assignee", "@me"], capturar=True)
        if SIMULAR:
            url = ".../issues/0"
        m = re.search(r"/issues/(\d+)", url)
        if not m:
            fallar(f"No pude leer el número del issue en: {url}")
        numero = int(m.group(1))
        print(f"  issue #{numero}: {url}")

    rama = f"{a.tipo}/{numero}-{slug(a.titulo)}" if numero is not None else f"{a.tipo}/{slug(a.titulo)}"
    paso(f"Creando rama {rama}")
    correr(["git", "switch", "-c", rama])
    print(f"\n✓ Listo. Trabaja en la rama {rama} y, cuando termines:\n"
          f'  python scripts/tarea.py subir "{a.tipo if a.tipo != "research" else "feat(research)"}: ..." <archivos>')


def cmd_subir(a: argparse.Namespace) -> None:
    requisitos()
    rama, principal = rama_actual(), rama_principal()
    if rama in (principal, ""):
        fallar(f"Estás en {principal or 'HEAD sin rama'}. Crea antes una rama con: python scripts/tarea.py nueva \"...\"")
    if not RE_COMMIT.match(a.mensaje):
        fallar(f'El mensaje no sigue Conventional Commits: "{a.mensaje}"\n'
               '  Formato: tipo(área): descripción en minúscula\n'
               '  Ejemplo: feat(research): agregar intervalos de predicción')
    numero = numero_issue(rama)

    if a.archivos:
        paso("Añadiendo " + ", ".join(a.archivos))
        correr(["git", "add", "--", *a.archivos])
    if not SIMULAR and not hay_cambios_preparados():
        print(leer(["git", "status", "--short"]))
        fallar("No hay nada preparado para el commit. Indica los archivos:\n"
               f'  python scripts/tarea.py subir "{a.mensaje}" ruta/archivo1 ruta/archivo2')

    if not SIMULAR:
        print("  Entra en el commit:\n    " + leer(["git", "diff", "--cached", "--stat"]).replace("\n", "\n    "))
    args = ["git", "commit", "-m", a.mensaje]
    if a.cuerpo:
        args += ["-m", a.cuerpo]
    if numero is not None:
        args += ["-m", f"Refs #{numero}"]
    paso("Commit")
    correr(args)

    paso(f"Subiendo {rama}")
    correr(["git", "push", "-u", "origin", rama])

    existente = "" if SIMULAR else pr_de_rama(rama)
    if existente:
        print(f"\n✓ PR actualizado: {existente}")
        return
    cuerpo = PLANTILLA_PR.format(
        resumen=a.cuerpo or a.mensaje,
        porque=a.porque or "(completar)",
        cierre=f"Closes #{numero}" if numero is not None else "",
        probar=a.probar or "1. (completar)",
    )
    paso("Abriendo PR")
    url = correr(["gh", "pr", "create", "--base", principal, "--head", rama, "--title", a.mensaje,
                  "--body", cuerpo, "--assignee", "@me"] + (["--draft"] if a.borrador else []), capturar=True)
    print(f"\n✓ PR abierto: {url}\n"
          "  Pide revisión al equipo. Cuando esté aprobado: python scripts/tarea.py terminar")


def cmd_terminar(a: argparse.Namespace) -> None:
    requisitos()
    rama, principal = rama_actual(), rama_principal()
    if rama == principal:
        fallar(f"Estás en {principal}. Cambia a la rama del PR que quieres fusionar.")
    if not SIMULAR and not pr_de_rama(rama):
        fallar(f"La rama {rama} no tiene un PR abierto. Ábrelo con: python scripts/tarea.py subir \"...\"")

    paso("Fusionando con squash y borrando la rama")
    salida = correr(["gh", "pr", "merge", rama, "--squash", "--delete-branch"], capturar=True, permitir_error=True)
    if not SIMULAR:
        estado = correr(["gh", "pr", "view", rama, "--json", "state", "--jq", ".state"],
                        capturar=True, permitir_error=True, modifica=False)
        if estado != "MERGED":
            fallar("GitHub no fusionó el PR. Lo habitual: falta la aprobación de otra persona o un chequeo "
                   f"está en rojo. Míralo con: gh pr view {rama} --web\n{salida}")
    if rama_actual() != principal:
        correr(["git", "switch", principal])
    correr(["git", "pull", "--ff-only"])
    correr(["git", "branch", "-D", rama], capturar=True, permitir_error=True)
    correr(["git", "fetch", "--prune"])
    print(f"\n✓ Fusionado. Estás en {principal} actualizado. El issue enlazado se cierra solo.")


def cmd_estado(a: argparse.Namespace) -> None:
    requisitos(necesita_gh=False)
    rama = rama_actual()
    print(f"Rama: {rama}")
    n = numero_issue(rama)
    print(f"Issue: #{n}" if n is not None else "Issue: (ninguno en el nombre de la rama)")
    if not RE_RAMA.match(rama) and rama != rama_principal():
        print("  Aviso: el nombre de la rama no sigue tipo/numero-descripcion")
    print(leer(["git", "status", "--short"]) or "Sin cambios pendientes")
    if shutil.which("gh"):
        subprocess.run(["gh", "pr", "status"])


# ---------------------------------------------------------------- CLI

def main() -> None:
    global SIMULAR
    for flujo in (sys.stdout, sys.stderr):
        try:
            flujo.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass
    p = argparse.ArgumentParser(prog="tarea", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--simular", action="store_true", help="muestra los comandos sin ejecutarlos")
    sub = p.add_subparsers(dest="comando", required=True)

    n = sub.add_parser("nueva", help="crea issue y rama desde main actualizado")
    n.add_argument("titulo", help='título del issue, p. ej. "Preparar notebook 03"')
    n.add_argument("--tipo", choices=TIPOS_RAMA, default="feat", help="prefijo de la rama (por defecto feat)")
    n.add_argument("--descripcion", help="qué hay que hacer (por defecto, el título)")
    n.add_argument("--hecho", action="append", metavar="CRITERIO", help="criterio de terminado; repetible")
    n.add_argument("--etiqueta", default="tarea", choices=["tarea", "error"])
    n.add_argument("--sin-issue", action="store_true", help="solo crea la rama (cambios menores)")
    n.set_defaults(func=cmd_nueva)

    s = sub.add_parser("subir", help="commit + push + abre (o actualiza) el PR")
    s.add_argument("mensaje", help='Conventional Commit, p. ej. "feat(research): agregar notebook 03"')
    s.add_argument("archivos", nargs="*", help="archivos a incluir (si no, usa lo ya preparado con git add)")
    s.add_argument("--cuerpo", help="explicación más larga del commit y resumen del PR")
    s.add_argument("--porque", help='sección "Por qué" del PR')
    s.add_argument("--probar", help='sección "Cómo probarlo" del PR')
    s.add_argument("--borrador", action="store_true", help="abre el PR como borrador (draft)")
    s.set_defaults(func=cmd_subir)

    t = sub.add_parser("terminar", help="fusiona el PR con squash, borra la rama y actualiza main")
    t.set_defaults(func=cmd_terminar)

    e = sub.add_parser("estado", help="muestra rama, issue, cambios y PR")
    e.set_defaults(func=cmd_estado)

    a = p.parse_args()
    SIMULAR = a.simular
    a.func(a)


if __name__ == "__main__":
    main()
