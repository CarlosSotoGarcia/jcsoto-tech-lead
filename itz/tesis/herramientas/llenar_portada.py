"""Pone los datos del autor en las páginas preliminares de una versión generada de la tesis.

1. Portada y oficio de autorización de impresión, con `datos_portada.json`: cada clave es el texto completo de un párrafo
   de la plantilla y su valor el texto nuevo. El párrafo conserva el formato de su primer run; los demás runs con texto se
   vacían. Lo que no está en la lista (número y fecha del oficio) se queda como en la plantilla y `marcar_instrucciones.py`
   lo resalta.
2. Dedicatoria y currículum vitae, que la plantilla no trae, con `borrador/<versión>/preliminares/dedicatoria-y-cv.md`:
   la dedicatoria va en una hoja propia antes de AGRADECIMIENTOS y el currículum en una hoja después de ellos (los
   agradecimientos los llena `llenar_tesis.py` en su control). Las dos llevan título de nivel 1, como AGRADECIMIENTOS, así
   que aparecen en el índice.

Uso (después de `quitar_instrucciones.py` y antes de `marcar_instrucciones.py`):
    python herramientas/llenar_portada.py "Loom - Tesis v05.docx" borrador/v05
"""

import json
import re
import sys
import unicodedata
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

from lxml import etree

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
NS = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'
DATOS = Path(__file__).with_name("datos_portada.json")


def _norm(texto: str) -> str:
    return " ".join(unicodedata.normalize("NFC", texto).split())


def _texto(p) -> str:
    return _norm("".join(t.text or "" for t in p.iter(W + "t")))


# ---------------------------------------------------------------- portada y oficio

def _reemplazar(raiz) -> tuple[int, set]:
    reemplazos = {_norm(k): v for k, v in json.loads(DATOS.read_text(encoding="utf-8"))["reemplazos"].items()}
    vistos = set()
    for p in raiz.iter(W + "p"):
        textos = list(p.iter(W + "t"))
        clave = _texto(p)
        if clave in reemplazos:
            textos[0].text = reemplazos[clave]
            for t in textos[1:]:
                t.text = ""
            vistos.add(clave)
    return len(vistos), set(reemplazos) - vistos


# Con el título real (dos o tres renglones) el oficio de autorización ya no cabe en su hoja y el «Vo.Bo.» se pasa solo a
# la siguiente. Antes de cada uno de estos párrafos se deja un solo renglón vacío donde había dos o más.
_COMPACTAR = ["C. Juan Carlos Soto García", "A T E N T A M E N T E", "Vo.Bo."]


def _compactar_oficio(raiz) -> int:
    quitados = 0
    for p in list(raiz.iter(W + "p")):
        if _texto(p) not in _COMPACTAR:
            continue
        vacio = lambda q: (q is not None and q.tag == W + "p" and not _texto(q)
                           and q.find(f".//{W}sectPr") is None and q.find(f".//{W}br") is None)
        while vacio(p.getprevious()) and vacio(p.getprevious().getprevious()):
            p.getparent().remove(p.getprevious())
            quitados += 1
    return quitados


# ---------------------------------------------------------------- dedicatoria y currículum

def _secciones(ruta: Path) -> dict[str, list[str]]:
    texto = re.sub(r"<!--.*?-->", "", ruta.read_text(encoding="utf-8"), flags=re.S)
    salida, actual = {}, None
    for linea in texto.splitlines():
        if linea.startswith("@@ "):
            actual = linea[3:].strip()
            salida[actual] = []
        elif actual and linea.strip():
            salida[actual].append(linea.rstrip())
    return salida


def _runs(texto: str, tam: int, cursiva: bool = False) -> str:
    salida = []
    for trozo in re.split(r"(\*\*[^*]+\*\*)", texto):
        if not trozo:
            continue
        negrita = trozo.startswith("**") and trozo.endswith("**")
        contenido = trozo[2:-2] if negrita else trozo
        rpr = (("<w:b/>" if negrita else "") + ("<w:i/>" if cursiva else "")
               + f'<w:sz w:val="{tam}"/><w:szCs w:val="{tam}"/>')
        salida.append(f'<w:r><w:rPr>{rpr}</w:rPr><w:t xml:space="preserve">{escape(contenido)}</w:t></w:r>')
    return "".join(salida)


def _p(contenido: str, jc: str = "both", antes: int = 0, despues: int = 0, sangria: str = "") -> str:
    return (f'<w:p {NS}><w:pPr><w:spacing w:before="{antes}" w:after="{despues}" w:line="240" w:lineRule="auto"/>'
            f'{sangria or "<w:ind w:firstLine=\"0\"/>"}<w:jc w:val="{jc}"/></w:pPr>{contenido}</w:p>')


