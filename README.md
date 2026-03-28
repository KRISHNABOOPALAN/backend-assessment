# Backend Developer Assessment

## Overview

This project implements a **data pipeline system** using Flask, FastAPI, and PostgreSQL.

- Flask acts as a mock API to provide customer data
- FastAPI ingests and processes the data
- PostgreSQL stores the data
- Docker Compose is used to run all services together

---

## Architecture

Flask (Mock API) → FastAPI (Ingestion Service) → PostgreSQL (Database)

---

## Tech Stack

- Python
- Flask
- FastAPI
- PostgreSQL
- SQLAlchemy
- Docker
- Docker Compose

---

## Project Structure

project-root/
│
├── docker-compose.yml
├── README.md
├── .gitignore
│
├── mock-server/
│   ├── app.py
│   ├── data/customers.json
|   ├── venv/
│   ├── requirements.txt
│   └── Dockerfile
│
└── pipeline-service/
    ├── main.py
    ├── venv/
    ├── database.py
    ├── models/customer.py
    ├── services/ingestion.py
    ├── requirements.txt
    └── Dockerfile

---

## How to Run the Project

### Step 1: Start Docker

Make sure Docker Desktop is running.

---

### Step 2: Run the Application

docker compose up --build

---

### Step 3: Verify Services

- Flask API: http://localhost:5000
- FastAPI Docs: http://localhost:8000/docs
- PostgreSQL: localhost:5432

---

##  API Endpoints

### * Flask Mock Server

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /api/health | Health check |
| GET | /api/customers?page=1&limit=5 | Get paginated customers |
| GET | /api/customers/{id} | Get single customer |

---

### * FastAPI Pipeline

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /api/ingest | Fetch and store data |
| GET | /api/customers?page=1&limit=5 | Get customers from DB |
| GET | /api/customers/{id} | Get single customer |

---

## Testing

The APIs were tested using:

- Postman
- FastAPI Swagger UI (/docs)

---

## Data Ingestion Flow

1. FastAPI calls Flask API
2. Fetches customer data with pagination
3. Inserts data into PostgreSQL
4. Updates existing records (Upsert logic)

---

## Features Implemented

- Pagination support
- Upsert logic (no duplicate records)
- REST API design
- Error handling (404 for missing records)
- Dockerized microservices setup

---

## Notes

- Ensure Docker is running before executing the project
- Database connection is configured via Docker network
- JSON data is loaded from file (not hardcoded)

---

## Author

Krishna Kumar B
