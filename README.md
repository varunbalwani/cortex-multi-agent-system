# Cortex — Personal Productivity Agent

An AI-powered personal assistant that manages your tasks, calendar, and notes through natural conversation. Built with Google ADK and Gemini 2.5 Flash.

🔗 **[Live Demo](https://multi-agent-system-835188137271.us-central1.run.app/dev-ui/)**

Ask it things like:
- "Schedule a team meeting tomorrow at 3pm"
- "Create a high priority task to finish the report by Friday"
- "Save a note about the project requirements"
- "Show me my pending tasks and upcoming events"
- "Schedule a meeting and create a follow-up task" (multi-step)

## How it works

Cortex uses a multi-agent architecture. A primary orchestrator understands what you need and delegates to specialized sub-agents:

```
You → Orchestrator Agent
        ├── Task Agent      → creates, lists, updates tasks (PostgreSQL)
        ├── Calendar Agent   → manages Google Calendar events (Calendar API)
        └── Notes Agent      → stores and retrieves notes (PostgreSQL)
```

One message can trigger multiple agents. "Schedule a meeting and remind me to prepare the agenda" hits both the calendar and task agents in a single turn.

## Tech Stack

- **Google ADK** — agent framework with sub-agent orchestration
- **Gemini 2.5 Flash** — LLM via Vertex AI
- **PostgreSQL (Neon)** — persistent storage for tasks and notes
- **Google Calendar API** — real calendar integration via OAuth2
- **Cloud Run** — production deployment
- **ADK Web UI** — built-in chat interface

## Project Structure

```
multi_agent_system/
├── agent.py                 ← ADK entry point (root_agent)
├── agents/
│   ├── orchestrator.py      ← primary agent, routes to sub-agents
│   ├── task_agent.py        ← task CRUD
│   ├── calendar_agent.py    ← Google Calendar operations
│   └── notes_agent.py       ← notes CRUD
├── tools/
│   ├── db_tools.py          ← PostgreSQL task & note functions
│   └── calendar_tools.py    ← Google Calendar API functions
├── db/
│   └── models.py            ← SQLAlchemy models (lazy connection)
├── oauth_setup.py           ← one-time Google Calendar auth
├── Dockerfile
├── requirements.txt
└── .env.example
```

## Setup

### 1. Clone and install

```bash
git clone <repo-url>
cd multi_agent_system
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Configure environment

```bash
cp .env.example .env
# Edit .env with your DATABASE_URL and GCP project details
```

### 3. Set up Google Calendar OAuth2

1. Enable Calendar API at [Google Cloud Console](https://console.cloud.google.com/apis/library/calendar-json.googleapis.com)
2. Create OAuth 2.0 credentials (Desktop app) and download as `credentials.json`
3. Add yourself as a test user in the OAuth consent screen
4. Run the auth flow:

```bash
python oauth_setup.py
```

### 4. Initialize the database

```bash
python -c "from db.models import init_db; init_db()"
```

### 5. Authenticate with GCP

```bash
gcloud auth application-default login
```

### 6. Run locally

```bash
cd ..  # go to parent directory
adk web --allow_origins "*"
```

Open http://localhost:8000, select `multi_agent_system`, and start chatting.

## Deploy to Cloud Run

```bash
gcloud run deploy multi-agent-system \
  --source ./multi_agent_system \
  --project <your-project-id> \
  --region us-central1 \
  --allow-unauthenticated \
  --memory 1Gi \
  --set-env-vars GOOGLE_CLOUD_PROJECT=<project-id>,GOOGLE_CLOUD_LOCATION=us-central1,GOOGLE_GENAI_USE_VERTEXAI=TRUE,DATABASE_URL=<your-db-url> \
  --set-secrets=/secrets/token/token.json=calendar-token:latest,/secrets/creds/credentials.json=calendar-credentials:latest
```

## License

MIT
