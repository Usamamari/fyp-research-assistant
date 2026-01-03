import os
import requests
from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ================= CONFIG =================
BASE_PATH = "data/research_papers"
CHUNK_SIZE = 400
TOP_K = 3
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# ================= STORAGE =================
documents = []
profile_chunks = []

# ================= HELPER FUNCTIONS =================
def chunk_text(text, size=CHUNK_SIZE):
    return [text[i:i + size] for i in range(0, len(text), size)]

# ================= LOAD RESEARCH PAPERS =================
if os.path.exists(BASE_PATH):
    for file in os.listdir(BASE_PATH):
        if file.lower().endswith(".pdf"):
            reader = PdfReader(os.path.join(BASE_PATH, file))
            for page in reader.pages:
                text = page.extract_text()
                if text:
                    documents.extend(chunk_text(text))

# ================= LOAD PROFILE =================
if os.path.exists("profile.txt"):
    with open("profile.txt", "r", encoding="utf-8") as f:
        profile_text = f.read()
        profile_chunks = chunk_text(profile_text)
        documents.extend(profile_chunks)

if not documents:
    raise ValueError("❌ No documents found. Please add PDFs or profile.txt.")

# ================= VECTORIZE =================
vectorizer = TfidfVectorizer(stop_words="english")
doc_vectors = vectorizer.fit_transform(documents)

# ================= LLM CALL =================
def call_llm(context, question):
    if not GROQ_API_KEY:
        return "❌ GROQ_API_KEY missing."

    prompt = f"""
You are an academic research assistant.

Answer ONLY using the context provided.
If the answer is not present, clearly say:
"Information not found in provided documents."

Context:
{context}

Question:
{question}
"""

    response = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {GROQ_API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": "llama-3.1-8b-instant",
            "messages": [
                {"role": "system", "content": "You are a professional academic assistant."},
                {"role": "user", "content": prompt}
            ],
            "temperature": 0.2
        }
    )

    try:
        data = response.json()
        return data["choices"][0]["message"]["content"]
    except Exception:
        return "⚠️ Failed to generate response from LLM."

# ================= MAIN ASK FUNCTION =================
def ask(question: str) -> str:
    q = question.lower().strip()

    # ---------- SYSTEM / LLM INFO ----------
    if (
        "llm" in q
        or "language model" in q
        or "which model" in q
        or "model are you using" in q
    ):
        return (
            "This system uses the LLaMA 3.1 (8B Instant) large language model "
            "accessed via the Groq API. The model is used only for answer generation, "
            "while document retrieval is handled locally using a Retrieval-Augmented "
            "Generation (RAG) pipeline."
        )

    # ---------- DEVELOPER / PROFILE INFO ----------
    if "who is usama" in q or "usama" in q:
        return (
            "Usama is a Bachelor of Computer Science (BSCS) student and the developer of this "
            "Final Year Project (FYP) Research Assistant. His project focuses on applying "
            "Artificial Intelligence techniques, particularly Retrieval-Augmented Generation (RAG), "
            "to support research paper analysis, academic activities, and intelligent information retrieval. "
            "The system has been designed to provide accurate, document-based answers in an academic setting."
        )

    if "developer" in q or "who developed" in q or "about you" in q:
        return (
            "This chatbot has been developed by Usama as part of his Final Year Project (FYP). "
            "The goal of the system is to assist students and researchers by intelligently "
            "answering questions from research papers and project documents using modern AI techniques."
        )

    if "usama" in q or "student" in q or "fyp" in q:
        if profile_chunks:
            context = "\n".join(profile_chunks)
            return call_llm(context, question)

    # ---------- STRICT RAG FLOW ----------
    query_vec = vectorizer.transform([question])
    similarities = cosine_similarity(query_vec, doc_vectors)[0]
    top_indices = similarities.argsort()[-TOP_K:][::-1]

    context = "\n".join([documents[i] for i in top_indices]).strip()

    if not context:
        return "Information not found in provided documents."

    return call_llm(context, question)
