import os

from dotenv import load_dotenv
from agent_framework import Agent
from agent_framework.openai import OpenAIChatCompletionClient

load_dotenv()  # carga las variables del .env (lo busca subiendo de carpeta)

TELEMETRIA_INSTRUCTIONS = (
    "Eres el sensor de Telemetria de una nave en descenso hacia Marte. "
    "Responde siempre en una linea con un dato de altitud actual, en kilometros. "
    "No inventes mas de un dato por respuesta."
)

DIAGNOSTICO_INSTRUCTIONS = (
    "Eres el Diagnostico de descenso del Control de Mision. "
    "Recibes el ultimo dato de altitud reportado por Telemetria y respondes en una linea "
    "si es seguro continuar la aproximacion de aterrizaje, y por que."
)


def _client() -> OpenAIChatCompletionClient:
    return OpenAIChatCompletionClient(
        model=os.getenv("AZURE_OPENAI_CHAT_COMPLETION_MODEL"),
        azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
        api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    )


def create_participants() -> list[Agent]:
    return [
        Agent(client=_client(), name="Telemetria", instructions=TELEMETRIA_INSTRUCTIONS),
        Agent(client=_client(), name="Diagnostico", instructions=DIAGNOSTICO_INSTRUCTIONS),
    ]
