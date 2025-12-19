import sys
import os

# Truco para asegurar que python encuentre el paquete 'src' estando en la raíz
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.agents.graph import app
from langchain_core.messages import HumanMessage
from rich.console import Console
from rich.panel import Panel

console = Console()

def main():
    console.print(Panel("[bold green]Bienvenido al Agente Demo de Jose[/bold green]\nEscribe 'salir' para terminar.", expand=False))
    
    # Historial de conversación en memoria (opcional, el grafo guarda estado x ejecución si usáramos thread_id)
    # Aquí simulamos una conversación continua pasando el historial previo?
    # LangGraph por defecto es stateless entre invokes a menos que usemos checkpointer.
    # Para este demo simple, pasaremos toda la lista de mensajes acumulada manualmente o 
    # simplemente confiaremos en que 'app.invoke' es una ejecución aislada. 
    # PERO, para un chat real, necesitamos pasar el historial previo.
    
    # Manera correcta simple para script: Acumular mensajes en una lista local y pasarla.
    # O usar un checkpointer en memoria. Usaremos lista local para simplicidad total.
    
    chat_history = []
    
    while True:
        try:
            user_text = console.input("[bold yellow]Tú:[/bold yellow] ")
            if user_text.lower() in ["salir", "exit", "quit"]:
                break
            
            # Crear mensaje de usuario
            user_message = HumanMessage(content=user_text)
            
            # --- Ejecución del Agente ---
            # Pasamos todo el historial + nuevo mensaje
            # Nota: Al usar 'messages' con reducer add_messages en el grafo, 
            # si pasamos inputs, se suman.
            # SIN EMBARGO, sin checkpointer, el grafo arranca de cero cada invoke.
            # Así que pasamos todo el historial acumulado nosotros mismos.
            
            inputs = {"messages": chat_history + [user_message]}
            
            # Ejecutamos!
            result = app.invoke(inputs)
            
            # El resultado contiene TODOS los mensajes de esa ejecución.
            # Extraemos los nuevos para mostrar y guardar.
            # Como pasamos chat_history como input, result['messages'] tendrá (historial + nuevos).
            # Identifiquemos la respuesta final del AI.
            
            final_messages = result["messages"]
            ai_response = final_messages[-1]
            
            console.print(f"[bold blue]Agente:[/bold blue] {ai_response.content}")
            
            # Actualizar nuestro historial local con lo que pasó realmente (incluyendo tool calls si queremos memoria completa)
            # Para este demo simple, basta guardar lo que retornó el grafo como 'la nueva verdad'
            chat_history = final_messages
            
        except KeyboardInterrupt:
            break
        except Exception as e:
            console.print(f"[bold red]Error:[/bold red] {e}")

if __name__ == "__main__":
    main()
