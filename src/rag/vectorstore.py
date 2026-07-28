"""Cliente de Supabase y vector store (pgvector) usados tanto por la ingesta como por el agente."""
import os
from functools import lru_cache

from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import SupabaseVectorStore
from supabase.client import Client, create_client

EMBEDDING_MODEL = "text-embedding-3-small"
TABLE_NAME = "documents"
QUERY_NAME = "match_documents"


def get_supabase_client() -> Client:
    url = os.environ["SUPABASE_URL"]
    key = os.environ["SUPABASE_SERVICE_KEY"]
    return create_client(url, key)


@lru_cache(maxsize=1)
def get_vectorstore() -> SupabaseVectorStore:
    client = get_supabase_client()
    embeddings = OpenAIEmbeddings(model=EMBEDDING_MODEL)
    return SupabaseVectorStore(
        client=client,
        embedding=embeddings,
        table_name=TABLE_NAME,
        query_name=QUERY_NAME,
    )
