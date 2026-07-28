-- Setup de Supabase para el vector store del agente BOB Subastas.
-- Ejecutar una sola vez en el SQL Editor del proyecto Supabase (o via MCP execute_sql).
-- Patron estandar de la integracion SupabaseVectorStore de LangChain.

-- 1. Extension de vectores
create extension if not exists vector;

-- 2. Tabla de documentos (chunks) con su embedding
create table if not exists documents (
    id uuid primary key default gen_random_uuid(),
    content text not null,
    metadata jsonb not null default '{}'::jsonb,
    embedding vector(1536) -- text-embedding-3-small
);

-- 3. Indice para acelerar la busqueda por similitud (coseno)
create index if not exists documents_embedding_idx
    on documents
    using ivfflat (embedding vector_cosine_ops)
    with (lists = 100);

-- 4. Funcion de similarity search usada por SupabaseVectorStore
create or replace function match_documents (
    query_embedding vector(1536),
    match_count int default 5,
    filter jsonb default '{}'
) returns table (
    id uuid,
    content text,
    metadata jsonb,
    similarity float
)
language plpgsql
as $$
begin
    return query
    select
        documents.id,
        documents.content,
        documents.metadata,
        1 - (documents.embedding <=> query_embedding) as similarity
    from documents
    where documents.metadata @> filter
    order by documents.embedding <=> query_embedding
    limit match_count;
end;
$$;
