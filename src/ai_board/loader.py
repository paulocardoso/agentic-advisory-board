from pathlib import Path
from langchain.docstore.document import Document


SUPPORTED_EXT = {".md", ".txt"}


def load_folder(path: str) -> list[Document]:
    docs = []
    for p in Path(path).rglob("*"):
        if p.suffix.lower() in SUPPORTED_EXT:
            docs.append(Document(page_content=p.read_text(), metadata={"source": p.name}))
    return docs