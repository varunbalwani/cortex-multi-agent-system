FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy app into a properly named subdirectory so ADK discovers it as 'multi_agent_system'
COPY . /app/multi_agent_system

WORKDIR /app

EXPOSE 8080

CMD ["adk", "web", "--host", "0.0.0.0", "--port", "8080", "--allow_origins", "*"]
