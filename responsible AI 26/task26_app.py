# Student Helpdesk Chatbot (engine + Streamlit interface)
import json, re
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
WORDS = {"fees": "fee", "fess": "fee", "price": "fee", "cost": "fee", "charges": "fee",
         "kitni": "", "kitna": "", "hai": "", "kya": "", "kab": "when", "kaise": "how",
         "timing": "timings", "time": "timings", "certi": "certificate",
         "admision": "admission", "addmission": "admission", "corse": "course",
         "courses": "course", "installment": "installments", "emi": "installments"}
# Short questions that need a fixed best match
SHORT = {"fee": "What is the course fee?", "course": "Which courses are available?",
         "admission": "How can I take admission?", "timings": "What are the academy timings?",
         "certificate": "Will I get a certificate?"}

def clean(text):
    tokens = re.findall(r"[a-z0-9]+", text.lower())
    return " ".join(w for w in (WORDS.get(t, t) for t in tokens) if w)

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
    scores = sum(cosine_similarity(v.transform([text]), m)[0] for v, m in zip(vecs, mats)) / 2
    i = scores.argmax()
    if scores[i] < 0.35:
        return "Sorry, I am not sure about that. Please contact the academy office.", float(scores[i])
    return faqs[i]["answer"], float(scores[i])

def related(text, answer):
    vecs, mats = build()
    scores = cosine_similarity(vecs[1].transform([text]), mats[1])[0]
    return [faqs[i]["question"] for i in scores.argsort()[::-1]
            if faqs[i]["answer"] != answer and scores[i] > 0.15][:3]

ICONS = {"fees": "💰", "courses": "📚", "admission": "📝", "timings": "⏰", "certificates": "🏆"}

def ask(question):
    answer, score = reply(question)
    found = next((f for f in faqs if f["answer"] == answer), None)
    category = found["category"] if found else None
    st.session_state.messages.append({"role": "user", "text": question})
    st.session_state.messages.append({"role": "assistant", "text": answer,
                                      "score": score, "category": category})

st.set_page_config(page_title="Student Helpdesk", page_icon="🎓", layout="wide")
st.markdown("""<style>
.banner{background:linear-gradient(120deg,#6d28d9,#2563eb,#06b6d4);padding:28px;border-radius:20px;
        color:white;margin-bottom:16px;box-shadow:0 8px 24px rgba(37,99,235,.35)}
.banner h1{color:white;margin:0;padding:0}
div.stButton>button{border-radius:22px;width:100%;border:1px solid #6d28d9}
div.stButton>button:hover{background:#6d28d9;color:white}
div[data-testid="stMetric"]{border:1px solid #c4b5fd;border-radius:14px;padding:10px 14px}
</style>
<div class="banner"><h1>🎓 Student Helpdesk</h1>Your smart assistant for academy questions</div>""",
            unsafe_allow_html=True)


# Task 26: privacy notice and responsible use
with st.expander("🔒 Privacy Notice and Responsible Use", expanded=True):
    st.markdown("""
- Your name and chat are used only during this session. This app does not write them to a file or database.
- Do not type passwords, mobile numbers, ID numbers or bank details.
- Answers are automated, based on sample FAQs, and may be wrong. Confirm fees and dates with the academy office.
- A downloaded chat file is saved on your device, so keep it safe.
""")

messages = st.session_state.setdefault("messages", [])

with st.sidebar:
    st.header("👤 Your Details")
    name = st.text_input("Your name")
    st.header("📂 Browse FAQs")
    topic = st.selectbox("Choose a topic", list(ICONS), format_func=lambda c: f"{ICONS[c]} {c.title()}")
    picked = st.selectbox("Choose a question", [f["question"] for f in faqs if f["category"] == topic])
    browse = st.button("Ask this question")
    st.info("Privacy: nothing is saved by this app. Chat is cleared when the session ends.")
    if st.button("🗑️ Clear chat"):
        messages.clear()

top = st.container()
clicked = picked if browse else None
for column, topic_name in zip(st.columns(len(ICONS)), ICONS):
    if column.button(f"{ICONS[topic_name]} {topic_name.title()}"):
        clicked = SHORT[{"courses": "course", "certificates": "certificate",
                         "fees": "fee"}.get(topic_name, topic_name)]

question = st.chat_input("Type your question...") or clicked
if question:
    ask(question)

bot = [m for m in messages if m["role"] == "assistant"]
with top:
    c1, c2, c3 = st.columns(3)
    c1.metric("📖 FAQs loaded", len(faqs))
    c2.metric("💬 Questions asked", len(bot))
    c3.metric("❓ Not answered", sum(m["text"].startswith("Sorry") for m in bot))

st.chat_message("assistant").write(f"Hello **{name or 'Student'}**! 👋 How can I help you?")
for m in messages:
    with st.chat_message(m["role"]):
        st.write(m["text"])
        if m.get("score") is not None:
            label = f"{ICONS[m['category']]} {m['category'].title()} • " if m["category"] else ""
            st.caption(f"{label}Confidence: {m['score']:.0%}")
            st.progress(min(float(m["score"]), 1.0))

if bot and bot[-1]["category"]:
    st.write("**You may also ask:**")
    asked = {m["text"] for m in messages if m["role"] == "user"}
    related = [f["question"] for f in faqs
               if f["category"] == bot[-1]["category"] and f["question"] not in asked
               and f["answer"] != bot[-1]["text"]][:3]
    for q in related:
        st.button(q, key="rel_" + q, on_click=ask, args=(q,))

if messages:
    chat = pd.DataFrame([{"who": m["role"], "message": m["text"]} for m in messages])
    st.download_button("⬇️ Download chat (CSV)", chat.to_csv(index=False), "chat_history.csv")
