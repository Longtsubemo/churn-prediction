# Week 3. Build: docker build -t churn-api .   Run: docker run -p 8000:8000 churn-api
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ app/
COPY src/ src/
COPY models/ models/
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
