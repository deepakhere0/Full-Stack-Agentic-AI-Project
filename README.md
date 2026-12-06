# Full-Stack Agentic AI System

A full-stack AI agent built with **LangGraph + FastAPI + React + Three.js**.

The agent runs on **Llama 3.2:3b** locally via Ollama by default, with OpenAI GPT-4.1 as a plug-in option. The frontend is a 3D interactive UI with custom GLSL shaders — not just a plain chat box.

---

## What's inside

```
agent/       → LangGraph graph, state, LLM, tools, prompts, logger, exceptions
backend/     → FastAPI server with /chat endpoint
frontend/    → React + Vite + Three.js (R3F) UI
```

---

## Agent Architecture

The agent uses a `StateGraph` from LangGraph. State is typed with a `TypedDict` schema so nothing is hidden in raw strings.

```
User Prompt
    ↓
AgentState { messages: List[BaseMessage] }
    ↓
llm_node  →  END
```

Currently one node (`llm_node`) — designed to extend with tool nodes, memory nodes, router logic, etc.

**LLM setup:**
- Default: `llama3.2:3b` via `ChatOllama` (runs locally, no API key needed)
- Optional: `gpt-4.1` via `init_chat_model` from LangChain (needs `OPENAI_API_KEY`)

Switch by changing `get_llama_llm()` to `get_openai_llm()` in `agent/nodes/llm_node.py`.

---

## Backend

FastAPI app with one route:

```
POST /chat
Body: { "prompt": "..." }
Response: { "response": "..." }
```

CORS is configured for `localhost:5173` (Vite dev server).

Custom exception class captures file name + line number from the traceback automatically — makes debugging much easier.

---

## Frontend

React + Vite with a Three.js (React Three Fiber) 3D scene on the homepage.

- Custom `WobblyGeometry` with GLSL vertex/fragment shaders
- `PostProcessing`, `Lights`, and `Camera` are separated into their own components
- Chat UI connects to the FastAPI backend at `/chat`
- Routes: `/` (Hero + 3D scene) and `/chat`

---

## Tech Stack

| Layer | Tech |
|---|---|
| Agent | LangGraph, LangChain |
| LLM | Llama 3.2:3b (Ollama) / OpenAI GPT-4.1 |
| Backend | FastAPI, Pydantic, Uvicorn |
| Frontend | React, Vite, Three.js, React Three Fiber, GLSL |
| Observability | LangSmith, custom file logger |
| Env / Packages | Python 3.11+, uv |

---

## Setup

### Backend

```bash
git clone https://github.com/deepakhere0/Full-Stack-Agentic-AI-Project.git
cd Full-Stack-Agentic-AI-Project

uv venv
.venv\Scripts\activate      # Windows
# source .venv/bin/activate  # Mac/Linux

uv pip install -r requirements.txt
```

Create a `.env` file if using OpenAI:
```
OPENAI_API_KEY=your_key_here
LANGCHAIN_API_KEY=your_key_here   # optional, for LangSmith tracing
```

For Llama (default) — make sure Ollama is running:
```bash
ollama pull llama3.2:3b
ollama serve
```

Start the server:
```bash
uvicorn backend.main:app --reload
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

---

## Project Structure (detailed)

```
agent/
├── graph/
│   └── builder.py          # builds and compiles the StateGraph
├── nodes/
│   └── llm_node.py         # the LLM node (invokes LLM, updates state)
├── state/
│   └── agent_state.py      # AgentState TypedDict
├── llm/
│   ├── openai_llm.py       # GPT-4.1 via init_chat_model
│   └── llama_llm.py        # llama3.2:3b via ChatOllama
├── tools/
│   └── calculator.py       # example tool (division)
├── prompts/
│   └── system.py           # system prompt
├── logger/
│   └── logger.py           # timestamped file logging to /logs
├── exceptions/
│   └── custom_exception.py # captures file + line from traceback
└── runner.py               # entry point: run_agent(prompt)

backend/
├── main.py                 # FastAPI app + CORS + exception handler
├── routes.py               # POST /chat
└── schemas.py              # ChatRequest, ChatResponse (Pydantic)

frontend/
├── src/
│   ├── canvas/             # Three.js scene components
│   ├── geometry/           # WobblyGeometry custom geometry
│   ├── materials/          # WobblyMaterial + WobblyDepthMaterial
│   ├── shaders/            # vertex.glsl, fragment.glsl, simplexNoise4d.glsl
│   ├── meshes/             # WobblySphere
│   ├── components/Chat.jsx # chat UI
│   └── pages/              # Hero.jsx, ChatSection.jsx
```

---

## Roadmap

- [ ] Add tool nodes (web search, calculator integration)
- [ ] Router node for conditional branching
- [ ] Short-term memory (conversation history)
- [ ] RAG pipeline (vector store + retrieval node)
- [ ] Streaming responses to frontend
- [ ] Multi-agent setup with LangGraph supervisor

---

## Author

**Deepak Jangir**
