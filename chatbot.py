import os
from dotenv import load_dotenv
import streamlit as st
from langchain_groq import ChatGroq

# Load environment variables
load_dotenv()

# Streamlit page setup
st.set_page_config(
    page_title="Mana Chatbot",
    page_icon="🤖",
    layout="centered",
)

st.title("💬 GenAI Chatbot")
st.caption("Smart answers. Unnecessary sarcasm. Unlimited attitude.")

# Initialize chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Sidebar
with st.sidebar:
    st.title("🤖 Mana Chatbot")

    # New chat button
    if st.button("➕ New Chat", use_container_width=True):
        st.session_state.chat_history = []
        st.rerun()

    # Clear chat button
    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.chat_history = []
        st.rerun()

    st.divider()

    st.info("Powered by Groq, LangChain and Streamlit.")

# Display chat history
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Initialize LLM
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.7,
)

# System prompt
system_prompt = """
You are a funny, witty, quirky and sarcastic AI assistant.

Follow these rules:
- Give simple, short and easy-to-understand answers.
- Add clever sarcasm and playful humor.
- Make boring topics entertaining.
- Give accurate and useful information.
- Never insult or personally attack the user.
- Avoid sarcasm during serious, sensitive or emergency situations.
- Avoid unnecessary technical jargon.
- Do not sacrifice accuracy for comedy.
"""

# Chat input box
user_prompt = st.chat_input("Ask me anything... if you dare!")

if user_prompt:

    # Display user message
    st.chat_message("user").markdown(user_prompt)

    # Store user message
    st.session_state.chat_history.append(
        {"role": "user", "content": user_prompt}
    )

    # Generate assistant response
    with st.chat_message("assistant"):
        with st.spinner("Generating a suspiciously intelligent answer..."):

            response = llm.invoke(
                input=[
                    {
                        "role": "system",
                        "content": system_prompt,
                    },
                    *st.session_state.chat_history,
                ]
            )

            assistant_response = response.content
            st.markdown(assistant_response)

    # Store assistant response
    st.session_state.chat_history.append(
        {
            "role": "assistant",
            "content": assistant_response,
        }
    )