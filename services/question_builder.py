from interfaces.base import IQuestionBuilder,IRandomizer
from models import Topic,Difficulty,Question

class QuestionBuilder(IQuestionBuilder):
    """Builds questions from templates with randomization"""
    
    def __init__(self, topic: Topic, difficulty: Difficulty):
        self.topic = topic
        self.difficulty = difficulty
    
    def build(self, template: dict, randomizer: IRandomizer) -> Question:
        template_type = template.get("type", "")
        
        # Dispatch to appropriate builder method
        builder_method = getattr(self, f"_build_{template_type}", self._build_generic)
        return builder_method(template, randomizer)
    
    def _build_arithmetic(self, template: dict, randomizer: IRandomizer) -> Question:
        a = randomizer.randint(*template["range"])
        b = randomizer.randint(*template["range"])
        op_symbol, op_func = randomizer.choice(template["operations"])
        answer = str(op_func(a, b))
        
        question_text = template["template"].format(a=a, op=op_symbol, b=b)
        choices = self._generate_numeric_distractors(int(answer), randomizer)
        explanation = template["explanation"].format(a=a, op=op_symbol, b=b, answer=answer)
        
        return self._create_question(question_text, choices, answer, explanation, randomizer)
    
    def _build_string(self, template: dict, randomizer: IRandomizer) -> Question:
        s = randomizer.choice(template["strings"])
        n = randomizer.randint(*template["range"])
        answer = s * n
        
        question_text = template["template"].format(s=s, n=n)
        choices = [answer] + [s * i for i in range(1, 5) if s * i != answer][:3]
        explanation = template["explanation"].format(n=n)
        
        return self._create_question(question_text, choices, answer, explanation, randomizer)
    
    def _build_list_index(self, template: dict, randomizer: IRandomizer) -> Question:
        lst = randomizer.sample(range(10, 100), 5)
        idx = randomizer.randint(0, len(lst) - 1)
        answer = str(lst[idx])
        
        question_text = template["template"].format(lst=lst, idx=idx)
        choices = [answer] + [str(x) for x in lst if str(x) != answer][:3]
        explanation = template["explanation"].format(idx=idx, answer=answer)
        
        return self._create_question(question_text, choices, answer, explanation, randomizer)
    
    def _build_type_check(self, template: dict, randomizer: IRandomizer) -> Question:
        value, answer = randomizer.choice(template["values"])
        question_text = template["template"].format(value=value)
        choices = ["int", "float", "str", "list", "bool"]
        explanation = template["explanation"].format(value=value, answer=answer)
        
        return self._create_question(question_text, choices, answer, explanation, randomizer)
    
    def _build_list_slice(self, template: dict, randomizer: IRandomizer) -> Question:
        lst = list(range(randomizer.randint(1, 3), randomizer.randint(8, 12)))
        start = randomizer.randint(0, len(lst) - 3)
        end = randomizer.randint(start + 1, len(lst))
        answer = str(lst[start:end])
        
        question_text = template["template"].format(lst=lst, start=start, end=end)
        choices = [answer, str(lst[start:end+1]), str(lst[start-1:end] if start > 0 else lst[:end]), str(lst[start:end-1])]
        choices = list(set(choices))[:4]
        explanation = template["explanation"].format(start=start, end=end)
        
        return self._create_question(question_text, choices, answer, explanation, randomizer)
    
    def _build_list_comprehension(self, template: dict, randomizer: IRandomizer) -> Question:
        lst = randomizer.sample(range(1, 6), 3)
        n = randomizer.randint(2, 3)
        op_symbol, op_func = randomizer.choice(template["operations"])
        answer = str([op_func(x, n) for x in lst])
        
        question_text = template["template"].format(lst=lst, op=op_symbol, n=n)
        wrong1 = str([op_func(x, n+1) for x in lst])
        wrong2 = str([op_func(x, n-1) for x in lst])
        wrong3 = str(lst)
        choices = [answer, wrong1, wrong2, wrong3]
        explanation = template["explanation"].format(op=op_symbol, n=n)
        
        return self._create_question(question_text, choices, answer, explanation, randomizer)
    
    def _build_lambda(self, template: dict, randomizer: IRandomizer) -> Question:
        arg = randomizer.randint(2, 5)
        n = randomizer.randint(2, 3)
        op_symbol, op_func = randomizer.choice(template["operations"])
        answer = str(op_func(arg, n))
        
        question_text = template["template"].format(op=op_symbol, n=n, arg=arg)
        choices = self._generate_numeric_distractors(int(answer), randomizer)
        explanation = template["explanation"].format(op=op_symbol, n=n, arg=arg)
        
        return self._create_question(question_text, choices, answer, explanation, randomizer)
    
    def _build_nested_list(self, template: dict, randomizer: IRandomizer) -> Question:
        matrix = [[randomizer.randint(1, 9) for _ in range(3)] for _ in range(3)]
        i, j = randomizer.randint(0, 2), randomizer.randint(0, 2)
        answer = str(matrix[i][j])
        
        question_text = template["template"].format(matrix=matrix, i=i, j=j)
        all_vals = [str(v) for row in matrix for v in row]
        choices = [answer] + [v for v in all_vals if v != answer][:3]
        explanation = template["explanation"].format(i=i, j=j)
        
        return self._create_question(question_text, choices, answer, explanation, randomizer)
    
    def _build_slice_len(self, template: dict, randomizer: IRandomizer) -> Question:
        slice_vals = randomizer.sample(range(1, 20), randomizer.randint(3, 6))
        answer = str(len(slice_vals))
        question_text = template["template"].format(slice=f"[]int{{{', '.join(map(str, slice_vals))}}}")
        choices = self._generate_numeric_distractors(int(answer), randomizer, small=True)
        explanation = template["explanation"]
        return self._create_question(question_text, choices, answer, explanation, randomizer)
    
    def _build_variable_decl(self, template: dict, randomizer: IRandomizer) -> Question:
        type_name, answer = randomizer.choice(template["types"])
        question_text = template["template"].format(type=type_name)
        choices = ["0", '""', "false", "nil"]
        explanation = template["explanation"].format(type=type_name, answer=answer)
        return self._create_question(question_text, choices, answer, explanation, randomizer)
    
    def _build_typeof(self, template: dict, randomizer: IRandomizer) -> Question:
        value, answer = randomizer.choice(template["values"])
        question_text = template["template"].format(value=value)
        choices = ['"number"', '"string"', '"boolean"', '"object"', '"undefined"']
        explanation = template["explanation"].format(value=value, answer=answer)
        return self._create_question(question_text, choices, answer, explanation, randomizer)
    
    def _build_generic(self, template: dict, randomizer: IRandomizer) -> Question:
        """Fallback for concept-based questions"""
        answer = template.get("answer", "")
        distractors = template.get("distractors", [])
        question_text = template.get("template", "")
        explanation = template.get("explanation", "")
        
        # Handle operation-based templates
        if "operations" in template:
            op_name, answer = randomizer.choice(template["operations"])
            question_text = template["template"].format(operation=op_name)
            explanation = template["explanation"].format(answer=answer, operation=op_name)
            distractors = [v for _, v in template["operations"] if v != answer][:3]
        
        if "methods" in template:
            action, answer = randomizer.choice(template["methods"])
            question_text = template["template"].format(action=action)
            explanation = template["explanation"].format(answer=answer, action=action)
            distractors = [v for _, v in template["methods"] if v != answer][:3]
        
        choices = [answer] + distractors[:3]
        return self._create_question(question_text, choices, answer, explanation, randomizer)
    
    def _generate_numeric_distractors(self, answer: int, randomizer: IRandomizer, small: bool = False) -> list[str]:
        """Generate plausible wrong numeric answers"""
        if small:
            offsets = [-2, -1, 1, 2]
        else:
            offsets = [-5, -2, -1, 1, 2, 5, 10]
        
        distractors = [str(answer + o) for o in offsets if answer + o > 0]
        distractors = [d for d in distractors if d != str(answer)]
        return [str(answer)] + randomizer.sample(distractors, min(3, len(distractors)))
    
    def _create_question(self, text: str, choices: list[str], answer: str, 
                         explanation: str, randomizer: IRandomizer) -> Question:
        """Create final Question object with shuffled choices"""
        # Ensure we have exactly 4 unique choices
        choices = list(dict.fromkeys(choices))[:4]
        while len(choices) < 4:
            choices.append(f"None of the above ({len(choices)})")
        
        shuffled = randomizer.shuffle(choices)
        
        return Question(
            topic=self.topic,
            difficulty=self.difficulty,
            question=text,
            choices=shuffled,
            answer=answer,
            explanation=explanation
        )