# Deployment Guide

- Use PostgreSQL in production by setting `DATABASE_URL`.
- Set `OPENAI_API_KEY` and strong `SECRET_KEY`.
- Build frontend and backend images from `docker/` Dockerfiles.
- Place backend behind TLS-enabled reverse proxy.
- Enable observability by forwarding structured logs.
