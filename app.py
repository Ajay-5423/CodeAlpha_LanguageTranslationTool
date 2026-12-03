
import streamlit as st
from deep_translator import MyMemoryTranslator
import streamlit.components.v1 as components
import base64

# Page configuration
st.set_page_config(
    page_title="Language Translator",
    page_icon="🌍",
    layout="centered"
)

# Custom CSS
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #eef5ff, #f8fbff);
}
.main .block-container {
    max-width: 900px;
    padding-top: 2rem;
}
.hero {
    background: linear-gradient(120deg, #2563eb, #7c3aed);
    padding: 30px;
    border-radius: 18px;
    color: white;
    text-align: center;
    margin-bottom: 25px;
}
.hero h1 {
    color: white;
    font-size: 34px;
}
.hero p {
    color: white;
    font-size: 16px;
}
.result-box {
    background: white;
    border: 1px solid #dbeafe;
    border-radius: 15px;
    padding: 20px;
    margin-top: 15px;
}
.stButton button {
    background: linear-gradient(90deg, #2563eb, #7c3aed);
    color: white;
    border-radius: 10px;
    border: none;
    min-height: 45px;
    font-weight: bold;
}
footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="hero">
    <h1>🌍 Language Translator</h1>
    <p>Break language barriers with smart translation</p>
    <p>CodeAlpha AI Internship Project</p>
</div>
""", unsafe_allow_html=True)

# Supported languages
languages = {
    "English": "en-GB",
    "Hindi": "hi-IN",
    "French": "fr-FR",
    "German": "de-DE",
    "Spanish": "es-ES",
    "Japanese": "ja-JP",
    "Chinese": "zh-CN",
    "Arabic": "ar-SA",
    "Russian": "ru-RU",
    "Italian": "it-IT",
    "Portuguese": "pt-PT",
    "Bengali": "bn-IN",
    "Urdu": "ur-PK"
}

# Language selection
col1, col2 = st.columns(2)

with col1:
    source = st.selectbox(
        "From Language",
        list(languages.keys())
    )

with col2:
    target = st.selectbox(
        "To Language",
        list(languages.keys()),
        index=1
    )

# Input text
input_text = st.text_area(
    "✍️ Enter text to translate",
    height=150,
    max_chars=500,
    placeholder="Type your text here..."
)

# Translate button
if st.button("🌐 Translate Now", use_container_width=True):

    if not input_text.strip():
        st.warning("Please enter some text.")

    elif source == target:
        st.warning("Please select different languages.")

    else:
        try:
            with st.spinner("Translating your text..."):

                translator = MyMemoryTranslator(
                    source=languages[source],
                    target=languages[target]
                )

                result = translator.translate(input_text)

                st.session_state["translated_text"] = result
                st.session_state["translated_language"] = languages[target]

            st.success("Translation completed successfully!")

        except Exception as error:
            st.session_state.pop("translated_text", None)
            st.error("Translation service is unavailable. Please try again.")
            st.caption(str(error))

# Display translated result
if "translated_text" in st.session_state:

    translated_text = st.session_state["translated_text"]
    target_code = st.session_state["translated_language"]

    st.markdown("### 📝 Translated Result")

    st.text_area(
        "Your translated text:",
        value=translated_text,
        height=150,
        disabled=True
    )

    # Copy and speech controls
    copy_col, speech_col = st.columns(2)

    # Encode text safely for JavaScript
    encoded_text = base64.b64encode(
        translated_text.encode("utf-8")
    ).decode("ascii")

    components.html(f"""
    <div style="display:flex; gap:10px;">
      <button onclick="copyText()"
        style="flex:1;padding:12px;background:#2563eb;color:white;
        border:0;border-radius:9px;cursor:pointer;font-size:15px;">
        📋 Copy Translation
      </button>
      <button onclick="speakText()"
        style="flex:1;padding:12px;background:#7c3aed;color:white;
        border:0;border-radius:9px;cursor:pointer;font-size:15px;">
        🔊 Listen
      </button>
    </div>
    <p id="message" style="font-size:13px;color:green;"></p>

    <script>
    const encoded = "{encoded_text}";
    const bytes = Uint8Array.from(atob(encoded), c => c.charCodeAt(0));
    const translated = new TextDecoder().decode(bytes);

    function copyText() {{
        const area = document.createElement("textarea");
        area.value = translated;
        document.body.appendChild(area);
        area.select();
        try {{
            document.execCommand("copy");
            document.getElementById("message").innerText =
                "Translation copied!";
        }} catch (e) {{
            document.getElementById("message").innerText =
                "Copy not supported in this browser.";
        }}
        area.remove();
    }}

    function speakText() {{
        if (!("speechSynthesis" in window)) {{
            document.getElementById("message").innerText =
                "Speech is not supported by this browser.";
            return;
        }}

        window.speechSynthesis.cancel();
        const speech = new SpeechSynthesisUtterance(translated);
        speech.lang = "{target_code}";
        speech.rate = 0.9;
        window.speechSynthesis.speak(speech);

        document.getElementById("message").innerText =
            "Playing translated text...";
    }}
    </script>
    """, height=90)

# Footer
st.divider()

st.markdown("""
<div style="text-align:center;color:#64748b;padding:15px;">
    <b>CodeAlpha AI Internship</b><br>
    Language Translation Tool | Built with Python & Streamlit
</div>
""", unsafe_allow_html=True)
