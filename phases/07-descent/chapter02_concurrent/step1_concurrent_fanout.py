import asyncio

from agent_framework.orchestrations import ConcurrentBuilder
from mission_control import create_participants


async def main() -> None:
    paracaidas, escudo_termico = create_participants()
    agentes = {paracaidas.name, escudo_termico.name}
    workflow = ConcurrentBuilder(participants=[paracaidas, escudo_termico]).build()

    print("Consultando subsistemas en paralelo...\n")

    # stream=True devuelve los eventos a medida que ocurren: vemos a cada agente arrancar y terminar
    async for event in workflow.run("Reporta el estado de tu subsistema durante el descenso.", stream=True):
        if event.executor_id not in agentes:
            continue
        if event.type == "executor_invoked":
            print(f"... {event.executor_id} trabajando")
        elif event.type == "executor_completed":
            respuesta = event.data[0].agent_response
            print(f"[{event.executor_id}] {respuesta.text}")

    print("\nTodos los subsistemas reportaron.")


if __name__ == "__main__":
    asyncio.run(main())
