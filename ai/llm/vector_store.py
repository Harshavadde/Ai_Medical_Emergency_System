from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import (
    HuggingFaceEmbeddings
)

embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

VECTOR_PATH = "rag_data/vector_db"

def save_vector_store(chunks):

    db = FAISS.from_texts(
        chunks,
        embedding_model
    )

    db.save_local(VECTOR_PATH)


def load_vector_store():

    db = FAISS.load_local(
        VECTOR_PATH,
        embedding_model,
        allow_dangerous_deserialization=True
    )

    return db