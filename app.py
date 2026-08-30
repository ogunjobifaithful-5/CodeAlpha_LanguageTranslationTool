import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS
import io

# Page Setup
st.set_page_config(page_title="Pro Language Translator", page_icon="🌐", layout="centered")
st.title("🌐 AI Language Translator Pro")
st.caption("Powered by Google Translate, Streamlit & gTTS")

# Supported Languages
LANGUAGES = {
    "English": "en",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Italian": "it",
    "Portuguese": "pt",
    "Chinese (Simplified)": "zh-CN",
    "Japanese": "ja",
    "Arabic": "ar",
    "Russian": "ru",
    "Yoruba": "yo",
    "Hausa": "ha",
    "Igbo": "ig"
}

lang_names = list(LANGUAGES.keys())

# Language Selection & Swap Feature
col_src, col_swap, col_tgt = st.columns([4, 1, 4])

with col_src:
    src_lang = st.selectbox("From:", lang_names, index=0)

with col_tgt:
    tgt_lang = st.selectbox("To:", lang_names, index=1)

with col_swap:
    st.write(" ")
    st.write(" ")
    if st.button("🔄"):
        src_lang, tgt_lang = tgt_lang, src_lang

# File Upload Feature
uploaded_file = st.file_uploader("Or upload a .txt file to translate:", type=["txt"])
default_text = ""
if uploaded_file is not None:
    default_text = uploaded_file.read().decode("utf-8")

# Text Input Area
text_to_translate = st.text_area("Enter Text:", value=default_text, height=140, placeholder="Type or paste text here...")

# Character & Word Count Metrics
if text_to_translate:
    st.caption(f"📊 Metrics: {len(text_to_translate)} characters | {len(text_to_translate.split())} words")

# Process Translation
if st.button("Translate", type="primary", use_container_width=True):
    if not text_to_translate.strip():
        st.warning("Please enter text or upload a file first.")
    else:
        try:
            src_code = LANGUAGES[src_lang]
            tgt_code = LANGUAGES[tgt_lang]

            translated = GoogleTranslator(source=src_code, target=tgt_code).translate(text_to_translate)

            st.success("Translation Complete!")
            st.subheader("Result:")
            st.write(translated)

            # Text-to-Speech (Audio Feature)
            try:
                tts = gTTS(text=translated, lang=tgt_code)
                fp = io.BytesIO()
                tts.write_to_fp(fp)
                fp.seek(0)
                st.audio(fp, format="audio/mp3")
            except Exception:
                st.info("Audio preview is not supported for this language.")

            # Download File Feature
            st.download_button(
                label="📥 Download Translated Text",
                data=translated,
                file_name=f"translated_{tgt_code}.txt",
                mime="text/plain"
            )

        except Exception as e:
            st.error(f"Error processing translation: {e}")