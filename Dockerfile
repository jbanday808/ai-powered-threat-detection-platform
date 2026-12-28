FROM python:3.12-slim

WORKDIR /app

# The triage helper only uses Python's standard library.
# Do not install unnecessary build-time packages in the runtime image.
RUN python -m pip uninstall --yes pip

COPY ai-triage ./ai-triage

CMD ["python3", "ai-triage/triage.py"]
