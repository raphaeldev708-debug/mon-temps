# mon-temps

Une app pour comprendre où passe son temps et ce qui donne envie de se lever le matin.
Tout est décrit dans [docs/PRD.md](docs/PRD.md).

## Structure

```
backend/    API en Python (FastAPI + SQLAlchemy)
frontend/   Interface en React (Vite)
docs/       Documents du projet (PRD…)
```

## Lancer le projet en local (Windows)

### Le back-end
```
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Puis ouvre http://localhost:8000/api/health : tu dois voir `{"status":"ok"}`.
La doc de l'API est sur http://localhost:8000/docs

### Le front-end
Dans un autre terminal :
```
cd frontend
npm install
npm run dev
```
Puis ouvre http://localhost:5173
