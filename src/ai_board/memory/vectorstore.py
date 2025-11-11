# src/ai_board/memory/vectorstore.py

from pathlib import Path
from typing import Iterable, List
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from langchain_core.documents import Document  # ✅ Updated import

class VectorMemory:
    """
    A lightweight persistent vector memory built on FAISS.

    - Persists across runs in `.vectorstore/`
    - Allows adding new documents (meeting transcripts, notes, context)
    - Provides semantic search for prior advice or decisions
    """

    def __init__(self, persist_path: str = ".vectorstore"):
        self.persist_path = Path(persist_path)
        self.persist_path.mkdir(parents=True, exist_ok=True)
        self.embeddings = OpenAIEmbeddings()
        self.vs: FAISS | None = None
        self._load()

    def _load(self):
        """Load an existing FAISS index or create a new one."""
        index_path = self.persist_path / "index.faiss"
        if index_path.exists():
            self.vs = FAISS.load_local(
                self.persist_path.as_posix(),
                self.embeddings,
                allow_dangerous_deserialization=True,
            )
        else:
            # Create with a small default text to bootstrap
            self.vs = FAISS.from_texts(
                ["AI Advisory Board memory initialized."],
                self.embeddings
            )
            self.vs.save_local(self.persist_path.as_posix())

    def add(self, docs: Iterable[Document]):
        """Add new LangChain Documents and persist."""
        docs = list(docs)
        if not docs:
            return
        self.vs.add_documents(docs)
        self.vs.save_local(self.persist_path.as_posix())

    def add_texts(self, texts: List[str], metadata: dict | None = None):
        """Helper to add plain strings as documents."""
        docs = [Document(page_content=t, metadata=metadata or {}) for t in texts]
        self.add(docs)

    def search(self, query: str, k: int = 5) -> List[Document]:
        """Return top-k semantically similar documents."""
        return self.vs.similarity_search(query, k=k)

    def clear(self):
        """Reset memory."""
        self.persist_path.mkdir(parents=True, exist_ok=True)
        self.vs = FAISS.from_texts(["Memory reset."], self.embeddings)
        self.vs.save_local(self.persist_path.as_posix())
