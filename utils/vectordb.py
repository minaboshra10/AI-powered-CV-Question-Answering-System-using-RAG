import chromadb

client = chromadb.PersistentClient(path="chroma_db")

collection = client.get_or_create_collection(name="cv_data")


def add_documents(chunks, embeddings):

    ids = [f"chunk_{i}"for i in range(len(chunks))]

    collection.add(
        documents=chunks,
        embeddings=embeddings.tolist(),
        ids=ids
    )


def search_documents(query_embedding, k=3):

    results = collection.query(
        query_embeddings=query_embedding.tolist(),
        n_results=k
    )

    return results
 