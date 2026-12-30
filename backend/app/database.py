"""Connexion à la base de données.

En local on utilise SQLite (un simple fichier, rien à installer).
Plus tard, on changera DATABASE_URL pour PostgreSQL.
"""
import os

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./mon_temps.db")

connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}
engine = create_engine(DATABASE_URL, connect_args=connect_args)
SessionLocal = sessionmaker(bind=engine, autoflush=False)


class Base(DeclarativeBase):
    pass


def get_db():
    """Donne une session de base de données à chaque requête, puis la ferme."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
