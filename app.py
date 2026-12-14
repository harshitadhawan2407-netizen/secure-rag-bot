"""
Simple web interface for the helpdesk bot.
Run with:  streamlit run app.py
(Set your OPENAI_API_KEY, OPENAI_BASE_URL and LLM_MODEL in the same terminal first.)
"""
import streamlit as st

from rag_bot import ask

st.set_page_config(page_title="College Helpdesk Bot", page_icon="🎓")
st.title("🎓 College Helpdesk Bot")
st.caption("Answers come only from the college documents. Unknown questions are escalated to a human.")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

question = st.chat_input("Ask a question, e.g. What are the library timings?")
if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                answer = ask(question)
            except Exception as e:
                answer = f"Something went wrong: {type(e).__name__}. Check the terminal and bot.log."
        st.write(answer)
    st.session_state.messages.append({"role": "assistant", "content": answer})
