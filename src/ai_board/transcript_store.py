from pathlib import Path
from datetime import datetime


class TranscriptStore:
    def __init__(self, root: str = ".vectorstore"):
        self.root = Path(root)
        self.root.mkdir(parents=True, exist_ok=True)


    def write(self, meeting_id: str, content: str):
        ts = datetime.utcnow().strftime("%Y%m%dT%H%M%SZ")
        path = self.root / f"meeting_{meeting_id}_{ts}.md"
        path.write_text(content)
        return path