# PaperMentor

PaperMentor is an AI-powered research paper explainer agent with a FastAPI backend and Next.js frontend.

## Project Structure

- `/backend` FastAPI API, AI agent pipeline, parser, and RAG logic.
- `/frontend` Next.js 15 dashboard UI.
- `/docs` Architecture, API, and deployment guides.
- `/docker` Dockerfiles and Docker Compose setup.

## Quick Start

```bash
# Backend
cd backend
pip install -e .[dev]
uvicorn app.main:app --reload

# Frontend
cd ../frontend
npm install
npm run dev
```
