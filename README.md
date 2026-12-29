# SchemeSathi: AI Assistant for Indian Government Schemes

Ask questions about government schemes in plain language and get answers with the exact source document and page. Built with Retrieval-Augmented Generation (RAG) over official documents.

**Live demo:** https://schemesathi-c9z5kgtk8gxkgpk5prngapp.streamlit.app/
_First load may take a minute on the free host._

![PM-KISAN answer](screenshots/pmkisan_answer.png)
![PM-JAY answer](screenshots/pmjay_answer.png)
![Not found handling](screenshots/not_found.png)

## Features
- Answers come only from the official documents, with source file and page
- Replies "I couldn't find this in the available documents" instead of guessing
- Mentions different figures when documents disagree (for example PM Ujjwala assistance in 2023)
- FastAPI backend and Streamlit interface

## Documents used
| Scheme | Document |
|---|---|
| PM-KISAN | Operational Guidelines (revised 29.03.2020) |
| UGC National Scholarship for Postgraduate Studies | Guidelines 2021 |
| PM Mudra Yojana | PIB factsheet, April 2025 |
| PMAY-Urban | Housing for All Scheme Guidelines, January 2021 |
| AB PM-JAY | Beneficiary Identification Guidelines, Operational Guidelines, Grievance Redressal Guidelines (Dec 2021) |
| PM Ujjwala Yojana | PIB factsheet (May 2023) and SoP for 75 lakh connections (Oct 2023) |

## How it works
User question → embedding search in ChromaDB → top passages → Groq LLM (gpt-oss-20b) → answer with citations → Streamlit

## Evaluation
- 47 hand-written questions across 9 documents
- **Top-3 retrieval accuracy: 97.9% (46/47); top-1: 93.6% (44/47)**
- Chunk size 800 characters with 150 overlap
- Some questions accept more than one correct document where PM-JAY files overlap
- This measures finding the right document, not the correctness of the final answer

## Known limitations
- Questions that don't name the scheme can retrieve the wrong document. Example: "Within how much time should PM-KISAN grievances be disposed of?" returned PM-JAY grievance files, because they discuss grievances at length. Naming the scheme in the question fixes it.
- Documents have different dates and can give different figures (PM Ujjwala support is ₹1,600 in the May 2023 factsheet and ₹2,200 in the October 2023 SoP).
- The scholarship document is the UGC postgraduate scholarship, not the general National Scholarship Portal guide.
- Not official advice; always verify on the official scheme portals.

## Run locally
1. `python -m venv venv` then `venv\Scripts\activate`
2. `pip install -r requirements.txt`
3. Create `backend/.env` with `GROQ_API_KEY=your_key`
4. `cd backend` then `python ingest.py`
5. In `backend`: `uvicorn main:app --reload`
6. In a second terminal: `cd frontend` then `streamlit run app.py`

Single-app version: `streamlit run streamlit_app.py`

## Tech stack
Python, FastAPI, ChromaDB, PyMuPDF, Groq (gpt-oss-20b), Streamlit

## Future improvements
- Telugu and Hindi question support
- Detect the scheme named in a question and filter retrieval to it
- Answer-quality evaluation, not only retrieval