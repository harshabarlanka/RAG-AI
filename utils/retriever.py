def retrieve_documents(vector_store, query, k=4):
    """
    Retrieve the top-k most relevant document chunks.
    """

    results = vector_store.similarity_search(
        query=query,
        k=k
    )

    return results