from builders.base import BaseQuestionBuilder
from models import Template, Topic, Difficulty ,Question
from interfaces.base import IRandomizer

class ConceptQuestionBuilder(BaseQuestionBuilder):
    """Handles concept-based multiple choice questions"""
    
    def __init__(self):
        super().__init__([
            "concept", "type_check", "keyword", "join", "aggregate",
            "pattern", "solid", "variable_decl", "slice_len", "closure"
        ])
    
    def build(self, template: Template, topic: Topic,
              difficulty: Difficulty, randomizer: IRandomizer) -> Question:
        params = template.params
        
        # Handle templates with selectable options
        if "values" in params:
            value, answer = randomizer.choice(params["values"])
            question_text = template.template.format(value=value)
            explanation = template.explanation.format(value=value, answer=answer)
            choices = params.get("choices", [answer] + params.get("distractors", []))
        elif "operations" in params:
            op_name, answer = randomizer.choice(params["operations"])
            question_text = template.template.format(operation=op_name)
            explanation = template.explanation.format(answer=answer, operation=op_name)
            choices = [v for _, v in params["operations"]]
        elif "types" in params:
            type_name, answer = randomizer.choice(params["types"])
            question_text = template.template.format(type=type_name)
            explanation = template.explanation.format(type=type_name, answer=answer)
            choices = ["0", '""', "false", "nil"]
        else:
            # Static question
            answer = params.get("answer", "")
            question_text = template.template
            explanation = template.explanation
            choices = [answer] + params.get("distractors", [])[:3]
        
        return self._create_question(
            question_text, choices, answer, explanation, topic, difficulty, randomizer
        )