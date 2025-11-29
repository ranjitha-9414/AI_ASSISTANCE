from chromadb import PersistentClient
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.embeddings import SentenceTransformerEmbeddings
import os

print("Loading HR policy PDF...")
loader = PyPDFLoader("data/hr_policies.pdf")
docs = loader.load()

print("✂️ Splitting into chunks...")
splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=200)
chunks = splitter.split_documents(docs)

print("Initializing ChromaDB using PersistentClient...")
client = PersistentClient(path="vectorstore")

collection = client.get_or_create_collection("hr_docs")

# FREE embeddings model
print("Loading FREE embeddings model...")
embedder = SentenceTransformerEmbeddings(model_name="all-MiniLM-L6-v2")

print("Creating embeddings & storing chunks...")
for i, chunk in enumerate(chunks):
    collection.add(
        ids=[f"chunk_{i}"],
        documents=[chunk.page_content],
        embeddings=[embedder.embed_query(chunk.page_content)]
    )

print("Ingestion completed successfully!")
