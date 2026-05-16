# Customer Support AI

A multi-agent AI customer support system built with **LangGraph**, **LangChain**, and **OpenAI**. It routes customer queries through a pipeline of specialized AI agents — handling voice input, language detection, sentiment analysis, fraud detection, human escalation, personalized responses, AI memory, and CRM integration.

---

## Features

| Feature | Description |
|---|---|
| **Multi-Agent Routing** | Automatically routes queries to billing, tech, or shipping specialists |
| **Voice AI** | Accepts audio input via OpenAI Whisper (STT) and returns spoken responses via OpenAI TTS |
| **Multi-Language Support** | Detects language, translates to English for processing, replies in the customer's original language |
| **Sentiment Analysis** | Classifies customer tone as positive, neutral, or negative |
| **Fraud Detection** | Flags suspicious queries using LLM reasoning + customer account context |
| **Human Escalation** | Automatically escalates to a human agent on fraud, negative sentiment, or complex issues |
| **AI Memory** | Persists the last 10 interactions per customer in a local JSON store |
| **Personalized Responses** | Injects customer name, plan, and history into every specialist agent prompt |
| **CRM Integration** | Fetches customer profiles and logs interactions — mock data included, real API ready |
| **Quality Check** | Every AI response is evaluated for professionalism, accuracy, and conciseness |

---

## Project Structure

```
customer-support-ai/
│
├── app/
│   ├── agents/
│   │   ├── intent_agent.py       # Classifies query → billing / tech / shipping
│   │   ├── language_agent.py     # Detects language and translates to English
│   │   ├── sentiment_agent.py    # Detects customer sentiment
│   │   ├── fraud_agent.py        # Flags suspicious activity
│   │   ├── escalation_agent.py   # Decides if human agent is needed
│   │   ├── billing_agent.py      # Billing specialist (personalized)
│   │   ├── tech_agent.py         # Tech support specialist (personalized)
│   │   ├── shipping_agent.py     # Shipping specialist (personalized)
│   │   └── quality_agent.py      # Evaluates response quality
│   │
│   ├── graph/
│   │   └── workflow.py           # LangGraph pipeline wiring all agents
│   │
│   ├── tools/
│   │   ├── voice_tools.py        # Whisper STT + OpenAI TTS
│   │   ├── memory_tools.py       # JSON-based AI memory store
│   │   ├── crm_tools.py          # CRM profile fetch + interaction logging
│   │   ├── billing_tools.py      # Billing tool functions
│   │   ├── shipping_tools.py     # Shipping tool functions
│   │   └── tech_tools.py         # Tech support tool functions
│   │
│   ├── state.py                  # Shared LangGraph state (CustomerState)
│   ├── api.py                    # FastAPI endpoint (reserved)
│   └── main.py                   # Entry point — text and voice examples
│
├── memory_store.json             # Auto-created on first run
├── requirements.txt
└── .env
```

---

## Agent Pipeline

Every query — text or voice — flows through this pipeline:

```
Input (text or audio)
        │
        ▼
  [language_agent]      Detect language → translate to English if needed
        │
        ▼
  [sentiment_agent]     Classify tone: positive / neutral / negative
        │
        ▼
  [fraud_agent]         Flag suspicious patterns using query + CRM context
        │
        ▼
  [escalation_agent] ──── fraud OR negative sentiment? ──► END
        │                                                  (human agent message)
        │ (no escalation)
        ▼
  [intent_agent]        Classify: billing / tech / shipping
        │
   ┌────┼────┐
   ▼    ▼    ▼
billing tech shipping   Personalized response using CRM profile + AI memory
   └────┴────┘
        │
        ▼
  [quality_agent]       PASS / FAIL check on the response
        │
       END
```

---

## Quickstart

### 1. Clone the repository

```bash
git clone https://github.com/your-username/customer-support-ai.git
cd customer-support-ai
```

### 2. Create a virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Copy `.env` and fill in your keys:

```bash
OPENAI_API_KEY=<your-openai-api-key>

# Optional — leave blank to use built-in mock CRM data
CRM_BASE_URL=
CRM_API_KEY=
```

### 5. Run

```bash
python -m app.main
```

---

## Usage

### Text query

```python
from app.graph.workflow import graph

result = graph.invoke({
    "query": "My payment failed but money got deducted",
    "customer_id": "C001"
})

print(result["intent"])        # billing
print(result["sentiment"])     # negative
print(result["fraud_flag"])    # False
print(result["escalate"])      # True / False
print(result["response"])      # personalized reply
print(result["quality_score"]) # PASS
```

