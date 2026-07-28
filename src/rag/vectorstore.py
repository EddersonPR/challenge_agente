"""Cliente de Supabase y vector store (pgvector) usados tanto por la ingesta como por el agente."""
from functools import lru_cache

from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import SupabaseVectorStore
from supabase.client import Client, create_client

from src.config import EMBEDDING_MODEL, OPENAI_API_KEY, SUPABASE_SERVICE_KEY, SUPABASE_URL

TABLE_NAME = "documents"
QUERY_NAME = "match_documents"


def get_supabase_client() -> Client:
    return create_client(SUPABASE_URL, SUPABASE_SERVICE_KEY)


@lru_cache(maxsize=1)
def get_vectorstore() -> SupabaseVectorStore:
    client = get_supabase_client()
    embeddings = OpenAIEmbeddings(model=EMBEDDING_MODEL, api_key=OPENAI_API_KEY)
    return SupabaseVectorStore(
        client=client,
        embedding=embeddings,
        table_name=TABLE_NAME,
        query_name=QUERY_NAME,
    )
