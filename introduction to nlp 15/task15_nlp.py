# Task 15: Introduction to NLP
import re
from nltk.tokenize import wordpunct_tokenize
from nltk.stem import PorterStemmer

stop_words = {"what", "is", "the", "are", "a", "an", "of", "for", "to",
              "i", "can", "my", "do", "you", "in", "and"}
stemmer = PorterStemmer()

questions = [
    "Hello!! What are the Course FEES for 2026?",
    "Can I pay my fees in installments???",
    "When do the classes start?"
]

for text in questions:
    print("Original :", text)

    lower = text.lower()                          # 1. lowercase
    clean = re.sub(r"[^a-z\s]", "", lower)        # 2. remove punctuation and numbers
    tokens = wordpunct_tokenize(clean)            # 3. tokenize
    filtered = [w for w in tokens if w not in stop_words]   # 4. remove stop words
    stems = [stemmer.stem(w) for w in filtered]   # 5. stemming

    print("Cleaned  :", clean.strip())
    print("Tokens   :", tokens)
    print("No stops :", filtered)
    print("Stems    :", stems)
    print()
