from .base import BaseAgent
from pathlib import Path


class OutsiderAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="Outsider",
            prompt_file=Path(__file__).parent.parent / "prompts" / "outsider.j2",
            temperature=0.5,
            )