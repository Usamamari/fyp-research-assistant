import streamlit as st
from rag import ask

# ================= PAGE CONFIG =================
st.set_page_config(
    page_title="FYP Research Assistant",
    page_icon="📊",
    layout="wide"
)

# ================= GLOBAL CSS =================
st.markdown("""
<style>
body {
    background-color: #0b0f1a;
    color: #e5e7eb;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #020617, #020617);
    padding: 20px;
}

.sidebar-box {
    background: linear-gradient(160deg, #020617, #020617);
    border: 1px solid #1e293b;
    border-radius: 14px;
    padding: 22px;
    color: #e5e7eb;
}

/* Main cards */
.main-card {
    background: #020617;
    border: 1px solid #1e293b;
    border-radius: 18px;
    padding: 35px;
    box-shadow: 0 20px 40px rgba(0,0,0,0.5);
}

/* Input */
input {
    background-color: #020617 !important;
    border: 1px solid #334155 !important;
    border-radius: 12px !important;
    color: #e5e7eb !important;
    padding: 14px !important;
}

/* Answer box */
.answer-box {
    background: #020617;
    border-left: 5px solid #22c55e;
    padding: 20px;
    border-radius: 12px;
    margin-top: 20px;
}

/* Footer */
.footer {
    margin-top: 60px;
    text-align: center;
    color: #94a3b8;
    font-size: 14px;
}
</style>
""", unsafe_allow_html=True)

# ================= SIDEBAR =================
st.sidebar.markdown("""
<div class="sidebar-box">
<h2>📌 Project Overview</h2>
<p>
<b>FYP Research Assistant</b> is an intelligent academic chatbot developed
as part of a <b>Final Year Project (FYP)</b>.
</p>

<p>
The system follows a <b>Retrieval-Augmented Generation (RAG)</b> architecture.
It retrieves relevant content from research papers and project activities
and uses a large language model only for answer generation.
</p>

<hr style="border:1px solid #1e293b">

<p><b>Developed By</b><br>
Usama</p>
</div>
""", unsafe_allow_html=True)

# ================= MAIN HEADER =================
st.markdown("## 📊 FYP Research Assistant")
st.markdown(
    "Ask questions related to your **research papers, activities, methodology, "
    "and system design**. Answers are strictly document-grounded."
)

st.markdown("---")

# ================= MAIN CARD =================
with st.container():
    st.markdown('<div class="main-card">', unsafe_allow_html=True)

    st.markdown("### 🔍 Research Question")

    question = st.text_input(
        "",
        placeholder="e.g. What methodology is used for PSX stock market analysis?"
    )

    if question:
        with st.spinner("Analyzing documents and generating answer..."):
            answer = ask(question)

        st.markdown("### ✅ Answer")
        st.markdown(
            f'<div class="answer-box">{answer}</div>',
            unsafe_allow_html=True
        )

    st.markdown("</div>", unsafe_allow_html=True)

# ================= FOOTER =================
st.markdown(
    '<div class="footer">'
    'FYP Research Assistant | Developed by Usama'
    '</div>',
    unsafe_allow_html=True
)
