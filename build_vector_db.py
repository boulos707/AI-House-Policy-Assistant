from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
import os

PDF_PATH = "data/tax_policy.pdf"
DB_DIR = "vector_db"

loader = PyPDFLoader(PDF_PATH)
pages = loader.load()

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

documents = splitter.split_documents(pages)

embeddings = OllamaEmbeddings(model="mxbai-embed-large")

db = Chroma(
    persist_directory=DB_DIR,
    embedding_function=embeddings
)

db.add_documents(documents)

print("Vector DB created")
