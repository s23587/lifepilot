LifePilot – Architecture
1. Overview

LifePilot is an AI-powered personal life assistant built with Python.

The application helps users manage tasks and organize their daily activities.

2. Current Architecture

The backend uses a layered architecture:

API Layer: FastAPI endpoints.
Service Layer: Business logic.
Repository Layer: Database operations.
Schema Layer: Pydantic validation.
Database Layer: SQLAlchemy and SQLite.
3. Database

The current development database is SQLite.

The main implemented entity is Task.

Task fields:

id
user_id
title
description
category
priority
status
due_date
estimated_minutes
created_at
4. REST API

API prefix: /api/v1

Implemented endpoints:

Method	Endpoint	Description
GET	/health	Health check
POST	/api/v1/tasks	Create task
GET	/api/v1/tasks	List tasks
GET	/api/v1/tasks/{id}	Get task
PATCH	/api/v1/tasks/{id}	Update task
DELETE	/api/v1/tasks/{id}	Delete task
5. Validation

Pydantic validates incoming task data.

The application validates:

Task title
Priority
Status
Estimated execution time
6. Testing

Automated tests use Pytest and FastAPI TestClient.

The tests cover CRUD operations, validation and basic task ownership isolation.

7. Current Limitations
SQLite is used instead of PostgreSQL.
Authentication is not implemented.
The application currently uses a demonstration user.
AI integration is not implemented.
Scheduling functionality is not implemented.
8. Future Development

Planned components:

OpenAI API integration
Task extraction
RAG
LangGraph
Planning Agent
Critic Agent
Streamlit frontend