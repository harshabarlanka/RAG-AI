from utils.embeddings import load_embedding_model
from utils.vectorstore import load_vector_store
from utils.retriever import retrieve_documents
from rag import generate_answer

print("=" * 60)
print("Loading Embedding Model...")
print("=" * 60)

embedding_model = load_embedding_model()

print("\nLoading FAISS Database...")

vector_store = load_vector_store(embedding_model)

print("Database Loaded Successfully!")

print("=" * 60)

while True:

    query = input("\nAsk a question (or type 'exit'): ")

    if query.lower() == "exit":
        print("\nGoodbye!")
        break

    # Retrieve relevant chunks
    docs = retrieve_documents(
        vector_store,
        query
    )

    # Generate answer
    answer = generate_answer(
        query,
        docs
    )

    print("\n" + "=" * 60)
    print("Answer")
    print("=" * 60)

    print(answer)

    print("\nSources:")

    pages = sorted(set(doc.metadata["page"] + 1 for doc in docs))

    print(f"Pages: {pages}")