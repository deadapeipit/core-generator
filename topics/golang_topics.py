from templates.base_template import ITemplateProvider
from models import Topic,Difficulty,Template
from interfaces.ai_expander import ITemplateExpansionService

class GolangTemplateProvider(ITemplateProvider):
    """Provides Golang question templates only"""
    
    def __init__(self, ai_expansion_service: ITemplateExpansionService | None = None):
        self.ai_service = ai_expansion_service
    
    def get_topic(self) -> Topic:
        return Topic.GOLANG
    
    def get_static_templates(self, difficulty: Difficulty) -> list[Template]:
        templates = {
            Difficulty.EASY: [
                Template(
                    type="variable_decl",
                    template="What is the zero value of type {type} in Go?",
                    params={
                        "types": [("int", "0"), ("string", '""'), ("bool", "false"), 
                                 ("float64", "0.0"), ("*int", "nil")]
                    },
                    explanation="In Go, {type} has zero value {answer}."
                ),
                Template(
                    type="concept",
                    template="Which keyword is used to declare a constant in Go?",
                    params={"answer": "const", "distractors": ["var", "let", "define"]},
                    explanation="const declares immutable values in Go."
                ),
                Template(
                    type="concept",
                    template="What is the short variable declaration operator in Go?",
                    params={"answer": ":=", "distractors": ["=", "==", "=>"]},
                    explanation=":= declares and initializes a variable with inferred type."
                ),
                Template(
                    type="concept",
                    template="Which function prints output with a newline in Go?",
                    params={"answer": "fmt.Println", "distractors": ["fmt.Print", "fmt.Printf", "fmt.Sprint"]},
                    explanation="fmt.Println prints arguments followed by a newline."
                ),
            ],
            Difficulty.MEDIUM: [
                Template(
                    type="concept",
                    template="What keyword is used to start a goroutine in Go?",
                    params={"answer": "go", "distractors": ["async", "spawn", "thread"]},
                    explanation="The go keyword starts a new goroutine for concurrent execution."
                ),
                Template(
                    type="concept",
                    template="What is used for communication between goroutines?",
                    params={"answer": "channel", "distractors": ["mutex", "pipe", "queue"]},
                    explanation="Channels are typed conduits for sending/receiving values between goroutines."
                ),
                Template(
                    type="concept",
                    template="Which keyword is used to handle multiple channel operations?",
                    params={"answer": "select", "distractors": ["switch", "case", "match"]},
                    explanation="select lets a goroutine wait on multiple channel operations."
                ),
                Template(
                    type="concept",
                    template="What does defer do in Go?",
                    params={
                        "answer": "Delays execution until surrounding function returns",
                        "distractors": ["Runs immediately", "Creates a goroutine", "Handles errors"]
                    },
                    explanation="defer schedules a function call to run after the function completes."
                ),
                Template(
                    type="concept",
                    template="How do you create a slice with length 5 and capacity 10?",
                    params={
                        "answer": "make([]int, 5, 10)",
                        "distractors": ["new([]int, 5, 10)", "[]int{5, 10}", "slice(int, 5, 10)"]
                    },
                    explanation="make([]T, length, capacity) creates a slice with specified dimensions."
                ),
                Template(
                    type="concept",
                    template="What is the result of append([]int{1,2}, 3, 4)?",
                    params={
                        "answer": "[1 2 3 4]",
                        "distractors": ["[1 2 [3 4]]", "[3 4 1 2]", "error"]
                    },
                    explanation="append adds elements to the end of a slice."
                ),
            ],
            Difficulty.HARD: [
                Template(
                    type="concept",
                    template="What happens when you send on a nil channel?",
                    params={
                        "answer": "Blocks forever",
                        "distractors": ["Panics", "Returns zero value", "Returns error"]
                    },
                    explanation="Sending on nil channel blocks forever; receiving also blocks forever."
                ),
                Template(
                    type="concept",
                    template="What is the purpose of context.Context in Go?",
                    params={
                        "answer": "Carry deadlines, cancellation signals, and request-scoped values",
                        "distractors": ["Memory management", "Error handling", "Type conversion"]
                    },
                    explanation="Context provides cancellation, deadlines, and values across API boundaries."
                ),
                Template(
                    type="concept",
                    template="What does the blank identifier _ do in Go?",
                    params={
                        "answer": "Discards a value",
                        "distractors": ["Creates nil", "Declares private variable", "Imports package"]
                    },
                    explanation="The blank identifier discards values when you don't need them."
                ),
                Template(
                    type="concept",
                    template="Which interface is implemented by all types in Go?",
                    params={
                        "answer": "interface{} (empty interface)",
                        "distractors": ["Object", "Any", "Base"]
                    },
                    explanation="The empty interface has no methods, so all types implement it."
                ),
                Template(
                    type="concept",
                    template="What is a race condition best detected with in Go?",
                    params={
                        "answer": "go run -race",
                        "distractors": ["go test", "go vet", "go fmt"]
                    },
                    explanation="The -race flag enables the built-in race detector."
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