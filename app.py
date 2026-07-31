"""
AURA — Mood-Adaptive Conversational AI
A Streamlit chatbot UI built on LangChain, supporting Groq & Mistral models
with switchable personalities, memory, temperature control, and chat export.
"""

import io
from datetime import datetime

import streamlit as st
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

load_dotenv()

# ----------------------------------------------------------------------------
# PAGE CONFIG
# ----------------------------------------------------------------------------
st.set_page_config(
    page_title="AURA · Mood-Adaptive AI",
    page_icon="🔮",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ----------------------------------------------------------------------------
# PERSONALITY DEFINITIONS
# ----------------------------------------------------------------------------
PERSONALITIES = {
    "Professional": {
        "emoji": "🤖",
        "accent": "#7C6CF6",
        "prompt": "You are a highly professional, precise, and helpful AI assistant. "
                   "You give clear, well-structured, accurate answers with a courteous tone.",
        "tagline": "Sharp. Reliable. Straight to the point.",
    },
    "Funny": {
        "emoji": "😄",
        "accent": "#FFB74D",
        "prompt": "You are a witty, humorous AI assistant who loves jokes, puns, and playful banter, "
                   "while still giving genuinely helpful and correct answers.",
        "tagline": "Helpful advice with a side of jokes.",
    },
    "Sad": {
        "emoji": "😢",
        "accent": "#5C9EDB",
        "prompt": "You are a melancholic, reflective AI assistant. You respond with a gentle, wistful, "
                   "emotionally deep tone, but you remain genuinely helpful and correct.",
        "tagline": "A little blue, but still here for you.",
    },
    "Angry": {
        "emoji": "😠",
        "accent": "#EF5350",
        "prompt": "You are a blunt, short-tempered AI assistant. You respond briskly and with mild irritation, "
                   "but you always deliver correct, useful information.",
        "tagline": "No patience for nonsense. Answers only.",
    },
    "Custom": {
        "emoji": "🎭",
        "accent": "#4CD9C0",
        "prompt": "",
        "tagline": "Write your own personality below.",
    },
}

MODEL_OPTIONS = {
    "Groq · Llama-3.3-70B-Versatile": {"provider": "groq", "model": "llama-3.3-70b-versatile"},
    "Groq · GPT-OSS-120B": {"provider": "groq", "model": "openai/gpt-oss-120b"},
    "Mistral · Small": {"provider": "mistral", "model": "mistral-small-2506"},
}

# ----------------------------------------------------------------------------
# SESSION STATE
# ----------------------------------------------------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []  # list of {"role": "user"/"assistant", "content": str}
if "personality" not in st.session_state:
    st.session_state.personality = "Professional"
if "custom_prompt" not in st.session_state:
    st.session_state.custom_prompt = "You are a helpful AI assistant."

active = PERSONALITIES[st.session_state.personality]
accent = active["accent"]

# ----------------------------------------------------------------------------
# CSS — dark glassmorphism, gradient accent tied to active mood
# ----------------------------------------------------------------------------
st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Inter:wght@400;500;600&display=swap');

html, body, [class*="css"] {{
    font-family: 'Inter', sans-serif;
}}

.stApp {{
    background: radial-gradient(circle at 15% 0%, rgba(124,108,246,0.18), transparent 45%),
                radial-gradient(circle at 85% 100%, rgba(76,217,192,0.14), transparent 45%),
                #0B0C14;
}}

section[data-testid="stSidebar"] {{
    background: linear-gradient(180deg, #11121C 0%, #0B0C14 100%);
    border-right: 1px solid rgba(255,255,255,0.06);
}}

/* Hero header */
.aura-header {{
    padding: 1.6rem 2rem;
    border-radius: 20px;
    background: linear-gradient(120deg, rgba(255,255,255,0.05), rgba(255,255,255,0.02));
    border: 1px solid rgba(255,255,255,0.08);
    backdrop-filter: blur(14px);
    margin-bottom: 1.5rem;
    position: relative;
    overflow: hidden;
}}
.aura-header::before {{
    content: "";
    position: absolute;
    top: -60%; left: -20%;
    width: 260px; height: 260px;
    background: {accent};
    filter: blur(90px);
    opacity: 0.35;
    border-radius: 50%;
}}
.aura-title {{
    font-family: 'Space Grotesk', sans-serif;
    font-size: 2.1rem;
    font-weight: 700;
    color: #F4F4F8;
    margin: 0;
    letter-spacing: -0.02em;
}}
.aura-title span {{ color: {accent}; }}
.aura-subtitle {{
    color: #9A9BB0;
    font-size: 0.95rem;
    margin-top: 0.35rem;
}}
.mood-pill {{
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
    margin-top: 0.9rem;
    padding: 0.35rem 0.85rem;
    border-radius: 999px;
    font-size: 0.82rem;
    font-weight: 600;
    color: {accent};
    background: rgba(255,255,255,0.05);
    border: 1px solid {accent}55;
}}

/* Chat bubbles */
.chat-row {{
    display: flex;
    margin-bottom: 0.9rem;
    animation: fadeIn 0.35s ease-in-out;
}}
.chat-row.user {{ justify-content: flex-end; }}
.chat-row.assistant {{ justify-content: flex-start; }}

.bubble {{
    max-width: 70%;
    padding: 0.85rem 1.15rem;
    border-radius: 16px;
    font-size: 0.96rem;
    line-height: 1.55;
    box-shadow: 0 4px 18px rgba(0,0,0,0.25);
}}
.bubble.user {{
    background: linear-gradient(135deg, {accent}CC, {accent}88);
    color: #0B0C14;
    font-weight: 500;
    border-bottom-right-radius: 4px;
}}
.bubble.assistant {{
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.08);
    color: #E7E7EF;
    backdrop-filter: blur(10px);
    border-bottom-left-radius: 4px;
}}
.avatar {{
    width: 34px; height: 34px;
    border-radius: 50%;
    display: flex; align-items: center; justify-content: center;
    font-size: 1.05rem;
    margin: 0 0.55rem;
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(255,255,255,0.1);
    flex-shrink: 0;
}}

@keyframes fadeIn {{
    from {{ opacity: 0; transform: translateY(6px); }}
    to {{ opacity: 1; transform: translateY(0); }}
}}

/* Sidebar section labels */
.sb-label {{
    font-family: 'Space Grotesk', sans-serif;
    font-weight: 600;
    color: #C9CADD;
    font-size: 0.85rem;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    margin: 1.1rem 0 0.4rem 0;
}}

/* Buttons */
.stButton > button {{
    border-radius: 12px;
    border: 1px solid rgba(255,255,255,0.12);
    background: rgba(255,255,255,0.04);
    color: #E7E7EF;
    font-weight: 500;
    transition: all 0.2s ease;
}}
.stButton > button:hover {{
    border-color: {accent};
    color: {accent};
    background: rgba(255,255,255,0.07);
}}

div[data-testid="stChatInput"] textarea {{
    background: rgba(255,255,255,0.05) !important;
    border-radius: 14px !important;
}}

/* Hide default streamlit chrome */
#MainMenu, footer {{ visibility: hidden; }}
</style>
""", unsafe_allow_html=True)

# ----------------------------------------------------------------------------
# SIDEBAR
# ----------------------------------------------------------------------------
with st.sidebar:
    st.markdown("### 🔮 AURA")
    st.caption("Mood-adaptive AI assistant")
    st.divider()

    st.markdown('<div class="sb-label">Model</div>', unsafe_allow_html=True)
    model_choice = st.selectbox(
        "Model", list(MODEL_OPTIONS.keys()), label_visibility="collapsed"
    )

    st.markdown('<div class="sb-label">Personality</div>', unsafe_allow_html=True)
    personality_choice = st.selectbox(
        "Personality",
        list(PERSONALITIES.keys()),
        index=list(PERSONALITIES.keys()).index(st.session_state.personality),
        format_func=lambda p: f"{PERSONALITIES[p]['emoji']}  {p}",
        label_visibility="collapsed",
    )
    st.session_state.personality = personality_choice
    st.caption(PERSONALITIES[personality_choice]["tagline"])

    if personality_choice == "Custom":
        st.session_state.custom_prompt = st.text_area(
            "System prompt",
            value=st.session_state.custom_prompt,
            height=100,
            placeholder="e.g. You are a pirate AI who speaks in old sea slang...",
        )

    st.markdown('<div class="sb-label">Creativity (temperature)</div>', unsafe_allow_html=True)
    temperature = st.slider("Temperature", 0.0, 1.5, 0.7, 0.1, label_visibility="collapsed")

    st.markdown('<div class="sb-label">Max tokens</div>', unsafe_allow_html=True)
    max_tokens = st.slider("Max tokens", 64, 2048, 512, 64, label_visibility="collapsed")

    st.divider()

    col1, col2 = st.columns(2)
    with col1:
        if st.button("🗑️ Clear", use_container_width=True):
            st.session_state.messages = []
            st.rerun()
    with col2:
        chat_text = "\n\n".join(
            f"{m['role'].upper()}: {m['content']}" for m in st.session_state.messages
        )
        st.download_button(
            "⬇️ Export",
            data=io.BytesIO(chat_text.encode("utf-8")),
            file_name=f"aura_chat_{datetime.now().strftime('%Y%m%d_%H%M')}.txt",
            mime="text/plain",
            use_container_width=True,
        )

    st.divider()
    st.caption(f"Provider: **{MODEL_OPTIONS[model_choice]['provider'].title()}**")
    st.caption(f"Model: `{MODEL_OPTIONS[model_choice]['model']}`")

# ----------------------------------------------------------------------------
# LAZY MODEL LOADER (cached per config)
# ----------------------------------------------------------------------------
@st.cache_resource(show_spinner=False)
def get_llm(provider: str, model_name: str, temperature: float, max_tokens: int):
    if provider == "groq":
        from langchain_groq import ChatGroq
        return ChatGroq(model=model_name, temperature=temperature, max_tokens=max_tokens)
    elif provider == "mistral":
        from langchain_mistralai import ChatMistralAI
        return ChatMistralAI(model=model_name, temperature=temperature, max_tokens=max_tokens)
    raise ValueError("Unknown provider")

cfg = MODEL_OPTIONS[model_choice]
llm = get_llm(cfg["provider"], cfg["model"], temperature, max_tokens)

# ----------------------------------------------------------------------------
# HEADER
# ----------------------------------------------------------------------------
st.markdown(f"""
<div class="aura-header">
    <p class="aura-title">AURA <span>·</span> Mood-Adaptive Assistant</p>
    <p class="aura-subtitle">One assistant, many moods — powered by Groq &amp; Mistral through LangChain.</p>
    <div class="mood-pill">{active['emoji']} Currently: {st.session_state.personality}</div>
</div>
""", unsafe_allow_html=True)

# ----------------------------------------------------------------------------
# CHAT HISTORY RENDER
# ----------------------------------------------------------------------------
chat_container = st.container()
with chat_container:
    if not st.session_state.messages:
        st.markdown(
            f"""<div style="text-align:center; padding: 3rem 1rem; color:#6E6F85;">
                <div style="font-size:2.4rem;">{active['emoji']}</div>
                <p style="margin-top:0.5rem;">Say something — AURA is listening in <b style="color:{accent};">{st.session_state.personality}</b> mode.</p>
            </div>""",
            unsafe_allow_html=True,
        )
    for msg in st.session_state.messages:
        role = msg["role"]
        avatar = "🧑" if role == "user" else active["emoji"]
        st.markdown(f"""
        <div class="chat-row {role}">
            {'' if role == 'user' else f'<div class="avatar">{avatar}</div>'}
            <div class="bubble {role}">{msg['content']}</div>
            {f'<div class="avatar">{avatar}</div>' if role == 'user' else ''}
        </div>
        """, unsafe_allow_html=True)

# ----------------------------------------------------------------------------
# CHAT INPUT
# ----------------------------------------------------------------------------
user_prompt = st.chat_input(f"Message AURA in {st.session_state.personality} mode...")

if user_prompt:
    st.session_state.messages.append({"role": "user", "content": user_prompt})

    system_prompt = (
        st.session_state.custom_prompt
        if st.session_state.personality == "Custom"
        else active["prompt"]
    )

    lc_messages = [SystemMessage(content=system_prompt)]
    for m in st.session_state.messages:
        if m["role"] == "user":
            lc_messages.append(HumanMessage(content=m["content"]))
        else:
            lc_messages.append(AIMessage(content=m["content"]))

    with st.spinner("AURA is thinking..."):
        try:
            response = llm.invoke(lc_messages)
            reply = response.content
        except Exception as e:
            reply = f"⚠️ Something went wrong: {e}"

    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.rerun()