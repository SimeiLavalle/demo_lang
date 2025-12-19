from typing import TypedDict, Annotated, List
from langgraph.graph.message import add_messages
from langchain_core.messages import AnyMessage

class AgentState(TypedDict):
    """
    Estado del agente.
    'messages': Lista de mensajes que se van acumulando (User, AI, System, Tool).
    add_messages es un 'reducer' que le dice a LangGraph que concatene mensajes nuevos
    en lugar de sobrescribir la lista.
    """
    messages: Annotated[List[AnyMessage], add_messages]
