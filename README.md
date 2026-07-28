# 🔨 Asistente de IA Corporativo — BOB Subastas

![Python](https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1.3-1C3C3C?logo=langchain&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-1.2-1C3C3C?logo=langgraph&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-gpt--4o--mini-412991?logo=openai&logoColor=white)
![Supabase](https://img.shields.io/badge/Supabase-pgvector-3ECF8E?logo=supabase&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Community%20Cloud-FF4B4B?logo=streamlit&logoColor=white)

Agente de inteligencia artificial que responde preguntas de los colaboradores de una empresa
sobre sus documentos internos (RH, Finanzas, Legal, Operaciones, Estrategia, Marketing, Datos
y Sistemas, Comunicación Interna), en múltiples formatos: PDF, Word, Excel, PowerPoint,
Markdown, CSV, JSON y HTML.

Proyecto desarrollado para el desafío de Inteligencia Artificial de **Alura**.

**Repositorio:** [github.com/EddersonPR/challenge_agente](https://github.com/EddersonPR/challenge_agente)

> **Sobre los datos**: la empresa usada como referencia es real — [BOB Subastas](https://www.somosbob.com/),
> un marketplace peruano de subastas industriales (vehículos, maquinaria y activos de segundo
> uso de grandes empresas). Sin embargo, **todos los documentos internos del agente son
> ficticios**, generados con fines educativos a partir de la información pública del sitio web
> (misión, categorías, cifras de impacto, premios). No son documentos internos reales de BOB.
> Cada archivo generado incluye un disclaimer con esta aclaración.

## Descripción general

El agente funciona como una base de conocimiento conversacional, centralizada y siempre
disponible, abierta a cualquier colaborador (sin restricciones de acceso por rol, tal como
pide el desafío). Ante una pregunta:

1. Busca los fragmentos más relevantes entre los documentos internos indexados (RAG).
2. Redacta una respuesta en lenguaje natural basada exclusivamente en esos fragmentos.
3. Cita el documento y la categoría de donde salió la información.
4. Si la respuesta no está en los documentos, lo dice explícitamente en vez de inventarla.

## Arquitectura de la solución

```mermaid
flowchart LR
    subgraph Ingesta [Ingesta offline]
        A[Documentos internos<br/>PDF · DOCX · XLSX · PPTX<br/>MD · CSV · JSON · HTML] --> B[Loaders por extensión<br/>src/ingestion/loaders.py]
        B --> C[Chunking<br/>RecursiveCharacterTextSplitter]
        C --> D[Embeddings<br/>OpenAI text-embedding-3-small]
        D --> E[(Supabase Postgres<br/>pgvector)]
    end

    subgraph Consulta [Consulta en tiempo real]
        F[Colaborador] --> G[UI de chat<br/>Streamlit]
        G --> H[Agente ReAct<br/>LangGraph + gpt-4o-mini]
        H -- tool: buscar_documentos --> E
        E -- fragmentos + metadata --> H
        H --> G
    end
```

- **Ingesta** (`src/ingestion/`): recorre `data/sample_docs/`, carga cada archivo con el loader
  adecuado según su extensión, lo trocea, genera embeddings y lo sube a Supabase junto con
  metadata (`categoria`, `archivo`).
- **Agente** (`src/rag/`): un agente ReAct construido con LangGraph (`create_react_agent` de
  `langgraph.prebuilt`) que tiene una única tool, `buscar_documentos` (definida con `@tool`),
  para hacer *similarity search* sobre pgvector (opcionalmente filtrando por categoría). El
  modelo decide cuándo invocarla y redacta la respuesta final citando la fuente.
- **Config centralizada** (`src/config.py`): carga de API keys y nombres de modelo en un único
  módulo, en vez de repetir `os.getenv(...)` por archivo.
- **UI** (`src/app/streamlit_app.py`): chat en Streamlit que mantiene el historial de la
  conversación en sesión y llama al agente en cada turno.

> El agente sigue el mismo patrón enseñado en el curso de LangGraph de Alura
> (`create_react_agent(model=llm, tools=tools, prompt=...)`), y las versiones de
> `langchain`/`langgraph`/`langchain-openai` usadas aquí coinciden con las de ese curso.

## Tecnologías y herramientas utilizadas

| Componente | Tecnología |
| --- | --- |
| Orquestación del agente | [LangChain](https://python.langchain.com/) + [LangGraph](https://langchain-ai.github.io/langgraph/) |
| LLM | OpenAI `gpt-4o-mini` |
| Embeddings | OpenAI `text-embedding-3-small` |
| Vector store | [Supabase](https://supabase.com/) (Postgres + extensión `pgvector`) |
| UI | [Streamlit](https://streamlit.io/) |
| Hosting | [Streamlit Community Cloud](https://streamlit.io/cloud) |
| Loaders de documentos | `pypdf`, `docx2txt`, `openpyxl`, `python-pptx`, `beautifulsoup4`, lectura nativa (Markdown, JSON, CSV) |
| Lenguaje | Python 3.11+ |

## Estructura del proyecto

```text
challenge_agente/
├── data/sample_docs/       # documentos ficticios de ejemplo, por categoría
├── sql/supabase_setup.sql  # extensión pgvector, tabla documents, función match_documents
├── src/
│   ├── config.py             # API keys y nombres de modelo, centralizados
│   ├── ingestion/           # loaders.py, ingest.py
│   ├── rag/                 # vectorstore.py, tools.py, graph.py, prompts.py
│   └── app/                 # streamlit_app.py
├── scripts/
│   ├── generate_sample_docs.py  # genera los documentos ficticios de ejemplo
│   └── test_agent.py            # prueba el agente por CLI con preguntas de ejemplo
├── CHECKLIST.md             # checklist de avance del proyecto
└── requirements.txt
```

## Instrucciones para ejecutar el proyecto

### 1. Requisitos previos

- Python 3.11+
- Una cuenta [OpenAI](https://platform.openai.com/) con API key
- Un proyecto [Supabase](https://supabase.com/) (tier free)

### 2. Instalación

```bash
python -m venv .venv
.venv/Scripts/activate       # Windows
# source .venv/bin/activate  # macOS/Linux

pip install -r requirements.txt
```

### 3. Configurar Supabase

En el **SQL Editor** de tu proyecto Supabase, ejecuta el contenido de
[`sql/supabase_setup.sql`](sql/supabase_setup.sql). Esto crea la extensión `vector`, la tabla
`documents` y la función `match_documents` que usa `SupabaseVectorStore` de LangChain.

### 4. Variables de entorno

Copia `.env.example` a `.env` y completa tus credenciales:

```env
OPENAI_API_KEY=
SUPABASE_URL=
SUPABASE_SERVICE_KEY=
```

`SUPABASE_SERVICE_KEY` es la **service_role key** (Settings → API), no la `anon`/`publishable`.

### 5. Indexar los documentos

```bash
python -m src.ingestion.ingest
```

Esto recorre `data/sample_docs/`, genera los embeddings y los sube a Supabase. Puedes agregar
tus propios documentos dentro de esa carpeta (organizados en subcarpetas por categoría) y
volver a correr el comando para reindexar.

### 6. Correr la app

```bash
streamlit run src/app/streamlit_app.py
```

Abre `http://localhost:8501` y pregunta lo que necesites.

## Deploy

La app está desplegada en **Streamlit Community Cloud**, conectada al repositorio de GitHub.
Las credenciales (`OPENAI_API_KEY`, `SUPABASE_URL`, `SUPABASE_SERVICE_KEY`) se configuran como
*secrets* de la app en el panel de Streamlit Cloud, no se versionan en el repo.

**App en producción:** [bob-subastas-agente-ia.streamlit.app](https://bob-subastas-agente-ia.streamlit.app/)

![Agente corriendo en Streamlit Community Cloud](docs/deploy_streamlit_cloud.png)

## Ejemplos de preguntas que el agente puede responder

- ¿Cuántos días de vacaciones tengo por año?
- ¿Qué debo hacer en mi primera semana en BOB?
- ¿Cuál es el EBITDA de 2025?
- ¿Cuánto tiempo tiene BOB para liquidar a un aliado tras cerrar una venta?
- ¿Qué comisión cobra BOB por vender un auto en subasta en vivo?
- ¿Cuál es la meta de tiempo de cierre de un lote desde su publicación?
- ¿Qué debo verificar antes de publicar un lote?
- ¿Cuáles son los objetivos de producto para 2026?

## Ejemplos de respuestas generadas

**Pregunta:** ¿Cuántos días de vacaciones tengo por año?

> Tienes derecho a 30 días calendario de vacaciones por cada año completo de servicio,
> conforme a la legislación laboral peruana. Este beneficio aplica a todos los colaboradores
> con contrato indeterminado o a plazo fijo mayor a 6 meses. Las vacaciones deben ser
> coordinadas con al menos 15 días de anticipación con tu manager directo.
>
> Fuente: politica_vacaciones_beneficios.pdf | Categoría: rh.

**Pregunta:** ¿Qué comisión cobra BOB por vender un auto en subasta en vivo?

> BOB cobra las siguientes comisiones por vender un auto en subasta en vivo:
>
> - **Autos y vehículos livianos**: 8% de la venta, con una comisión mínima de USD 150.
> - **Camiones y vehículos pesados**: 7% de la venta, con una comisión mínima de USD 300.
>
> Estas tarifas son aplicables a las subastas en vivo.
>
> Fuente: tabla_comisiones_tarifas.xlsx (marketing).

**Pregunta:** ¿Cuánto tiempo tiene BOB para liquidar a un aliado tras cerrar una venta?

> BOB tiene un plazo de 10 días hábiles para liquidar al aliado tras cerrar una venta. Esta
> liquidación se realiza descontando la comisión pactada, según lo establecido en el contrato
> tipo de consignación.
>
> Fuentes: Manual de Proceso de Subastas (operaciones), Contrato Tipo de Aliado Consignante
> (legal).

## Estado del proyecto

Ver [`CHECKLIST.md`](CHECKLIST.md) para el detalle paso a paso de lo completado y lo pendiente.

---

## Notas

**Sobre el requisito de OCI:** el enunciado original del desafío pide desplegar el agente en
**Oracle Cloud Infrastructure (OCI)**. No se utilizó OCI por un tema de accesos y permisos para
obtener la versión de prueba gratuita (*Free Trial*) de Oracle Cloud, y por esa razón se optó
por otro stack tecnológico para el hosting y la base de datos vectorial (Streamlit Community
Cloud + Supabase, ambos con tier gratuito). La arquitectura y el código son perfectamente
portables a OCI si en el futuro se cuenta con esa infraestructura.