def _titulo(texto: str) -> str:
    return (f'<w:p {NS}><w:pPr><w:pStyle w:val="Heading1"/><w:pageBreakBefore/></w:pPr>'
            f'<w:r><w:t>{escape(texto)}</w:t></w:r></w:p>')


def _control(tag: str, alias: str, parrafos: list[str]) -> str:
    """Envuelve los párrafos en un control de contenido, como las demás secciones (así marcar_instrucciones no los toma por
    texto de la plantilla)."""
    cuerpo = "".join(re.sub(r"^<w:p " + re.escape(NS), "<w:p", p) for p in parrafos)
    return (f'<w:sdt {NS}><w:sdtPr><w:alias w:val="{alias}"/><w:tag w:val="{tag}"/></w:sdtPr>'
            f"<w:sdtContent>{cuerpo}</w:sdtContent></w:sdt>")


def _dedicatoria(lineas: list[str]) -> list[str]:
    parrafos = [_p(_runs(linea, 24, cursiva=True), jc="right", antes=6000 if i == 0 else 0, despues=60)
                for i, linea in enumerate(lineas)]
    return [_titulo("DEDICATORIA"), _control("tesis_dedicatoria", "Dedicatoria", parrafos)]


def _cv(lineas: list[str]) -> list[str]:
    xml = []
    for linea in lineas:
        if linea.startswith("# "):
            xml.append(_p(_runs("**" + linea[2:] + "**", 26), jc="center", antes=240, despues=40))
        elif linea.startswith("> "):
            xml.append(_p(_runs(linea[2:], 19), jc="center", despues=20))
        elif linea.startswith("## "):
            xml.append(
                f'<w:p {NS}><w:pPr><w:pBdr><w:bottom w:val="single" w:sz="4" w:space="1" w:color="000000"/></w:pBdr>'
                '<w:spacing w:before="160" w:after="60" w:line="240" w:lineRule="auto"/><w:ind w:firstLine="0"/>'
                f'<w:jc w:val="left"/></w:pPr>{_runs("**" + linea[3:].upper() + "**", 20)}</w:p>')
        elif linea.startswith("- "):
            xml.append(_p(_runs("• " + linea[2:], 20), despues=50, sangria='<w:ind w:left="284" w:hanging="284"/>'))
        else:
            xml.append(_p(_runs(linea, 20), despues=40))
    return [_titulo("CURRÍCULUM VITAE"), _control("tesis_cv", "Currículum vitae", xml)]


def _insertar(raiz, carpeta: Path) -> str:
    ruta = carpeta / "preliminares" / "dedicatoria-y-cv.md"
    if not ruta.exists():
        return "sin dedicatoria ni currículum (no existe " + str(ruta) + ")"
    secciones = _secciones(ruta)
    cuerpo = raiz.find(W + "body")
    titulo = next(p for p in cuerpo.iter(W + "p")
                  if _texto(p) == "AGRADECIMIENTOS" and p.find(f"{W}pPr/{W}pStyle[@{W}val='Heading1']") is not None)
    control = next(s for s in cuerpo.iter(W + "sdt")
                   if s.find(f"{W}sdtPr/{W}tag[@{W}val='tesis_agradecimientos']") is not None)
    hechas = []
    if secciones.get("dedicatoria"):
        ppr = titulo.find(W + "pPr")
        if ppr.find(W + "pageBreakBefore") is None:
            ppr.insert(1, etree.SubElement(ppr, W + "pageBreakBefore"))
        for xml in _dedicatoria(secciones["dedicatoria"]):
            titulo.addprevious(etree.fromstring(xml))
        hechas.append("dedicatoria")
    if secciones.get("cv"):
        ancla = control
        for xml in _cv(secciones["cv"]):
            nodo = etree.fromstring(xml)
            ancla.addnext(nodo)
            ancla = nodo
        hechas.append("currículum")
    return ", ".join(hechas) or "ninguna página nueva"


def main(docx: str, carpeta: str | None = None) -> None:
    ruta = Path(docx)
    with zipfile.ZipFile(ruta) as z:
        raiz = etree.fromstring(z.read("word/document.xml"))
        otros = {n: z.read(n) for n in z.namelist() if n != "word/document.xml"}
        orden = z.namelist()
    llenados, faltan = _reemplazar(raiz)
    compactados = _compactar_oficio(raiz)
    paginas = _insertar(raiz, Path(carpeta)) if carpeta else "sin carpeta de borrador"
    xml = etree.tostring(raiz, xml_declaration=True, encoding="UTF-8", standalone=True)
    with zipfile.ZipFile(ruta, "w", zipfile.ZIP_DEFLATED) as z:
        for n in orden:
            z.writestr(n, xml if n == "word/document.xml" else otros[n])
    print(f"Portada y oficio: {llenados} párrafos llenados"
          + (f"; no aparecen: {sorted(faltan)}" if faltan else "")
          + f"; {compactados} renglones vacíos quitados del oficio. Páginas agregadas: {paginas}.")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
