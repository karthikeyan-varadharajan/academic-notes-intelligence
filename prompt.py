def build_prompt(context, question):
    return f"""
You are an academic assistant.

Answer the question using ONLY the information from the notes below.
If the answer is not present, say:
"Information not available in the notes."

Notes:
{context}

Question:
{question}

Answer:
"""
