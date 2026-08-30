import streamlit as st

st.title("🎉 My First Streamlit App")

st.write("Hello! My app is working.")

name = st.text_input("Enter your name")

if name:
    st.success("Hello " + name + "!")
    