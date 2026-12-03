
import streamlit as st
import streamlit.components.v1 as components
import argostranslate.translate
import base64
import argostranslate.package

def install_translation_model():

    installed = argostranslate.translate.get_installed_languages()

    if any(lang.code == "hi" for lang in installed):
        translation = argostranslate.translate.get_translation_from_codes("en", "hi")

        if translation is not None:
            return

    argostranslate.package.update_package_index()

    packages = argostranslate.package.get_available_packages()

    package = next(
        (p for p in packages if p.from_code == "en" and p.to_code == "hi"),
        None
    )

    if package is None:
        raise RuntimeError("English-Hindi model not found.")

    download_path = package.download()
    argostranslate.package.install_from_path(download_path)


install_translation_model()

# ---------------------------------
# PAGE CONFIGURATION
# ---------------------------------

st.set_page_config(
    page_title="Language Translator",
    page_icon="🌍",
    layout="centered"
)

# ---------------------------------
# LANGUAGE CONFIGURATION
# ---------------------------------

speech_languages = {
    "en": "en-US",
    "hi": "hi-IN",
    "fr": "fr-FR",
    "de": "de-DE",
    "es": "es-ES",
    "ja": "ja-JP",
    "zh": "zh-CN",
    "ar": "ar-SA",
    "ru": "ru-RU",
    "it": "it-IT",
    "pt": "pt-PT",
    "bn": "bn-IN",
    "ur": "ur-PK"
}

# ---------------------------------
# GET INSTALLED LANGUAGES
# ---------------------------------

installed_languages = (
    argostranslate.translate.get_installed_languages()
)

available_pairs = []

for source_lang in installed_languages:
    for target_lang in installed_languages:

        if source_lang.code == target_lang.code:
            continue

        translation = (
            argostranslate.translate.get_translation_from_codes(
                source_lang.code,
                target_lang.code
            )
        )

        if translation is not None:
            available_pairs.append(
                (source_lang, target_lang)
            )

if not available_pairs:
    st.error(
        "No translation models are installed. "
        "Please install a language model first."
    )
    st.stop()

# ---------------------------------
# CUSTOM CSS
# ---------------------------------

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
    border-radius: 20px;
    color: white;
    text-align: center;
    margin-bottom: 30px;
}

.hero h1 {
    color: white;
    font-size: 34px;
}

.hero p {
    color: white;
    font-size: 16px;
}

