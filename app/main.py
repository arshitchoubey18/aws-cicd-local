from fastapi import FastAPI
import os
import socket

app = FastAPI()
VERSION = os.getenv("APP_VERSION", "v1.0")
ENV = os.getenv("ENVIRONMENT", "dev")

@app.get("/")
def home():
    return {
        "message": "Hello from Arshit - CI/CD Demo",
        "version": VERSION,
        "environment": ENV,
        "hostname": socket.gethostname()
    }

@app.get("/health")
def health():
    return {"status": "healthy"}