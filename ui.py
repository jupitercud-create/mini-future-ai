import streamlit as st
from app import run_ai  # your backend function

# Page settings
st.set_page_config(page_title="Mini Future AI", layout="centered")

# Title
st.markdown("""
    <h1 style='text-align: center;'>🤖 Mini Future AI</h1>
    <p style='text-align: center;'>Predict the future with AI 🚀</p>
""", unsafe_allow_html=True)

# Input box
topic = st.text_input("Enter topic")

# Button
if st.button("Predict"):

    if topic.strip() == "":
        st.warning("Please enter a topic")
    else:
        # Steps display
        st.write("🔍 Researching...")
        st.write("📊 Analyzing...")
        st.write("🤖 Predicting...")

        # Loading spinner
        with st.spinner("Thinking... 🤖"):
            result = run_ai(topic)

        # Output
        st.success("FINAL RESULT:")
        st.write(result)