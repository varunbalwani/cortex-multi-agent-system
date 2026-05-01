import os
import sys

# Ensure the package root is on the path so submodules resolve correctly
sys.path.insert(0, os.path.dirname(__file__))

from dotenv import load_dotenv
load_dotenv()

os.environ.setdefault("GOOGLE_CLOUD_PROJECT", "cortex-492714")
os.environ.setdefault("GOOGLE_CLOUD_LOCATION", "us-central1")
os.environ.setdefault("GOOGLE_GENAI_USE_VERTEXAI", "TRUE")

from agents.orchestrator import orchestrator  # noqa: E402

root_agent = orchestrator
