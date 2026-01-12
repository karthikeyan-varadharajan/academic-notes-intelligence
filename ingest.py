from dotenv import load_dotenv
load_dotenv()

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

def ingest_notes():
    # ---------------------------------------------------
    # 1. Read academic notes
    # ---------------------------------------------------
    with open("data/notes.txt", "r", encoding="utf-8") as f:
        text = f.read()

    # ---------------------------------------------------
    # 2. Text Chunking
    # ---------------------------------------------------
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=400,
        chunk_overlap=80
    )
    chunks = splitter.split_text(text)

    # ---------------------------------------------------
    # 3. Local Embeddings (NO API, NO COST)
    # ---------------------------------------------------
    embeddings = HuggingFaceEmbeddings(
        model_name="all-MiniLM-L6-v2"
    )

    # ---------------------------------------------------
    # 4. Store in Chroma Vector DB
    # ---------------------------------------------------
    Chroma.from_texts(
        texts=chunks,
        embedding=embeddings,
        persist_directory="vector_store"
    )

    print("✅ Notes ingested successfully (clean & updated)")

if __name__ == "__main__":
    ingest_notes()
