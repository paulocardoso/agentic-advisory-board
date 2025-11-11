import typer
from pathlib import Path 
from ai_board.orchestrator.board import AdvisoryBoard
from ai_board.logging import section
from dotenv import load_dotenv

load_dotenv()

app = typer.Typer()


@app.command()
def main(
    context_file: Path = typer.Option(..., "--context-file", help="Path to the context markdown file."),
    question: str = typer.Option(..., "--question", help="Main question for the advisory board.")
):
    ctx = Path(context_file).read_text()
    board = AdvisoryBoard()

    out = board.run_meeting(context=ctx, question=question)
    section("SYNTHESIS")
    print(out.synthesis)


if __name__ == "__main__":
    app()