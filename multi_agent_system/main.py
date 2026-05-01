"""
Entry point for ADK Web UI and API.
Run with: adk web  (for ADK Web UI)
Or:       uvicorn main:app  (for raw FastAPI)
"""
import os
from dotenv import load_dotenv

load_dotenv()

# Ensure GCP project is set for Vertex AI
os.environ.setdefault("GOOGLE_CLOUD_PROJECT", "cortex-492714")
os.environ.setdefault("GOOGLE_CLOUD_LOCATION", "us-central1")
os.environ.setdefault("GOOGLE_GENAI_USE_VERTEXAI", "TRUE")

from agents.orchestrator import orchestrator  # noqa: E402 — must come after env setup

# ADK expects root_agent at module level for `adk web` discovery
root_agent = orchestrator
agent = orchestrator  # alias for compatibility
