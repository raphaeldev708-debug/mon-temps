"""Point d'entrée de l'API. Lancer avec : uvicorn app.main:app --reload"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from . import models  # noqa: F401  (enregistre les tables)
from .database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title="mon-temps")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # le front React en local
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/health")
def health():
    """Petite route pour vérifier que le serveur tourne."""
    return {"status": "ok"}
