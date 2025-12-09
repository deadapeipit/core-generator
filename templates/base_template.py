from abc import abstractmethod
from interfaces.base import ITemplateProvider
from models import Difficulty, Topic

class BaseTemplateProvider(ITemplateProvider):
    """Base class for topic templates - extend for new topics"""
    
    def __init__(self):
        self._templates: dict[Difficulty, list[dict]] = {
            Difficulty.EASY: [],
            Difficulty.MEDIUM: [],
            Difficulty.HARD: []
        }
        self._load_templates()
    
    @abstractmethod
    def _load_templates(self):
        """Override to load topic-specific templates"""
        pass
    
    def get_template(self, difficulty: Difficulty) -> dict:
        templates = self._templates.get(difficulty, [])
        if not templates:
            raise ValueError(f"No templates for difficulty: {difficulty}")
        return templates
    
    @abstractmethod
    def get_topic(self) -> Topic:
        pass