import pandas as pd

df = pd.read_excel("data/Gen_AI Dataset.xlsx")

df["document"] = (
    "Recruiter query: " + df["Query"].astype(str) +
    ". Relevant SHL assessment: " + df["Assessment_url"].astype(str)
)

df.to_csv("data/documents.csv", index=False)

print("Documents created:", len(df))