# Python FastAPI AI Service

A small AI backend service built with Python and FastAPI.

This project exposes a REST endpoint that receives a user question, sends it to an LLM through Groq, and returns the generated answer.

## Goal

The goal of this project is to learn how to build a basic AI backend service using Python.

This project focuses on practical AI service development, not Python theory.

## Tech Stack

- Python
- FastAPI
- Pydantic
- Uvicorn
- Groq API
- OpenAI-compatible SDK
- Environment variables
- Logging

## Features

- REST API with FastAPI
- `POST /ask` endpoint
- Request and response models with Pydantic
- Input validation
- Groq LLM integration
- API key loaded from environment variables
- Basic error handling
- Logging
- Response time logging
- Provider timeout

## Project Structure

```text
python-fastapi-ai-service/
│
├── app/
│   ├── routes/
│   │   └── ask_routes.py
│   │
│   ├── main.py
│   ├── schemas.py
│   ├── config.py
│   ├── logger.py
│   ├── ask_service.py
│   └── llm_service.py
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Architecture

```text
Client
  ↓
FastAPI Route
  ↓
Ask Service
  ↓
LLM Service
  ↓
Groq API
```

Responsibilities:

```text
main.py          Starts the FastAPI application
ask_routes.py    Handles the /ask HTTP endpoint
schemas.py       Defines request and response models
config.py        Reads environment variables
logger.py        Configures application logging
ask_service.py   Contains application-level logic
llm_service.py   Calls the Groq LLM API
```

## API Endpoints

### Health Check

```http
GET /health
```

Response:

```json
{
  "status": "ok"
}
```

### Config Check

```http
GET /config-check
```

Response:

```json
{
  "app_name": "Python FastAPI AI Service",
  "has_groq_api_key": true,
  "groq_base_url": "https://api.groq.com/openai/v1",
  "groq_model": "openai/gpt-oss-20b"
}
```

The API key value is never returned.

### Ask AI

```http
POST /ask
```

Request:

```json
{
  "question": "Explain what an AI service is"
}
```

Response:

```json
{
  "answer": "An AI service is a backend or cloud-based system that uses artificial intelligence to process input and return useful output."
}
```

## Validation Rules

The `question` field:

- Must be a string
- Must not be empty
- Must not contain only blank spaces
- Must be at most 1000 characters

Invalid request example:

```json
{
  "question": ""
}
```

Example validation response:

```json
{
  "detail": [
    {
      "type": "string_too_short",
      "loc": ["body", "question"],
      "msg": "String should have at least 1 character",
      "input": "",
      "ctx": {
        "min_length": 1
      }
    }
  ]
}
```

## Environment Variables

Create a `.env` file in the project root:

```env
APP_NAME=Python FastAPI AI Service
GROQ_API_KEY=your_groq_api_key
GROQ_BASE_URL=https://api.groq.com/openai/v1
GROQ_MODEL=openai/gpt-oss-20b
```

Never commit `.env` to GitHub.

## Setup

### 1. Clone the project

```bash
git clone <your-repository-url>
cd python-fastapi-ai-service
```

### 2. Create a virtual environment

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create `.env`

Create a `.env` file and add your Groq configuration:

```env
APP_NAME=Python FastAPI AI Service
GROQ_API_KEY=your_groq_api_key
GROQ_BASE_URL=https://api.groq.com/openai/v1
GROQ_MODEL=openai/gpt-oss-20b
```

### 5. Run the application

```bash
uvicorn app.main:app --reload
```

The API will run at:

```text
http://127.0.0.1:8000
```

Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

## Test with curl

### Health check

```bash
curl http://127.0.0.1:8000/health
```

### Ask endpoint

```bash
curl -X POST "http://127.0.0.1:8000/ask" \
  -H "Content-Type: application/json" \
  -d "{\"question\":\"Explain FastAPI in one paragraph\"}"
```

## Error Handling

| Case | HTTP Status | Description |
|---|---:|---|
| Invalid request body | 422 | Pydantic validation error |
| Missing Groq API key | 500 | Server configuration error |
| Groq/provider failure | 502 | AI provider failed to respond |

## Logging

The service logs:

- When `/ask` receives a request
- When the AI answer is generated successfully
- The response time in milliseconds
- Provider failures

Example log:

```text
2026-06-14 21:26:36,373 | INFO | ai-service | Received /ask request
2026-06-14 21:26:37,701 | INFO | ai-service | Successfully generated AI answer in 1328.31 ms
```

Sensitive data such as API keys should never be logged.

## Current Status

Implemented:

- FastAPI application
- `/ask` endpoint
- Pydantic request/response models
- Environment variable configuration
- Groq LLM API integration
- Input validation
- Error handling
- Logging
- Response time logging
- Provider timeout
- Swagger documentation

## Next Possible Improvements

- Add unit tests
- Add Docker support
- Add CORS for frontend integration
- Connect to Angular
- Connect to Spring Boot
- Add conversation memory
- Add streaming responses
- Add RAG with documents