# scripts/build_index.py
import typer
from langchain_core.documents import Document  # ✅ Updated import
from ai_board.tools.loader.loader import load_folder
from ai_board.memory.vectorstore import VectorMemory
from ai_board.config import settings
from dotenv import load_dotenv

load_dotenv()

app = typer.Typer()

@app.command()
def main(path: str = "data/knowledge"):
    
    docs = load_folder(path)
    if not docs:
        print("No docs found; add .md/.txt files under data/knowledge")
        return
    vm = VectorMemory(settings.vector_dir)
    vm.add(docs)
    print(f"Indexed {len(docs)} documents into {settings.vector_dir}")

if __name__ == "__main__":
    app()
