# AI Assignment - FastAPI REST API Application

## Project Overview

This project is developed using Python and FastAPI as part of an internship assignment.

The application demonstrates:

- Python fundamentals
- REST API development using FastAPI
- SQLite database integration
- AI model integration
- API documentation using Swagger/OpenAPI
- Logging and monitoring
- Docker containerization

---

## Features

### Basic APIs

- Home API
- Health Check API

### User Management APIs

- Create User
- Get All Users
- Get User by ID
- Delete User

### AI APIs

- Sentiment Analysis
- Text Summarization
- FAQ Chatbot

### Lead Assessment Service

- Create Lead
- Lead Summary
- Lead Risk Assessment

### Monitoring

- Request Logging
- Error Logging
- API Execution Time Tracking

---

## Technologies Used

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- TextBlob
- Docker

---

## Project Structure

```text
AI_Assignment/
│
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── ai.py
│   └── utils/
│
├── tests/
├── requirements.txt
├── Dockerfile
├── README.md
└── assignment.db
```

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd AI_Assignment
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
.\venv\Scripts\Activate.ps1
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

## Run Application

```bash
python -m uvicorn app.main:app --reload
```

Open:

```text
http://127.0.0.1:8000/docs
```

---

## Running with Docker

Build image:

```bash
docker build -t ai-assignment .
```

Run container:

```bash
docker run -p 8000:8000 ai-assignment
```

---

## API Documentation

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

---

## Author

Shubhangi Srivastava