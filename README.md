# 🤖 HR Assistant AI Agent  
### 48-Hour AI Agent Development Challenge – Submission

This project is built as part of the **AI Agent Development Challenge**, under the category **People & HR**.  
The AI Agent answers employee questions related to HR policies such as **leave rules, benefits, attendance, work hours, onboarding, exit policy**, and more.

The system uses a **PDF-based RAG (Retrieval-Augmented Generation)** approach with **free embeddings** and **ChromaDB**, ensuring zero cost and complete offline functionality.

---

# 1. Overview

The **HR Assistant Agent** helps employees quickly find HR policy information without manually reading long documents.  
Users simply type any HR-related question and the system retrieves the most relevant section from the HR policies PDF.

Example queries:
- *"What are my benefits?"*  
- *"How many leaves do I get?"*  
- *"What is the working time?"*  
- *"Tell me attendance rules"*  

---

# 2. Features

###  HR Policy Question Answering  
Retrieves relevant text from HR policy documents based on user queries.

###  Real-Time Search  
Results appear instantly as the user types.

###  Free & Offline Embeddings  
Uses **SentenceTransformer (all-MiniLM-L6-v2)** — no OpenAI key required.

###  Vector Search with ChromaDB  
Stores HR policy chunks in a vector database for fast retrieval.

###  Clean, Filtered Answers  
Only relevant lines are shown, avoiding unnecessary text.

###  Simple Streamlit UI  
User-friendly interface with real-time updates.

---


*(Replace with the PNG diagram when uploading to GitHub)*

---

#  3. Tech Stack & Tools Used

### **AI / ML**
- SentenceTransformer (all-MiniLM-L6-v2)  
- ChromaDB vector store  

### **Frameworks**
- Streamlit (Frontend)
- LangChain Community (PDF loader & utilities)

### **Languages**
- Python

### **Libraries**
- pypdf  
- sentence-transformers  
- chromadb  
- langchain-community  
- langchain-text-splitters  

---

## 4. How to Run Locally

Follow these steps to run the HR Assistant on your system:

```bash
# 1. Go to project folder
cd C:/Users/OneDrive/Desktop/hr-assistance

# 2. Activate virtual environment
venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Ingest the HR policy PDF (run once to prepare vector DB)
python ingest.py

# 5. Start the Streamlit application
streamlit run app.py



