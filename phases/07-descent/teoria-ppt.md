# Fase 07 · DESCENT — Guion de teoría (35 min)

Alcance de esta charla: **grafo de executors, edges, Sequential y Concurrent**.
Fuera de alcance (le toca a Enzo en el tema 08 — Orquestación multi-agente + HITL):
Handoff, Group Chat, Magentic y cualquier Human-in-the-Loop.

## 1. Grafo de executors (≈2 min)

- Un **workflow** en Microsoft Agent Framework es un **grafo**: nodos (`Executor`) conectados
  por **edges**.
- Un **executor** es cualquier unidad que recibe un mensaje y produce una salida — puede ser
  una función simple o un **agente completo** (un `Agent` se envuelve solo al pasarlo al builder,
  sin código extra).
- El workflow se arma con `WorkflowBuilder`, se ejecuta por **supersteps**: en cada paso corren
  en paralelo todos los executors que tengan mensaje pendiente, y se espera a que todos terminen
  antes de avanzar al siguiente paso.

**Mensaje clave:** un workflow no es "otro framework de agentes" — es la capa que decide
**en qué orden y con qué forma** varios agentes (o pasos) se conectan entre sí.

## 2. Edges (≈3 min)

- Un **edge** conecta dos executors: "la salida de A es la entrada de B".
- No hace falta mostrar los 5 tipos de edge que existen (secuencial, condicional, switch-case,
  multi-selección, fan-in) — alcanza con decir que **Sequential** y **Concurrent** son
  simplemente "configuraciones típicas" de edges ya armadas para no escribir el grafo a mano.

## 3. Sequential (≈6 min teoría + demo)

- **Qué es:** una cadena de agentes. Cada uno recibe **la salida del anterior** como entrada.
- **Cuándo usarlo:** cuando un paso depende genuinamente del resultado del paso anterior —
  ej. un dato se interpreta, y esa interpretación se usa para decidir algo.
- **Metáfora de la misión:** un reporte de descenso que se arma por etapas — telemetría cruda →
  interpretación de riesgo → decisión. Cada etapa necesita lo que escribió la anterior.
- **API:** `SequentialBuilder(participants=[agente_a, agente_b]).build()`, luego
  `await workflow.run(mensaje_inicial)`.

## 4. Concurrent (≈6 min teoría + demo)

- **Qué es:** el mismo mensaje de entrada se manda a **todos los agentes a la vez**; cada uno
  responde de forma independiente, y el workflow junta ("agrega") todas las respuestas al final.
- **Cuándo usarlo:** cuando los pasos **no dependen entre sí** — evaluar varias cosas en paralelo
  es más rápido que encadenarlas, y no hay razón para esperar a una antes de empezar la otra.
- **Metáfora de la misión:** así es como ocurre un descenso real a Marte — paracaídas, escudo
  térmico y retrocohetes se monitorean **al mismo tiempo**, no uno después del otro; nadie
  espera el reporte del paracaídas para empezar a revisar el escudo térmico.
- **API:** `ConcurrentBuilder(participants=[agente_a, agente_b]).build()`, luego
  `await workflow.run(mensaje_inicial)`. El agregador por defecto junta una respuesta por
  participante — no se cubre `.with_aggregator()` personalizado en esta charla.

## 5. Contraste final (≈3 min)

| | Sequential | Concurrent |
|---|---|---|
| Entrada de cada agente | la salida del agente anterior | el mismo mensaje inicial para todos |
| Dependencia entre pasos | sí, cada uno necesita al anterior | no, son independientes |
| Metáfora Marte | reporte que se arma por etapas | subsistemas monitoreados en simultáneo |
| Resultado | un valor final, ya refinado | una lista de respuestas, una por agente |

## 6. Qué viene después (≈1 min)

Una sola diapositiva: "Handoff, Group Chat y Magentic — cuando los agentes deciden entre ellos
quién sigue, y cuándo un humano tiene que aprobar un paso — los ve Enzo en el tema 08
(Orquestación multi-agente + HITL)."

## Notas para la demo en vivo

- Scripts ya escritos y probados de antemano (no improvisar código en vivo):
  `chapter01_sequential/step1_sequential_pipeline.py` y
  `chapter02_concurrent/step1_concurrent_fanout.py`.
- Si el tiempo aprieta, el demo de Concurrent es el más sacrificable (la teoría ya deja clara
  la diferencia con el contraste de la tabla).
