"""Google Calendar tools using OAuth2 for personal calendar."""
import os
import datetime
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from dotenv import load_dotenv
import json

load_dotenv()

SCOPES = ["https://www.googleapis.com/auth/calendar"]

# Support both local (relative) and Cloud Run (absolute secret mount) paths
_base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOKEN_FILE = os.getenv("GOOGLE_TOKEN_FILE") or os.path.join(_base, "token.json")
CREDENTIALS_FILE = os.getenv("GOOGLE_CREDENTIALS_FILE") or os.path.join(_base, "credentials.json")


def _get_calendar_service():
    print(f"[calendar] Looking for token at: {TOKEN_FILE} (exists: {os.path.exists(TOKEN_FILE)})")
    print(f"[calendar] Looking for creds at: {CREDENTIALS_FILE} (exists: {os.path.exists(CREDENTIALS_FILE)})")
    creds = None
    if os.path.exists(TOKEN_FILE):
        creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)
        print(f"[calendar] Token loaded. valid={creds.valid}, expired={creds.expired}, has_refresh={bool(creds.refresh_token)}")
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            print("[calendar] Refreshing expired token...")
            creds.refresh(Request())
            with open(TOKEN_FILE, "w") as f:
                f.write(creds.to_json())
            print("[calendar] Token refreshed and saved.")
        else:
            raise RuntimeError(
                f"No valid credentials. Token file: {TOKEN_FILE} (exists: {os.path.exists(TOKEN_FILE)}). "
                "Run oauth_setup.py first to authorize Google Calendar access."
            )
    return build("calendar", "v3", credentials=creds)


def list_events(max_results: int = 10, time_min: str = "") -> list[dict]:
    """List upcoming calendar events. time_min format: YYYY-MM-DDTHH:MM:SS (defaults to now)."""
    service = _get_calendar_service()
    if not time_min:
        time_min = datetime.datetime.utcnow().isoformat() + "Z"
    else:
        time_min = time_min + "Z" if not time_min.endswith("Z") else time_min

    events_result = service.events().list(
        calendarId="primary",
        timeMin=time_min,
        maxResults=max_results,
        singleEvents=True,
        orderBy="startTime",
    ).execute()

    events = events_result.get("items", [])
    return [
        {
            "id": e["id"],
            "summary": e.get("summary", "No title"),
            "start": e["start"].get("dateTime", e["start"].get("date")),
            "end": e["end"].get("dateTime", e["end"].get("date")),
            "description": e.get("description", ""),
        }
        for e in events
    ]


def create_event(
    summary: str,
    start_datetime: str,
    end_datetime: str,
    description: str = "",
    attendees: str = "",
) -> dict:
    """
    Create a calendar event.
    start_datetime / end_datetime format: YYYY-MM-DDTHH:MM:SS
    attendees: comma-separated email addresses (optional)
    """
    service = _get_calendar_service()

    event_body = {
        "summary": summary,
        "description": description,
        "start": {"dateTime": start_datetime, "timeZone": "Asia/Kolkata"},
        "end": {"dateTime": end_datetime, "timeZone": "Asia/Kolkata"},
    }

    if attendees:
        event_body["attendees"] = [{"email": e.strip()} for e in attendees.split(",")]

    event = service.events().insert(calendarId="primary", body=event_body).execute()
    return {
        "id": event["id"],
        "summary": event.get("summary"),
        "start": event["start"].get("dateTime"),
        "end": event["end"].get("dateTime"),
        "htmlLink": event.get("htmlLink"),
    }


def delete_event(event_id: str) -> dict:
    """Delete a calendar event by ID."""
    service = _get_calendar_service()
    service.events().delete(calendarId="primary", eventId=event_id).execute()
    return {"deleted": event_id}


def update_event(event_id: str, summary: str = "", description: str = "", start_datetime: str = "", end_datetime: str = "") -> dict:
    """Update an existing calendar event. Only provided fields are updated."""
    service = _get_calendar_service()
    event = service.events().get(calendarId="primary", eventId=event_id).execute()

    if summary:
        event["summary"] = summary
    if description:
        event["description"] = description
    if start_datetime:
        event["start"] = {"dateTime": start_datetime, "timeZone": "Asia/Kolkata"}
    if end_datetime:
        event["end"] = {"dateTime": end_datetime, "timeZone": "Asia/Kolkata"}

    updated = service.events().update(calendarId="primary", eventId=event_id, body=event).execute()
    return {
        "id": updated["id"],
        "summary": updated.get("summary"),
        "start": updated["start"].get("dateTime"),
        "end": updated["end"].get("dateTime"),
    }
