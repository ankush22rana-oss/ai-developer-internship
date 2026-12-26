# Task 21: Chatbot using NLP, TF-IDF and Similarity Search
import json
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

with open("knowledge_base.json") as file:
    faqs = json.load(file)["faqs"]

def clean(text):                      # NLP: lowercase and remove symbols
    return re.sub(r"[^a-z0-9\s]", "", text.lower())

vectorizer = TfidfVectorizer(preprocessor=clean, stop_words="english")
matrix = vectorizer.fit_transform([f["question"] for f in faqs])

def get_answer(question):
    scores = cosine_similarity(vectorizer.transform([question]), matrix)[0]
    best = scores.argmax()
    if scores[best] == 0:             # no matching word at all
        return "Sorry, I do not have an answer for that."
    return faqs[best]["answer"]

print("Student Helpdesk Chatbot (type exit to stop)")
while True:
    question = input("You: ")
    if question.lower() in ["exit", "bye"]:
        print("Bot: Goodbye!")
        break
    print("Bot:", get_answer(question))
