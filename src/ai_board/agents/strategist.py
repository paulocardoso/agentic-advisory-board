from .base import BaseAgent
from pathlib import Path


class StrategistAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="Strategist",
            prompt_file=Path(__file__).parent.parent / "prompts" / "strategist.j2",
            temperature=0.4,
        )