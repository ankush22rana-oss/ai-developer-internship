# Task 27: Testing and Debugging Dashboard
import pandas as pd
import streamlit as st
from task27_engine import faqs, reply
from task27_tests import TESTS

st.set_page_config(page_title="Chatbot Test Lab", page_icon="🧪", layout="wide")
st.markdown("""<style>
.hero{background:linear-gradient(120deg,#0f172a,#4338ca,#db2777);padding:30px;border-radius:22px;color:white;
      box-shadow:0 10px 30px rgba(67,56,202,.35);margin-bottom:18px}
.hero h1{color:white;margin:0;padding:0}
div[data-testid="stMetric"]{border:1px solid #a5b4fc;border-radius:16px;padding:14px 18px;
      box-shadow:0 4px 14px rgba(99,102,241,.18)}
div.stButton>button,div.stDownloadButton>button{border-radius:24px}
</style><div class="hero"><h1>🧪 Chatbot Test Lab</h1>Testing and debugging dashboard for the Student Helpdesk Chatbot</div>""",
            unsafe_allow_html=True)

def run_tests():
    rows = []
    for kind, question, expected in TESTS:
        answer, score = reply(question)
        found = next((f["category"] for f in faqs if f["answer"] == answer), "fallback")
        rows.append({"Type": kind, "Question": question, "Expected": expected, "Got": found,
                     "Confidence %": round((score or 0) * 100), "Result": "✅ Pass" if found == expected else "❌ Fail"})
    return pd.DataFrame(rows)

df = run_tests()
passed = df["Result"].str.contains("Pass")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Total tests", len(df))
c2.metric("Passed", int(passed.sum()))
c3.metric("Failed", int((~passed).sum()))
c4.metric("Pass rate", f"{passed.mean():.0%}")

tab1, tab2, tab3 = st.tabs(["📊 Summary", "📋 Test Results", "💬 Try a Question"])
with tab1:
    left, right = st.columns(2)
    left.subheader("Pass rate by test type (%)")
    left.bar_chart(passed.groupby(df["Type"]).mean() * 100, color="#6366f1")
    right.subheader("Pass rate by category (%)")
    right.bar_chart(passed.groupby(df["Expected"]).mean() * 100, color="#db2777")
    st.progress(float(passed.mean()), text=f"{passed.sum()} of {len(df)} tests passed")
with tab2:
    a, b = st.columns(2)
    kinds = a.multiselect("Test type", ["Normal", "Spelling", "Unknown"], ["Normal", "Spelling", "Unknown"])
    only_failed = b.toggle("Show only failed tests")
    view = df[df["Type"].isin(kinds)]
    if only_failed:
        view = view[view["Result"].str.contains("Fail")]
    st.dataframe(view, hide_index=True, width="stretch")
    st.download_button("⬇️ Download test report (CSV)", df.to_csv(index=False), "test_report.csv")
with tab3:
    question = st.text_input("Type any question")
    if question:
        answer, score = reply(question)
        st.chat_message("assistant").write(answer)
        if score is not None:
            st.progress(min(score, 1.0), text=f"Confidence: {score:.0%}")
