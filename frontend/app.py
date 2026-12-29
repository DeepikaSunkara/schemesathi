import requests
import streamlit as st

API_URL = "http://127.0.0.1:8000/ask"

st.title("SchemeSathi")
st.caption("Ask about Indian government schemes. Answers come from official documents. Not official advice.")

q = st.text_input("Your question")
if st.button("Ask") and q:
    with st.spinner("Searching documents..."):
        r = requests.post(API_URL, json={"question": q}, timeout=60).json()
    st.write(r["answer"])
    if r["sources"]:
        st.subheader("Sources")
        for s in r["sources"]:
            st.write(f"- {s['source']}, page {s['page']}")