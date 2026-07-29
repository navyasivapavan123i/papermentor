# PaperMentor

PaperMentor is a full-stack AI-powered research paper explainer with RAG-grounded analysis and Q&A.

## Repository Structure

- `frontend/` Next.js 15 app
- `backend/` FastAPI service with PaperExplainerAgent
- `docs/` architecture, install, API, deployment, environment docs
- `docker/` Dockerfiles + docker-compose
- `tests/` cross-service test area

## Quick Start

### Backend
```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

### Docker
```bash
cd docker
docker compose up --build
```

## Core Agent

`PaperExplainerAgent` tools:
- Extract PDF
- Split document
- Generate embeddings
- Retrieve context
- Summarize
- Explain terminology
- Generate quiz
- Generate flashcards
- Answer questions
- Compare papers

## Security
- PDF extension validation
- Max file size checks
- Sanitized upload filenames
- JWT auth
- Rate limiting middleware
- Pydantic input validation

## Testing
```bash
cd backend
pytest
```
