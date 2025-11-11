from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from langchain.docstore.document import Document
from pathlib import Path
from typing import Iterable


class VectorMemory:
    def __init__(self, persist_path: str):
        self.persist_path = persist_path
        self.embeddings = OpenAIEmbeddings()
        self.vs = None
        self._load()


    def _load(self):
        path = Path(self.persist_path)
        if (path / "index.faiss").exists():
            self.vs = FAISS.load_local(path.as_posix(), self.embeddings, allow_dangerous_deserialization=True)
        else:
            self.vs = FAISS.from_texts(["AI Advisory Board memory initialized."], self.embeddings)
            self.vs.save_local(path.as_posix())


    def add(self, docs: Iterable[Document]):
        self.vs.add_documents(list(docs))
        self.vs.save_local(self.persist_path)


    def search(self, query: str, k: int = 4):
        return self.vs.similarity_search(query, k=k)