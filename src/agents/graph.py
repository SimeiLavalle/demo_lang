from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import tools_condition

from src.agents.state import AgentState
from src.agents.nodes import agent_node, tool_node

# --- Construcción del Grafo (Workflow) ---

# 1. Inicializar el grafo con nuestro esquema de estado
workflow = StateGraph(AgentState)

# 2. Agregar los nodos
workflow.add_node("agent", agent_node)
workflow.add_node("tools", tool_node)

# 3. Definir las aristas (flujo)

# El punto de entrada START va directo al agente
workflow.add_edge(START, "agent")

# Desde el agente, decidimos condicionalmente a dónde ir:
# Si el agente decidió usar herramienta -> vamos a "tools"
# Si el agente respondió texto final -> vamos a END
workflow.add_conditional_edges(
    "agent",
    tools_condition,
)

# Si fuimos a herramientas ("tools"), siempre regresamos al agente
# para que interprete el resultado de la herramienta
workflow.add_edge("tools", "agent")

# 4. Compilar el grafo en una aplicación ejecutable
app = workflow.compile()
