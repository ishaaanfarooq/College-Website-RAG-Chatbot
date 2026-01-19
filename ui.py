import streamlit as st

from rag.retriever import retrieve
from rag.prompt import build_prompt
from rag.generator import generate_answer


st.set_page_config(page_title="College RAG Chatbot", layout="centered")

st.title("🎓 College Website Chatbot")
st.write("Ask questions about Jyothy Institute of Technology")


# chat history
if "messages" not in st.session_state:
    st.session_state.messages = []


# display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])


# user input
user_input = st.chat_input("Ask a question...")

if user_input:

    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    with st.spinner("Searching website..."):
        docs, _ = retrieve(user_input)
        prompt = build_prompt(docs, user_input)
        answer = generate_answer(prompt)

    st.session_state.messages.append({"role": "assistant", "content": answer})
    with st.chat_message("assistant"):
        st.markdown(answer)
