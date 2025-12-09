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