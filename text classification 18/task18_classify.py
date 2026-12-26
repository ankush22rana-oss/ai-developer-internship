# Task 18: Text Classification
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import cross_val_score

df = pd.read_csv("faq.csv")
X, y = df["question"], df["category"]

# Character n-grams also help with small spelling mistakes
model = make_pipeline(
    TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5)),
    LogisticRegression(C=10))

scores = cross_val_score(model, X, y, cv=5)
print("Total questions:", len(df))
print("5-fold accuracy:", round(scores.mean() * 100, 2), "%")

model.fit(X, y)
tests = ["How much is the fee?",
         "Which course can I join?",
         "I want to take admision",
         "What time is the class?",
         "When will I get my certificate?"]

print("\nPredictions:")
for question, category in zip(tests, model.predict(tests)):
    print(question, "->", category)
