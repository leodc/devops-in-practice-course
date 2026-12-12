#!/usr/bin/env python3
"""Localiza una clase de DevOps desde la práctica y comprueba sus materiales sin modificarlos."""

import argparse
import re
import sys
import unicodedata
from pathlib import Path
from typing import NamedTuple
from urllib.parse import unquote, urlsplit

RAIZ = Path(__file__).resolve().parents[1]
ENTREGA = ("leccion.md", "guion.md", "presentacion.html", "actividad.md",
           "solucion.md", "ficha-de-trabajo.pdf", "miniatura.png", "publicacion.md")


class Clase(NamedTuple):
    clave: str
    titulo: str
    seccion: str
    descripcion: str
    laboratorio: str


def normalizar(texto):
    simple = unicodedata.normalize("NFKD", texto.casefold()).encode("ascii", "ignore").decode()
    return " ".join(re.findall(r"[a-z0-9]+", simple))


def bloques(texto, patron):
    # El encabezado captura el número y el título. El resto es su descripción.
    partes = re.split(patron, texto, flags=re.M)
    return list(zip(partes[1::3], partes[2::3], partes[3::3]))


def leer_curso():
    texto = (RAIZ / "README.md").read_text(encoding="utf-8")
    temario = texto.partition("## Temario\n")[2].partition("\n## ")[0]
    secciones = bloques(temario, r"^### (\d+)\. (.+)$")
    if [n for n, _, _ in secciones] != [str(n) for n in range(1, 13)]:
        raise ValueError("Revisa las 12 secciones de README.md y su numeración.")

    apertura = temario.partition("### 1. ")[0].strip()
    titulo_video, _, descripcion = apertura.partition("\n")
    if not titulo_video.startswith("### ") or not titulo_video[4:].strip() or not descripcion.strip():
        raise ValueError("Revisa el video de presentación antes de la sección 1 en README.md.")
    video = Clase("00-01", titulo_video[4:].strip(), "Bienvenida", descripcion.strip(), "")

    clases = []
    for n, seccion, cuerpo in secciones:
        temas, _, laboratorio = cuerpo.partition("**Laboratorio.**")
        partes = bloques(temas, r"^(\d+)\. \*\*(.+?)\*\*[ \t]*(?:·[ \t]*)?")
        if not laboratorio.strip() or not partes:
            raise ValueError(f"Faltan clases o laboratorio en la sección {n}.")
        for pos, (i, titulo, descripcion) in enumerate(partes, 1):
            if i != str(pos) or not titulo.strip() or not descripcion.strip():
                raise ValueError(f"Revisa la numeración, el título y la descripción de {n}.{pos} en README.md.")
            clave = f"{int(n):02d}-{pos:02d}"
            clases.append(Clase(clave, titulo.strip(), seccion, descripcion.strip(), laboratorio.strip()))
    if len(clases) != 38:
        raise ValueError(f"Se esperaban 38 clases en README.md y se encontraron {len(clases)}.")

    # El índice 0 queda reservado a la bienvenida. Las clases conservan su número global.
    return [video, *clases]


def buscar(consulta, clases):
    clave = re.fullmatch(r"(\d+)[.-](\d+)", consulta)
    if consulta.isdecimal():
        indices = [int(consulta)] if 0 <= int(consulta) < len(clases) else []
    elif clave:
        codigo = f"{int(clave[1]):02d}-{int(clave[2]):02d}"
        indices = [i for i, c in enumerate(clases) if c.clave == codigo]
    else:
        texto = normalizar(consulta)
        titulos = [normalizar(c.titulo) for c in clases]
        indices = [i for i, t in enumerate(titulos) if t == texto]
        if not indices and texto in {"video de presentacion", "presentacion del curso",
                                     "video de presentacion del curso"}:
            indices = [0]
        if texto and not indices:
            indices = [i for i, t in enumerate(titulos) if texto in t]
        if texto and not indices:
            indices = [i for i, c in enumerate(clases) if texto in normalizar(c.descripcion)]
    if not indices:
        raise ValueError(f"No se encontró «{consulta}». Consulta --lista.")
    if len(indices) > 1:
        opciones = [f"{clases[i].clave} · {clases[i].titulo}" for i in indices]
        raise ValueError("Hay varias coincidencias. Indica una clave.\n" + "\n".join(opciones))
    return indices[0]


def carpeta(clase):
    base = RAIZ / "lessons"
    existentes = [d for d in base.glob(clase.clave + "-*") if d.is_dir()]
    if len(existentes) > 1:
        raise ValueError(f"Hay varias carpetas para {clase.clave} en lessons/.")
    slug = "-".join(normalizar(clase.titulo).split()[:8])
    return existentes[0] if existentes else base / f"{clase.clave}-{slug}"


