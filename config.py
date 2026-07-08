from os import environ as env
import multiprocessing

API_BASE_URL = "http://127.0.0.1"  # Base URL for the API
PORT = 8080  # Port number for the API

# PORT = int(env.get("PORT", 8080))
DEBUG_MODE = int(env.get("DEBUG_MODE", 1))

# Gunicorn config
bind = ":" + str(PORT)
workers = multiprocessing.cpu_count() * 2 + 1
threads = 2 * multiprocessing.cpu_count()

