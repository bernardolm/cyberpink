FROM python:3.13-slim
RUN pip install --no-cache-dir uv
WORKDIR /app
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-install-project
ENV PATH=/app/.venv/bin:$PATH
COPY . .
EXPOSE 2077
CMD ["python", "-m", "cyberpink", "--host", "0.0.0.0"]
