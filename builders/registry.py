from interfaces.base import IBuilderRegistry,IQuestionBuilder

class BuilderRegistry(IBuilderRegistry):
    """
    Registry for question builders.
    New builders can be registered without modifying existing code (OCP).
    Depends on IQuestionBuilder abstraction (DIP).
    """
    
    def __init__(self):
        self._builders: list[IQuestionBuilder] = []
    
    def register(self, builder: IQuestionBuilder) -> None:
        """Register a new builder - extends capability without modification"""
        self._builders.append(builder)
    
    def get_builder(self, template_type: str) -> IQuestionBuilder:
        """Find builder that can handle this template type"""
        for builder in self._builders:
            if builder.can_build(template_type):
                return builder
        raise ValueError(f"No builder registered for type: {template_type}")