# ---------------------------
# 1) Use an official Python image
# ---------------------------
    FROM python:3.11-slim

    # ---------------------------
    # 2) Set work directory inside container
    # ---------------------------
    WORKDIR /app
    
    # ---------------------------
    # 3) Install system dependencies (needed for psycopg2 / build tools)
    # ---------------------------
    RUN apt-get update && apt-get install -y \
        build-essential \
        libpq-dev \
        curl \
        && rm -rf /var/lib/apt/lists/*
    
    # ---------------------------
    # 4) Copy requirements first (better caching)
    # ---------------------------
    COPY requirements.txt .
    
    # ---------------------------
    # 5) Install Python dependencies
    # ---------------------------
    RUN pip install --no-cache-dir -r requirements.txt
    
    # ---------------------------
    # 6) Copy the application code
    # ---------------------------
    COPY . .
    
    # ---------------------------
    # 7) Default command (runs FastAPI using uvicorn)
    # ---------------------------
    CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
    