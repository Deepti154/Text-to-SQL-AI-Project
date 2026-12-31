import pandas as pd, sqlite3

df = pd.read_csv("SampleSuperstore.csv", encoding="latin-1")
df.columns = [c.strip().lower().replace(" ", "_").replace("-", "_") for c in df.columns]
df.to_sql("sales", sqlite3.connect("sales.db"), if_exists="replace", index=False)
print(df.columns.tolist())