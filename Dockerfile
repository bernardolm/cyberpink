FROM python:3.13-slim AS dependencias
ENV UV_PROJECT_ENVIRONMENT=/opt/venv UV_LINK_MODE=copy UV_PYTHON_DOWNLOADS=never UV_COMPILE_BYTECODE=1 \
    PATH=/opt/venv/bin:$PATH PYTHONDONTWRITEBYTECODE=1 HOME=/tmp NICEGUI_STORAGE_PATH=/tmp/nicegui
RUN pip install --no-cache-dir uv
WORKDIR /app
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev --no-cache

# Testes e geradores. O repositório é montado em /app na hora de rodar.
FROM dependencias AS ferramentas
RUN uv sync --frozen --no-cache
CMD ["pytest"]

FROM python:3.13-slim AS app
ENV PATH=/opt/venv/bin:$PATH PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 HOME=/tmp NICEGUI_STORAGE_PATH=/tmp/nicegui
WORKDIR /app
COPY --from=dependencias /opt/venv /opt/venv
COPY design-system/fontes design-system/fontes
COPY cyberpink cyberpink
# O contêiner roda com o usuário do host, que precisa ler o código.
RUN chmod -R a+rX /app
EXPOSE 2077
CMD ["python", "-m", "cyberpink", "--host", "0.0.0.0"]
