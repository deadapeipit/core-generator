from abc import ABC, abstractmethod
from models import Difficulty,Topic,Question,GenerateRequest,GenerateResponse,Any,Template


class IRandomizer(ABC):
    """Interface for randomization - only random operations"""
    
    @abstractmethod
    def shuffle(self, items: list) -> list:
        pass
    
    @abstractmethod
    def choice(self, items: list) -> Any:
        pass
    
    @abstractmethod
    def randint(self, a: int, b: int) -> int:
        pass
    
    @abstractmethod
    def sample(self, items: list, k: int) -> list:
        pass


class ITemplateProvider(ABC):
    """Interface for template providers - only template access"""
    
    @abstractmethod
    def get_templates(self, difficulty: Difficulty) -> list[Template]:
        pass
    
    @abstractmethod
    def get_topic(self) -> Topic:
        pass


class IQuestionBuilder(ABC):
    """Interface for question builders - only question construction"""
    
    @abstractmethod
    def can_build(self, template_type: str) -> bool:
        pass
    
    @abstractmethod
    def build(self, template: Template, topic: Topic, 
              difficulty: Difficulty, randomizer: IRandomizer) -> Question:
        pass


class IBuilderRegistry(ABC):
    """Interface for builder registration - only registry operations"""
    
    @abstractmethod
    def register(self, builder: IQuestionBuilder) -> None:
        pass
    
    @abstractmethod
    def get_builder(self, template_type: str) -> IQuestionBuilder:
        pass


class IOutputFormatter(ABC):
    """Interface for output formatting - only formatting"""
    
    @abstractmethod
    def format(self, questions: list[Question]) -> GenerateResponse:
        pass


class IQuestionGenerator(ABC):
    """Interface for the generator - only generation orchestration"""
    
    @abstractmethod
    def generate(self, request: GenerateRequest) -> GenerateResponse:
        pass