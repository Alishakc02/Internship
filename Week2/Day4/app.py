"""
Movie Explorer — Streamlit chat app with memory.

Setup:
    pip install -r requirements.txt

Local run:
    Create .streamlit/secrets.toml with:
        GOOGLE_API_KEY = "your-key-here"
    Then:
        streamlit run app.py
"""

import streamlit as st
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_google_genai import ChatGoogleGenerativeAI

st.set_page_config(page_title="Movie Explorer", page_icon="🎬")
st.title("🎬 Movie Explorer")
st.caption("A LangChain + Gemini chatbot that riffs on movie ideas with you.")


def get_text(response) -> str:
    """Handle both plain-string and block-list response.content formats."""
    content = response.content
    if isinstance(content, str):
        return content
    return "".join(block["text"] for block in content if block.get("type") == "text")


@st.cache_resource
def load_llm():
    api_key = st.secrets.get("GOOGLE_API_KEY")
    if not api_key:
        st.error("GOOGLE_API_KEY not found in secrets. Add it in .streamlit/secrets.toml (local) "
                  "or your app's Secrets settings (Streamlit Cloud).")
        st.stop()
    return ChatGoogleGenerativeAI(model="gemini-3.6-flash", google_api_key=api_key)


llm = load_llm()

SYSTEM_PROMPT = (
    "You are a creative, enthusiastic movie-concept assistant. Help the user "
    "brainstorm movie titles, plots, and vibes. Keep replies concise and engaging."
)

# --- Memory: conversation history lives in Streamlit's session_state ---
if "messages" not in st.session_state:
    st.session_state.messages = [SystemMessage(content=SYSTEM_PROMPT)]

# Render existing history (skip the system message)
for msg in st.session_state.messages:
    if isinstance(msg, HumanMessage):
        with st.chat_message("user"):
            st.markdown(msg.content)
    elif isinstance(msg, AIMessage):
        with st.chat_message("assistant"):
            st.markdown(msg.content)

# --- Chat input ---
user_input = st.chat_input("Pitch a theme, ask for a twist, or say 'make it darker'...")

if user_input:
    st.session_state.messages.append(HumanMessage(content=user_input))
    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = llm.invoke(st.session_state.messages)
            text = get_text(response)
            st.markdown(text)

    st.session_state.messages.append(AIMessage(content=text))

with st.sidebar:
    st.subheader("About")
    st.write("This app remembers your conversation, so you can ask follow-ups "
             "like *'give it a twist ending'* and it'll know what you mean.")
    if st.button("Clear conversation"):
        st.session_state.messages = [SystemMessage(content=SYSTEM_PROMPT)]
        st.rerun()