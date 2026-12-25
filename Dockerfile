FROM python:3.13-slim AS dependencies
ENV UV_PROJECT_ENVIRONMENT=/opt/venv UV_LINK_MODE=copy UV_PYTHON_DOWNLOADS=never UV_COMPILE_BYTECODE=1 \
    PATH=/opt/venv/bin:$PATH PYTHONDONTWRITEBYTECODE=1 HOME=/tmp NICEGUI_STORAGE_PATH=/tmp/nicegui
RUN pip install --no-cache-dir uv
WORKDIR /app
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev --no-cache

# Tests and generators. The repository is mounted at /app at run time.
FROM dependencies AS tools
RUN uv sync --frozen --no-cache
CMD ["pytest"]

FROM python:3.13-slim AS app
ENV PATH=/opt/venv/bin:$PATH PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 HOME=/tmp NICEGUI_STORAGE_PATH=/tmp/nicegui
WORKDIR /app
COPY --from=dependencies /opt/venv /opt/venv
COPY docs/design-system/fonts docs/design-system/fonts
COPY cyberpink cyberpink
# The container runs as the host user, who must be able to read the code.
RUN chmod -R a+rX /app
EXPOSE 2077
CMD ["python", "-m", "cyberpink", "--host", "0.0.0.0"]
