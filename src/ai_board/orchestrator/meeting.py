from dataclasses import dataclass
from typing import Dict


@dataclass
class MeetingOutcome:
    responses: Dict[str, str]
    synthesis: str