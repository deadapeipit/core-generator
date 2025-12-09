import random
from models import Optional

class SeededRandomizer:
    """Deterministic randomizer with seed support"""
    
    def __init__(self, seed: Optional[int] = None):
        self._random = random.Random(seed)
    
    def shuffle(self, items: list) -> list:
        result = items.copy()
        self._random.shuffle(result)
        return result
    
    def choice(self, items: list):
        return self._random.choice(items)
    
    def randint(self, a: int, b: int) -> int:
        return self._random.randint(a, b)
    
    def sample(self, items: list, k: int) -> list:
        return self._random.sample(items, k)

