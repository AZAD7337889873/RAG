# Enterprise Secure RAG System

A secure Retrieval-Augmented Generation (RAG) system with Role-Based Access Control (RBAC).

## Features

- Secure RBAC-based retrieval
- PDF & JSON ingestion
- Semantic search using ChromaDB
- OpenAI-powered response generation
- FastAPI backend

## Tech Stack

- FastAPI
- LangChain
- ChromaDB
- OpenAI
- JWT Authentication

## Project Structure

```text
RAG/
│
├── main.py
├── requirements.txt
├── .env
│
├── app/
│   ├── auth.py
│   ├── config.py
│   ├── rag/
│   ├── database/
│   └── utils/
```
