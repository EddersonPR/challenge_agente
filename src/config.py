"""Configuracion centralizada: API keys y nombres de modelos.

Mismo patron que my_keys.py / my_models.py de los cursos de LangChain y LangGraph:
un unico lugar donde se cargan las variables de entorno y se nombran los modelos,
para no repetir os.getenv(...) ni strings magicos por todo el proyecto.
"""
import os

from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_SERVICE_KEY = os.getenv("SUPABASE_SERVICE_KEY")

CHAT_MODEL = "gpt-4o-mini"
EMBEDDING_MODEL = "text-embedding-3-small"
