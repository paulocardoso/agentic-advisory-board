from .base import BaseAgent
from pathlib import Path


class OperatorAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="Operator",
            prompt_file=Path(__file__).parent.parent / "prompts" / "operator.j2",
            temperature=0.2,
        )