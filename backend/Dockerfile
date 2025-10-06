#FROM python:3.12-slim
#WORKDIR /app
#RUN mkdir -p /app/data && chmod 777 /app/data
#COPY requirements.txt ./
#RUN pip install --no-cache-dir -r requirements.txt
#COPY . .
#ENV PYTHONUNBUFFERED=1
#EXPOSE 8000
#CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]


FROM python:3.12-slim

# Set workdir
WORKDIR /app

# Create data folder for SQLite and give write perms
RUN mkdir -p /app/data && chmod 777 /app/data

# Install uv (recommended to install via pip inside slim image)
RUN pip install --no-cache-dir uv

# Copy project files
COPY . .

# Sync dependencies (pyproject.toml + uv.lock must be in your project root)
RUN uv sync --frozen --no-cache

# Ensure logs are flushed directly
ENV PYTHONUNBUFFERED=1
ENV PYTHONPATH=/app
EXPOSE 8000

# Run app with uv (uv run keeps venv isolated & reproducible)
CMD ["/app/.venv/bin/fastapi", "run", "app/main.py", "--host", "0.0.0.0", "--port", "8000"]

