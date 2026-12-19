
import streamlit as st
from chatbot import get_response
import uuid
from datetime import datetime

st.set_page_config(
    page_title="Music Learning Assistant",
    page_icon="🎵",
    layout="wide"
)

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

# Show previous messages
for message in current_chat["messages"]:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Input
if prompt := st.chat_input("Ask me something about music..."):
    # Add user message
    current_chat["messages"].append({"role": "user", "content": prompt})

    # Auto-title the chat
    if current_chat["title"] == "New Chat":
        current_chat["title"] = prompt[:40] + ("..." if len(prompt) > 40 else "")

    with st.chat_message("user"):
        st.markdown(prompt)

    # Get response with full history (memory)
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = get_response(current_chat["messages"])
            st.markdown(response)

    # Save assistant reply
    current_chat["messages"].append({"role": "assistant", "content": response})