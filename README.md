# Simple Dockerized Python App

A minimal Flask app with two endpoints:
- `GET /` returns a hello message
- `GET /health` returns service health

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Visit `http://localhost:5000`.

## Build Docker image

```bash
docker build -t simple-python-app .
```

## Run container

```bash
docker run --rm -p 5000:5000 simple-python-app
```

Then open:
- `http://localhost:5000`
- `http://localhost:5000/health`
