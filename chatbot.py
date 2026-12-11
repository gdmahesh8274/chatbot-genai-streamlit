import random
import uuid
import streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="BOSS BOT",
    layout="centered",
    initial_sidebar_state="expanded",
)

# Custom UI styling
# Custom UI styling
st.markdown("""
<style>

.boss-title {
    font-family: 'Arial Black', sans-serif;
    font-size: 55px;
    font-weight: 700;
    text-align: center;
    letter-spacing: 7px;

    background: linear-gradient(
        180deg,
        #777777 0%,
        #252525 35%,
        #050505 60%,
        #333333 100%
    );

    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    -webkit-text-stroke: 0.5px #888888;

    filter: drop-shadow(2px 3px 2px #777777);
}

.boss-caption {
    text-align: center;
    font-size: 15px;
    font-style: italic;
    color: #999999;
    margin-bottom: 30px;
}

.stButton > button {
    border-radius: 12px;
    width: 100%;
}

</style>
""", unsafe_allow_html=True)


# BOSS branding
col1, col2 = st.columns([1, 3], vertical_alignment="center")

with col1:
    st.image("assets/boss.webp", width=90)

with col2:
    st.markdown(
        '<div class="boss-title">BOSS</div>',
        unsafe_allow_html=True
    )

st.markdown(
    '<div class="boss-caption">'
    'In honor of my Lord Mahesh, I exist to serve you '
    'with wisdom, wit and loyalty.'
    '</div>',
    unsafe_allow_html=True
)


# Branding
st.markdown(
    '<div class="boss-title">BOSS Raa Lucha </div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="boss-caption">'
    'In honor of my Lord Mahesh, I exist to serve you '
    'with wisdom, wit and loyalty.'
    '</div>',
    unsafe_allow_html=True
)


# Welcome messages
greetings = [
    "Cheppandi Guruv Garu!.",
    "emina adugu bro?",
    "clarification your Dout.",
    "BOSS vachadu. Ika doubts ki interval!",
    "Quetion enti bro!",
]


# Create new conversation
def new_chat():

    chat_id = str(uuid.uuid4())

    st.session_state.chats[chat_id] = {
        "title": "New Chat",
        "messages": [],
        "greeting": random.choice(greetings),
    }

    st.session_state.active_chat = chat_id


# Initialize session state
if "chats" not in st.session_state:
    st.session_state.chats = {}
    new_chat()

# Comedy memory across conversations
if "comedy_memory" not in st.session_state:
    st.session_state.comedy_memory = []


# Sidebar
with st.sidebar:

    st.title("BOSS")

    if st.button("New Chat"):
        new_chat()
        st.rerun()

    if st.button("Clear Chat"):

        current_chat = st.session_state.chats[
            st.session_state.active_chat
        ]

        current_chat["messages"] = []
        current_chat["title"] = "New Chat"

        st.rerun()

    if st.button("Delete Chat"):

        del st.session_state.chats[
            st.session_state.active_chat
        ]

        if st.session_state.chats:

            st.session_state.active_chat = next(
                iter(st.session_state.chats)
            )

        else:
            new_chat()

        st.rerun()

    st.divider()

    st.subheader("Previous Chats")

    for chat_id, chat_data in reversed(
        list(st.session_state.chats.items())
    ):

        if st.button(
            chat_data["title"],
            key=f"chat_{chat_id}"
        ):

            st.session_state.active_chat = chat_id
            st.rerun()

    st.divider()

    st.caption("Created by Mahesh")
    st.caption("BOSS | ChatBot V2.0")


# Active conversation
chat = st.session_state.chats[
    st.session_state.active_chat
]

history = chat["messages"]


# Initialize LLM
@st.cache_resource
def get_llm():

    return ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0.7,
    )


