FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# 1) Ставим зависимости отдельным слоем (кешируется)
COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

# 2) Копируем только код (быстро пересобирается при изменениях)
COPY app /app/app
COPY handlers /app/handlers
COPY keyboards /app/keyboards
COPY middlewares /app/middlewares
COPY services /app/services
COPY states /app/states
COPY storage /app/storage

CMD ["python", "-m", "app.main"]