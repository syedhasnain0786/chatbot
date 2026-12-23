
import streamlit as st
from openai import OpenAI

# Page configuration
st.set_page_config(
    page_title="AI Chatbot",
    page_icon="💬",
    layout="centered"
)

# App title
st.title("💬 AI Chatbot")
st.caption("Powered by OpenAI")

# Load API key from Streamlit Secrets
try:
    api_key = st.secrets["key_PkB7FHI38W4yEiVa"]
except (KeyError, FileNotFoundError):
    st.error("OpenAI API key is missing. Please configure Streamlit Secrets.")
    st.stop()

# Initialize OpenAI client
client = OpenAI(api_key=api_key)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Clear chat button
if st.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Ask me anything..."):

    # Save user message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate AI response
    try:
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):

                stream = client.responses.create(
                    model="gpt-4.1-mini",
                    input=st.session_state.messages,
                    stream=True
                )

                response = st.write_stream(
                    stream
                )

        # Save assistant response
        st.session_state.messages.append({
            "role": "assistant",
            "content": response
        })

    except Exception as e:
        st.error(f"OpenAI API Error: {str(e)}")

        # Remove failed user message
        st.session_state.messages.pop()
