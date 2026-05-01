from google.adk.agents import LlmAgent
from tools.calendar_tools import list_events, create_event, delete_event, update_event

calendar_agent = LlmAgent(
    name="calendar_agent",
    model="gemini-2.5-flash",
    description="Manages Google Calendar: list upcoming events, create, update, and delete events.",
    instruction="""You are a calendar management assistant. You help users:
- List upcoming calendar events
- Create new events with title, start/end datetime, description, and optional attendees
- Update existing events
- Delete events

Datetime format is always YYYY-MM-DDTHH:MM:SS. All times are in Asia/Kolkata (IST) timezone.
Always confirm event creation/updates with a summary of what was scheduled.
When listing events, show title, date/time clearly.
""",
    tools=[list_events, create_event, delete_event, update_event],
)
