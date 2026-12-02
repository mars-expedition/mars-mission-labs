import asyncio

from agent_framework.orchestrations import SequentialBuilder
from mission_control import create_participants


async def main() -> None:
    telemetria, diagnostico = create_participants()
    workflow = SequentialBuilder(
        participants=[telemetria, diagnostico],
        output_from=[telemetria, diagnostico],  # ver cada paso del pipeline, no solo el ultimo
    ).build()

    result = await workflow.run("Iniciando secuencia de descenso.")

    for output in result.get_outputs():
        for message in output.messages:
            print(f"{message.author_name}: {message.text}")


if __name__ == "__main__":
    asyncio.run(main())
