import os

from dotenv import load_dotenv
from agent_framework import Agent
from agent_framework.openai import OpenAIChatCompletionClient

load_dotenv()  # carga las variables del .env (lo busca subiendo de carpeta)

PARACAIDAS_INSTRUCTIONS = (
    "Eres el subsistema de Paracaidas de una nave en descenso hacia Marte. "
    "Responde en una linea con el estado simulado de tu subsistema durante el descenso."
)

ESCUDO_TERMICO_INSTRUCTIONS = (
    "Eres el subsistema de Escudo Termico de una nave en descenso hacia Marte. "
    "Responde en una linea con el estado simulado de tu subsistema durante el descenso."
)


def _client() -> OpenAIChatCompletionClient:
    return OpenAIChatCompletionClient(
        model=os.getenv("AZURE_OPENAI_CHAT_COMPLETION_MODEL"),
        azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
        api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    )


def create_participants() -> list[Agent]:
    return [
        Agent(client=_client(), name="Paracaidas", instructions=PARACAIDAS_INSTRUCTIONS),
        Agent(client=_client(), name="EscudoTermico", instructions=ESCUDO_TERMICO_INSTRUCTIONS),
    ]
