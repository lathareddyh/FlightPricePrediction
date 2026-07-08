# FROM python:3.11.2
# COPY . /app
# WORKDIR /app
# RUN pip install -r requirements.txt
# EXPOSE ${PORT}
# # CMD gunicorn --workers=4 --bind 0.0.0.0:${PORT} app:app
# CMD ["python", "app.py"]

# FROM python:3.11-slim

# RUN pip install virtualenv
# ENV VIRTUAL_ENV=/venv
# RUN virtualenv venv -p python3
# ENV PATH="VIRTUAL_ENV/bin:$PATH"

# WORKDIR /app
# ADD . /app

# # Install dependencies
# RUN pip install -r requirements.txt

# # Expose port 
# ENV PORT 8080

# # Run the application:
# CMD ["gunicorn", "app:app", "--config=config.py"]

# GCP

FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8080

CMD ["gunicorn","-w","4","-b","0.0.0.0:8080","app:app"]