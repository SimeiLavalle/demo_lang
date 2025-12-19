from langchain_core.messages import SystemMessage
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langgraph.prebuilt import ToolNode

from src.utils.config import get_model_name
from src.prompts.system_prompts import MAIN_AGENT_SYSTEM_PROMPT
from src.agents.state import AgentState

# --- 1. Definición de Herramientas ---

@tool
def multiply(a: int, b: int) -> int:
    """Multiplica dos números enteros. Útil para cálculos."""
    return a * b

@tool
def add(a: int, b: int) -> int:
    """Suma dos números enteros."""
    return a + b

# Lista de herramientas disponibles
tools = [multiply, add]

# Nodo preconstruido para ejecutar herramientas
tool_node = ToolNode(tools)

# --- 2. Configuración del Modelo ---

# Inicializar modelo
# Asegúrate de tener OPENAI_API_KEY en tu .env
model = ChatOpenAI(model=get_model_name(), temperature=0)

# "Atar" (bind) las herramientas al modelo para que sepa que existen
model_with_tools = model.bind_tools(tools)

# --- 3. Definición de Nodos del Agente ---

def agent_node(state: AgentState):
    """
    Nodo principal del agente 'cerebro'.
    Decide si responder directamente o llamar a una herramienta.
    """
    messages = state["messages"]
    
    # Manejo simple del System Prompt:
    # Si no hay mensajes, o el primero no es system, podríamos inyectarlo.
    # Para simplificar y ser robustos, siempre concatenamos el system prompt al inicio
    # de la lista temporal que enviamos al modelo, sin guardarlo repetidamente en el estado global.
    
    system_message = SystemMessage(content=MAIN_AGENT_SYSTEM_PROMPT)
    messages_for_llm = [system_message] + messages
    
    response = model_with_tools.invoke(messages_for_llm)
    
    # Retornamos el nuevo mensaje para que se agregue al estado
    return {"messages": [response]}
