from pydantic import BaseModel, Field
from typing import Optional, Callable, Any
from enum import Enum
from dataclasses import dataclass
import uuid


class Difficulty(str, Enum):
    EASY = "easy"
    MEDIUM = "medium"
    HARD = "hard"


class Topic(str, Enum):
    PYTHON = "python"
    GOLANG = "golang"
    JAVASCRIPT = "javascript"
    OOP = "oop"
    SQL = "sql"


class Question(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    topic: Topic
    difficulty: Difficulty
    question: str
    choices: list[str]
    answer: str
    explanation: Optional[str] = None


class GenerateRequest(BaseModel):
    topic: Topic
    difficulty: Difficulty
    count: int = Field(default=5, ge=1, le=100)
    seed: Optional[int] = None


class GenerateResponse(BaseModel):
    questions: list[Question]


@dataclass
class Template:
    """Immutable template data structure"""
    type: str
    template: str
    params: dict[str, Any]
    explanation: str