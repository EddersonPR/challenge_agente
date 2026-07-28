# Checklist del Proyecto — Agente de IA Corporativo

Referencia: `indicaciones.txt` (enunciado del desafío de Alura). Stack: OpenAI + LangChain/LangGraph + Supabase (pgvector) + Streamlit + Streamlit Community Cloud.

> Nota: el enunciado original pide desplegar en OCI (Oracle Cloud). Se decidió desplegar en otra nube por falta de acceso a OCI. Esto se documenta explícitamente en el README como una desviación consciente del requisito.

## 1. Setup base del repo
- [x] Estructura de carpetas (`data/sample_docs`, `src/ingestion`, `src/rag`, `src/app`, `sql`)
- [x] `.gitignore`
- [x] `requirements.txt`
- [x] `.env.example`
- [x] `git init`
- [x] Primer commit

## 2. Documentos de ejemplo (multi-formato / multi-categoría) — empresa: BOB Subastas
- [x] RH (PDF, DOCX)
- [x] Finanzas (XLSX, PDF)
- [x] Legal (DOCX, PDF)
- [x] Operaciones (MD, PDF)
- [x] Estrategia (PPTX)
- [x] Marketing (PPTX, XLSX)
- [x] Datos y Sistemas (JSON, CSV)
- [x] Comunicación Interna (HTML, MD)

## 3. Supabase (vector store)
- [x] Crear proyecto Supabase (free tier) — proyecto `agentes_ia`, región Ohio (us-east-2)
- [x] Script `sql/supabase_setup.sql` listo (extensión `vector`, tabla `documents`, función `match_documents`)
- [x] Ejecutar el SQL en el proyecto real (con RLS habilitado; acceso solo vía `service_role key`)
- [x] Guardar credenciales en `.env` local

## 4. Pipeline de ingesta
- [x] `src/ingestion/loaders.py` (dispatcher por extensión)
- [x] `src/ingestion/ingest.py` (chunking + embeddings + upsert a Supabase)

## 5. Agente RAG (LangChain + LangGraph)
- [x] `src/rag/vectorstore.py`
- [x] `src/rag/tools.py` (retriever tool)
- [x] `src/rag/graph.py` (agente ReAct)
- [x] `src/rag/prompts.py`

## 6. UI Streamlit
- [x] `src/app/streamlit_app.py` (chat)

## 7. Pruebas locales
- [x] `ingest.py` corre sin errores y puebla Supabase (43 chunks indexados)
- [x] Chat local responde correctamente sobre 4 categorías distintas (RH, Finanzas, Legal, Operaciones) citando fuentes
- [x] Recolectar ejemplos reales de preguntas/respuestas para el README (`scripts/test_agent.py`)
- [x] Probada la app Streamlit real en el navegador (chat multi-turno, cita fuentes correctas)

## 8. GitHub
- [x] Crear repo público — [github.com/EddersonPR/challenge_agente](https://github.com/EddersonPR/challenge_agente)
- [x] Push del proyecto (sin secretos)

## 9. Deploy en Streamlit Community Cloud
- [x] Conectar repo, configurar secrets
- [x] Deploy exitoso — [bob-subastas-agente-ia.streamlit.app](https://bob-subastas-agente-ia.streamlit.app/)
- [x] Captura de pantalla del agente corriendo en la nube (validado con chrome-devtools MCP, `docs/deploy_streamlit_cloud.png`)

## 10. README.md
- [x] Descripción general
- [x] Arquitectura de la solución (diagrama mermaid)
- [x] Tecnologías y herramientas utilizadas
- [x] Nota sobre desviación del requisito OCI
- [x] Instrucciones para ejecutar el proyecto
- [x] Ejemplos de preguntas
- [x] Ejemplos de respuestas (reales, capturados en las pruebas)
- [x] Imagen/video del deploy (`docs/deploy_streamlit_cloud.png`)

---

**Proyecto completo.** Todos los requisitos del desafío están cumplidos, salvo el despliegue en
OCI (ver nota al inicio de este documento y la sección correspondiente del README).