.stButton button {
    background: linear-gradient(90deg, #2563eb, #7c3aed);
    color: white;
    border-radius: 10px;
    border: none;
    min-height: 45px;
    font-weight: bold;
}

.footer {
    text-align: center;
    color: #64748b;
    padding: 20px;
}

</style>
""", unsafe_allow_html=True)

# ---------------------------------
# HEADER
# ---------------------------------

st.markdown("""
<div class="hero">
    <h1>🌍 Language Translator</h1>
    <p>Break language barriers with smart translation</p>
    <p>CodeAlpha AI Internship Project</p>
</div>
""", unsafe_allow_html=True)

# ---------------------------------
# LANGUAGE SELECTION
# ---------------------------------

source_names = sorted(
    set(pair[0].name for pair in available_pairs)
)

default_source = (
    "English" if "English" in source_names
    else source_names[0]
)

col1, col2 = st.columns(2)

with col1:
    source_name = st.selectbox(
        "From Language",
        source_names,
        index=source_names.index(default_source)
    )

target_names = sorted(
    set(
        pair[1].name
        for pair in available_pairs
        if pair[0].name == source_name
    )
)

default_target = (
    "Hindi" if "Hindi" in target_names
    else target_names[0]
)

with col2:
    target_name = st.selectbox(
        "To Language",
        target_names,
        index=target_names.index(default_target)
    )

source_lang = next(
    lang for lang in installed_languages
    if lang.name == source_name
)

target_lang = next(
    lang for lang in installed_languages
    if lang.name == target_name
)

# ---------------------------------
# TEXT INPUT
# ---------------------------------

input_text = st.text_area(
    "✍️ Enter text to translate",
    height=150,
    max_chars=500,
    placeholder="Type your text here..."
)

# ---------------------------------
# TRANSLATION FUNCTION
# ---------------------------------

def translate_text(text, source_code, target_code):

    translation = (
        argostranslate.translate.get_translation_from_codes(
            source_code,
            target_code
        )
    )

    if translation is None:
        raise Exception(
            "Translation model is not installed for "
            "the selected languages."
        )

    result = translation.translate(text)

    if not result or not result.strip():
        raise Exception("No translation result was returned.")

    return result

# ---------------------------------
# TRANSLATE BUTTON
# ---------------------------------

if st.button(
    "🌐 Translate Now",
    use_container_width=True
):

    st.session_state.pop("translated_text", None)

    if not input_text.strip():

        st.warning("Please enter some text.")

    elif source_lang.code == target_lang.code:

        st.warning("Please select different languages.")

    else:

        try:

            with st.spinner("Translating your text..."):

                result = translate_text(
                    input_text,
                    source_lang.code,
                    target_lang.code
                )

                st.session_state["translated_text"] = result
                st.session_state["provider"] = "Argos Translate"
                st.session_state["translation_version"] = (
    st.session_state.get("translation_version", 0) + 1
)
                st.session_state["target_language"] = target_name
                st.session_state["speech_code"] = speech_languages.get(
                    target_lang.code,
                    target_lang.code
                )

                st.session_state["source_text"] = input_text

        except Exception as error:

            st.error("Translation failed.")
            st.caption(str(error))

# ---------------------------------
# TRANSLATED RESULT
# ---------------------------------

if "translated_text" in st.session_state:

    translated_text = st.session_state["translated_text"]

    target_language = st.session_state["target_language"]

    speech_code = st.session_state["speech_code"]

    st.success("Translation completed successfully!")

    st.markdown("### 📝 Translated Result")

    st.text_area(
        "Your translated text:",
        value=translated_text,
        height=150,
        disabled=True,
         key=f"translation_output_{st.session_state['translation_version']}"
    )

    st.caption(
        "Translation provider: "
        + st.session_state["provider"]
    )

    # ---------------------------------
    # COPY AND TEXT TO SPEECH
    # ---------------------------------

    encoded_text = base64.b64encode(
        translated_text.encode("utf-8")
    ).decode("ascii")

    html_code = """
    <div style="display:flex;gap:10px;">

        <button onclick="copyTranslation()"
        style="flex:1;padding:13px;background:#2563eb;
        color:white;border:0;border-radius:9px;
        cursor:pointer;font-size:15px;">
        📋 Copy Translation
        </button>

        <button onclick="speakTranslation()"
        style="flex:1;padding:13px;background:#7c3aed;
        color:white;border:0;border-radius:9px;
        cursor:pointer;font-size:15px;">
        🔊 Listen
        </button>

    </div>

    <p id="message" style="font-size:13px;color:green;"></p>

    <script>

    const encoded = "__ENCODED__";
    const speechLang = "__SPEECH__";

    const bytes = Uint8Array.from(
        atob(encoded),
        c => c.charCodeAt(0)
    );

    const translated = new TextDecoder().decode(bytes);

    function copyTranslation() {

        navigator.clipboard.writeText(translated)
        .then(() => {
            document.getElementById("message").innerText =
            "Translation copied successfully!";
        })
        .catch(() => {
            document.getElementById("message").innerText =
            "Copy unavailable in this browser.";
        });

    }

    function speakTranslation() {

        if (!("speechSynthesis" in window)) {
            document.getElementById("message").innerText =
            "Speech is not supported in this browser.";
            return;
        }

        window.speechSynthesis.cancel();

        const speech = new SpeechSynthesisUtterance(translated);

        speech.lang = speechLang;
        speech.rate = 0.9;

        window.speechSynthesis.speak(speech);

        document.getElementById("message").innerText =
        "Playing translated text...";

    }

    </script>
    """

    html_code = html_code.replace(
        "__ENCODED__",
        encoded_text
    )

    html_code = html_code.replace(
        "__SPEECH__",
        speech_code
    )

    components.html(html_code, height=85)

    # ---------------------------------
    # DOWNLOAD TRANSLATION
    # ---------------------------------

    st.download_button(
        label="⬇️ Download Translation",
        data=translated_text,
        file_name="translated_text.txt",
        mime="text/plain",
        use_container_width=True
    )

# ---------------------------------
# FOOTER
# ---------------------------------

st.divider()

st.markdown("""
<div class="footer">
    <b>CodeAlpha AI Internship</b><br>
    Language Translation Tool<br>
    Built with Python and Streamlit
</div>
""", unsafe_allow_html=True)

