"""Tool de retrieval que el agente usa para buscar en los documentos internos."""
from typing import Optional

from langchain_core.tools import tool

from src.rag.vectorstore import get_vectorstore

CATEGORIAS = [
    "rh", "finanzas", "legal", "operaciones",
    "estrategia", "marketing", "datos_sistemas", "comunicacion",
]


@tool
def buscar_documentos(query: str, categoria: Optional[str] = None) -> str:
    """Busca fragmentos relevantes en los documentos internos de BOB Subastas.

    Args:
        query: la consulta o pregunta del usuario, en lenguaje natural.
        categoria: opcional, filtra por categoria
            (rh, finanzas, legal, operaciones, estrategia, marketing, datos_sistemas, comunicacion).
    """
    vectorstore = get_vectorstore()
    filtro = {"categoria": categoria} if categoria in CATEGORIAS else None
    resultados = vectorstore.similarity_search(query, k=4, filter=filtro)

    if not resultados:
        return "No se encontraron documentos relevantes para esta consulta."

    fragmentos = []
    for doc in resultados:
        fuente = doc.metadata.get("archivo", "desconocido")
        cat = doc.metadata.get("categoria", "desconocida")
        fragmentos.append(f"[Fuente: {fuente} | Categoria: {cat}]\n{doc.page_content}")

    return "\n\n---\n\n".join(fragmentos)
