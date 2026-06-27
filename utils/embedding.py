from sentence_transformers import SentenceTransformer

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

def embed_documents(chunks):
    embeddings = model.encode(chunks)
    return embeddings

def embed_query(question):
    embedding = model.encode([question])
    return embedding