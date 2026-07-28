from dotenv import load_dotenv
load_dotenv()

from src.rag.graph import ask

preguntas = [
    "¿Cuántos días de vacaciones tengo por año?",
    "¿Cuál es el EBITDA de 2025?",
    "¿Cuánto tiempo tiene BOB para liquidar a un aliado tras cerrar una venta?",
    "¿Cuál es la meta de tiempo de cierre de un lote desde su publicación?",
]

for q in preguntas:
    print("=" * 80)
    print("PREGUNTA:", q)
    respuesta = ask([{"role": "user", "content": q}])
    print("RESPUESTA:", respuesta)
    print()
