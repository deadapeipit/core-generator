from templates.base_template import ITemplateProvider
from models import Topic,Difficulty,Template
from interfaces.ai_expander import ITemplateExpansionService

class OOPTemplateProvider(ITemplateProvider):
    """Provides OOP question templates only"""
    
    def __init__(self, ai_expansion_service: ITemplateExpansionService | None = None):
        self.ai_service = ai_expansion_service
    
    def get_topic(self) -> Topic:
        return Topic.OOP
    
    def get_static_templates(self, difficulty: Difficulty) -> list[Template]:
        templates = {
            Difficulty.EASY: [
                Template(
                    type="concept",
                    template="What OOP principle allows a class to inherit from another?",
                    params={"answer": "Inheritance", "distractors": ["Encapsulation", "Polymorphism", "Abstraction"]},
                    explanation="Inheritance enables a class to derive from a parent class."
                ),
            ],
            Difficulty.MEDIUM: [
                Template(
                    type="pattern",
                    template="Which design pattern ensures only one instance of a class?",
                    params={"answer": "Singleton", "distractors": ["Factory", "Observer", "Strategy"]},
                    explanation="Singleton restricts instantiation to one object."
                ),
            ],
            Difficulty.HARD: [
                Template(
                    type="solid",
                    template="Which SOLID principle states classes should be open for extension but closed for modification?",
                    params={"answer": "Open/Closed Principle", "distractors": ["Single Responsibility", "Liskov Substitution", "Dependency Inversion"]},
                    explanation="OCP promotes extending behavior without modifying existing code."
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