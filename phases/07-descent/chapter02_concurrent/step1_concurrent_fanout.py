import asyncio

from agent_framework.orchestrations import ConcurrentBuilder
from mission_control import create_participants


async def main() -> None:
    paracaidas, escudo_termico = create_participants()
    workflow = ConcurrentBuilder(participants=[paracaidas, escudo_termico]).build()

    result = await workflow.run("Reporta el estado de tu subsistema durante el descenso.")

    for message in result.get_outputs()[0].messages:
        print(f"{message.author_name}: {message.text}")


if __name__ == "__main__":
    asyncio.run(main())
