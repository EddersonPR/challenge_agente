"""Dispatcher de loaders por extension de archivo.

Nota: para .xlsx, .pptx y .md se usan loaders propios en vez de los `Unstructured*Loader`
de langchain_community, porque estos ultimos dependen de la libreria `unstructured` que
intenta descargar modelos NLTK en el primer uso y puede colgarse sin conexion a internet.
"""
import json
from pathlib import Path

from langchain_core.documents import Document
from langchain_community.document_loaders import (
    PyPDFLoader,
    Docx2txtLoader,
    CSVLoader,
    BSHTMLLoader,
)
from openpyxl import load_workbook
from pptx import Presentation


def _load_json(path: Path) -> list[Document]:
    """Convierte un JSON arbitrario en un Document de texto (evita depender de jq)."""
    data = json.loads(path.read_text(encoding="utf-8"))
    content = json.dumps(data, ensure_ascii=False, indent=2)
    return [Document(page_content=content, metadata={"source": str(path)})]


def _load_markdown(path: Path) -> list[Document]:
    """Lee el markdown como texto plano (mantiene la estructura, mejor senal para el LLM)."""
    content = path.read_text(encoding="utf-8")
    return [Document(page_content=content, metadata={"source": str(path)})]


def _load_xlsx(path: Path) -> list[Document]:
    """Convierte cada hoja de un Excel en un Document de texto tabular."""
    wb = load_workbook(path, data_only=True)
    docs = []
    for sheet in wb.worksheets:
        lines = []
        for row in sheet.iter_rows(values_only=True):
            if any(cell is not None for cell in row):
                lines.append(" | ".join("" if c is None else str(c) for c in row))
        if lines:
            content = f"Hoja: {sheet.title}\n" + "\n".join(lines)
            docs.append(Document(page_content=content, metadata={"source": str(path), "hoja": sheet.title}))
    return docs


def _load_pptx(path: Path) -> list[Document]:
    """Convierte cada slide de un PowerPoint en un Document de texto."""
    prs = Presentation(path)
    docs = []
    for i, slide in enumerate(prs.slides, start=1):
        lines = []
        for shape in slide.shapes:
            if shape.has_text_frame:
                text = shape.text_frame.text.strip()
                if text:
                    lines.append(text)
            if shape.has_table:
                for row in shape.table.rows:
                    lines.append(" | ".join(cell.text for cell in row.cells))
        if lines:
            content = f"Diapositiva {i}\n" + "\n".join(lines)
            docs.append(Document(page_content=content, metadata={"source": str(path), "slide": i}))
    return docs


LOADERS = {
    ".pdf": PyPDFLoader,
    ".docx": Docx2txtLoader,
    ".csv": CSVLoader,
    ".html": BSHTMLLoader,
}

CUSTOM_LOADERS = {
    ".json": _load_json,
    ".md": _load_markdown,
    ".xlsx": _load_xlsx,
    ".pptx": _load_pptx,
}


def load_file(path: Path) -> list[Document]:
    """Carga un archivo y devuelve su lista de Documents de LangChain."""
    ext = path.suffix.lower()

    if ext in CUSTOM_LOADERS:
        return CUSTOM_LOADERS[ext](path)

    loader_cls = LOADERS.get(ext)
    if loader_cls is None:
        raise ValueError(f"Extension no soportada: {ext} ({path})")

    return loader_cls(str(path)).load()
