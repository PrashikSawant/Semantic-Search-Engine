# 🔍 Day 11 — Semantic Search Engine

Search your knowledge base by meaning, not just keywords.
Built with ChromaDB, Sentence Transformers, Groq API, and Streamlit.

## 💡 What It Does
- Preloaded AI/ML knowledge base out of the box
- Add your own documents from the sidebar
- Search by semantic meaning — finds results even without exact keywords
- Ask AI tab — answers questions using only your knowledge base
- Shows similarity percentage for every result

## 🛠️ Tech Stack
- Python 3.10+
- ChromaDB — vector database for storing embeddings
- Sentence Transformers (all-MiniLM-L6-v2) — converts text to vectors
- Groq API (LLaMA 3.3 70B) — AI answers from retrieved context
- Streamlit — Web interface
- python-dotenv — API key management

## 🚀 Setup & Run

### 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/day11-semantic-search
cd day11-semantic-search

### 2. Install dependencies
pip install -r requirements.txt

### 3. Add your API key
Create a .env file:
GROQ_API_KEY=your_key_here

### 4. Run
streamlit run app.py

## 🧠 Key Concepts
- Embeddings — text converted to numerical vectors
- Vector similarity search — cosine similarity finds meaning
- ChromaDB persistent storage — data survives app restarts
- RAG pattern — retrieve context, inject into prompt, generate answer

## 📁 Project Structure
day11-semantic-search/
├── app.py                # Streamlit UI, tabs, sidebar
├── search_engine.py      # ChromaDB, embeddings, search, Groq
├── requirements.txt      # Dependencies
├── .env                  # API key (not committed)
├── .gitignore            # Ignores .env, chroma_db, cache
└── chroma_db/            # Auto-created, gitignored

## 🔗 Part of 30-Day AI Engineering Bootcamp
Day 11 of 30 | RAG & Vector Databases Phase
