from rag.retriever import retrieve
from rag.genai_explainer import explain

query = "Looking to hire Java developers who work well with business teams"

retrieved = retrieve(query)
explanation = explain(query, retrieved)

print("GENAI EXPLANATION:\n")
print(explanation)