# Core AI Question Generator - Setup Guide

## Table of Contents
1. [Prerequisites](#prerequisites)
2. [Project Structure](#project-structure)
3. [Installation](#installation)
4. [Configuration](#configuration)
5. [Running the Application](#running-the-application)
6. [API Reference](#api-reference)
7. [Testing](#testing)
8. [Docker Deployment](#docker-deployment)
9. [Go Backend Integration](#go-backend-integration)
10. [Troubleshooting](#troubleshooting)

---

## Prerequisites

| Requirement | Version |
|-------------|---------|
| Python | 3.10+ |
| pip | 21.0+ |
| Git | 2.30+ |
| Docker (optional) | 20.10+ |

---

## Project Structure

```
core_generator/
├── interfaces/
│   ├── ai_expander.py       # AI Expander interface
│   └── base.py              # Abstract interfaces (protocols)
├── templates/
│   └── base_template.py     # Base template provider
├── topics/
│   ├── python_topic.py      # Python questions
│   ├── golang_topic.py      # Golang questions
│   ├── javascript_topic.py  # JavaScript questions
│   ├── sql_topic.py         # SQL questions
│   └── oop_topic.py         # OOP questions
├── builders/
│   ├── aritmethic.py        # Aritmethic question builder
│   ├── base.py              # Base builder
│   ├── concept.py           # Concept question builder
│   ├── golang.py            # Golang question builder
│   ├── list_ops.py          # List/Array question builder 
│   ├── registry.py          # Registry question builder
│   └── string_ops.py        # String question builder
├── services/
│   ├── ai_template.py       # A Template expander
│   ├── randomizer.py        # Seeded randomizer
│   ├── formatter.py         # Output formatter
│   └── question_builder.py  # Question builder
├── .env                     # Environment Variables
├── config.py                # Load Config
├── container.py             # DI Container
├── models.py                # Pydantic data models
├── generator.py             # Main orchestrator
├── api.py                   # FastAPI endpoints
├── main.py                  # Entry point
├── requirements.txt         # Dependencies
├── Dockerfile               # Container config
├── docker-compose.yml       # Docker compose
└── tests/
    ├── test_generator.py
    └── test_api.py
```

---

## Installation

### Step 1: Clone the Repository

```bash
git clone https://github.com/your-org/core-question-generator.git
cd core-question-generator
```

### Step 2: Create Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate (Linux/macOS)
source venv/bin/activate

# Activate (Windows)
.\venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### requirements.txt

```
fastapi==0.109.0
uvicorn[standard]==0.27.0
pydantic==2.5.3
python-dotenv==1.0.0
anthropic>=0.30.0
pytest==7.4.4
httpx==0.26.0
```

---

## Configuration

### Environment Variables

Create a `.env` file in the project root:

```env
# Server Configuration
HOST=0.0.0.0
PORT=8000
DEBUG=false

# Generator Settings
DEFAULT_QUESTION_COUNT=5
MAX_QUESTION_COUNT=100
DEFAULT_SEED=null

# Logging
LOG_LEVEL=INFO
```

### Loading Configuration

```python
# config.py
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    host: str = "0.0.0.0"
    port: int = 8000
    debug: bool = False
    default_question_count: int = 5
    max_question_count: int = 100
    log_level: str = "INFO"

    class Config:
        env_file = ".env"

settings = Settings()
```

---

## Running the Application

### Development Mode

```bash
# With auto-reload
uvicorn api:app --reload --host 0.0.0.0 --port 8000

# Or using main.py
python main.py
```

### Production Mode

```bash
# With multiple workers
uvicorn api:app --host 0.0.0.0 --port 8000 --workers 4

# With Gunicorn (recommended)
gunicorn api:app -w 4 -k uvicorn.workers.UvicornWorker -b 0.0.0.0:8000
```

### Verify Installation

```bash
# Health check
curl http://localhost:8000/health

# Expected response
{"status": "healthy", "service": "question-generator"}
```

---

## API Reference

### Base URL
```
http://localhost:8000
```

### Endpoints

#### POST /generate
Generate multiple-choice questions.

**Request:**
```bash
curl -X POST http://localhost:8000/generate \
  -H "Content-Type: application/json" \
  -d '{
    "topic": "python",
    "difficulty": "easy",
    "count": 5,
    "seed": 42
  }'
```

**Parameters:**
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| topic | string | Yes | python, golang, javascript, sql, oop |
| difficulty | string | Yes | easy, medium, hard |
| count | integer | No | Number of questions (1-100, default: 5) |
| seed | integer | No | Random seed for reproducibility |

**Response:**
```json
{
  "questions": [
    {
      "id": "550e8400-e29b-41d4-a716-446655440000",
      "topic": "python",
      "difficulty": "easy",
      "question": "What is the output of: print(2 * 3)?",
      "choices": ["5", "6", "9", "23"],
      "answer": "6",
      "explanation": "2 * 3 performs multiplication."
    }
  ]
}
```

#### GET /topics
List available topics.

```bash
curl http://localhost:8000/topics
```

#### GET /health
Health check endpoint.

```bash
curl http://localhost:8000/health
```

### Interactive Documentation

- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

---

## Testing

### Run All Tests

```bash
pytest tests/ -v
```

### Run with Coverage

```bash
pytest tests/ --cov=. --cov-report=html
```

### Sample Test File

```python
# tests/test_generator.py
import pytest
from models import GenerateRequest, Topic, Difficulty
from generator import QuestionGeneratorService

class TestQuestionGenerator:
    def setup_method(self):
        self.service = QuestionGeneratorService()

    def test_generate_python_easy(self):
        request = GenerateRequest(
            topic=Topic.PYTHON,
            difficulty=Difficulty.EASY,
            count=5,
            seed=42
        )
        response = self.service.generate(request)
        assert len(response.questions) == 5

    def test_deterministic_with_seed(self):
        request = GenerateRequest(
            topic=Topic.PYTHON,
            difficulty=Difficulty.EASY,
            count=3,
            seed=123
        )
        r1 = self.service.generate(request)
        r2 = self.service.generate(request)
        assert r1.questions[0].question == r2.questions[0].question
```

---

## Docker Deployment

### Dockerfile

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "api:app", "--host", "0.0.0.0", "--port", "8000"]
```

### docker-compose.yml

```yaml
version: '3.8'

services:
  question-generator:
    build: .
    ports:
      - "8000:8000"
    environment:
      - DEBUG=false
      - LOG_LEVEL=INFO
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
      interval: 30s
      timeout: 10s
      retries: 3
```

### Build and Run

```bash
# Build image
docker build -t question-generator:latest .

# Run container
docker run -d -p 8000:8000 --name qgen question-generator:latest

# Using docker-compose
docker-compose up -d
```

---

## Go Backend Integration

### Sample Go Client

```go
package main

import (
    "bytes"
    "encoding/json"
    "net/http"
)

type GenerateRequest struct {
    Topic      string `json:"topic"`
    Difficulty string `json:"difficulty"`
    Count      int    `json:"count"`
    Seed       *int   `json:"seed,omitempty"`
}

type Question struct {
    ID          string   `json:"id"`
    Topic       string   `json:"topic"`
    Difficulty  string   `json:"difficulty"`
    Question    string   `json:"question"`
    Choices     []string `json:"choices"`
    Answer      string   `json:"answer"`
    Explanation string   `json:"explanation,omitempty"`
}

type GenerateResponse struct {
    Questions []Question `json:"questions"`
}

func GenerateQuestions(req GenerateRequest) (*GenerateResponse, error) {
    body, _ := json.Marshal(req)
    
    resp, err := http.Post(
        "http://localhost:8000/generate",
        "application/json",
        bytes.NewBuffer(body),
    )
    if err != nil {
        return nil, err
    }
    defer resp.Body.Close()

    var result GenerateResponse
    json.NewDecoder(resp.Body).Decode(&result)
    return &result, nil
}
```

---

## Troubleshooting

### Common Issues

| Issue | Solution |
|-------|----------|
| `ModuleNotFoundError` | Activate virtual environment, reinstall dependencies |
| Port 8000 in use | Change port: `--port 8001` or kill existing process |
| Import errors | Ensure you're in the project root directory |
| Docker build fails | Check Python version in Dockerfile matches local |

### Debug Mode

```bash
# Enable debug logging
LOG_LEVEL=DEBUG uvicorn api:app --reload
```

### Check Logs

```bash
# Docker logs
docker logs question-generator -f

# System logs
journalctl -u question-generator -f
```

---

## Support

- **Issues:** https://github.com/your-org/core-question-generator/issues
- **Documentation:** https://docs.your-org.com/question-generator
- **Email:** support@your-org.com
