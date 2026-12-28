FROM python:3.12-slim

WORKDIR /app

# The triage helper only uses Python's standard library.
# Do not install unnecessary build-time packages in the runtime image.
RUN python -m pip install --no-cache-dir --upgrade pip

COPY ai-triage ./ai-triage

CMD ["python3", "ai-triage/triage.py"]
