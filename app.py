
import streamlit as st

st.set_page_config(
    page_title="My AI Chatbot",
    page_icon="🤖"
)

st.title("🤖 My AI Chatbot")
st.write("Hello! I am your chatbot.")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

prompt = st.chat_input("Ask me anything...")

if prompt:
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.write(prompt)

    # Simple chatbot responses
    if "hello" in prompt.lower():
        answer = "Hello! How can I help you?"

    elif "your name" in prompt.lower():
        answer = "My name is My AI Chatbot!"

    elif "how are you" in prompt.lower():
        answer = "I am fine! Thank you 😊"

    elif "હેલો" in prompt.lower():
        answer = "નમસ્તે! હું તમારી કેવી રીતે મદદ કરી શકું?"

    else:
        answer = "Sorry! I don't know the answer yet."

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

    with st.chat_message("assistant"):
        st.write(answer)
