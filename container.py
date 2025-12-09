from interfaces.base import ITemplateProvider, IBuilderRegistry, IOutputFormatter, IQuestionBuilder, IRandomizer
from models import Topic, Optional
from builders.registry import BuilderRegistry
from builders.aritmethic import ArithmeticQuestionBuilder
from builders.string_ops import StringQuestionBuilder
from builders.list_ops import ListQuestionBuilder
from builders.concept import ConceptQuestionBuilder
from builders.golang import GolangQuestionBuilder
from services.formatter import JsonOutputFormatter
from services.randomizer import SeededRandomizer
from topics.python_topics import PythonTemplateProvider
from topics.sql_topics import SQLTemplateProvider
from topics.oop_topics import OOPTemplateProvider
from topics.javascript_topics import JavaScriptTemplateProvider
from topics.golang_topics import GolangTemplateProvider

class Container:
    """
    DI Container - Manages all dependencies.
    High-level modules depend on abstractions injected here.
    """
    
    def __init__(self):
        self._template_providers: dict[Topic, ITemplateProvider] = {}
        self._builder_registry: IBuilderRegistry = BuilderRegistry()
        self._formatter: IOutputFormatter = JsonOutputFormatter()
        
        self._setup_defaults()
    
    def _setup_defaults(self):
        """Configure default implementations"""
        # Register builders (OCP: add new builders here)
        self._builder_registry.register(ArithmeticQuestionBuilder())
        self._builder_registry.register(StringQuestionBuilder())
        self._builder_registry.register(ListQuestionBuilder())
        self._builder_registry.register(ConceptQuestionBuilder())
        self._builder_registry.register(GolangQuestionBuilder())
        
        # Register template providers (OCP: add new topics here)
        self.register_provider(PythonTemplateProvider())
        self.register_provider(SQLTemplateProvider())
        self.register_provider(OOPTemplateProvider())
        self.register_provider(JavaScriptTemplateProvider())
        self.register_provider(GolangTemplateProvider())
    
    def register_provider(self, provider: ITemplateProvider) -> None:
        """Register a template provider"""
        self._template_providers[provider.get_topic()] = provider
    
    def register_builder(self, builder: IQuestionBuilder) -> None:
        """Register a question builder"""
        self._builder_registry.register(builder)
    
    def get_provider(self, topic: Topic) -> ITemplateProvider:
        provider = self._template_providers.get(topic)
        if not provider:
            raise ValueError(f"No provider for topic: {topic}")
        return provider
    
    def get_builder_registry(self) -> IBuilderRegistry:
        return self._builder_registry
    
    def get_formatter(self) -> IOutputFormatter:
        return self._formatter
    
    def create_randomizer(self, seed: Optional[int] = None) -> IRandomizer:
        return SeededRandomizer(seed)