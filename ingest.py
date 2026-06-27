from utils.loader import load_pdf
from utils.splitter import split_documents
from utils.embeddings import load_embedding_model
from utils.vectorstore import create_vector_store, save_vector_store

print("\nLoading PDF...")

documents = load_pdf("data/Your big idea.pdf")

print(f"Loaded {len(documents)} pages.")

print("\nSplitting document...")

chunks = split_documents(documents)

print(f"Generated {len(chunks)} chunks.")

print("\nLoading embedding model...")

embedding_model = load_embedding_model()

print("\nCreating vector database...")

vector_store = create_vector_store(
    chunks,
    embedding_model
)

print("\nSaving vector database...")

save_vector_store(vector_store)

print("\n✅ Ingestion completed successfully!")