# GenAI Assessment Recommendation (RAG)

## Overview
This project implements a web-based GenAI-style assessment recommendation system using a Retrieval-Augmented Generation (RAG) architecture.

## Architecture
- **Retrieval Layer (R):**
  TF-IDF + cosine similarity to retrieve relevant SHL assessments.
- **Generation Layer (G):**
  Generates human-readable explanations in a modular way.
- **Web Interface:**
  Streamlit-based UI for recruiter queries.

## Tech Stack
- Python
- Pandas
- scikit-learn
- Streamlit

## How to Run
```bash
pip install pandas scikit-learn streamlit
python data/prepare_documents.py
streamlit run ui/app.py