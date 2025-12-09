from builders.base import BaseQuestionBuilder
from models import Template, Topic, Difficulty ,Question
from interfaces.base import IRandomizer

class StringQuestionBuilder(BaseQuestionBuilder):
    """Handles only string questions"""
    
    def __init__(self):
        super().__init__(["string", "typeof"])
    
    def build(self, template: Template, topic: Topic,
              difficulty: Difficulty, randomizer: IRandomizer) -> Question:
        
        if template.type == "string":
            return self._build_string(template, topic, difficulty, randomizer)
        elif template.type == "typeof":
            return self._build_typeof(template, topic, difficulty, randomizer)
        raise ValueError(f"Unsupported type: {template.type}")
    
    def _build_string(self, template: Template, topic: Topic,
                      difficulty: Difficulty, randomizer: IRandomizer) -> Question:
        params = template.params
        s = randomizer.choice(params["strings"])
        n = randomizer.randint(*params["range"])
        answer = s * n
        
        question_text = template.template.format(s=s, n=n)
        choices = [answer] + [s * i for i in range(1, 5) if s * i != answer][:3]
        explanation = template.explanation.format(n=n)
        
        return self._create_question(
            question_text, choices, answer, explanation, topic, difficulty, randomizer
        )
    
    def _build_typeof(self, template: Template, topic: Topic,
                      difficulty: Difficulty, randomizer: IRandomizer) -> Question:
        params = template.params
        value, answer = randomizer.choice(params["values"])
        
        question_text = template.template.format(value=value)
        choices = params.get("choices", ['"number"', '"string"', '"boolean"', '"object"'])
        explanation = template.explanation.format(value=value, answer=answer)
        
        return self._create_question(
            question_text, choices, answer, explanation, topic, difficulty, randomizer
        )