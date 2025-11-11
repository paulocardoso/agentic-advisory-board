import os
import pytest
from src.ai_board.orchestrator.board import AdvisoryBoard


@pytest.mark.skipif(not os.getenv("OPENAI_API_KEY"), reason="Requires OpenAI key")
def test_meeting_runs():
    board = AdvisoryBoard()
    out = board.run_meeting(context="Context", question="Test question")
    assert "Action" in out.synthesis or len(out.synthesis) > 10