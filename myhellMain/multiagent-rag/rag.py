import shutil
import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter


class RAG:
    def __init__(self):
        self.embedding = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )
        self.db = None

    def build(self, pdf_path):
        if os.path.exists("vector_db"):
            shutil.rmtree("vector_db")

        print("Loading PDF...")

        loader = PyPDFLoader(pdf_path)
        docs = loader.load()

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=250,
        )

        chunks = splitter.split_documents(docs)

        self.db = Chroma.from_documents(
            documents=chunks,
            embedding=self.embedding,
            persist_directory="vector_db",
        )

        print("Database ready!")

    def search(self, question):
        return self.db.similarity_search(question, k=5)