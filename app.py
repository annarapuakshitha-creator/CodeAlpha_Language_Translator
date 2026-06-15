import streamlit as st
from deep_translator import GoogleTranslator
import pyperclip

st.set_page_config(
    page_title="AI Language Translator",
    page_icon="🌍",
    layout="centered"
)

st.title("🌍 AI Language Translation Tool")

st.markdown("Translate text between multiple languages instantly.")

languages = {
    "English": "en",
    "Telugu": "te",
    "Hindi": "hi",
    "Tamil": "ta",
    "Kannada": "kn",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Japanese": "ja",
    "Chinese": "zh-CN"
}

if "history" not in st.session_state:
    st.session_state.history = []

text = st.text_area(
    "Enter Text",
    height=150,
    placeholder="Type text here..."
)

st.write(f"Characters: {len(text)}")

col1, col2 = st.columns(2)

with col1:
    source_lang = st.selectbox(
        "Source Language",
        list(languages.keys())
    )

with col2:
    target_lang = st.selectbox(
        "Target Language",
        list(languages.keys()),
        index=1
    )

translated = ""

if st.button("Translate"):

    if text.strip() == "":
        st.warning("Please enter some text.")
    else:

        translated = GoogleTranslator(
            source=languages[source_lang],
            target=languages[target_lang]
        ).translate(text)

        st.success("Translation Successful")

        st.text_area(
            "Translated Text",
            translated,
            height=150
        )

        st.session_state.history.append(
            f"{source_lang} → {target_lang}: {text[:50]}"
        )

if translated:

    if st.button("Copy Translation"):
        pyperclip.copy(translated)
        st.success("Copied Successfully!")

st.subheader("📜 Translation History")

if st.session_state.history:

    for item in reversed(st.session_state.history):
        st.write("•", item)

else:
    st.write("No translations yet.")