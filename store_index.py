import os
from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
# Use the Ollama embeddings implementation from the langchain-ollama package
from langchain_ollama import OllamaEmbeddings
# Chroma vectorstore import from langchain_community (new namespace)
from langchain_community.vectorstores import Chroma

BASE_DATA_PATH = "data"
VECTORSTORE_PATH = "vectorstores"

embedding = OllamaEmbeddings(model="nomic-embed-text")

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

domains = [
    "finance",
    "mindset",
    "productivity",
    "psychology",
    "relationships",
    "trauma"
]

for domain in domains:
    print(f"Indexing {domain}...")

    domain_path = os.path.join(BASE_DATA_PATH, domain)
    documents = []

    for file in os.listdir(domain_path):
        if file.endswith(".pdf"):
            loader = PyPDFLoader(os.path.join(domain_path, file))
            documents.extend(loader.load())

    texts = text_splitter.split_documents(documents)

    persist_dir = os.path.join(VECTORSTORE_PATH, domain)

    db = Chroma.from_documents(
        texts,
        embedding,
        persist_directory=persist_dir
    )

    db.persist()

print("All domain indexes created.")
