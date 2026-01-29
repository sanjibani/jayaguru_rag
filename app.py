import streamlit as st
import os
import base64
from rag_engine import get_rag_chain

# --- API Key Handling for Streamlit Cloud ---
# Ensure OPENAI_API_KEY is set in environment for LangChain/OpenAI to find
if "OPENAI_API_KEY" not in os.environ and "OPENAI_API_KEY" in st.secrets:
    os.environ["OPENAI_API_KEY"] = st.secrets["OPENAI_API_KEY"]

# Offline fallback for transliteration
try:
    from indic_transliteration import sanscript
    from indic_transliteration.sanscript import transliterate
    TRANSLITERATION_AVAILABLE = True
except ImportError:
    TRANSLITERATION_AVAILABLE = False

# --- Page Config ---
st.set_page_config(
    page_title="Divine Dialogue",
    page_icon="🕉️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --- UI Text Translations ---
UI_TEXT = {
    "english": {
        "header_title": "Swami Nigamananda",
        "status": "ONLINE",
        "wisdom_title": "Daily Wisdom",
        "wisdom_quote": '"Real peace is not the absence of conflict, but the presence of God within your own heart."',
        "date_badge": "Today",
        "welcome_msg": "Welcome, seeker. The path to truth begins with a single, sincere question. What guidance do you seek?",
        "input_placeholder": "Type message...",
        "guru_name": "Swami",
        "user_name": "You",
        "language_label": "Language",
    },
    "odia": {
        "header_title": "ସ୍ୱାମୀ ନିଗମାନନ୍ଦ",
        "status": "ଅନଲାଇନ୍",
        "wisdom_title": "ଦୈନିକ ଜ୍ଞାନ",
        "wisdom_quote": '"ପ୍ରକୃତ ଶାନ୍ତି ହେଉଛି ନିଜ ହୃଦୟରେ ଭଗବାନଙ୍କ ଉପସ୍ଥିତି।"',
        "date_badge": "ଆଜି",
        "welcome_msg": "ସ୍ୱାଗତ, ସାଧକ। ସତ୍ୟର ପଥ ଏକ ଆନ୍ତରିକ ପ୍ରଶ୍ନରୁ ଆରମ୍ଭ ହୁଏ। ତୁମେ କେଉଁ ମାର୍ଗଦର୍ଶନ ଚାହୁଁଛ?",
        "input_placeholder": "ବାର୍ତ୍ତା ଲେଖନ୍ତୁ...",
        "guru_name": "ସ୍ୱାମୀ",
        "user_name": "ଆପଣ",
        "language_label": "ଭାଷା",
    }
}

# --- Helper Function to Encode Image ---
def get_image_base64(image_path):
    """Convert local image to base64 for embedding"""
    with open(image_path, "rb") as img_file:
        return base64.b64encode(img_file.read()).decode()

# --- Assets ---
# Convert local avatar image to base64 data URI
try:
    avatar_b64 = get_image_base64("swami_avatar.jpg")
    GURU_AVATAR = f"data:image/jpeg;base64,{avatar_b64}"
except FileNotFoundError:
    # Fallback to online image if local file not found
    GURU_AVATAR = "https://www.nsspuri.org/assets/PremikaGuru1.jpg"

# --- Session State Initialization ---
if "language" not in st.session_state:
    st.session_state.language = "english"
if "messages" not in st.session_state:
    st.session_state.messages = []
if "transliteration_input" not in st.session_state:
    st.session_state.transliteration_input = ""

# Get current language text
text = UI_TEXT[st.session_state.language]

# --- Custom CSS ---
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@400;700&family=Outfit:wght@300;400;500;700&display=swap');

    :root {
        --bg-color: #FFF9E6; /* Slightly darker cream for better contrast */
        --accent-color: #D97706; /* Darker saffron for better visibility */
        --text-primary: #1F2937; /* Dark gray instead of light gray */
        --text-secondary: #6B7280; /* Medium gray */
        --chat-user-bg: #FEF3C7; /* Warmer user bubble */
        --chat-bot-bg: #FFFFFF;
        --border-color: #E5E7EB;
    }

    .stApp {
        background-color: var(--bg-color);
        font-family: 'Outfit', sans-serif;
        color: var(--text-primary);
    }
    
    header {visibility: hidden;}
    
    .mobile-header {
        display: flex;
        align-items: center;
        justify-content: space-between;
        background-color: var(--bg-color);
        padding: 10px 0;
        margin-bottom: 10px;
        position: sticky;
        top: 0;
        z-index: 99;
        border-bottom: 1px solid var(--border-color);
    }
    
    .header-content {
        text-align: center;
        flex-grow: 1;
    }
    
    .header-title {
        font-family: 'Cinzel', serif;
        font-weight: 700;
        font-size: 1.1rem;
        color: #92400E; /* Dark amber for header */
        margin: 0;
    }
    
    .header-status {
        font-size: 0.7rem;
        color: #059669; /* Darker green for better contrast */
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 4px;
        margin-top: 2px;
        font-weight: 600;
    }
    
    .menu-icon {
        font-size: 1.5rem;
        cursor: pointer;
        padding: 0 15px;
        color: var(--text-primary);
    }

    .wisdom-card {
        background: white;
        border-radius: 12px;
        padding: 15px;
        margin-bottom: 20px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.08);
        border-left: 4px solid var(--accent-color);
    }
    
    .wisdom-header {
        display: flex;
        align-items: center;
        gap: 5px;
        font-size: 0.75rem;
        color: var(--accent-color);
        font-weight: 700;
        letter-spacing: 1px;
        margin-bottom: 8px;
        text-transform: uppercase;
    }
    
    .wisdom-text {
        font-family: 'Cinzel', serif;
        font-size: 0.95rem;
        color: #374151; /* Darker text for readability */
        font-style: italic;
        line-height: 1.6;
    }

    .date-divider {
        display: flex;
        justify-content: center;
        margin: 15px 0;
    }
    
    .date-badge {
        background-color: rgba(255,255,255,0.9);
        border: 1px solid var(--border-color);
        border-radius: 20px;
        padding: 4px 12px;
        font-size: 0.7rem;
        color: var(--text-secondary);
        font-weight: 500;
    }

    .chat-row {
        display: flex;
        margin-bottom: 20px;
        align-items: flex-start;
    }
    
    .chat-row.user {
        justify-content: flex-end;
    }
    
    .avatar-img {
        width: 36px;
        height: 36px;
        border-radius: 50%;
        object-fit: cover;
        box-shadow: 0 2px 4px rgba(0,0,0,0.15);
        border: 2px solid white;
    }
    
    .avatar-badge {
        width: 36px;
        height: 36px;
        border-radius: 50%;
        background-color: #D97706; /* Darker amber badge */
        color: white;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 0.6rem;
        font-weight: 700;
        box-shadow: 0 2px 4px rgba(0,0,0,0.15);
    }
    
    .bubble {
        padding: 16px;
        border-radius: 18px;
        font-size: 0.95rem;
        line-height: 1.6;
        box-shadow: 0 2px 6px rgba(0,0,0,0.08);
        max-width: 85%;
    }
    
    .bubble-assistant {
        background-color: var(--chat-bot-bg);
        margin-left: 10px;
        border-top-left-radius: 4px;
        color: var(--text-primary);
        border: 1px solid var(--border-color);
    }
    
    .bubble-user {
        background-color: var(--chat-user-bg);
        margin-right: 10px;
        border-top-right-radius: 4px;
        color: var(--text-primary);
        border: 1px solid #FDE68A;
    }
    
    .name-label {
        font-size: 0.7rem;
        font-weight: 600;
        color: var(--accent-color);
        margin-bottom: 4px;
        display: block;
    }
    
    .language-selector {
        position: absolute;
        right: 10px;
        top: 10px;
        z-index: 100;
    }
    
    /* Streamlit selectbox styling */
    div[data-baseweb="select"] > div {
        background-color: white !important;
        border: 1px solid var(--border-color) !important;
        border-radius: 8px !important;
        color: var(--text-primary) !important;
    }
    
    /* Input fields */
    .stTextInput input {
        background-color: white !important;
        border: 2px solid var(--border-color) !important;
        border-radius: 25px !important;
        color: var(--text-primary) !important;
        font-size: 16px !important;
        padding: 12px 20px !important;
    }
    
    .stTextInput input:focus {
        border-color: var(--accent-color) !important;
        box-shadow: 0 0 0 3px rgba(217, 119, 6, 0.1) !important;
    }
    
    .stTextInput input::placeholder {
        color: var(--text-secondary) !important;
        opacity: 0.7;
    }
    
    /* Form button */
    .stButton > button {
        background-color: var(--accent-color) !important;
        color: white !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 12px 20px !important;
        font-weight: 600 !important;
        box-shadow: 0 2px 6px rgba(217, 119, 6, 0.3) !important;
    }
    
    .stButton > button:hover {
        background-color: #B45309 !important;
        box-shadow: 0 4px 12px rgba(217, 119, 6, 0.4) !important;
    }
    
    /* Chat input (if using st.chat_input) */
    .stChatInput textarea {
        border-radius: 25px !important;
        border: 2px solid var(--border-color) !important;
        background-color: white !important;
        color: var(--text-primary) !important;
        box-shadow: 0 2px 10px rgba(0,0,0,0.08) !important;
        font-size: 16px !important;
    }
    
    .stChatInput textarea:focus {
        border-color: var(--accent-color) !important;
        box-shadow: 0 0 0 3px rgba(217, 119, 6, 0.1) !important;
    }
    
    .stChatInput textarea::placeholder {
        color: var(--text-secondary) !important;
    }
