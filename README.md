# Week 1 – FastAPI Lead Scoring API

A FastAPI project that scores and manages leads, built as Week 1 of an AI automation learning track.

## Features
- FastAPI backend
- SQLAlchemy for database models
- Dockerized for easy deployment

## Tech Stack
- Python 3.11
- FastAPI
- SQLAlchemy
- Uvicorn
- Docker

## Getting Started

### Run locally
```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

### Run with Docker
```bash
docker build -t week1-fastapi .
docker run -p 8000:8000 week1-fastapi
```

API will be available at `http://localhost:8000`
