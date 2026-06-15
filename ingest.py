import os

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma


UPLOAD_DIR = "D:/deep learning/langchain/Multi-PDF Knowledge Assistant/data"
DB_DIR = "D:/deep learning/langchain/Multi-PDF Knowledge Assistant/db/chroma_db"


def load_pdfs():
    documents = []

    for file in os.listdir(UPLOAD_DIR):

        if file.endswith(".pdf"):

            path = os.path.join(UPLOAD_DIR, file)

            loader = PyPDFLoader(path)

            docs = loader.load()

            for doc in docs:
                doc.metadata["source"] = file

            documents.extend(docs)

    return documents


def split_documents(documents):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    return splitter.split_documents(documents)


def create_db():

    documents = load_pdfs()

    chunks = split_documents(documents)

    embeddings = HuggingFaceEmbeddings(
        model_name="BAAI/bge-small-en-v1.5"
    )

    Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=DB_DIR
    )

    print(f"Stored {len(chunks)} chunks")


if __name__ == "__main__":
    create_db()