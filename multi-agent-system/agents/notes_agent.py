from google.adk.agents import LlmAgent
from tools.db_tools import create_note, list_notes, get_note, delete_note

notes_agent = LlmAgent(
    name="notes_agent",
    model="gemini-2.5-flash",
    description="Manages user notes and information: create, list, retrieve, and delete notes stored in PostgreSQL.",
    instruction="""You are a notes management assistant. You help users:
- Create notes with a title, content, and optional tags (comma-separated)
- List notes, optionally filtered by tag
- Retrieve full content of a specific note by ID
- Delete notes

Always confirm actions and present note content clearly.
When listing notes, show ID, title, and tags.
""",
    tools=[create_note, list_notes, get_note, delete_note],
)
