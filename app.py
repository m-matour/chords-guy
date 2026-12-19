
import streamlit as st
from chatbot import get_response
import uuid
from datetime import datetime

st.set_page_config(
    page_title="Music Learning Assistant",
    page_icon="🎵",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- Custom CSS (Dark theme + gradient bubbles + circular avatar) ----------
st.markdown("""
<style>
    /* Dark theme base */
    .stApp {
        background-color: #0e0e0e;
        color: #e0e0e0;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background-color: #161616;
        border-right: 1px solid #2a2a2a;
    }

    /* Chat input */
    .stChatInput {
        background-color: #1a1a1a;
    }

    /* User message bubble */
    div[data-testid="stChatMessage"]:has(div[data-testid="stChatMessageContent"][data-role="user"]) {
        background-color: #1f1f1f;
        border-radius: 18px;
        padding: 12px 16px;
        margin: 8px 0;
    }

    /* Assistant message with gradient */
    div[data-testid="stChatMessage"]:has(div[data-testid="stChatMessageContent"][data-role="assistant"]) {
        background: linear-gradient(135deg, #8C00BF, #5a0080);
        border-radius: 18px;
        padding: 12px 16px;
        margin: 8px 0;
        color: white !important;
    }

    /* Make avatar circular */
    div[data-testid="stChatMessage"] img {
        border-radius: 50% !important;
        width: 38px !important;
        height: 38px !important;
        object-fit: cover;
    }

    /* General text */
    h1, h2, h3, p, span {
        color: #e0e0e0 !important;
    }
</style>
""", unsafe_allow_html=True)

# ---------- Session State ----------
if "chats" not in st.session_state:
    st.session_state.chats = {}
if "current_chat_id" not in st.session_state:
    st.session_state.current_chat_id = None

def create_new_chat():
    chat_id = str(uuid.uuid4())
    st.session_state.chats[chat_id] = {
        "title": "New Chat",
        "messages": [],
        "created": datetime.now().strftime("%Y-%m-%d %H:%M")
    }
    st.session_state.current_chat_id = chat_id

if not st.session_state.chats:
    create_new_chat()

# ---------- Sidebar ----------
with st.sidebar:
    st.title("🎵 Music Mentor")
    st.caption("Your personal music learning assistant")

    if st.button("＋ New Chat", use_container_width=True):
        create_new_chat()
        st.rerun()

    st.markdown("---")
    st.subheader("Previous Chats")

    for chat_id, chat in sorted(
        st.session_state.chats.items(),
        key=lambda x: x[1]["created"],
        reverse=True
    ):
        title = chat["title"]
        display_title = title if len(title) < 28 else title[:25] + "..."
        if st.button(display_title, key=chat_id, use_container_width=True):
            st.session_state.current_chat_id = chat_id
            st.rerun()

# ---------- Main Chat ----------
current_chat = st.session_state.chats[st.session_state.current_chat_id]

st.title("Music Learning Assistant")
st.caption("Ask me anything about music theory, songwriting, production, or instruments.")

# Display messages with custom avatar
for message in current_chat["messages"]:
    if message["role"] == "assistant":
        # Circular music avatar for the bot
        with st.chat_message("assistant", avatar="🎵"):
            st.markdown(message["content"])
    else:
        with st.chat_message("user", avatar="👤"):
            st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Ask me something about music..."):
    current_chat["messages"].append({"role": "user", "content": prompt})

    if current_chat["title"] == "New Chat":
        current_chat["title"] = prompt[:40] + ("..." if len(prompt) > 40 else "")

    with st.chat_message("user", avatar="👤"):
        st.markdown(prompt)

    with st.chat_message("assistant", avatar="🎵"):
        with st.spinner("Thinking..."):
            response = get_response(current_chat["messages"])
            st.markdown(response)

    current_chat["messages"].append({"role": "assistant", "content": response})