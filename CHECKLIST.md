# Checklist del Proyecto — Agente de IA Corporativo

Referencia: `indicaciones.txt` (enunciado del desafío de Alura). Stack: OpenAI + LangChain/LangGraph + Supabase (pgvector) + Streamlit + Streamlit Community Cloud.

> Nota: el enunciado original pide desplegar en OCI (Oracle Cloud). Se decidió desplegar en otra nube por falta de acceso a OCI. Esto se documenta explícitamente en el README como una desviación consciente del requisito.

## 1. Setup base del repo
- [x] Estructura de carpetas (`data/sample_docs`, `src/ingestion`, `src/rag`, `src/app`, `sql`)
- [x] `.gitignore`
- [x] `requirements.txt`
- [x] `.env.example`
- [x] `git init`
- [ ] Primer commit

## 2. Documentos de ejemplo (multi-formato / multi-categoría)
- [ ] RH (PDF, DOCX)
- [ ] Finanzas (XLSX, PDF)
- [ ] Legal (DOCX, PDF)
- [ ] Operaciones (MD, PDF)
- [ ] Estrategia (PPTX)
- [ ] Marketing (PPTX, XLSX)
- [ ] Datos y Sistemas (JSON, CSV)
- [ ] Comunicación Interna (HTML, MD)

## 3. Supabase (vector store)
- [ ] Crear proyecto Supabase (free tier)
- [ ] Habilitar extensión `vector`
- [ ] Crear tabla `documents` + función `match_documents` (`sql/supabase_setup.sql`)
- [ ] Guardar credenciales en `.env` local

## 4. Pipeline de ingesta
- [ ] `src/ingestion/loaders.py` (dispatcher por extensión)
- [ ] `src/ingestion/ingest.py` (chunking + embeddings + upsert a Supabase)

## 5. Agente RAG (LangChain + LangGraph)
- [ ] `src/rag/vectorstore.py`
- [ ] `src/rag/tools.py` (retriever tool)
- [ ] `src/rag/graph.py` (agente ReAct)
- [ ] `src/rag/prompts.py`

## 6. UI Streamlit
- [ ] `src/app/streamlit_app.py` (chat)

## 7. Pruebas locales
- [ ] `ingest.py` corre sin errores y puebla Supabase
- [ ] Chat local responde correctamente sobre 3+ categorías distintas
- [ ] Recolectar ejemplos reales de preguntas/respuestas para el README

## 8. GitHub
- [ ] Crear repo público
- [ ] Push del proyecto (sin secretos)

## 9. Deploy en Streamlit Community Cloud
- [ ] Conectar repo, configurar secrets
- [ ] Deploy exitoso
- [ ] Captura de pantalla o video del agente corriendo en la nube

## 10. README.md
- [ ] Descripción general
- [ ] Arquitectura de la solución
- [ ] Tecnologías y herramientas utilizadas
- [ ] Nota sobre desviación del requisito OCI
- [ ] Instrucciones para ejecutar el proyecto
- [ ] Ejemplos de preguntas
- [ ] Ejemplos de respuestas
- [ ] Imagen/video del deploy
