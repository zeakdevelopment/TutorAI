import os
import shutil
from typing import List
from langchain.schema import Document
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

# ✅ Reusable embedding model
embedding_model = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

# ✅ Configurable default path
DEFAULT_FAISS_PATH = os.getenv("FAISS_INDEX_PATH", "data/faiss_index")


def save_to_faiss(docs: List[Document], path: str = None):
    """
    Embeds documents and saves them to FAISS vector store.
    If index already exists at path, it is overwritten.
    """
    path = path or DEFAULT_FAISS_PATH

    # Clean previous FAISS index
    if os.path.exists(path):
        shutil.rmtree(path)

    vectorstore = FAISS.from_documents(docs, embedding_model)
    vectorstore.save_local(folder_path=path)
    print(f"[✅] FAISS index saved at: {path}")


def load_faiss_index(path: str = None, model=None) -> FAISS:
    """
    Loads FAISS vector store from disk using the same embedding model.
    """
    path = path or DEFAULT_FAISS_PATH
    model = model or embedding_model
    return FAISS.load_local(
        folder_path=path,
        embeddings=model,
        allow_dangerous_deserialization=True  # Needed for loading saved index
    )


def similarity_search(query: str, vectorstore: FAISS, k: int = 3) -> List[Document]:
    """
    Perform similarity search on the provided FAISS vectorstore.
    """
    return vectorstore.similarity_search(query, k=k)
