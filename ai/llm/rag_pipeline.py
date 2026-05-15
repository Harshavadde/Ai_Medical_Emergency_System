import os

from ai.llm.embeddings import get_embedding
from ai.llm.vector_store import collection

DATA_PATH = "rag_data"



def chunk_text(text, chunk_size=400):

    chunks = []

    for i in range(0, len(text), chunk_size):

        chunks.append(text[i:i + chunk_size])

    return chunks



def load_documents():

    print("Loading documents...")

    for root, dirs, files in os.walk(DATA_PATH):

        for file in files:

            if file.endswith(".txt"):

                path = os.path.join(root, file)

                with open(path, "r", encoding="utf-8") as f:
                    text = f.read()

                chunks = chunk_text(text)

                for idx, chunk in enumerate(chunks):

                    embedding = get_embedding(chunk)

                    collection.add(
                        documents=[chunk],
                        embeddings=[embedding],
                        ids=[f"{file}_{idx}"]
                    )

                print(f"Loaded: {file}")

    print("Documents Loaded Successfully")



def retrieve_context(query):

    query_embedding = get_embedding(query)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=1
    )

    return results['documents'][0]


if __name__ == "__main__":
    load_documents()