
import streamlit as st
from chatbot import get_response

st.set_page_config(
    page_title="Music Learning Assistant",
    page_icon="🎵"
)

st.title("🎵 Music Learning Assistant")
st.write("Your personal assistant for learning music.")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Chat input
prompt = st.chat_input("Ask me something about music...")

if prompt:
    # Add user message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.write(prompt)

    # Get AI response
    with st.spinner("Thinking..."):
        response = get_response(prompt)

    # Add assistant message
    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

    with st.chat_message("assistant"):
        st.write(response)