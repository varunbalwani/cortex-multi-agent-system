# Setup Guide

## 1. Configure environment

```bash
cp .env.example .env
# Edit .env with your actual DATABASE_URL and other values
```

## 2. Install dependencies

```bash
pip install -r requirements.txt
```

## 3. Initialize the database

```bash
python db/models.py
```

## 4. Set up Google Calendar OAuth2

### Step 1 — Enable Calendar API
Go to: https://console.cloud.google.com/apis/library/calendar-json.googleapis.com?project=cortex-492714
Click "Enable".

### Step 2 — Create OAuth2 credentials
Go to: https://console.cloud.google.com/apis/credentials?project=cortex-492714
- Click "Create Credentials" → "OAuth 2.0 Client IDs"
- Application type: **Desktop app**
- Download JSON → save as `credentials.json` in this directory

### Step 3 — Add OAuth consent screen
Go to: https://console.cloud.google.com/apis/credentials/consent?project=cortex-492714
- User type: External (or Internal if Workspace org)
- Add your email as a test user
- Add scope: `https://www.googleapis.com/auth/calendar`

### Step 4 — Run OAuth flow
```bash
python oauth_setup.py
```
This opens a browser, you sign in, and `token.json` is saved.

## 5. Authenticate with Vertex AI

```bash
gcloud auth application-default login
gcloud config set project cortex-492714
```

## 6. Run ADK Web UI locally

```bash
adk web
```
Open http://localhost:8000 — select `orchestrator` agent and start chatting.

## 7. Deploy to Cloud Run (optional)

```bash
gcloud run deploy multi-agent-system \
  --source . \
  --project cortex-492714 \
  --region us-central1 \
  --allow-unauthenticated \
  --set-env-vars DATABASE_URL="your_connection_string",GOOGLE_CLOUD_PROJECT=cortex-492714,GOOGLE_GENAI_USE_VERTEXAI=TRUE
```

> Note: For Cloud Run, mount `token.json` as a Secret Manager secret since OAuth tokens can't be baked into the image.
