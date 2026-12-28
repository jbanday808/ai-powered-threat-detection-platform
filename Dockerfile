FROM python:3.12-slim

WORKDIR /app

RUN python -m pip install --no-cache-dir --upgrade pip setuptools wheel jaraco.context

COPY ai-triage ./ai-triage

CMD ["python3", "ai-triage/triage.py"]
