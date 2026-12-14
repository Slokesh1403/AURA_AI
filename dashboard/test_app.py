import streamlit as st

st.set_page_config(
    page_title="Aura AI Test",
    page_icon="🤖",
    layout="wide"
)

st.title("Aura AI - Streamlit Test")

st.success("Streamlit is working correctly!")

name = st.text_input("Enter your name")

if st.button("Test"):
    st.write(f"Hello, {name}!")

st.write("Dashboard rendering test completed.")