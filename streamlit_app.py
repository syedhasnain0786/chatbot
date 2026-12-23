
import streamlit as st
from openai import OpenAI

st.set_page_config(
    page_title="AI Chatbot",
    page_icon="💬",
    layout="centered"
)

st.title("💬 AI Chatbot")
st.caption("Powered by OpenAI")

# Load API key
try:
    api_key = st.secrets["key_PkB7FHI38W4yEiVa"]
except (KeyError, FileNotFoundError):
    st.error("API key missing. Check Streamlit Secrets.")
    st.stop()

client = OpenAI(api_key=api_key)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Clear chat
if st.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
if prompt := st.chat_input("Ask me anything..."):

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    try:
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):

                stream = client.chat.completions.create(
                    model="gpt-4.1-mini",
                    messages=st.session_state.messages,
                    stream=True
                )

                response = st.write_stream(
                    chunk.choices[0].delta.content or ""
                    for chunk in stream
                )

        st.session_state.messages.append({
            "role": "assistant",
            "content": response
        })

    except Exception as e:
        st.error(f"OpenAI API Error: {e}")
        st.session_state.messages.pop()
