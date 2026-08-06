import streamlit as st
from deep_translator import GoogleTranslator

st.set_page_config(
    page_title="English–Thai Translator",
    page_icon="🌐",
    layout="centered"
)

if "translation" not in st.session_state:
    st.session_state.translation = ""

def clear_form():
    st.session_state.english_text = ""
    st.session_state.translation = ""

st.title("English–Thai Translator")
st.write("Enter English text and click the button to translate it into Thai.")

english_text = st.text_area(
    "English text",
    placeholder="Example: Education creates opportunities for everyone.",
    height=180,
    max_chars=5000,
    key="english_text"
)

column1, column2 = st.columns(2)

with column1:
    translate_button = st.button(
        "Translate into Thai",
        type="primary",
        use_container_width=True
    )

with column2:
    st.button(
        "Clear",
        on_click=clear_form,
        use_container_width=True
    )

if translate_button:
    if english_text.strip() == "":
        st.warning("Please enter some English text.")
    else:
        try:
            with st.spinner("Translating..."):
                translator = GoogleTranslator(
                    source="en",
                    target="th"
                )

                st.session_state.translation = translator.translate(
                    english_text.strip()
                )

        except Exception:
            st.session_state.translation = ""
            st.error("Translation is temporarily unavailable. Please try again.")

st.text_area(
    "คำแปลภาษาไทย",
    value=st.session_state.translation,
    height=180,
    disabled=True
)

st.caption("Developed by Ajarn Amekha Sritaboot")
