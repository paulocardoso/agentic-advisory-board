# src/ai_board/tools/loader.py

from pathlib import Path
from langchain_core.documents import Document
from typing import List

SUPPORTED_EXT = {".md", ".txt"}

def load_folder(path: str) -> List[Document]:
    """
    Recursively load all .md and .txt files from a folder and return them as LangChain Documents.

    Args:
        path (str): Path to the folder containing files.

    Returns:
        List[Document]: List of Document objects with file content and metadata.
    """
    docs: List[Document] = []
    base = Path(path)

    if not base.exists():
        print(f"[WARN] Folder not found: {base.resolve()}")
        return docs

    for file_path in base.rglob("*"):
        if file_path.is_file() and file_path.suffix.lower() in SUPPORTED_EXT:
            try:
                content = file_path.read_text(encoding="utf-8")
                docs.append(
                    Document(
                        page_content=content,
                        metadata={"source": file_path.name, "path": str(file_path.resolve())},
                    )
                )
            except Exception as e:
                print(f"[ERROR] Failed to load {file_path}: {e}")

    print(f"[INFO] Loaded {len(docs)} documents from {path}")
    return docs
