"""UI de chat del agente de conocimiento interno de BOB Subastas."""
import os
import sys
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT))
load_dotenv()

# Streamlit Community Cloud entrega credenciales via st.secrets; local usa .env
for key in ("OPENAI_API_KEY", "SUPABASE_URL", "SUPABASE_SERVICE_KEY"):
    if key not in os.environ and key in st.secrets:
        os.environ[key] = st.secrets[key]

from src.rag.graph import ask  # noqa: E402

st.set_page_config(page_title="Asistente BOB Subastas", page_icon="🔨", layout="centered")

st.title("🔨 Asistente interno — BOB Subastas")
st.caption(
    "Pregunta lo que necesites sobre RH, Finanzas, Legal, Operaciones, Estrategia, "
    "Marketing, Datos y Sistemas o Comunicación Interna. Abierto a todo colaborador."
)

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

question = st.chat_input("Escribe tu pregunta...")

if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Buscando en los documentos internos..."):
            try:
                answer = ask(st.session_state.messages)
            except Exception as e:
                answer = f"Ocurrió un error al consultar el agente: {e}"
        st.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})