</style>
""", unsafe_allow_html=True)

# --- Mobile Header with Language Selector ---
st.markdown(f"""
<div class="mobile-header">
    <div class="menu-icon">≡</div>
    <div class="header-content">
        <div style="display: flex; flex-direction: column; align-items: center;">
            <img src="{GURU_AVATAR}" style="width: 24px; height: 24px; border-radius: 50%; margin-bottom: 4px;">
            <p class="header-title">{text["header_title"]}</p>
            <div class="header-status">● {text["status"]}</div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# --- Language Selector (Below Header on Mobile) ---
col_empty, col_lang, col_empty2 = st.columns([1, 2, 1])
with col_lang:
    language_options = {"English": "english", "ଓଡ଼ିଆ": "odia"}
    selected_lang = st.selectbox(
        text["language_label"],
        list(language_options.keys()),
        index=0 if st.session_state.language == "english" else 1,
        key="lang_selector",
        label_visibility="visible"
    )
    if language_options[selected_lang] != st.session_state.language:
        st.session_state.language = language_options[selected_lang]
        # Reset messages on language change
        st.session_state.messages = []
        st.rerun()

# Refresh text after potential language change
text = UI_TEXT[st.session_state.language]

# --- Daily Wisdom ---
st.markdown(f"""
<div class="wisdom-card">
    <div class="wisdom-header">
        <span>🔆</span> {text["wisdom_title"]}
    </div>
    <div class="wisdom-text">
        {text["wisdom_quote"]}
    </div>
</div>
""", unsafe_allow_html=True)

