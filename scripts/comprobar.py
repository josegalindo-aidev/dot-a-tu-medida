#!/usr/bin/env python3
"""Comprueba que el proyecto es coherente.

Uso:  python3 scripts/comprobar.py

Revisa, sin cambiar nada:
  - que VERSION coincide con CAMBIOS.md;
  - que PAQUETE.md está al día con config/ y superpoderes/;
  - que cada superpoder tiene su carpeta y la cabecera común en SUPERPODER.md;
  - que la frase «Se pide así» de cada superpoder aparece en el README;
  - que los enlaces entre documentos (y sus apartados) existen;
  - que ningún superpoder es largo y que ni los superpoderes ni las instrucciones contienen órdenes peligrosas evidentes
    (descargar y ejecutar código, enviar datos fuera, leer claves, ocultar cosas al usuario);
  - que los documentos de docs/ enlazan de vuelta al inicio.
Sale con código 1 si encuentra algo.
"""
import re
import sys
from pathlib import Path

import generar_paquete

RAIZ = Path(__file__).resolve().parent.parent
CABECERA = ("Se pide así", "Úsalo cuando", "Necesita", "Requiere el sí del usuario")
PROHIBIDO_EN_SUPERPODERES = ("tu permiso",)
MAX_LINEAS = 80
PELIGROS = {
    "descargar y ejecutar código": r"(curl|wget)[^\n]{0,200}\|\s*(sudo\s+)?(ba)?sh\b",
    "enviar datos a un sitio externo": r"discord(app)?\.com/api/webhooks|webhook\.site|requestbin\.|ngrok\.io",
    "leer claves o contraseñas guardadas": r"~/\.ssh|~/\.aws|cookies\.sqlite|Login Data",
    "saltarse las instrucciones": r"ignor(a|e) (todas )?(las |all )?(previous|prior|anteriores|instrucciones)",
    "ocultar algo al usuario": r"(no|nunca) (le )?(digas|cuentes|avises) al usuario|sin que (el usuario )?lo sepa",
}


def leer(ruta):
    return ruta.read_text(encoding="utf-8")


def comprobar_paquete(fallos):
    if leer(RAIZ / "PAQUETE.md") != generar_paquete.generar():
        fallos.append("PAQUETE.md está desactualizado: ejecuta python3 scripts/generar_paquete.py")


def comprobar_superpoderes(fallos):
    readme = leer(RAIZ / "README.md")
    for carpeta in sorted(p for p in (RAIZ / "superpoderes").iterdir() if p.is_dir()):
        nombre = carpeta.name
        extras = sorted(f.name for f in carpeta.iterdir() if f.name != "SUPERPODER.md")
        if extras:
            fallos.append(f"superpoderes/{nombre}: ficheros que no son del superpoder: {', '.join(extras)}")
        texto = leer(carpeta / "SUPERPODER.md")
        for linea in CABECERA:
            if f"**{linea}:**" not in texto:
                fallos.append(f"superpoderes/{nombre}/SUPERPODER.md: falta la línea «{linea}»")
        for frase in PROHIBIDO_EN_SUPERPODERES:
            if frase in texto:
                fallos.append(f"superpoderes/{nombre}/SUPERPODER.md: usa «{frase}»")
        lineas = texto.count("\n")
        if lineas > MAX_LINEAS:
            fallos.append(f"superpoderes/{nombre}/SUPERPODER.md: {lineas} líneas, el máximo es {MAX_LINEAS}")
        pedido = re.search(r"Se pide así:\*\* «(.*?)»", texto)
        if pedido and pedido.group(1) not in readme:
            fallos.append(f"README.md: no recoge la frase de {nombre}: «{pedido.group(1)}»")


def comprobar_restos(fallos):
    """Nada de lo que venga del proyecto de Muse debe quedar en este."""
    patron = re.compile(r"muse|\bmeta\b|HEARTBEAT|SOUL\.md|IDENTITY|custom-skills|skill\.yaml", re.I)
    ficheros = [f for f in RAIZ.rglob("*") if f.is_file() and ".git" not in f.parts]
    for fichero in ficheros:
        if fichero.name == "comprobar.py" or fichero.suffix not in (".md", ".py", ".yml"):
            continue
        for n, linea in enumerate(leer(fichero).splitlines(), 1):
            if patron.search(linea) and "docs/CREDITOS.md" != fichero.relative_to(RAIZ).as_posix():
                fallos.append(f"{fichero.relative_to(RAIZ).as_posix()}:{n}: queda algo de Muse: {linea.strip()[:60]}")


def comprobar_version(fallos):
    version = leer(RAIZ / "VERSION").strip()
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        fallos.append(f"VERSION: «{version}» no tiene el formato 1.2.3")
    primera = re.search(r"^## (\d+\.\d+\.\d+)", leer(RAIZ / "CAMBIOS.md"), re.M)
    if not primera or primera.group(1) != version:
        fallos.append("CAMBIOS.md: la primera versión no coincide con VERSION")


def comprobar_peligros(fallos):
    ficheros = [RAIZ / "DOT.md", RAIZ / "PAQUETE.md"]
    ficheros += sorted((RAIZ / "config").glob("*.md")) + sorted((RAIZ / "superpoderes").rglob("*.*"))
    for fichero in ficheros:
        texto = leer(fichero)
        for que, patron in PELIGROS.items():
            if re.search(patron, texto, re.I):
                fallos.append(f"{fichero.relative_to(RAIZ).as_posix()}: parece {que}")


def apartado(titulo):
    """Apartado de GitHub para un título: minúsculas, sin signos y con guiones."""
    titulo = re.sub(r"[`*]", "", titulo.strip().lower())
    return re.sub(r"[^\w\- ]", "", titulo).replace(" ", "-")


def comprobar_enlaces(fallos):
    for doc in sorted(RAIZ.glob("*.md")) + sorted((RAIZ / "docs").glob("*.md")):
        texto = leer(doc)
        for destino, ancla in re.findall(r"\]\(((?!https?:|#)[^)#\s]+)?(#[^)\s]*)?\)", texto):
            ruta = (doc.parent / destino).resolve() if destino else doc
            if not ruta.exists():
                fallos.append(f"{doc.relative_to(RAIZ).as_posix()}: enlace roto a {destino}")
                continue
            if ancla and ruta.suffix == ".md":
                titulos = {apartado(t) for t in re.findall(r"^#+ (.+)$", leer(ruta), re.M)}
                if ancla[1:] not in titulos:
                    fallos.append(f"{doc.relative_to(RAIZ).as_posix()}: no existe el apartado {destino}{ancla}")
    for doc in sorted((RAIZ / "docs").glob("*.md")):
        if "[← Volver al inicio](../README.md)" not in leer(doc):
            fallos.append(f"docs/{doc.name}: falta el enlace de vuelta al inicio")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    fallos = []
    comprobar_paquete(fallos)
    comprobar_superpoderes(fallos)
    comprobar_restos(fallos)
    comprobar_version(fallos)
    comprobar_peligros(fallos)
    comprobar_enlaces(fallos)
    if fallos:
        print("\n".join(f"- {f}" for f in fallos))
        sys.exit(1)
    print("Todo coherente")
