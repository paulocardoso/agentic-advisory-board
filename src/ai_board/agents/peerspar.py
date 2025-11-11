from .base import BaseAgent
from pathlib import Path


class PeerSparAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="PeerSpar",
            prompt_file=Path(__file__).parent.parent / "prompts" / "peerspar.j2",
            temperature=0.5,
        )