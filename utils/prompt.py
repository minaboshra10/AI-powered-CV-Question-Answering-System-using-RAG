def build_prompt(context, question):

    prompt = f"""
You are an AI assistant specialized in answering questions about CVs.

Use ONLY the information provided in the context below.

If the answer is not found in the context, reply:
"I couldn't find this information in the document."

Context:
{context}

Question:
{question}

Answer:
"""

    return prompt