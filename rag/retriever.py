import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# load documents
df = pd.read_csv("data/documents.csv")

documents = df["document"].tolist()
assessment_urls = df["Assessment_url"].tolist()

# convert text to vectors
vectorizer = TfidfVectorizer(stop_words="english")
doc_vectors = vectorizer.fit_transform(documents)

def retrieve(query, top_k=5):
    query_vec = vectorizer.transform([query])
    similarities = cosine_similarity(query_vec, doc_vectors)[0]

    top_indices = similarities.argsort()[-top_k:][::-1]

    results = []
    for idx in top_indices:
        results.append({
            "assessment_url": assessment_urls[idx],
            "score": round(similarities[idx], 3)
        })

    return results