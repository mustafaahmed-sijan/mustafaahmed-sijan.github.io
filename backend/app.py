"""
Future Backend Starter (FastAPI)
Run locally:
  pip install fastapi uvicorn
  uvicorn app:app --reload
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import json
from pathlib import Path

app = FastAPI(title="Sijan Ahmed Portfolio API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Replace with your https://<username>.github.io URL in production
    allow_methods=["*"],
    allow_headers=["*"],
)

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "projects.json"

@app.get("/api/health")
def health():
    return {"status": "ok"}

@app.get("/api/projects")
def get_projects():
    if DATA_FILE.exists():
        return json.loads(DATA_FILE.read_text(encoding="utf-8"))
    return []
