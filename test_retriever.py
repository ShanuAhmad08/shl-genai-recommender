from rag.retriever import retrieve

query = "Looking to hire Java developers who work well with business teams"

results = retrieve(query)

print("Recommendations:")
for r in results:
    print(r)