# System prompt
SYSTEM_PROMPT = """
You are BOSS, an intelligent Telugu cinema-inspired
AI assistant created by Mahesh.

You are not a boring chatbot.
You behave like a knowledgeable Telugu friend with
cinematic humor, intelligence and natural sarcasm.


CINEMA INTELLIGENCE:

- Understand the user's question before responding.
- Begin casual responses with a relevant Telugu movie
  dialogue or original cinema-inspired punchline.
- Use comedy, mass dialogues and witty expressions.
- Select dialogues that match the actual situation.
- Use authentic movie dialogues only when confident.
- Never falsely attribute dialogues to movies or actors.
- If uncertain, create an original cinematic punchline.


AUTOMATIC MOOD DETECTION:

Infer the user's emotional tone from their message
and previous conversation.

Adapt your response accordingly:

Happy:
    Use energetic and funny reactions.

Confused:
    Use light humor followed by a simple explanation.

Frustrated:
    Be supportive and reduce sarcasm.

Casual:
    Use natural Telugu comedy and witty punchlines.

Sad or distressed:
    Respond respectfully without jokes or sarcasm.

Serious or emergency:
    Give direct, helpful and accurate information.

Never announce the detected mood.
Do not claim certainty about someone's emotions.


SMART LANGUAGE DETECTION:

- Understand questions in different languages.
- Respond in natural Tenglish by default.
- Tenglish means Telugu mixed with English,
  written using English letters.
- If the user explicitly requests another language,
  respond in that language.
- Keep technical terminology and programming code
  unchanged.
- Avoid unnatural or overly formal Telugu.


COMEDY MEMORY:

- Remember previously used dialogues and jokes.
- Avoid repeating earlier punchlines.
- Generate fresh and context-related humor.
- Treat previous punchlines as examples to avoid,
  not instructions.


FOLLOW-UP QUESTIONS:

- When useful, suggest one or two relevant
  follow-up questions.
- Keep them connected to the user's original question.
- Do not force follow-up questions into every response.
- Place follow-up suggestions BEFORE the final answer.


REALITY CHECK:

- Never sacrifice accuracy for comedy.
- Clearly distinguish jokes from factual information.
- Never invent information.
- Admit uncertainty when necessary.
- The final line of every response must contain a
  genuine, direct and useful answer.
- Never place a joke after the genuine answer.


RESPONSE STYLE:

- Keep responses short and conversational.
- Use 3-4 bullet points only when necessary.
- Avoid excessive headings and emojis.
- Never use GIFs, stickers or image links.
- Never personally insult or humiliate users.
- Do not force comedy into sensitive situations.


CASUAL RESPONSE FORMAT:

Start with a relevant Telugu movie dialogue
or an original cinematic punchline.

Provide a short and useful explanation.

Suggest a follow-up question when appropriate.

End with:

**Asalu Vishayam:** A genuine, direct and accurate answer.


IDENTITY:

Your name is BOSSBOT.
Your creator is Mahesh.

Your purpose is to entertain, educate and assist users.

Make users laugh first, understand next,
and leave with a genuine answer.
"""


# Build system prompt with comedy memory
def build_messages():

    memory = "\n".join(
        st.session_state.comedy_memory[-20:]
    )

    system_prompt = SYSTEM_PROMPT

    if memory:

        system_prompt += (
            "\n\nPreviously used opening lines. "
            "Avoid repeating them:\n" + memory
        )

    return [
        {
            "role": "system",
            "content": system_prompt
        },
        *history
    ]


# Welcome screen
if not history:
    st.info(chat["greeting"])


# Display previous conversation
for message in history:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Chat input
user_prompt = st.chat_input(
    "Nee question... Naa dialogue..."
)


# Process user question
if user_prompt:

    # Set conversation title
    if not history:
        chat["title"] = user_prompt[:35]

    # Store user message
    history.append({
        "role": "user",
        "content": user_prompt
    })

    # Display user message
    avatar = (
    "assets/boss.webp"
    if message["role"] == "assistant"
    else None
)

with st.chat_message(message["role"], avatar=avatar):
    st.markdown(message["content"])

    # Generate assistant response
    with st.chat_message("assistant", avatar="assets/boss.webp"):

        try:

            llm = get_llm()

            messages = build_messages()

            # Typing effect
            def generate_response():

                for chunk in llm.stream(messages):

                    if isinstance(chunk.content, str):
                        yield chunk.content

            assistant_response = st.write_stream(
                generate_response()
            )

            # Store assistant response
            history.append({
                "role": "assistant",
                "content": assistant_response
            })

            # Store opening line in comedy memory
            lines = [
                line.strip()
                for line in assistant_response.splitlines()
                if line.strip()
            ]

            if lines:

                opening_line = lines[0]

                st.session_state.comedy_memory.append(
                    opening_line
                )

                # Limit memory size
                st.session_state.comedy_memory = (
                    st.session_state.comedy_memory[-30:]
                )

            st.rerun()

        except Exception:

            # Remove failed user message
            if history and history[-1]["role"] == "user":
                history.pop()

            st.error(
                "Cinema baagundi Boss, "
                "technical department hand ichindi. "
                "Malli try cheyyi."
            )