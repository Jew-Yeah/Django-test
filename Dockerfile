# Minimal Dockerfile (optional). Uses SQLite file DB.
FROM python:3.11-slim
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
RUN apt-get update && apt-get install -y --no-install-recommends     gcc libjpeg-dev zlib1g-dev && rm -rf /var/lib/apt/lists/*
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt gunicorn
COPY . .
EXPOSE 8000
CMD ["bash", "-lc", "python manage.py migrate && gunicorn newsfeed.wsgi:application --bind 0.0.0.0:8000"]
