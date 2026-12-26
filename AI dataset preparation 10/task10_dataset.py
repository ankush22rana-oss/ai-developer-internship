# Task 10: AI Dataset Preparation
import pandas as pd

df = pd.read_csv("faq.csv")
print("Total questions:", len(df))
print("\nQuestions per category:")
print(df["category"].value_counts())
print("\nMissing values:", df.isnull().sum().sum())
print("Duplicate questions:", df["question"].duplicated().sum())
print("\nFirst 5 rows:")
print(df[["question", "category"]].head())
