# Task 17: Similarity Search using Cosine Similarity
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

df = pd.read_csv("faq.csv")
vectorizer = TfidfVectorizer(stop_words="english")
matrix = vectorizer.fit_transform(df["question"])

def find_similar(question, top=3):
    scores = cosine_similarity(vectorizer.transform([question]), matrix)[0]
    best = scores.argsort()[::-1][:top]
    print("\nYour question:", question)
    for rank, i in enumerate(best, 1):
        print(rank, ".", df["question"][i], "| score:", round(scores[i], 2))

find_similar("course fee")
find_similar("batch timings")
find_similar("how to get certificate")
