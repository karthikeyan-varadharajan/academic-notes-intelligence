# 📘 Intelligence System for Academic Notes

## 📌 Objective
Design and implement an Intelligence System for Academic Notes that answers student questions only using the given academic notes.  
The system understands the meaning of questions, retrieves relevant content, and generates grounded answers without hallucinating.

If the required information is not present in the notes, the system clearly responds with:

Information not available in the notes.

Precision and correctness are prioritized over creativity.

---

## 🔑 Mandatory Features Implemented

- Text Chunking  
- Semantic Search  
- Context-Bound Answering (AI)  
- Hallucination Control  
- Source Attribution  

---

## 🧠 System Workflow

1. Academic notes are provided as input  
2. Notes are split into smaller chunks  
3. Chunks are converted into vector embeddings  
4. Embeddings are stored in a vector database  
5. User asks a question  
6. Semantic search retrieves the most relevant chunk  
7. AI model generates an answer strictly from retrieved context  
8. Answer and source are displayed  

---

## 🛠️ Technologies Used

- Programming Language: Python  
- AI Model: FLAN-T5 (Google Open-Source LLM)  
- Embeddings: Sentence Transformers  
- Vector Database: ChromaDB  
- Framework: LangChain  
- Execution: Local / Offline  

No paid APIs or internet access required at runtime.

---

## 📂 Project Structure

academic-notes-intelligence/
├── app.py  
├── ingest.py  
├── utils.py  
├── prompt.py  
├── requirements.txt  
├── data/
│   └── notes.txt  
├── vector_store/  
└── README.md  

---

## ▶️ How to Run the Project

### Step 1: Install Dependencies
pip install -r requirements.txt

### Step 2: Add Academic Notes
Add academic content to:
data/notes.txt

### Step 3: Ingest Notes
python ingest.py

Expected output:
Notes ingested successfully

### Step 4: Run the Application
python app.py

---

## ❓ Sample Usage

### Question present in notes
what is backpropagation

Answer:
an algorithm used in neural networks to update weights

Sources:
Backpropagation is an algorithm used in neural networks to update weights.

---

### Question not present in notes
what is blockchain

Output:
Information not available in the notes.

This confirms hallucination control.

---

## 🎯 Evaluation Compliance

AI-based model: Yes  
Text Chunking: Yes  
Semantic Search: Yes  
Context-Bound Answering: Yes  
Hallucination Control: Yes  
Source Attribution: Yes  

---

## 🧠 Viva Explanation

The system uses semantic search on embedded academic notes and an AI model to generate answers strictly from the retrieved context. If the answer is not present in the notes, it explicitly refuses to answer.

---

## 🚀 Conclusion

This project demonstrates a reliable and precise academic question answering system that prioritizes correctness and transparency. It fully satisfies all mandatory requirements and is ready for submission.

---

## ✅ Submission Ready

- Public GitHub repository  
- Clean and runnable code  
- No API keys exposed  
- Proper documentation  

