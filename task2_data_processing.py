# task2_clean_data.py
# TrendPulse: Clean JSON data and save as CSV

import pandas as pd, json, os

# --- Load JSON file ---
fname = "/content/data/trends_20260410.json"
with open(fname) as f:
    raw = json.load(f)

df = pd.DataFrame(raw)
print(f"Loaded {len(df)} stories from {fname}")

# --- Clean the JSON File Data ---
# We want to remove any duplicates rows with the same post_id
df = df.drop_duplicates(subset="post_id")
print("After removing duplicates:", len(df))

# Drop rows where post_id, title, or score is missing
df = df.dropna(subset=["post_id","title","score"])
print("After removing nulls:", len(df))

# Make sure score and num_comments are integers
df["score"] = df["score"].astype(int)
df["num_comments"] = df["num_comments"].astype(int)

# Remove stories where quality score is less than 5
df = df[df["score"] >= 5]
print("After removing low scores:", len(df))

# Strip extra spaces from the title column
df["title"] = df["title"].str.strip()

# --- Save the file as CSV ---
out = "data/trends_clean.csv"
os.makedirs("data", exist_ok=True)
df.to_csv(out, index=False)

print(f"\nSaved {len(df)} rows to {out}\n")

# Quick summary: how many stories per category
print("Stories per category:")
print(df["category"].value_counts())
