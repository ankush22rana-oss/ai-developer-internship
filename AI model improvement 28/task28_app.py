# Task 28: AI Model Improvement - Performance and Unresolved Query Report
import pandas as pd
import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer, ENGLISH_STOP_WORDS
from sklearn.metrics.pairwise import cosine_similarity

old = pd.read_csv("faq.csv")

# Improvement 1: other ways students ask the same thing (existing answers reused)
alias = [("How much money do I have to pay?", "What is the course fee?"),
         ("Can I learn from home?", "Are online classes available?"),
         ("Will you help me get a job?", "Do you provide placement support?"),
         ("Which papers should I bring?", "What documents are required for admission?"),
         ("Can I get my money back?", "Is the fee refundable?"),
         ("When do you open and close?", "What are the academy timings?")]
answers = old.set_index("question")
rows = [{"question": q, "answer": answers.answer[src], "category": answers.category[src]} for q, src in alias]
# Improvement 2: new topics that had no answer
for topic in ["hostel", "parking", "canteen"]:
    rows.append({"question": f"Is there a {topic}?", "category": "other",
                 "answer": f"Please contact the academy office for {topic} information."})
new = pd.concat([old, pd.DataFrame(rows)], ignore_index=True)
new.to_csv("faq_improved.csv", index=False)

# Test questions (worded differently from the added ones)
tests = [("how much money is needed", "fees"), ("can i study at home", "courses"), ("do you help in getting a job", "courses"),
         ("what papers do i need", "admission"), ("money back policy", "fees"), ("what time do you close", "timings"),
         ("hostel facility", "other"), ("parking for bikes", "other"), ("canteen food", "other"), ("batch timings", "timings"),
         ("duplicate certificate", "certificates"), ("demo class", "admission"), ("who is your teacher", "other"),
         ("do you have a library", "other"), ("minimum attendance", "certificates")]

def evaluate(data):
    vecs = [TfidfVectorizer(stop_words=list(ENGLISH_STOP_WORDS | {"available"})),
            TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5))]
    mats = [v.fit_transform(data.question) for v in vecs]
    result = []
    for q, expected in tests:
        s = sum(cosine_similarity(v.transform([q]), m)[0] for v, m in zip(vecs, mats)) / 2
        i = s.argmax()
        got = data.category[i] if s[i] >= 0.35 else "unresolved"
        result.append({"Query": q, "Expected": expected, "Got": got, "Confidence %": round(s[i] * 100),
                       "Correct": got == expected})
    return pd.DataFrame(result)

before, after = evaluate(old), evaluate(new)
open_queries = after[~after.Correct]
open_queries.to_csv("unresolved_queries.csv", index=False)

st.set_page_config(page_title="Improvement Report", page_icon="📈", layout="wide")
st.markdown("""<div style="background:linear-gradient(120deg,#064e3b,#0d9488,#2563eb);padding:26px;border-radius:20px;color:white">
<h1 style="color:white;margin:0">📈 Model Improvement Report</h1>Student Helpdesk Chatbot: before and after</div>""",
            unsafe_allow_html=True)
a, b, c, d = st.columns(4)
a.metric("FAQs", len(new), f"+{len(new) - len(old)}")
b.metric("Accuracy before", f"{before.Correct.mean():.0%}")
c.metric("Accuracy after", f"{after.Correct.mean():.0%}", f"{(after.Correct.mean() - before.Correct.mean()) * 100:+.0f} points")
d.metric("Unresolved / wrong", len(open_queries), int(len(open_queries) - (~before.Correct).sum()), delta_color="inverse")
st.subheader("Correct answers: before and after")
st.bar_chart(pd.DataFrame({"Before": [before.Correct.sum()], "After": [after.Correct.sum()]}, index=["Correct"]), stack=False)
st.subheader("Unresolved query report")
st.dataframe(open_queries.drop(columns="Correct"), hide_index=True, width="stretch")
st.download_button("⬇️ Download report (CSV)", after.to_csv(index=False), "performance_report.csv")
