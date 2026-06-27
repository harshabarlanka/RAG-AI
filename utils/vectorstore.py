from langchain_community.vectorstores import FAISS


def create_vector_store(chunks, embedding_model):
    """
    Create a FAISS vector database.
    """

    vector_store = FAISS.from_documents(
        documents=chunks,
        embedding=embedding_model
    )

    return vector_store


def save_vector_store(vector_store):
    """
    Save FAISS database locally.
    """

    vector_store.save_local("db/faiss_index")


def load_vector_store(embedding_model):
    """
    Load FAISS database from disk.
    """

    vector_store = FAISS.load_local(
        "db/faiss_index",
        embedding_model,
        allow_dangerous_deserialization=True
    )

    return vector_store