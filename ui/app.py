import sys
import os
import streamlit as st

# Fix imports when running from ui/
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from rag.retriever import retrieve
from rag.genai_explainer import explain

st.set_page_config(page_title="SHL GenAI Assessment Recommender")

st.title("GenAI Assessment Recommendation (RAG)")
st.write("Enter a hiring query to get suitable SHL assessments.")

query = st.text_area("Hiring Query")

if st.button("Recommend Assessments"):
    if query.strip() == "":
        st.warning("Please enter a query.")
    else:
        results = retrieve(query, top_k=5)
        explanation = explain(query, results)

        st.subheader("Recommended Assessments")
        for r in results:
            st.markdown(f"- 🔗 {r['assessment_url']}")

        st.subheader("Explanation")
        st.write(explanation)