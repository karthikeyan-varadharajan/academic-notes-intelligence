from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from prompt import build_prompt
from transformers import pipeline

# ---------------------------------------------------
# 1. Load Local AI Model (FLAN-T5)
# ---------------------------------------------------
qa_model = pipeline(
    "text2text-generation",
    model="google/flan-t5-base",
    max_length=256
)

# ---------------------------------------------------
# 2. Load Embeddings (Local)
# ---------------------------------------------------
embeddings = HuggingFaceEmbeddings(
    model_name="all-MiniLM-L6-v2"
)

# ---------------------------------------------------
# 3. Load Vector Store
# ---------------------------------------------------
vectordb = Chroma(
    persist_directory="vector_store",
    embedding_function=embeddings
)

# ---------------------------------------------------
# 4. Question Answering Logic
# ---------------------------------------------------
def answer_question(question: str):
    docs = vectordb.similarity_search(question, k=1)

    # Hallucination control
    if not docs:
        return "Information not available in the notes.", []

    context = "\n".join(doc.page_content for doc in docs)
    prompt = build_prompt(context, question)

    response = qa_model(prompt)[0]["generated_text"]

    # ✅ Remove duplicate sources
    unique_docs = []
    seen = set()
    for doc in docs:
        text = doc.page_content.strip()
        if text not in seen:
            unique_docs.append(doc)
            seen.add(text)

    return response.strip(), unique_docs


# ---------------------------------------------------
# 5. CLI Interface
# ---------------------------------------------------
if __name__ == "__main__":
    print("📘 Academic Notes Intelligence System (Offline AI)")
    print("Type your question or 'exit' to quit.")

    while True:
        query = input("\nAsk a question (or exit): ").strip()

        if query.lower() == "exit":
            print("👋 Exiting system.")
            break

        answer, sources = answer_question(query)

        print("\n✅ Answer:")
        print(answer)

        print("\n📚 Sources:")
        if not sources:
            print("Information not available in the notes.")
        else:
            for src in sources:
                print("-", src.page_content.strip())
