
import streamlit as st
from chatbot import get_answer

st.set_page_config(
    page_title="NexaAI | FAQ Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load CSS
def load_css():
    with open("style.css") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css()

# Session State
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar
with st.sidebar:
    st.markdown("## 🤖 NexaAI")
    st.caption("Your Intelligent FAQ Assistant")

    st.markdown("---")

    st.markdown("### Explore Topics")

    topics = [
        "🐍 Python",
        "📊 Data Science",
        "🧠 Artificial Intelligence",
        "⚙️ Machine Learning",
        "🗄️ SQL & Databases"
    ]

    for topic in topics:
        st.markdown(f"• {topic}")

    st.markdown("---")

    if st.button("🗑️ Clear Conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.caption("Powered by Python & Machine Learning")

# Welcome Section
st.markdown("""
<div class="welcome-section">
    <div class="welcome-tag">✦ YOUR SMART LEARNING COMPANION</div>
    <h1>Welcome to <span>NexaAI</span> 🚀</h1>
    <p>
        Explore Python, Data Science, AI and more.
        Ask questions and discover answers instantly.
    </p>
    <div class="welcome-note">
        ✨ Learn smarter. Explore further. Grow faster.
    </div>
</div>
""", unsafe_allow_html=True)

# Dashboard Heading
st.markdown("""
<div class="section-title">
    <h2>💬 AI Chat Assistant</h2>
    <p>Your questions deserve intelligent answers.</p>
</div>
""", unsafe_allow_html=True)

# Suggested Questions
st.markdown("### ✨ Suggested Questions")

suggestions = [
    "What is Python?",
    "What is Data Science?",
    "What is Machine Learning?",
    "What is SQL?"
]

cols = st.columns(4)

for i, question in enumerate(suggestions):
    with cols[i]:
        if st.button(question, use_container_width=True):
            st.session_state.messages.append(
                {"role": "user", "content": question}
            )

            answer = get_answer(question)

            st.session_state.messages.append(
                {"role": "assistant", "content": answer}
            )

# Chat Display
st.markdown("---")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# User Input
user_input = st.chat_input("Ask me anything about Python, Data Science, AI...")

if user_input:
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    answer = get_answer(user_input)

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )

    st.rerun()
