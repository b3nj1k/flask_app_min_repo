# Minimal Flask App

This repository contains only the Flask application meant to be deployed by your multicloud autodeploy tool.

## Endpoints
- `GET /` — simple HTML page
- `GET /health` — returns `{ "status": "ok" }`

## Local dev (Windows cmd.exe)

```cmd
cd /d C:\path\to\repo
py -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000

## Production
The deploy tool runs Gunicorn with the entry `app:app`.
