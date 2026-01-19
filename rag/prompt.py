def build_prompt(context_chunks, question):
    context = "\n\n".join(context_chunks)

    return f"""
You are answering questions about Jyothy Institute of Technology using only the website content below.

If the answer is not clearly present, say:
"Information not found in the website data."

Website Content:
{context}

Question:
{question}

Answer:
"""
