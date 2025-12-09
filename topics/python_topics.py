from templates.base_template import ITemplateProvider
from models import Topic,Difficulty,Template
from interfaces.ai_expander import ITemplateExpansionService

class PythonTemplateProvider(ITemplateProvider):
    """Provides Python question templates only"""
    
    def __init__(self, ai_expansion_service: ITemplateExpansionService | None = None):
        self.ai_service = ai_expansion_service
    
    def get_topic(self) -> Topic:
        return Topic.PYTHON
    
    def get_static_templates(self, difficulty: Difficulty) -> list[Template]:
        templates = {
            Difficulty.EASY: [
                Template(
                    type="arithmetic",
                    template="What is the output of: print({a} {op} {b})?",
                    params={
                        "operations": [("+", lambda a, b: a + b), 
                                      ("*", lambda a, b: a * b),
                                      ("-", lambda a, b: a - b)],
                        "range": (1, 10)
                    },
                    explanation="{a} {op} {b} equals {answer} in Python."
                ),
                Template(
                    type="string",
                    template="What is the output of: print('{s}' * {n})?",
                    params={"strings": ["ab", "xy", "hi"], "range": (2, 4)},
                    explanation="String multiplication repeats the string {n} times."
                ),
                Template(
                    type="list_index",
                    template="Given lst = {lst}, what is lst[{idx}]?",
                    params={},
                    explanation="List indexing starts at 0, so index {idx} returns {answer}."
                ),
                Template(
                    type="type_check",
                    template="What is the type of {value} in Python?",
                    params={
                        "values": [("42", "int"), ("3.14", "float"), 
                                  ("'hello'", "str"), ("[1,2]", "list")],
                        "choices": ["int", "float", "str", "list", "bool"]
                    },
                    explanation="{value} is of type {answer} in Python."
                ),
            ],
            Difficulty.MEDIUM: [
                Template(
                    type="list_slice",
                    template="Given lst = {lst}, what is lst[{start}:{end}]?",
                    params={},
                    explanation="Slicing from index {start} to {end} (exclusive)."
                ),
                Template(
                    type="list_comprehension",
                    template="What is the output of: [x{op}{n} for x in {lst}]?",
                    params={
                        "operations": [("*", lambda x, n: x * n), 
                                      ("+", lambda x, n: x + n)]
                    },
                    explanation="List comprehension applies {op}{n} to each element."
                ),
            ],
            Difficulty.HARD: [
                Template(
                    type="lambda",
                    template="What is (lambda x: x{op}{n})({arg})?",
                    params={
                        "operations": [("**", lambda x, n: x ** n), 
                                      ("*", lambda x, n: x * n)]
                    },
                    explanation="Lambda creates anonymous function, applies {op}{n} to {arg}."
                ),
                Template(
                    type="nested_list",
                    template="Given m = {matrix}, what is m[{i}][{j}]?",
                    params={},
                    explanation="Nested indexing: first index {i} gets row, then {j} gets element."
                ),
            ],
        }
        return templates.get(difficulty, [])
    
    def get_templates(self, difficulty: Difficulty) -> list[Template]:
        templates = self.get_static_templates(difficulty)

        if self.ai_service:
            ai_templates = self.ai_service.expand(
                topic=Topic.SQL,
                difficulty=difficulty,
                existing=templates,
                count=2
            )
            templates.extend(ai_templates)

        return templates