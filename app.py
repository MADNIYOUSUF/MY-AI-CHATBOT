import streamlit as st
from groq import Groq


client = Groq(api_key="enter your api key")


st.set_page_config(page_title="AI Chatbot", page_icon="🤖", layout="centered")


st.markdown("""
<style>

/* Background */
.stApp {
    background: linear-gradient(135deg, #0d1117, #161b22, #1f2937);
    color: white;
    font-family: 'Segoe UI', sans-serif;
}

/* Glowing Title */
.glow-text {
    text-align: center;
    font-size: 42px;
    font-weight: bold;
    color: #38bdf8;
    text-shadow: 0 0 5px #38bdf8,
                 0 0 10px #38bdf8,
                 0 0 20px #0ea5e9,
                 0 0 40px #0ea5e9;
    margin-bottom: 10px;
}

/* Glowing assistant replies */
.glow-reply {
    color: #e0f2fe;
    text-shadow: 0 0 5px #38bdf8,
                 0 0 10px #38bdf8,
                 0 0 20px #6366f1;
    font-weight: 500;
}

/* Animated glowing button */
.glow-button {
    display: block;
    text-align: center;
    padding: 12px;
    margin: 10px auto 20px auto;
    width: 260px;
    border-radius: 25px;
    font-weight: bold;
    background: linear-gradient(90deg, #38bdf8, #818cf8);
    color: white;
    box-shadow: 0 0 10px #38bdf8, 0 0 20px #818cf8;
    animation: pulse 2s infinite;
}

@keyframes pulse {
    0% { box-shadow: 0 0 10px #38bdf8; }
    50% { box-shadow: 0 0 25px #818cf8; }
    100% { box-shadow: 0 0 10px #38bdf8; }
}

/* Chat Input */
[data-testid="stChatInput"] textarea {
    background-color: #0f172a !important;
    color: white !important;
    border-radius: 15px !important;
    border: 1px solid #334155 !important;
}

/* Buttons */
.stButton>button {
    background: linear-gradient(90deg, #38bdf8, #818cf8);
    color: white;
    border-radius: 10px;
    border: none;
    font-weight: bold;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #111827;
}

</style>
""", unsafe_allow_html=True)


particles_js = """
<script src="https://cdn.jsdelivr.net/npm/particles.js"></script>
<div id="particles-js"></div>
<script>
particlesJS("particles-js", {
  "particles": {
    "number": {"value": 60},
    "size": {"value": 3},
    "color": {"value": "#475569"},
    "line_linked": {"enable": true, "color": "#38bdf8"},
    "move": {"speed": 2}
  }
});
</script>
<style>
#particles-js {
  position: fixed;
  width: 100%;
  height: 100%;
  z-index: -1;
}
</style>
"""
st.components.v1.html(particles_js, height=0)


with st.sidebar:
    st.title("⚙ Bot Settings")
    temperature = st.slider("Creativity", 0.0, 1.0, 0.7)
    if st.button("🗑 Clear Chat"):
        st.session_state.messages = [
            {"role": "system", "content": "You are a helpful AI assistant."}
        ]
        st.rerun()


st.markdown('<div class="glow-text">⚡ MY CHATGPT</div>', unsafe_allow_html=True)
st.markdown('<div class="glow-button">🚀 Your AI Assistant is Ready</div>', unsafe_allow_html=True)


if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": "You are a helpful AI assistant."}
    ]


for msg in st.session_state.messages:
    if msg["role"] != "system":
        avatar = "🧑" if msg["role"] == "user" else "🤖"
        with st.chat_message(msg["role"], avatar=avatar):
            if msg["role"] == "assistant":
                st.markdown(f'<div class="glow-reply">{msg["content"]}</div>', unsafe_allow_html=True)
            else:
                st.markdown(msg["content"])


if prompt := st.chat_input("Ask me anything..."):
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user", avatar="🧑"):
        st.markdown(prompt)

    with st.chat_message("assistant", avatar="🤖"):
        with st.spinner("Thinking... ⚡"):
            completion = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=st.session_state.messages,
                temperature=temperature
            )
            reply = completion.choices[0].message.content
            st.markdown(f'<div class="glow-reply">{reply}</div>', unsafe_allow_html=True)

    st.session_state.messages.append({"role": "assistant", "content": reply})
