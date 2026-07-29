# PaperMentor Architecture

## High-Level
- **Frontend (Next.js 15 + TypeScript)**: upload, dashboard, analysis cards, chat.
- **Backend (FastAPI)**: auth, upload, parsing, RAG indexing, analysis, chat.
- **Agent Core**: `PaperExplainerAgent` with summarization, terminology, quiz, flashcards, Q&A, compare.
- **RAG Layer**: intelligent chunking + FAISS retrieval with section metadata.
- **Storage**: SQLAlchemy models for users, papers, chunks, embeddings, sessions, chats, quiz, flashcards.

## Request Flow
1. PDF upload validated and stored.
2. Parser extracts text + section metadata.
3. Chunker preserves section context.
4. Embeddings generated and indexed.
5. Agent retrieves context and generates JSON analysis.
6. Session/chat persisted for history.
