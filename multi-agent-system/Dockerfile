FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Initialize DB tables on startup
RUN python -c "from db.models import init_db; init_db()" || true

EXPOSE 8080

# ADK web UI on Cloud Run
CMD ["adk", "web", "--host", "0.0.0.0", "--port", "8080"]
