"""Agente RAG (LangGraph ReAct) del asistente de conocimiento interno de BOB Subastas."""
from functools import lru_cache

from langchain_openai import ChatOpenAI
from langgraph.prebuilt import create_react_agent

from src.config import CHAT_MODEL, OPENAI_API_KEY
from src.rag.prompts import SYSTEM_PROMPT
from src.rag.tools import buscar_documentos


@lru_cache(maxsize=1)
def build_agent():
    llm = ChatOpenAI(model=CHAT_MODEL, api_key=OPENAI_API_KEY, temperature=0)
    return create_react_agent(model=llm, tools=[buscar_documentos], prompt=SYSTEM_PROMPT)


def ask(messages: list[dict]) -> str:
    """messages: lista de dicts {"role": "user"|"assistant", "content": str}."""
    agent = build_agent()
    result = agent.invoke({"messages": messages})
    return result["messages"][-1].content
