import streamlit as st
from brute_force import brute_force_attack

st.set_page_config(page_title="Brute Force Demo", layout="centered")

st.markdown("<h1 style='text-align:center;'>🔐 Brute Force Attack Simulator</h1>", unsafe_allow_html=True)

username = st.text_input("Enter Target Username")

uploaded_file = st.file_uploader("Upload Password Wordlist (.txt)")

if st.button("Start Attack"):
    if username and uploaded_file:
        wordlist = uploaded_file.read().decode("utf-8").splitlines()

        result = brute_force_attack(username, wordlist)

        if result:
            st.success(f"Password Found: {result}")
        else:
            st.error("Password Not Found")
    else:
        st.warning("Please enter username and upload wordlist.")
