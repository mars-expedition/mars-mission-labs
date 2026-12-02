import asyncio

from agent_framework.orchestrations import SequentialBuilder
from mission_control import create_participants

ITERACIONES = 3


async def main() -> None:
    telemetria, diagnostico = create_participants()
    agentes = {telemetria.name, diagnostico.name}
    workflow = SequentialBuilder(
        participants=[telemetria, diagnostico],
        output_from=[telemetria, diagnostico],  # ver cada paso del pipeline, no solo el ultimo
    ).build()

    print("Iniciando secuencia de descenso...\n")
    ultima_altitud = None

    for i in range(1, ITERACIONES + 1):
        print(f"--- Iteracion {i}/{ITERACIONES} ---")
        prompt = "Iniciando secuencia de descenso."
        if ultima_altitud:
            # le pasamos el dato anterior para que la nave siga bajando entre iteraciones
            prompt = f"Continua el descenso. Ultima altitud reportada: {ultima_altitud}"

        texto_telemetria = ""
        # stream=True devuelve los eventos a medida que ocurren: vemos la respuesta escribirse en vivo
        async for event in workflow.run(prompt, stream=True):
            if event.type == "executor_invoked" and event.executor_id in agentes:
                print(f"[{event.executor_id}] ", end="", flush=True)
            elif event.type == "output" and event.data.text:
                print(event.data.text, end="", flush=True)
                if event.executor_id == telemetria.name:
                    texto_telemetria += event.data.text
            elif event.type == "executor_completed" and event.executor_id in agentes:
                print("\n")

        ultima_altitud = texto_telemetria.strip()

    print("Secuencia completada.")


if __name__ == "__main__":
    asyncio.run(main())
