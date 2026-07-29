# PaperMentor Architecture

- Frontend: Next.js dashboard for upload, analysis, chat, and history.
- Backend: FastAPI API with agent orchestration, PDF parsing, and RAG retrieval.
- Data layer: SQLite by default; configurable for PostgreSQL.
- AI Agent: `PaperExplainerAgent` with extract/split/embed/retrieve/analyze/chat/compare tools.
