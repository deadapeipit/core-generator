from templates.base_template import ITemplateProvider
from models import Topic,Difficulty,Template
from interfaces.ai_expander import ITemplateExpansionService

class JavaScriptTemplateProvider(ITemplateProvider):
    """Provides JavaScript question templates only"""
    
    def __init__(self, ai_expansion_service: ITemplateExpansionService | None = None):
        self.ai_service = ai_expansion_service
    
    def get_topic(self) -> Topic:
        return Topic.JAVASCRIPT
    
    def get_static_templates(self, difficulty: Difficulty) -> list[Template]:
        templates = {
            Difficulty.EASY: [
                Template(
                    type="typeof",
                    template="What is typeof {value} in JavaScript?",
                    params={
                        "values": [("42", '"number"'), ('"hello"', '"string"'), 
                                  ("true", '"boolean"'), ("[]", '"object"'),
                                  ("null", '"object"'), ("undefined", '"undefined"'),
                                  ("function(){}", '"function"')],
                        "choices": ['"number"', '"string"', '"boolean"', '"object"', '"undefined"', '"function"']
                    },
                    explanation="typeof {value} returns {answer} in JavaScript."
                ),
                Template(
                    type="concept",
                    template="Which keyword declares a block-scoped variable?",
                    params={"answer": "let", "distractors": ["var", "const", "def"]},
                    explanation="let declares block-scoped variables that can be reassigned."
                ),
                Template(
                    type="concept",
                    template="Which keyword declares a constant that cannot be reassigned?",
                    params={"answer": "const", "distractors": ["let", "var", "final"]},
                    explanation="const declares block-scoped variables that cannot be reassigned."
                ),
                Template(
                    type="concept",
                    template="What does console.log() do?",
                    params={
                        "answer": "Outputs to the console",
                        "distractors": ["Returns a value", "Creates a variable", "Throws an error"]
                    },
                    explanation="console.log() prints values to the browser/Node.js console."
                ),
                Template(
                    type="arithmetic",
                    template="What is the result of {a} {op} {b} in JavaScript?",
                    params={
                        "operations": [("+", lambda a, b: a + b), 
                                      ("*", lambda a, b: a * b),
                                      ("-", lambda a, b: a - b)],
                        "range": (1, 10)
                    },
                    explanation="{a} {op} {b} equals {answer}."
                ),
            ],
            Difficulty.MEDIUM: [
                Template(
                    type="concept",
                    template="What is the result of '5' == 5 in JavaScript?",
                    params={
                        "answer": "true",
                        "distractors": ["false", "undefined", "TypeError"]
                    },
                    explanation="== performs type coercion, so '5' equals 5."
                ),
                Template(
                    type="concept",
                    template="What is the result of '5' === 5 in JavaScript?",
                    params={
                        "answer": "false",
                        "distractors": ["true", "undefined", "TypeError"]
                    },
                    explanation="=== checks type and value without coercion."
                ),
                Template(
                    type="concept",
                    template="Which array method adds elements to the end?",
                    params={"answer": "push()", "distractors": ["pop()", "shift()", "unshift()"]},
                    explanation="push() adds one or more elements to the end of an array."
                ),
                Template(
                    type="concept",
                    template="Which array method removes the last element?",
                    params={"answer": "pop()", "distractors": ["push()", "shift()", "splice()"]},
                    explanation="pop() removes and returns the last element."
                ),
                Template(
                    type="concept",
                    template="What does Array.map() return?",
                    params={
                        "answer": "A new array with transformed elements",
                        "distractors": ["The original array", "undefined", "A single value"]
                    },
                    explanation="map() creates a new array by calling a function on every element."
                ),
                Template(
                    type="concept",
                    template="What is the purpose of async/await?",
                    params={
                        "answer": "Handle promises with synchronous-style code",
                        "distractors": ["Create threads", "Handle errors", "Define classes"]
                    },
                    explanation="async/await makes asynchronous code easier to read and write."
                ),
                Template(
                    type="list_comprehension",
                    template="What is [{lst}].map(x => x{op}{n})?",
                    params={
                        "operations": [("*", lambda x, n: x * n), 
                                      ("+", lambda x, n: x + n)]
                    },
                    explanation="map() applies the function to each element, returning [{answer}]."
                ),
            ],
            Difficulty.HARD: [
                Template(
                    type="closure",
                    template="What concept allows inner functions to access outer scope variables?",
                    params={
                        "answer": "Closure",
                        "distractors": ["Hoisting", "Prototype", "Binding"]
                    },
                    explanation="Closures capture variables from their lexical scope."
                ),
                Template(
                    type="concept",
                    template="What is the event loop responsible for?",
                    params={
                        "answer": "Managing asynchronous callbacks",
                        "distractors": ["Memory allocation", "Type checking", "Garbage collection"]
                    },
                    explanation="The event loop handles async operations by queuing callbacks."
                ),
                Template(
                    type="concept",
                    template="What does 'this' refer to in an arrow function?",
                    params={
                        "answer": "The enclosing lexical scope's this",
                        "distractors": ["The function itself", "The global object", "undefined"]
                    },
                    explanation="Arrow functions inherit 'this' from their surrounding scope."
                ),
                Template(
                    type="concept",
                    template="What is the prototype chain used for?",
                    params={
                        "answer": "Inheritance and property lookup",
                        "distractors": ["Memory management", "Event handling", "Error handling"]
                    },
                    explanation="JavaScript uses prototype chain for inheritance and property resolution."
                ),
                Template(
                    type="concept",
                    template="What does Object.freeze() do?",
                    params={
                        "answer": "Makes object immutable (shallow)",
                        "distractors": ["Deletes object", "Copies object", "Seals object prototype"]
                    },
                    explanation="freeze() prevents adding, removing, or modifying properties."
                ),
                Template(
                    type="concept",
                    template="What is the difference between null and undefined?",
                    params={
                        "answer": "null is intentional absence, undefined is uninitialized",
                        "distractors": ["They are identical", "null is falsy, undefined is not", "undefined is an object"]
                    },
                    explanation="null is assigned explicitly; undefined means no value assigned."
                ),
                Template(
                    type="concept",
                    template="What does the spread operator (...) do with arrays?",
                    params={
                        "answer": "Expands array into individual elements",
                        "distractors": ["Merges arrays destructively", "Creates a reference", "Flattens nested arrays"]
                    },
                    explanation="Spread expands iterables into individual elements."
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