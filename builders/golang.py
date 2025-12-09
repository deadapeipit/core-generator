from builders.base import BaseQuestionBuilder
from models import Template, Topic, Difficulty ,Question
from interfaces.base import IRandomizer

class GolangQuestionBuilder(BaseQuestionBuilder):
    """Handles Golang-specific question types"""
    
    def __init__(self):
        super().__init__(["slice_len", "slice_cap", "slice_append"])
    
    def build(self, template: Template, topic: Topic,
              difficulty: Difficulty, randomizer: IRandomizer) -> Question:
        
        if template.type == "slice_len":
            return self._build_slice_len(template, topic, difficulty, randomizer)
        elif template.type == "slice_cap":
            return self._build_slice_cap(template, topic, difficulty, randomizer)
        elif template.type == "slice_append":
            return self._build_slice_append(template, topic, difficulty, randomizer)
        raise ValueError(f"Unsupported type: {template.type}")
    
    def _build_slice_len(self, template: Template, topic: Topic,
                         difficulty: Difficulty, randomizer: IRandomizer) -> Question:
        # Generate random slice elements
        count = randomizer.randint(3, 7)
        elements = randomizer.sample(range(1, 20), count)
        elements_str = ", ".join(map(str, elements))
        answer = str(len(elements))
        
        question_text = template.template.format(elements=elements_str)
        choices = self._numeric_distractors(int(answer), randomizer)
        explanation = template.explanation
        
        return self._create_question(
            question_text, choices, answer, explanation, topic, difficulty, randomizer
        )
    
    def _build_slice_cap(self, template: Template, topic: Topic,
                         difficulty: Difficulty, randomizer: IRandomizer) -> Question:
        length = randomizer.randint(3, 7)
        capacity = randomizer.randint(length + 2, length + 10)
        answer = str(capacity)
        
        question_text = template.template.format(len=length, cap=capacity)
        choices = self._numeric_distractors(int(answer), randomizer)
        explanation = template.explanation
        
        return self._create_question(
            question_text, choices, answer, explanation, topic, difficulty, randomizer
        )
    
    def _build_slice_append(self, template: Template, topic: Topic,
                            difficulty: Difficulty, randomizer: IRandomizer) -> Question:
        elements = randomizer.sample(range(1, 10), randomizer.randint(2, 4))
        new_val = randomizer.randint(10, 20)
        answer = str(len(elements) + 1)
        
        elements_str = ", ".join(map(str, elements))
        question_text = template.template.format(slice=f"[]int{{{elements_str}}}", val=new_val)
        choices = self._numeric_distractors(int(answer), randomizer)
        explanation = template.explanation
        
        return self._create_question(
            question_text, choices, answer, explanation, topic, difficulty, randomizer
        )