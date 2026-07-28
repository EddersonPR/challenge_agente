"""Recorre data/sample_docs, chunkea, embebe y sube los documentos a Supabase.

Uso: python -m src.ingestion.ingest
"""
from pathlib import Path

from dotenv import load_dotenv
from langchain_text_splitters import RecursiveCharacterTextSplitter

from src.ingestion.loaders import load_file
from src.rag.vectorstore import get_vectorstore

load_dotenv()

ROOT = Path(__file__).resolve().parent.parent.parent
SAMPLE_DOCS = ROOT / "data" / "sample_docs"

SPLITTER = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=150)


def iter_files():
    for path in sorted(SAMPLE_DOCS.rglob("*")):
        if path.is_file():
            yield path


def main():
    vectorstore = get_vectorstore()
    all_chunks = []

    for path in iter_files():
        categoria = path.parent.name
        try:
            docs = load_file(path)
        except ValueError as e:
            print(f"[SKIP] {e}")
            continue

        chunks = SPLITTER.split_documents(docs)
        for chunk in chunks:
            chunk.metadata.update({"categoria": categoria, "archivo": path.name})
        all_chunks.extend(chunks)
        print(f"[OK] {path.relative_to(ROOT)} -> {len(chunks)} chunks")

    if not all_chunks:
        print("No se encontraron documentos para indexar.")
        return

    vectorstore.add_documents(all_chunks)
    print(f"\nTotal indexado: {len(all_chunks)} chunks en Supabase.")


if __name__ == "__main__":
    main()
