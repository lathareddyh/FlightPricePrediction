# FROM python:3.11.2
# COPY . /app
# WORKDIR /app
# RUN pip install -r requirements.txt
# EXPOSE ${PORT}
# # CMD gunicorn --workers=4 --bind 0.0.0.0:${PORT} app:app
# CMD ["python", "app.py"]

FROM python:3.11-slim

# Prevents python from creating pyc files
ENV PYTHONDONTWRITEBYTECODE=1

# Displays output immediately
ENV PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["gunicorn", "--bind", "0.0.0.0:8000", "app:app"]