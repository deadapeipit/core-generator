from templates.base_template import ITemplateProvider
from models import Topic,Difficulty,Template
from interfaces.ai_expander import ITemplateExpansionService

class SQLTemplateProvider(ITemplateProvider):
    """Provides SQL question templates only"""
    
    def __init__(self, ai_expansion_service: ITemplateExpansionService | None = None):
        self.ai_service = ai_expansion_service
    
    def get_topic(self) -> Topic:
        return Topic.SQL
    
    def get_static_templates(self, difficulty: Difficulty) -> list[Template]:
        templates = {
            Difficulty.EASY: [
                Template(
                    type="concept",
                    template="Which SQL clause is used to filter rows?",
                    params={"answer": "WHERE", "distractors": ["SELECT", "FROM", "ORDER BY"]},
                    explanation="WHERE clause filters rows based on conditions."
                ),
                Template(
                    type="keyword",
                    template="Which keyword removes duplicate rows from results?",
                    params={"answer": "DISTINCT", "distractors": ["UNIQUE", "DIFFERENT", "SINGLE"]},
                    explanation="DISTINCT eliminates duplicate rows from query results."
                ),
            ],
            Difficulty.MEDIUM: [
                Template(
                    type="join",
                    template="Which JOIN returns only matching rows from both tables?",
                    params={"answer": "INNER JOIN", "distractors": ["LEFT JOIN", "RIGHT JOIN", "FULL JOIN"]},
                    explanation="INNER JOIN returns only rows with matches in both tables."
                ),
                Template(
                    type="aggregate",
                    template="Which function returns the {operation} of a column?",
                    params={"operations": [("average", "AVG"), ("total", "SUM"), ("count", "COUNT")]},
                    explanation="{answer}() computes the {operation} of values."
                ),
            ],
            Difficulty.HARD: [
                Template(
                    type="concept",
                    template="What type of subquery returns a single value?",
                    params={"answer": "Scalar subquery", "distractors": ["Table subquery", "Row subquery", "Column subquery"]},
                    explanation="Scalar subqueries return exactly one value."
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