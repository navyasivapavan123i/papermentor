# Installation

## Prerequisites
- Python 3.11+
- Node 20+

## Backend
```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Frontend
```bash
cd frontend
npm install
npm run dev
```

## Docker
```bash
cd docker
docker compose up --build
```
