from .base import BaseAgent
from pathlib import Path


class ReverseMentorAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="ReverseMentor",
            prompt_file=Path(__file__).parent.parent / "prompts" / "reverse_mentor.j2",
            temperature=0.5,
            )