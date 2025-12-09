from interfaces.base import IOutputFormatter
from models import Question,GenerateResponse

class JsonOutputFormatter(IOutputFormatter):
    """Formats questions into JSON response"""
    
    def format(self, questions: list[Question]) -> GenerateResponse:
        return GenerateResponse(questions=questions)