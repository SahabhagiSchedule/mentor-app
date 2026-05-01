import streamlit as st
import pandas as pd

# 1. Connect to your Sheet
try:
    url = st.secrets["sheet_url"]
    csv_url = url.replace('/edit', '/export?format=csv')
    df = pd.read_csv(csv_url)
except:
    st.error("Setting up... Please add the sheet_url in Streamlit Settings.")
    st.stop()

# 2. Simple Login
if "login" not in st.session_state:
    st.session_state.login = False

if not st.session_state.login:
    user = st.text_input("Username")
    pw = st.text_input("Password", type="password")
    if st.button("Login"):
        if user == "anthony" and pw == "shoonya2026":
            st.session_state.login = True
            st.rerun()
        else:
            st.error("Wrong details")
    st.stop()

# 3. Show the Sheet
st.success("Logged In!")
st.dataframe(df)
