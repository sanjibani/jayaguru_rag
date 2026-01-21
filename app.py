import streamlit as st
import os
import speech_recognition as sr
from gtts import gTTS
from io import BytesIO
import time
from rag_engine import get_rag_chain

st.set_page_config(page_title="Thakur Nigamananda Bot", page_icon="🙏")

# Custom CSS for "Saffron/Spiritual" vibe
st.markdown("""
<style>
    .stApp {
        background-color: #FFF8E7;
    }
    .stChatMessage {
        background-color: #FFFFFF;
        border-radius: 10px;
        padding: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .stButton>button {
        background-color: #FF9933;
        color: white;
        border-radius: 20px;
        border: none;
    }
    .stButton>button:hover {
        background-color: #E68A00;
    }
</style>
""", unsafe_allow_html=True)

st.title("🙏 Thakur Nigamananda")
st.markdown("**'Chat with the Master' - Ask about life, spirituality, and yoga.**")

# Initialize Chat History
if "messages" not in st.session_state:
    st.session_state.messages = []

# Initialize RAG Chain (Lazy load)
@st.cache_resource
def load_chain():
    return get_rag_chain()

try:
    chain = load_chain()
except Exception as e:
    st.error(f"Failed to load RAG engine. Make sure Ollama is running and data is ingested. Error: {e}")
    chain = None

# Display Chat History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if "audio" in message:
            st.audio(message["audio"], format="audio/mp3")

# Function to handle response generation
def generate_response(prompt):
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        
        if chain:
            try:
                full_response = chain.invoke(prompt)
                message_placeholder.markdown(full_response)
                
                # TTS
                tts = gTTS(text=full_response, lang='en') # Autodetect or default to en, gTTS has lang detection? No, need to specify. 
                # Improving language detection or defaulting to 'en' (which handles indic scripts poorly in TTS sometimes, but gTTS is okay).
                # Actually gTTS needs lang code. For now default 'en' or maybe 'hi'/'bn'. 
                # Let's try to detect or just map based on prompt script? 
                # For simplicity, we'll stick to 'en' (fallback) or add a selector.
                
                audio_fp = BytesIO()
                tts.write_to_fp(audio_fp)
                st.audio(audio_fp, format='audio/mp3')
                
                st.session_state.messages.append({"role": "assistant", "content": full_response, "audio": audio_fp})
            except Exception as e:
                error_msg = f"Error generating response: {e}"
                message_placeholder.markdown(error_msg)
                st.session_state.messages.append({"role": "assistant", "content": error_msg})
        else:
             st.warning("System not ready.")

# Text Input
if prompt := st.chat_input("Ask a question..."):
    generate_response(prompt)

# Voice Input Sidebar
with st.sidebar:
    st.header("Voice Settings")
    if st.button("🎤 Record Question"):
        r = sr.Recognizer()
        with sr.Microphone() as source:
            st.info("Listening... Speak now.")
            try:
                audio = r.listen(source, timeout=5, phrase_time_limit=10)
                st.success("Processing audio...")
                text = r.recognize_google(audio)
                st.info(f"You said: {text}")
                generate_response(text)
            except sr.UnknownValueError:
                st.error("Could not understand audio.")
            except sr.RequestError as e:
                st.error(f"Could not request results; {e}")
            except Exception as e:
                 st.error(f"Microphone error: {e}")

    st.markdown("---")
    st.markdown("*Requires Ollama running in background.*")