# --- Date Divider ---
st.markdown(f"""
<div class="date-divider">
    <div class="date-badge">{text["date_badge"]}</div>
</div>
""", unsafe_allow_html=True)

# --- Initialize Messages ---
if not st.session_state.messages:
    st.session_state.messages.append({
        "role": "assistant", 
        "content": text["welcome_msg"]
    })

# --- RAG Setup ---
@st.cache_resource
def load_chain(lang, api_key=None):
    return get_rag_chain(language=lang, openai_api_key=api_key)

try:
    # Retrieve API Key from Secrets or Env
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key and "OPENAI_API_KEY" in st.secrets:
        api_key = st.secrets["OPENAI_API_KEY"]

    chain = load_chain(st.session_state.language, api_key)
except Exception as e:
    st.error(f"Error loading RAG chain: {e}")
    chain = None

# --- Chat Rendering ---
for msg in st.session_state.messages:
    if msg["role"] == "assistant":
        st.markdown(f"""
        <div class="chat-row">
            <img src="{GURU_AVATAR}" class="avatar-img">
            <div class="bubble bubble-assistant">
                <span class="name-label">{text["guru_name"]}</span>
                {msg["content"]}
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div class="chat-row user">
            <div class="bubble bubble-user">
                {msg["content"]}
            </div>
            <div class="avatar-badge">{text["user_name"]}</div>
        </div>
        """, unsafe_allow_html=True)

# --- Transliteration Input for Odia ---
if st.session_state.language == "odia":
    # Google Input Tools Transliteration via JavaScript
    st.markdown("""
    <script type="text/javascript" src="https://www.google.com/jsapi"></script>
    <script type="text/javascript">
        google.load("elements", "1", {packages: "transliteration"});
        function onLoad() {
            var options = {
                sourceLanguage: google.elements.transliteration.LanguageCode.ENGLISH,
                destinationLanguage: [google.elements.transliteration.LanguageCode.ORIYA],
                shortcutKey: 'ctrl+g',
                transliterationEnabled: true
            };
            var control = new google.elements.transliteration.TransliterationControl(options);
            control.makeTransliteratable(['odia-input']);
        }
        google.setOnLoadCallback(onLoad);
    </script>
    """, unsafe_allow_html=True)

# --- Spacing for Input ---
st.markdown("<div style='height: 80px;'></div>", unsafe_allow_html=True)

# --- Input Area (Unified Chat Input for Both Languages) ---
prompt = st.chat_input(text["input_placeholder"])

if prompt:
    # For Odia: Transliterate if it's Roman script
    final_text = prompt
    if st.session_state.language == "odia" and TRANSLITERATION_AVAILABLE and prompt.isascii():
        try:
            # ITRANS to Oriya transliteration
            final_text = transliterate(prompt, sanscript.ITRANS, sanscript.ORIYA)
        except:
            final_text = prompt
    
    st.session_state.messages.append({"role": "user", "content": final_text})
    st.rerun()

# --- RAG Response Handling ---
if st.session_state.messages and st.session_state.messages[-1]["role"] == "user":
    with st.spinner("..."):
        if chain:
            try:
                response = chain.invoke(st.session_state.messages[-1]["content"])
                st.session_state.messages.append({"role": "assistant", "content": response})
                st.rerun()
            except Exception as e:
                st.error(f"Error: {e}")

# --- Sidebar ---
with st.sidebar:
    st.title("Settings")
    if st.button("Reset Chat"):
        st.session_state.messages = []
        st.rerun()
