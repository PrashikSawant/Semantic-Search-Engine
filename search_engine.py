import chromadb
from sentence_transformers import SentenceTransformer
from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

# initialize everything once
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")
chroma_client = chromadb.PersistentClient(path="./chroma_db")
collection = chroma_client.get_or_create_collection(
    name="knowledge_base",
    metadata={"hnsw:space": "cosine"}
)
groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# preloaded sample data
SAMPLE_DATA = [
    "Machine learning is a subset of AI where systems learn from data to improve performance without being explicitly programmed.",
    "Neural networks are computing systems inspired by biological neural networks in animal brains.",
    "Deep learning uses multiple layers of neural networks to learn representations of data.",
    "Natural language processing (NLP) enables computers to understand and generate human language.",
    "Transformers are a type of neural network architecture that revolutionized NLP tasks.",
    "RAG stands for Retrieval Augmented Generation — combining search with language model generation.",
    "Vector databases store embeddings and allow similarity search at scale.",
    "ChromaDB is an open source vector database designed for AI applications.",
    "Embeddings are numerical representations of text that capture semantic meaning.",
    "Fine-tuning is the process of training a pretrained model on a specific dataset for a specific task.",
    "Prompt engineering is the practice of designing inputs to get better outputs from language models.",
    "LLaMA is an open source large language model developed by Meta AI.",
    "Groq is a hardware and software company that provides ultra-fast LLM inference.",
    "Streamlit is a Python framework for building data and AI web applications quickly.",
    "Sentence transformers convert sentences into fixed-size vectors preserving semantic meaning.",
]

def load_sample_data():
    """Load preloaded data into ChromaDB if not already loaded"""
    existing = collection.count()
    if existing == 0:
        embeddings = embedding_model.encode(SAMPLE_DATA).tolist()
        collection.add(
            documents=SAMPLE_DATA,
            embeddings=embeddings,
            ids=[f"sample_{i}" for i in range(len(SAMPLE_DATA))]
        )
        return True
    return False

def add_document(text, doc_id=None):
    """Add a new document to the collection"""
    if not doc_id:
        doc_id = f"user_{collection.count()}"
    embedding = embedding_model.encode([text]).tolist()
    collection.add(
        documents=[text],
        embeddings=embedding,
        ids=[doc_id]
    )

def semantic_search(query, top_k=3):
    """Search collection using semantic similarity"""
    query_embedding = embedding_model.encode([query]).tolist()
    results = collection.query(
        query_embeddings=query_embedding,
        n_results=min(top_k, collection.count())
    )
    # zip documents with distances
    docs = results["documents"][0]
    distances = results["distances"][0]
    return list(zip(docs, distances))

def answer_with_context(query, results):
    """Use Groq to answer query using retrieved context"""
    if not results:
        return "No relevant documents found."

    context = "\n".join([f"- {doc}" for doc, _ in results])

    prompt = f"""You are a helpful assistant. Answer the question using ONLY the context below.
If the answer isn't in the context, say so.

Context:
{context}

Question: {query}

Answer:"""

    response = groq_client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=300,
        temperature=0.3
    )
    return response.choices[0].message.content