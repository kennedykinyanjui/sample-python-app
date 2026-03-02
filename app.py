from flask import Flask
import os

app = Flask(__name__)


@app.get("/")
def home():
    return {"message": "Hello from Dockerized Python app"}


@app.get("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    host = "0.0.0.0"
    port = int(os.getenv("PORT", "5000"))
    app.run(host=host, port=port)
