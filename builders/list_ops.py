from builders.base import BaseQuestionBuilder
from models import Template, Topic, Difficulty ,Question
from interfaces.base import IRandomizer

class ListQuestionBuilder(BaseQuestionBuilder):
    """Handles only list/array questions"""
    
    def __init__(self):
        super().__init__(["list_index", "list_slice", "list_comprehension", "nested_list"])
    
    def build(self, template: Template, topic: Topic,
              difficulty: Difficulty, randomizer: IRandomizer) -> Question:
        
        builders = {
            "list_index": self._build_list_index,
            "list_slice": self._build_list_slice,
            "list_comprehension": self._build_list_comprehension,
            "nested_list": self._build_nested_list,
        }
        
        builder_func = builders.get(template.type)
        if not builder_func:
            raise ValueError(f"Unsupported type: {template.type}")
        return builder_func(template, topic, difficulty, randomizer)
    
    def _build_list_index(self, template: Template, topic: Topic,
                          difficulty: Difficulty, randomizer: IRandomizer) -> Question:
        lst = randomizer.sample(range(10, 100), 5)
        idx = randomizer.randint(0, len(lst) - 1)
        answer = str(lst[idx])
        
        question_text = template.template.format(lst=lst, idx=idx)
        choices = [answer] + [str(x) for x in lst if str(x) != answer][:3]
        explanation = template.explanation.format(idx=idx, answer=answer)
        
        return self._create_question(
            question_text, choices, answer, explanation, topic, difficulty, randomizer
        )
    
    def _build_list_slice(self, template: Template, topic: Topic,
                          difficulty: Difficulty, randomizer: IRandomizer) -> Question:
        lst = list(range(randomizer.randint(1, 3), randomizer.randint(8, 12)))
        start = randomizer.randint(0, len(lst) - 3)
        end = randomizer.randint(start + 2, min(start + 5, len(lst)))
        answer = str(lst[start:end])
        
        question_text = template.template.format(lst=lst, start=start, end=end)
        choices = list(set([
            answer,
            str(lst[start:end+1]),
            str(lst[max(0,start-1):end]),
            str(lst[start:end-1])
        ]))[:4]
        explanation = template.explanation.format(start=start, end=end)
        
        return self._create_question(
            question_text, choices, answer, explanation, topic, difficulty, randomizer
        )
    
    def _build_list_comprehension(self, template: Template, topic: Topic,
                                   difficulty: Difficulty, randomizer: IRandomizer) -> Question:
        params = template.params
        lst = randomizer.sample(range(1, 6), 3)
        n = randomizer.randint(2, 3)
        op_symbol, op_func = randomizer.choice(params["operations"])
        result = [op_func(x, n) for x in lst]
        answer = str(result)
        
        question_text = template.template.format(lst=lst, op=op_symbol, n=n)
        choices = [
            answer,
            str([op_func(x, n+1) for x in lst]),
            str([op_func(x, n-1) for x in lst]),
            str(lst)
        ]
        explanation = template.explanation.format(op=op_symbol, n=n)
        
        return self._create_question(
            question_text, choices, answer, explanation, topic, difficulty, randomizer
        )
    
    def _build_nested_list(self, template: Template, topic: Topic,
                           difficulty: Difficulty, randomizer: IRandomizer) -> Question:
        matrix = [[randomizer.randint(1, 9) for _ in range(3)] for _ in range(3)]
        i, j = randomizer.randint(0, 2), randomizer.randint(0, 2)
        answer = str(matrix[i][j])
        
        question_text = template.template.format(matrix=matrix, i=i, j=j)
        all_vals = [str(v) for row in matrix for v in row]
        choices = [answer] + [v for v in all_vals if v != answer][:3]
        explanation = template.explanation.format(i=i, j=j)
        
        return self._create_question(
            question_text, choices, answer, explanation, topic, difficulty, randomizer
        )