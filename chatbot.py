import os 
from dotenv import load_dotenv
import streamlit as st
from langchain_groq import ChatGroq

#load the env
load_dotenv()

#streamlit page steup
st.set_page_config(
    page_title="chatbot",
    page_icon="🤖",
    layout="centered",
)
st.title("💬GenAI Chatbot") 

#inititate chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

#llm inititate
llm = ChatGroq(
    model = "openai/gpt-oss-120b",
    temperature=0.0,
)

#input box
user_prompt = st.chat_input("Ask Chatbot...") 

if user_prompt:
    st.chat_message("user").markdown(user_prompt)
    st.session_state.chat_history.append({"role": "user", "content": user_prompt})

    response = llm.invoke(
        input=[
            {
                "role": "system",
                "content": "You are a helpful assistant. Give short, simple answers in 4-5 bullet points with a quirky and sarcastic tone.",
            },
            *st.session_state.chat_history,
        ]
    )
    assistant_response = response.content
    st.session_state.chat_history.append({"role": "assistant", "content": assistant_response})

    with st.chat_message("assistant"):
        st.markdown(assistant_response)
