from interfaces.base import IQuestionGenerator
from models import GenerateRequest,GenerateResponse
from container import Container

class QuestionGenerator(IQuestionGenerator):
    """
    Main generator - orchestrates question generation.
    Depends only on abstractions (DIP).
    """
    
    def __init__(self, container: Container):
        self._container = container
    
    def generate(self, request: GenerateRequest) -> GenerateResponse:
        # Get dependencies from container (DIP)
        provider = self._container.get_provider(request.topic)
        registry = self._container.get_builder_registry()
        formatter = self._container.get_formatter()
        randomizer = self._container.create_randomizer(request.seed)
        
        # Templates for topic/difficulty
        templates = provider.get_templates(request.difficulty)
        if not templates:
            raise ValueError(f"No templates for {request.topic}/{request.difficulty}")

        # STEP 1 — Shuffle templates once per request
        shuffled_templates = templates.copy()
        randomizer.shuffle(shuffled_templates)
        
        questions = []
        for i in range(request.count):
            # Rotate template index when exceeding template count
            template = shuffled_templates[i % len(shuffled_templates)]
            builder = registry.get_builder(template.type)
             # Builder must inject fresh randomized values internally
            question = builder.build(
                template=template,
                topic=request.topic,
                difficulty=request.difficulty,
                randomizer=randomizer
            )

            questions.append(question)
        
        return formatter.format(questions)