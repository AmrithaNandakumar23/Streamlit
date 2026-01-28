import streamlit as st
st.title("Amritha")
n=st.text_input("Enter your name")
if st.button("Submit"):
    st.success(f"welcome {n}")
if st.button("Cancel"):
    st.success(f"RE-DO {n}")