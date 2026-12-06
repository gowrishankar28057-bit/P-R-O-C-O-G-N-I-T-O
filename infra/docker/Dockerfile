# Development scaffold; image digest and transitive dependency locks are Phase 02 gates.
FROM python:3.11-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
COPY pyproject.toml README.md ./
COPY src ./src
RUN python -m pip install --no-cache-dir .
USER 10001:10001
EXPOSE 8000
CMD ["python", "-m", "uvicorn", "procognito.main:app", "--host", "0.0.0.0", "--port", "8000", "--no-access-log"]
