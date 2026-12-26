# Task 16: Text Vectorization using TF-IDF
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer

documents = [
    "what is the course fee",
    "what are the batch timings",
    "what is the course duration"
]

vectorizer = TfidfVectorizer()
matrix = vectorizer.fit_transform(documents)
words = vectorizer.get_feature_names_out()

print("Sentences:")
for i, doc in enumerate(documents, 1):
    print(i, doc)

print("\nVocabulary:", ", ".join(words))
print("Matrix shape:", matrix.shape)

table = pd.DataFrame(matrix.toarray(), columns=words, index=["S1", "S2", "S3"])
print("\nTF-IDF values:")
print(table.round(2).T)

print("\nIDF of each word:")
for word, idf in zip(words, vectorizer.idf_):
    print(word, ":", round(idf, 2))

new_question = ["course fee"]
print("\nNew question vector:")
print(vectorizer.transform(new_question).toarray().round(2))
