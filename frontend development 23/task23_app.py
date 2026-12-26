# Task 23: Chat Interface using Streamlit
import streamlit as st

st.set_page_config(page_title="Student Helpdesk", page_icon="🎓")
st.title("🎓 Student Helpdesk Chatbot")
st.caption("Ask about fees, courses, admission, timings or certificates.")

with st.sidebar:
    st.header("Your Details")
    name = st.text_input("Your name")
    course = st.selectbox("Course interest", ["Python", "AI", "Data Analytics", "Web Development"])
    if st.button("Clear chat"):
        st.session_state.messages = []

if "messages" not in st.session_state:
    st.session_state.messages = []

st.chat_message("assistant").write(f"Hello {name or 'Student'}! How can I help you?")

for message in st.session_state.messages:
    st.chat_message(message["role"]).write(message["text"])

question = st.chat_input("Type your question")
if question:
    reply = f"You asked: {question}. The chatbot engine will be connected in the next task."
    st.session_state.messages.append({"role": "user", "text": question})
    st.session_state.messages.append({"role": "assistant", "text": reply})
    st.rerun()