### Voice query

```python
from app.main import run_voice

run_voice("customer_query.mp3", customer_id="C001")
# Transcribes audio → runs full pipeline → saves spoken response to response.mp3
```

### Example output

```json
{
  "query": "My payment failed but money got deducted",
  "language": "en",
  "translated_query": "My payment failed but money got deducted",
  "sentiment": "negative",
  "fraud_flag": false,
  "escalate": true,
  "intent": "billing",
  "response": "I understand your concern and I'm escalating this to a human agent right away. A specialist will contact you within 30 minutes.",
  "quality_score": "PASS"
}
```

---

## State Schema

All agents share a single `CustomerState` TypedDict defined in `app/state.py`:

| Field | Type | Description |
|---|---|---|
| `query` | `str` | Raw customer input |
| `intent` | `str` | `billing` / `tech` / `shipping` |
| `response` | `str` | Final AI response |
| `quality_score` | `str` | `PASS` or `FAIL` |
| `audio_path` | `str` | Path to input audio file |
| `language` | `str` | ISO 639-1 language code (e.g. `es`, `fr`) |
| `translated_query` | `str` | English translation for internal processing |
| `sentiment` | `str` | `positive` / `neutral` / `negative` |
| `fraud_flag` | `bool` | `True` if query is suspicious |
| `escalate` | `bool` | `True` if routed to human agent |
| `customer_id` | `str` | Customer identifier |
| `customer_profile` | `dict` | Name, plan, account status from CRM |
| `memory` | `list` | Last 10 interaction summaries |

---

## AI Memory

Memory is stored in `memory_store.json` at the project root. Each customer gets a list of up to 10 interaction summaries that are injected into specialist agent prompts for context.

```json
{
  "C001": [
    "Billing: My payment failed but money got deducted → resolved",
    "Tech: App crashes on login → resolved"
  ]
}
```

To reset memory for a customer, remove their entry from `memory_store.json`.

---

## CRM Integration

`app/tools/crm_tools.py` supports two modes:

**Mock mode** (default — no config needed):
```python
MOCK_CRM = {
    "C001": {"name": "Alice Johnson", "plan": "Premium", "account_status": "active", "open_tickets": 1},
    "C002": {"name": "Bob Smith",     "plan": "Basic",   "account_status": "suspended", "open_tickets": 3},
}
```

**Real CRM mode** — set in `.env`:
```bash
CRM_BASE_URL=https://your-crm.com/api
CRM_API_KEY=<your-crm-api-key>
```

The tool will call `GET /customers/{customer_id}` to fetch profiles and `POST /interactions` to log resolutions.

---

## Voice AI

Powered by OpenAI's audio APIs:

| Direction | Model | Function |
|---|---|---|
| Speech → Text | `whisper-1` | `speech_to_text(audio_path)` |
| Text → Speech | `tts-1` (voice: alloy) | `text_to_speech(text, output_path)` |

Supported audio formats: `mp3`, `mp4`, `mpeg`, `mpga`, `m4a`, `wav`, `webm`

---

## Multi-Language Support

The `language_agent` runs first in the pipeline:

1. Detects the ISO 639-1 language code of the input
2. If not English, translates to English and stores it in `translated_query`
3. All downstream agents process `translated_query`
4. Specialist agents are instructed to reply in the customer's original language

Supported languages: any language supported by GPT-4o-mini (100+)

---

## Escalation Logic

The `escalation_agent` triggers human handoff when **any** of these conditions are true:

- `fraud_flag` is `True`
- `sentiment` is `negative`
- LLM judges the query as too complex or urgent for AI handling

When escalated, the pipeline ends immediately with a handoff message — no specialist agent runs.

---

## Dependencies

```
langgraph          # Multi-agent graph orchestration
langchain          # LLM abstraction layer
langchain-openai   # OpenAI LLM integration
openai             # Whisper STT + TTS
fastapi            # API server (reserved for future use)
uvicorn            # ASGI server
python-dotenv      # Environment variable loading
requests           # CRM HTTP calls
```

---

## Roadmap

- [ ] FastAPI REST endpoint (`POST /chat`, `POST /voice`)
- [ ] WebSocket support for real-time streaming responses
- [ ] Persistent memory with a vector database (e.g. Pinecone, pgvector)
- [ ] Real CRM adapters (Salesforce, HubSpot, Zendesk)
- [ ] Dashboard for monitoring agent decisions and quality scores
- [ ] Support for additional intents (returns, account management, general)

---

## License

MIT
