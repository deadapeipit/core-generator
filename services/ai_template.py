# services/ai_template_expander.py

import json
from interfaces.ai_expander import ITemplateExpansionService
from models import Template
from anthropic import Anthropic

class AITemplateExpansionService(ITemplateExpansionService):

    def __init__(self, api_key: str):
        self.client = Anthropic(api_key=api_key)

    def expand(self, topic, difficulty, existing, count=3):
        prompt = f"""
        Generate {count} new question templates for topic={topic.value},
        difficulty={difficulty.value}.
        Use this JSON format:
        {{
            "type": "...",
            "template": "...",
            "params": {{ ... }},
            "explanation": "..."
        }}

        Existing examples:
        {json.dumps([e.to_dict() for e in existing], indent=2)}
        """

        response = self.client.messages.create(
            model="claude-3-sonnet-20240229",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=600
        )

        data = json.loads(response.content[0].text)

        templates = []
        for item in data:
            templates.append(
                Template(
                    type=item["type"],
                    template=item["template"],
                    params=item.get("params", {}),
                    explanation=item["explanation"]
                )
            )

        return templates
