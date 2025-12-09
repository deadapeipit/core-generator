from interfaces.base import IRandomizer
from models import Difficulty,Template,Topic,Question
from builders.base import BaseQuestionBuilder

class ArithmeticQuestionBuilder(BaseQuestionBuilder):
    """Handles only arithmetic questions - single responsibility"""
    
    def __init__(self):
        super().__init__(["arithmetic", "lambda"])
    
    def build(self, template: Template, topic: Topic,
              difficulty: Difficulty, randomizer: IRandomizer) -> Question:
        
        if template.type == "arithmetic":
            return self._build_arithmetic(template, topic, difficulty, randomizer)
        elif template.type == "lambda":
            return self._build_lambda(template, topic, difficulty, randomizer)
        raise ValueError(f"Unsupported type: {template.type}")
    
    def _build_arithmetic(self, template: Template, topic: Topic,
                          difficulty: Difficulty, randomizer: IRandomizer) -> Question:
        params = template.params
        a = randomizer.randint(*params["range"])
        b = randomizer.randint(*params["range"])
        op_symbol, op_func = randomizer.choice(params["operations"])
        answer = str(op_func(a, b))
        
        question_text = template.template.format(a=a, op=op_symbol, b=b)
        choices = self._numeric_distractors(int(answer), randomizer)
        explanation = template.explanation.format(a=a, op=op_symbol, b=b, answer=answer)
        
        return self._create_question(
            question_text, choices, answer, explanation, topic, difficulty, randomizer
        )
    
    def _build_lambda(self, template: Template, topic: Topic,
                      difficulty: Difficulty, randomizer: IRandomizer) -> Question:
        params = template.params
        arg = randomizer.randint(2, 5)
        n = randomizer.randint(2, 3)
        op_symbol, op_func = randomizer.choice(params["operations"])
        answer = str(op_func(arg, n))
        
        question_text = template.template.format(op=op_symbol, n=n, arg=arg)
        choices = self._numeric_distractors(int(answer), randomizer)
        explanation = template.explanation.format(op=op_symbol, n=n, arg=arg)
        
        return self._create_question(
            question_text, choices, answer, explanation, topic, difficulty, randomizer
        )