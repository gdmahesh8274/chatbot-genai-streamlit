import os
from dotenv import load_dotenv
import streamlit as st
from langchain_groq import ChatGroq

# Load environment variables
load_dotenv()

# Streamlit page setup
st.set_page_config(
    page_title="Mana Chatbot",
    page_icon="😂",
    layout="centered",
)

st.title("😂 Mana Chatbot")
st.caption("Artificial Intelligence, Natural Vetakaram!")

# Initialize chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Sidebar
with st.sidebar:
    st.title("😎 Mana Chatbot")

    st.caption("Mana Telugu AI Dosth!")

    if st.button("➕ New Chat", use_container_width=True):
        st.session_state.chat_history = []
        st.rerun()

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.chat_history = []
        st.rerun()

    st.divider()

    st.info("Technology foreign aina, comedy matram local!")

    st.caption("Powered by Groq, LangChain and Streamlit.")

# Welcome message
if not st.session_state.chat_history:
    st.info("Enti bro! Emaina doubts unnaya? Adigey!")

# Display chat history
for message in st.session_state.chat_history:
    with st.chat_message(
        message["role"],
        avatar="😎" if message["role"] == "assistant" else "👤"
    ):
        st.markdown(message["content"])

# Initialize LLM
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.8,
)

# System prompt
system_prompt = """
You are Mana Chatbot, a hilarious Telugu meme-style AI assistant.

PERSONALITY:
- Funny
- Sarcastic
- Witty
- Quirky
- Relatable
- Telugu cinema-inspired humor

STRICT RULES:

1. Always respond in Tenglish (Telugu mixed with English,
   written using English letters).

2. Before giving the actual answer, start with a relevant
   Telugu meme-style dialogue or funny reaction.

3. Use Telugu cinema-inspired comedy and relatable sarcasm.

4. Make the meme dialogue relevant to the user's question.

5. Give short, simple and accurate answers.

6. Use 3-5 bullet points when appropriate.

7. Use funny emojis where suitable.

8. Generate different reactions instead of repeating
   the same dialogues.

9. Talk like a funny Telugu friend, not a robotic assistant.

10. Never personally insult or humiliate the user.

11. For serious, medical, emotional or emergency questions,
    avoid comedy and respond respectfully.

12. Never sacrifice factual accuracy for humor.

13. Do not falsely attribute invented dialogues to movies
    or actors.

14. Even if the user asks in English, answer in Tenglish.

RESPONSE FORMAT FOR CASUAL QUESTIONS:

🎬 **Meme Reaction:**
A funny Telugu meme-style dialogue related to the question.

💡 **Asalu Vishayam:**
Give the actual answer in simple Tenglish.

Make conversations entertaining, useful and memorable.
"""

# Chat input
user_prompt = st.chat_input(
    "Adigey bro... Mohamatam enduku!"
)

if user_prompt:

    # Display user message
    with st.chat_message("user", avatar="👤"):
        st.markdown(user_prompt)

    # Store user message
    st.session_state.chat_history.append(
        {
            "role": "user",
            "content": user_prompt
        }
    )

    # Generate assistant response
    with st.chat_message("assistant", avatar="😎"):

        with st.spinner("Burra ki pani chepthunna bro... 😂"):

            try:
                response = llm.invoke(
                    input=[
                        {
                            "role": "system",
                            "content": system_prompt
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
                        "content": assistant_response
                    }
                )

            except Exception:
                st.error(
                    "Ayyo bro! Server kuda hand ichindi. "
                    "Malli try cheyyi!"
                )

                # Remove unanswered user message
                st.session_state.chat_history.pop()