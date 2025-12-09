from interfaces.base import IQuestionBuilder,IRandomizer
from models import Topic, Difficulty,Question

class BaseQuestionBuilder(IQuestionBuilder):
    """Base builder with shared utilities - extend for new types"""
    
    def __init__(self, supported_types: list[str]):
        self._supported_types = supported_types
    
    def can_build(self, template_type: str) -> bool:
        return template_type in self._supported_types
    
    def _create_question(
        self, 
        text: str, 
        choices: list[str], 
        answer: str,
        explanation: str, 
        topic: Topic, 
        difficulty: Difficulty,
        randomizer: IRandomizer
    ) -> Question:
        """Shared question creation logic"""
        unique_choices = list(dict.fromkeys(choices))[:4]
        while len(unique_choices) < 4:
            unique_choices.append(f"None of these")
        
        return Question(
            topic=topic,
            difficulty=difficulty,
            question=text,
            choices=randomizer.shuffle(unique_choices),
            answer=answer,
            explanation=explanation
        )
    
    def _numeric_distractors(self, answer: int, randomizer: IRandomizer) -> list[str]:
        """Generate plausible wrong numeric answers"""
        offsets = [-5, -2, -1, 1, 2, 5]
        distractors = [str(answer + o) for o in offsets if answer + o > 0]
        return [str(answer)] + randomizer.sample(distractors, 3)