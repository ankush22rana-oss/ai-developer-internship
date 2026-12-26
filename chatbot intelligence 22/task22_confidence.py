# Task 22: Chatbot Intelligence (Confidence Score and Fallback)
import json
from sklearn.feature_extraction.text import TfidfVectorizer, ENGLISH_STOP_WORDS
from sklearn.metrics.pairwise import cosine_similarity

with open("knowledge_base.json") as file:
    faqs = json.load(file)["faqs"]
questions = [f["question"] for f in faqs]

# Word matching for meaning, character matching for spelling mistakes
vectorizers = [
    TfidfVectorizer(stop_words=list(ENGLISH_STOP_WORDS | {"available"})),
    TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5))]
matrices = [v.fit_transform(questions) for v in vectorizers]

THRESHOLD = 0.35
FALLBACK = "Sorry, I am not sure about that. Please contact the academy office."

def get_answer(question):
    scores = sum(cosine_similarity(v.transform([question]), m)[0]
                 for v, m in zip(vectorizers, matrices)) / 2
    best = scores.argmax()
    confidence = scores[best]
    if confidence < THRESHOLD:
        return FALLBACK, confidence
    return faqs[best]["answer"], confidence

print("Student Helpdesk Chatbot (type exit to stop)")
print("Privacy: your details are used only in this chat and are not saved.")
print("Press Enter to skip any question.\n")

name = input("Your name: ") or "Student"
age = input("Your age: ") or "Not given"
city = input("Your city: ") or "Not given"
mobile = input("Your mobile number: ") or "Not given"
email = input("Your email: ") or "Not given"
course = input("Your course interest: ") or "Not given"

print("\n--- Your Details ---")
print("Name  :", name)
print("Age   :", age)
print("City  :", city)
print("Mobile:", mobile)
print("Email :", email)
print("Course:", course)
print("\nBot: Hello", name + "! How can I help you?")

while True:
    question = input("You: ")
    if question.lower() in ["exit", "bye"]:
        print("Bot: Goodbye", name + "!")
        break
    answer, confidence = get_answer(question)
    print("Bot:", answer)
    print("Confidence:", round(confidence * 100), "%")
