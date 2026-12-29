import os
import sys
import streamlit as st

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(ROOT, "backend"))

try:
    if "GROQ_API_KEY" in st.secrets:
        os.environ["GROQ_API_KEY"] = st.secrets["GROQ_API_KEY"]
except Exception:
    pass

import ingest
import rag

st.set_page_config(page_title="SchemeSathi", page_icon="🇮🇳")


@st.cache_resource(show_spinner="Preparing the document database (first run only)...")
def prepare():
    if rag.collection.count() == 0:
        ingest.run(rag.collection)
    return True


prepare()

st.title("SchemeSathi")
st.caption("Ask about Indian government schemes. Answers come from official documents. Not official advice.")

q = st.text_input("Your question")
if st.button("Ask") and q:
    with st.spinner("Searching documents..."):
        r = rag.answer(q)
    st.write(r["answer"])
    if r["sources"]:
        st.subheader("Sources")
        for s in r["sources"]:
            st.write(f"- {s['source']}, page {s['page']}")