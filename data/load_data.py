import pandas as pd

# load the excel file
df = pd.read_excel("data/Gen_AI Dataset.xlsx")

print("File loaded successfully")
print("Total rows:", len(df))
print("Columns:")
for col in df.columns:
    print("-", col)

print("\nFirst 3 rows:")
print(df.head(3))