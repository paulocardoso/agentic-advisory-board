# src/ai_board/memory/transcript_store.py

from pathlib import Path
from datetime import datetime
from typing import Optional

class TranscriptStore:
    """
    Simple Markdown-based transcript storage for each AI Advisory Board meeting.

    - Writes transcripts to disk as Markdown files (.md)
    - Filenames include meeting_id and UTC timestamp
    - Returns the full path so it can be reindexed into VectorMemory later
    """

    def __init__(self, root: str = ".vectorstore/transcripts"):
        self.root = Path(root)
        self.root.mkdir(parents=True, exist_ok=True)

    def write(self, meeting_id: str, content: str, suffix: Optional[str] = None) -> Path:
        """
        Write a meeting transcript to disk.

        Args:
            meeting_id (str): Unique ID or label for the session (e.g., 'q4_strategy')
            content (str): Full Markdown content of the meeting
            suffix (Optional[str]): Optional custom suffix (e.g., 'summary', 'raw')

        Returns:
            Path: The full file path of the saved transcript
        """
        ts = datetime.utcnow().strftime("%Y%m%dT%H%M%SZ")
        filename = f"meeting_{meeting_id}_{ts}"
        if suffix:
            filename += f"_{suffix}"
        filename += ".md"

        path = self.root / filename
        path.write_text(content, encoding="utf-8")
        return path

    def list_transcripts(self) -> list[Path]:
        """List all transcript files stored."""
        return sorted(self.root.glob("*.md"))

    def read_latest(self) -> Optional[str]:
        """Return content of the most recent transcript, if any."""
        files = self.list_transcripts()
        if not files:
            return None
        latest = files[-1]
        return latest.read_text(encoding="utf-8")

    def clear(self):
        """Delete all stored transcripts (use carefully)."""
        for f in self.root.glob("*.md"):
            f.unlink()
