# Task 25: Semantic Search using AI Embeddings (compared with TF-IDF)
import pandas as pd
from sentence_transformers import SentenceTransformer, util
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

df = pd.read_csv("faq.csv")
questions = df["question"].tolist()

# TF-IDF: matches words
tfidf = TfidfVectorizer(stop_words="english")
matrix = tfidf.fit_transform(questions)

# Embeddings: matches meaning (model downloads on first run)
model = SentenceTransformer("all-MiniLM-L6-v2")
embeddings = model.encode(questions)

tests = ["How much money do I need to pay?",
         "Can I learn from home?",
         "Will you help me get a job?",
         "Which papers should I bring to join?"]

for text in tests:
    s1 = cosine_similarity(tfidf.transform([text]), matrix)[0]
    s2 = util.cos_sim(model.encode(text), embeddings)[0]
    i, j = int(s1.argmax()), int(s2.argmax())
    print("\nQuestion:", text)
    print("TF-IDF  :", questions[i] if s1[i] > 0 else "No match", "|", round(float(s1[i]), 2))
    print("Semantic:", questions[j], "|", round(float(s2[j]), 2))
    print("Answer  :", df["answer"][j])
