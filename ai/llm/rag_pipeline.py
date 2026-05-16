from langchain.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter

from ai.llm.vector_store import save_vector_store

def process_pdf(pdf_path):

    loader = PyPDFLoader(pdf_path)

    documents = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    chunks = splitter.split_documents(documents)

    text_chunks = [
        chunk.page_content
        for chunk in chunks
    ]

    save_vector_store(text_chunks)

    return len(text_chunks)