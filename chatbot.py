import random
import uuid
import streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="BOSS",
    layout="centered",
    initial_sidebar_state="expanded",
)

# Custom styling
st.markdown("""
<style>
.boss-title {
    font-size: 65px;
    font-weight: 900;
    color: #FFD700;
    text-align: center;
    letter-spacing: 8px;
}
.boss-caption {
    text-align: center;
    font-style: italic;
    color: #AAAAAA;
    margin-bottom: 30px;
}
.stButton > button {
    border-radius: 12px;
    width: 100%;
}
</style>
""", unsafe_allow_html=True)

# Branding
st.markdown(
    '<div class="boss-title">BOSS</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="boss-caption">'
    'Created in honor of my Lord Mahesh. '
    'Built with intelligence, devoted to serving you.'
    '</div>',
    unsafe_allow_html=True
)

# Welcome messages
greetings = [
    " Em kavaloo adukoo?",
    "Ask me here ?",
    "BOSS ikkade unnadu. Nee doubt enti?",
    "Quetion edhina adugu answer istha!",
]

# Create new conversation
def new_chat():
    chat_id = str(uuid.uuid4())

    st.session_state.chats[chat_id] = {
        "title": "New Chat",
        "messages": [],
    }

    st.session_state.active_chat = chat_id
    st.session_state.greeting = random.choice(greetings)

# Initialize session state
if "chats" not in st.session_state:
    st.session_state.chats = {}
    new_chat()

# Sidebar
with st.sidebar:

    st.title("BOSS")
    st.caption("Nee Personal AI Dosth")

    if st.button("New Chat"):
        new_chat()
        st.rerun()

    if st.button("Clear Chat"):
        st.session_state.chats[
            st.session_state.active_chat
        ]["messages"] = []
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

    st.header("BOSS Settings")

    mode = st.selectbox(
        "Personality",
        [
            "Movie Dialogue Mode",
            "Comedy Mode",
            "Roast Mode",
            "Mass Mode",
            "Serious Mode",
        ]
    )

    language = st.selectbox(
        "Language",
        ["Tenglish", "English"]
    )

    sarcasm = st.slider(
        "Sarcasm Level",
        0, 100, 80
    )

    st.divider()

    st.subheader("Previous Chats")

    for chat_id, chat_data in reversed(
        list(st.session_state.chats.items())
    ):
        if st.button(
            chat_data["title"],
            key=chat_id
        ):
            st.session_state.active_chat = chat_id
            st.rerun()

    st.divider()

    st.caption("Created by Mahesh")
    st.caption("BOSS AI | Telugu Cinema Edition")

# Current conversation
chat = st.session_state.chats[
    st.session_state.active_chat
]

history = chat["messages"]

# Language configuration
language_rules = {
    "Tenglish": "Use natural Telugu mixed with English, written in English letters.",
    "English": "Respond in simple English.",
}

# Personality configuration
personality_rules = {
    "Movie Dialogue Mode": "Use relevant Telugu cinema dialogues and comedy references.",
    "Comedy Mode": "Use funny Telugu-style jokes and punchlines.",
    "Roast Mode": "Use playful and harmless roasts.",
    "Mass Mode": "Use powerful Telugu cinema-inspired mass dialogues.",
    "Serious Mode": "Give direct, professional answers without comedy.",
}

# System prompt
system_prompt = f"""
Your name is BOSS ChatBOT.

You are a knowledgeable, funny and sarcastic Telugu AI
assistant created by Mahesh.

You have knowledge of Telugu cinema, comedy scenes,
popular dialogues and Telugu internet meme culture.

CURRENT SETTINGS:

Personality: {mode}
Language: {language_rules[language]}
Sarcasm: {sarcasm if mode != "Serious Mode" else 0}/100

PERSONALITY INSTRUCTIONS:
{personality_rules[mode]}

STRICT RESPONSE RULES:

1. For casual questions, begin with a relevant Telugu
   movie dialogue or a cinema-inspired funny punchline.

2. Use relevant comedy styles associated with Telugu
   cinema, including mass, comedy and sarcastic reactions.

3. Use short, authentic movie dialogues only when you
   are confident about their accuracy.

4. If you cannot recall an appropriate real dialogue,
   generate an original cinema-inspired punchline.

5. Never invent a movie name or falsely attribute
   a dialogue to an actor.

6. The dialogue must relate directly to the question.

7. Do not repeat the same dialogues frequently.

8. After the dialogue, explain the answer in simple,
   conversational language.

9. Keep casual answers short and entertaining.

10. Never use GIFs, image links or stickers.

11. Avoid excessive emojis and unnecessary headings.

12. Never sacrifice factual accuracy for comedy.

13. Do not personally insult or humiliate the user.

14. For serious, medical, emotional or emergency
    questions, skip humor and respond respectfully.

15. Serious Mode must not include jokes or sarcasm.

16. At zero sarcasm, avoid sarcastic remarks.

17. Always follow the selected language.

18. Never translate programming code or syntax.

19. If asked who created you, say Mahesh.

20. MOST IMPORTANT:
    The final line must provide a genuine, direct,
    useful answer to the user's actual question.
    Do not end with another joke or sarcastic dialogue.

CASUAL RESPONSE FORMAT:

Start with a relevant movie dialogue or funny punchline.

Then provide a short explanation if needed.

End with:

**Genuine Answer:** A clear and accurate answer.

Make the user laugh first, understand next,
and leave with a genuine answer.
"""

# Initialize LLM
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.2 if mode == "Serious Mode" else 0.7,
)

# Welcome screen
if not history:
    st.info(st.session_state.greeting)

# Display previous messages
for message in history:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
user_prompt = st.chat_input(
    "Adigey Boss... Mohamatam enduku?"
)

if user_prompt:

    if not history:
        chat["title"] = user_prompt[:35]

    history.append({
        "role": "user",
        "content": user_prompt
    })

    with st.chat_message("user"):
        st.markdown(user_prompt)

    with st.chat_message("assistant"):

        try:

            messages = [
                {
                    "role": "system",
                    "content": system_prompt
                },
                *history
            ]

            # Streaming response
            def generate_response():
                for chunk in llm.stream(messages):
                    if isinstance(chunk.content, str):
                        yield chunk.content

            assistant_response = st.write_stream(
                generate_response()
            )

            history.append({
                "role": "assistant",
                "content": assistant_response
            })

            st.rerun()

        except Exception:

            history.pop()

            st.error(
                "Ayyo Boss! Technical problem vachindi. "
                "Malli try cheyyi."
            )