"""
Run this ONCE to authorize Google Calendar access for your personal account.
It will open a browser window, ask you to sign in, and save token.json.

Usage:
    python oauth_setup.py
"""
import os
from google_auth_oauthlib.flow import InstalledAppFlow
from dotenv import load_dotenv

load_dotenv()

SCOPES = ["https://www.googleapis.com/auth/calendar"]
CREDENTIALS_FILE = os.getenv("GOOGLE_CREDENTIALS_FILE", "credentials.json")
TOKEN_FILE = os.getenv("GOOGLE_TOKEN_FILE", "token.json")


def main():
    if not os.path.exists(CREDENTIALS_FILE):
        print(f"ERROR: {CREDENTIALS_FILE} not found.")
        print("\nTo get credentials.json:")
        print("1. Go to https://console.cloud.google.com/apis/credentials")
        print("   Project: cortex-492714")
        print("2. Click 'Create Credentials' → 'OAuth 2.0 Client IDs'")
        print("3. Application type: Desktop app")
        print("4. Download the JSON and save it as 'credentials.json' in this directory")
        print("5. Also enable the Google Calendar API at:")
        print("   https://console.cloud.google.com/apis/library/calendar-json.googleapis.com")
        return

    flow = InstalledAppFlow.from_client_secrets_file(CREDENTIALS_FILE, SCOPES)
    creds = flow.run_local_server(port=0)

    with open(TOKEN_FILE, "w") as f:
        f.write(creds.to_json())

    print(f"\nAuthorization successful. Token saved to {TOKEN_FILE}")
    print("You can now run the agent.")


if __name__ == "__main__":
    main()
