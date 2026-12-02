# Fase 07 · DESCENT: Workflows con Agentes

Código de la fase 07 del bootcamp **MISIÓN MARTE**. El agente sigue siendo el Control de Misión
de una expedición a Marte: aprende a encadenar pasos en un workflow, igual que el descenso real
(separación del escudo térmico, paracaídas, retrocohetes) es una secuencia de etapas coordinadas
donde cada una dispara la siguiente.

Guía completa, con explicaciones y salidas de ejemplo:
**https://mars-expedition.github.io/mars-mission/phases/07-descent.html**

## Contenido de la carpeta

Cada capítulo tiene un `mission_control.py` con los agentes del capítulo (`create_participants()`)
y su `stepN_*.py`, que es donde está lo que se enseña.

| Capítulo | Step | Qué muestra |
|---|---|---|
| `chapter01_sequential` | `step1_sequential_pipeline.py` | `SequentialBuilder`: Telemetría reporta un dato, Diagnóstico lo usa para decidir — cada paso depende del anterior |
| `chapter02_concurrent` | `step1_concurrent_fanout.py` | `ConcurrentBuilder`: Paracaídas y Escudo Térmico responden al mismo mensaje en paralelo, sin depender entre sí |

Ver [`teoria-ppt.md`](teoria-ppt.md) para el guion de la charla (35 min, solo grafo de executors,
edges, Sequential y Concurrent — Handoff/Group Chat/Magentic/HITL quedan para el tema 08).

## Requisitos

- [uv](https://docs.astral.sh/uv/) (instala Python 3.12 o superior y las dependencias por ti).
- Un recurso de **Azure OpenAI** con una implementación del modelo `gpt-5-mini` y su clave de API.

## Preparación

Desde esta carpeta (`phases/07-descent`):

```bash
uv sync
cp .env.example .env        # en Windows: Copy-Item .env.example .env
```

Completa el `.env` con tus datos. El endpoint va **sin** `/openai/v1` al final:

```bash
AZURE_OPENAI_ENDPOINT=https://<recurso>.openai.azure.com/
AZURE_OPENAI_API_KEY=<tu-clave>
AZURE_OPENAI_CHAT_COMPLETION_MODEL=<nombre-de-tu-implementacion>
```

El `.env` tiene tu clave: no lo subas al repositorio (ya está en `.gitignore`).

## Cómo ejecutar

Desde esta carpeta, cada step se corre así:

```bash
uv run chapter01_sequential/step1_sequential_pipeline.py
uv run chapter02_concurrent/step1_concurrent_fanout.py
```
