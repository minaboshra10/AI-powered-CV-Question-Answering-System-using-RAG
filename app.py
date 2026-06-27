from utils.loader import load_pdf
from utils.splitter import split_text
from utils.embedding import embed_documents, embed_query
from utils.vectordb import (add_documents,search_documents,collection)
from utils.prompt import build_prompt
from utils.llm import ask_llm

# Load PDF
pdf_path = "data/Mina Boshra Asham.pdf"

text = load_pdf(pdf_path)

# Split into chunks
chunks = split_text(text)

# Create embeddings
embeddings = embed_documents(chunks)

# Store in ChromaDB (only once)
if collection.count() == 0:
    add_documents(chunks, embeddings)
    print("Documents Added!")
else:
    print("Database already exists.")

# Ask Question
question = input("Ask a question: ")

# Embed Question
query_embedding = embed_query(question)

# Retrieve Relevant Chunks
results = search_documents(query_embedding)

documents = results["documents"][0]

context = "\n\n".join(documents)

# Build Prompt
prompt = build_prompt(context, question)

# Ask Gemini
answer = ask_llm(prompt)

# Print Answer
print("\nAnswer:\n")
print(answer)