def verificar(ruta, clase):
    errores = []
    for nombre in ENTREGA:
        archivo = ruta / nombre
        if not archivo.is_file() or not archivo.stat().st_size:
            errores.append(f"Falta {nombre} o está vacío.")
            continue
        if archivo.suffix == ".pdf":
            pdf = archivo.read_bytes()
            if not pdf.startswith(b"%PDF-") or b"%%EOF" not in pdf[-1024:]:
                errores.append("La ficha PDF está dañada o incompleta.")
        elif archivo.suffix == ".png":
            png = archivo.read_bytes()
            ancho = int.from_bytes(png[16:20], "big")
            alto = int.from_bytes(png[20:24], "big")
            if (not png.startswith(b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
                    or not png.endswith(b"IEND\xae\x42\x60\x82")
                    or not ancho or ancho * 9 != alto * 16):
                errores.append("La miniatura debe ser un PNG de proporción 16:9.")
        elif not archivo.read_text(encoding="utf-8").strip():
            errores.append(f"El archivo {nombre} solo contiene espacios.")

    for archivo in sorted(ruta.rglob("*.md")):
        texto = archivo.read_text(encoding="utf-8")
        if archivo in (ruta / "leccion.md", ruta / "publicacion.md"):
            encabezado = re.match(r"^#[ \t]+(.+)$", texto, flags=re.M)
            if not encabezado or encabezado[1].split() != clase.titulo.split():
                errores.append(f"{archivo.name} debe empezar con el título del temario «# {clase.titulo}».")
        texto = re.sub(r"```.*?```", "\n\n", texto, flags=re.S)
        if archivo == ruta / "publicacion.md":
            # Solo se admite variar el espaciado, conservando tildes, mayúsculas y puntuación.
            parrafos = re.split(r"^[ \t]*$|^#{1,6}[ \t]+.*$", texto, flags=re.M)
            if not any(p.split() == clase.descripcion.split() for p in parrafos):
                errores.append("publicacion.md debe incluir la descripción exacta del temario en un párrafo propio.")
        # Ignora los ejemplos de sintaxis Markdown dentro de bloques y código en línea.
        texto = re.sub(r"`[^`\n]*`", "", texto)
        enlaces = re.findall(r"\]\(([^)\n]+)\)", texto)
        enlaces += re.findall(r"^\[(?!\^)[^\]\n]+\]:[ \t]*(.+)$", texto, flags=re.M)
        for enlace in enlaces:
            ruta_enlace = re.sub(r"""\s+["'].*["']$""", "", enlace.strip())
            destino = urlsplit(ruta_enlace.strip("<>"))
            if not destino.scheme and not destino.netloc and destino.path:
                local = Path(unquote(destino.path))
                if local.is_absolute() or not (archivo.parent / local).exists():
                    errores.append(f"{archivo.relative_to(ruta)} · Revisa el enlace «{enlace}».")
    if errores:
        raise ValueError("\n".join(errores))
    print("\nVerificación básica correcta. Revisa también la presentación y la ficha renderizadas.")


def main():
    parser = argparse.ArgumentParser(description=__doc__, add_help=False,
                                     usage="%(prog)s --lista | CLASE [--verificar]")
    parser.add_argument("-h", "--help", action="help", help="mostrar esta ayuda y salir")
    parser.add_argument("clase", nargs="?", help="título, fragmento, término de la descripción, posición (2.3 o 02-03) o número global (0 para la bienvenida)")
    parser.add_argument("--lista", action="store_true", help="listar los títulos y sus claves")
    parser.add_argument("--verificar", action="store_true", help="comprobar los ocho entregables y los enlaces locales")
    args = parser.parse_args()
    if (args.lista and (args.clase or args.verificar)) or not (args.lista or args.clase):
        parser.error("Usa --lista o indica una clase con las opciones que necesites.")

    clases = leer_curso()
    if args.lista:
        for n, clase in enumerate(clases):
            print(f"{n:2} · {clase.clave} · {clase.titulo}")
        return

    i = buscar(args.clase.strip(), clases)
    clase = clases[i]
    ruta = carpeta(clase)
    print(f"{i} · {clase.clave} · Título · {clase.titulo}\nSección · {clase.seccion}\nDescripción · {clase.descripcion}")
    if clase.laboratorio:
        print(f"\nLaboratorio de la sección · {clase.laboratorio}")
    for etiqueta, j in (("Anterior", i - 1), ("Siguiente", i + 1)):
        if 0 <= j < len(clases):
            print(f"{etiqueta} · {clases[j].clave} · {clases[j].titulo}")
    print(f"Carpeta · {ruta.relative_to(RAIZ)}/")
    if args.verificar:
        verificar(ruta, clase)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        sys.exit(str(error))
