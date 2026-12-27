# Chatbot engine used by the Task 27 testing dashboard
import json, re
from difflib import get_close_matches
import pandas as pd
from pathlib import Path
import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer, ENGLISH_STOP_WORDS
from sklearn.metrics.pairwise import cosine_similarity

# Load both knowledge files and remove repeated questions
folder = Path(__file__).parent
json_faqs = json.loads((folder / "knowledge_base.json").read_text())["faqs"]
csv_faqs = pd.read_csv(folder / "faq.csv").to_dict("records")
faqs = list({f["question"].lower(): f for f in json_faqs + csv_faqs}.values())

# Common short forms, spellings and Hinglish words
WORDS = {"fees": "fee", "fess": "fee", "cost": "fee", "charges": "fee",
         "kitni": "", "kitna": "", "hai": "", "kya": "", "kab": "when", "kaise": "how",
         "timing": "timings", "time": "timings", "certi": "certificate",
         "admision": "admission", "addmission": "admission", "corse": "course",
         "courses": "course", "installment": "installments", "emi": "installments"}
# Short questions that need a fixed best match
SHORT = {"fee": "What is the course fee?", "course": "Which courses are available?",
         "admission": "How can I take admission?", "timings": "What are the academy timings?",
         "certificate": "Will I get a certificate?"}

# Fix 1: correct misspelled words using the words found in the FAQs
VOCAB = sorted({w for f in faqs for w in re.findall(r"[a-z]+", f["question"].lower())})

def correct(word):
    if len(word) < 4 or word in VOCAB or word in WORDS:
        return word
    match = get_close_matches(word, VOCAB, n=1, cutoff=0.8)
    # Fix 3: the first letter must match, so "match" is not changed to "batch"
    return match[0] if match and match[0][0] == word[0] else word

def clean(text):
    tokens = re.findall(r"[a-z0-9]+", text.lower())
    return " ".join(w for w in (WORDS.get(t, t) for t in map(correct, tokens)) if w)

@st.cache_resource
def build():
    q = [f["question"] for f in faqs]
    vecs = [TfidfVectorizer(preprocessor=clean, stop_words=list(ENGLISH_STOP_WORDS | {"available"})),
            TfidfVectorizer(preprocessor=clean, analyzer="char_wb", ngram_range=(3, 5))]
    return vecs, [v.fit_transform(q) for v in vecs]

def reply(text):
    t = clean(text)
    if t in ("hi", "hello", "hey", "namaste"):
        return "Hello! Ask me about fees, courses, admission, timings or certificates.", None
    if t in ("thanks", "thank you", "bye"):
        return "You are welcome. Have a nice day!", None
    if t in SHORT:
        return next(f["answer"] for f in faqs if f["question"] == SHORT[t]), 1.0
    vecs, mats = build()
    scores = sum(cosine_similarity(v.transform([t]), m)[0] for v, m in zip(vecs, mats)) / 2
    i = scores.argmax()
    if scores[i] < 0.35:
        return "Sorry, I am not sure about that. Please contact the academy office.", float(scores[i])
    return faqs[i]["answer"], float(scores[i])

