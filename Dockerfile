FROM python:3.12-slim

WORKDIR /app

ENV UV_SYSTEM_PYTHON=1

COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/uv

COPY pyproject.toml uv.lock ./

RUN uv sync --frozen

COPY ./app ./app

# ИСПРАВЛЕНИЕ: добавили "uv", "run" перед uvicorn
CMD ["uv", "run", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]