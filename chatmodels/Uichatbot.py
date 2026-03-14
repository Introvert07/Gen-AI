import streamlit as st
from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI
from langchain_core.messages import AIMessage, SystemMessage, HumanMessage

# Load environment variables
load_dotenv()

# --- LIGHT RETRO UI STYLING ---
st.set_page_config(page_title="Retro Chat OS", page_icon="📜")

st.markdown(
    """
    <style>
    /* Classic light gray background */
    .stApp {
        background-color: #c0c0c0;
    }
    
    /* Retro 'System' Font */
    html, body, [class*="css"], p, h1, h2, h3, div, span, label {
        color: #000000 !important;
        font-family: "Lucida Console", "Courier New", monospace !important;
    }

    /* Windows 95 style beveled containers */
    [data-testid="stChatMessage"] {
        background-color: #ffffff;
        border-left: 3px solid #ffffff;
        border-top: 3px solid #ffffff;
        border-right: 3px solid #808080;
        border-bottom: 3px solid #808080;
        border-radius: 0px; 
        margin-bottom: 10px;
    }

    /* Input styling */
    [data-testid="stChatInput"] {
        border: 2px solid #000080 !important; /* Navy Blue focus */
        border-radius: 0px !important;
    }

    /* Sidebar styling for the mode selector */
    [data-testid="stSidebar"] {
        background-color: #dfdfdf;
        border-right: 2px solid #808080;
    }
    
    /* Buttons */
    .stButton>button {
        border-radius: 0px;
        border: 2px solid #000000;
        background-color: #c0c0c0;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# --- SIDEBAR: MODE SELECTION (Your logic) ---
with st.sidebar:
    st.header("SYSTEM CONFIG")
    st.write("Choose ur AI-model:")
    choice = st.radio("Select Mode:", ("1 (Angry)", "2 (Funny)", "3 (Sad)"), index=1)
    
    if "1" in choice:
        system_prompt = "You are a very angry and short-tempered AI-agent."
        st.warning("MODE: ANGRY")
    elif "3" in choice:
        system_prompt = "You are a very sad, gloomy, and dramatic AI-agent."
        st.info("MODE: GLOOMY")
    else:
        system_prompt = "You are a funny and sarcastic AI-agent."
        st.success("MODE: HUMOR")

    if st.button("RESET SYSTEM"):
        st.session_state.messages = [SystemMessage(content=system_prompt)]
        st.rerun()

# --- CORE FUNCTIONALITY ---
model = ChatMistralAI(model="mistral-small-2506", temperature=0.9)

if "messages" not in st.session_state:
    st.session_state.messages = [SystemMessage(content=system_prompt)]

st.title("📜 Chat_Manager.exe")
st.write("--- Welcome. Enter '0' to clear current buffer. ---")

# Display chat history
for msg in st.session_state.messages:
    if isinstance(msg, HumanMessage):
        with st.chat_message("user"):
            st.markdown(f"**YOU:** {msg.content}")
    elif isinstance(msg, AIMessage):
        with st.chat_message("assistant"):
            st.markdown(f"**BOT:** {msg.content}")

# Chat Input
if prompt := st.chat_input("you : "):
    
    # "0" logic to clear chat
    if prompt == "0":
        st.session_state.messages = [SystemMessage(content=system_prompt)]
        st.rerun()

    # Add user message
    st.session_state.messages.append(HumanMessage(content=prompt))
    with st.chat_message("user"):
        st.markdown(f"**YOU:** {prompt}")

    # Generate Response
    with st.chat_message("assistant"):
        response = model.invoke(st.session_state.messages)
        st.markdown(f"**BOT:** {response.content}")
        
    st.session_state.messages.append(AIMessage(content=response.content))