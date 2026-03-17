import streamlit as st

st.title("📄 Word Counter")

text = st.text_area("Enter your text here: ", height=400)

if text:
    word_count = len(text.split())
    character_count = len(text)
    lines = len(text.splitlines())

    st.subheader("📊 Word Results")
    
    st.write(f"Word Count: {word_count}")
    st.write(f"Characters: {character_count}")
    st.write(f"Lines: {lines}")