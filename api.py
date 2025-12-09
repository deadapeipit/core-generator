from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from container import Container
from generator import QuestionGenerator
from models import GenerateRequest,GenerateResponse,Topic

# Initialize container and generator
container = Container()
generator = QuestionGenerator(container)

app = FastAPI(
    title="Core AI Question Generator",
    description="SOLID Architecture MCQ Generator",
    version="2.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/generate", response_model=GenerateResponse)
async def generate_questions(request: GenerateRequest):
    try:
        return generator.generate(request)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/topics")
async def list_topics():
    return {"topics": [t.value for t in Topic]}


@app.get("/health")
async def health():
    return {"status": "healthy", "version": "2.0.0", "architecture": "SOLID"}