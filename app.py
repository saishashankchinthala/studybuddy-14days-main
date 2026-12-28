import os

import streamlit as st

if not os.environ.get("GROQ_API_KEY"):
    try:
        cloud_api_key = st.secrets.get("GROQ_API_KEY")
    except FileNotFoundError:
        cloud_api_key = None
    if cloud_api_key:
        os.environ["GROQ_API_KEY"] = cloud_api_key

from studybuddy.chat import chat, new_history
from studybuddy.chains import make_flashcards, study_chain, summarise_docs
from studybuddy.loaders import load_all


st.set_page_config(page_title="StudyBuddy", page_icon="🤖")
st.title("StudyBuddy 🤖")
st.caption("Your AI & ML study helper")

# Create session state once for chat memory and displayed output.
if "history" not in st.session_state:
    st.session_state.history = new_history()
if "messages" not in st.session_state:
    st.session_state.messages = []
if "tool_output" not in st.session_state:
    st.session_state.tool_output = None

st.sidebar.header("Study tools")
topic = st.sidebar.text_input("Topic")

if st.sidebar.button("Explain"):
    if not topic.strip():
        st.warning("Enter a topic first")
    else:
        try:
            with st.spinner("Thinking..."):
                result = study_chain.invoke({"level": "college", "topic": topic})
            st.session_state.tool_output = {
                "type": "explain",
                "topic": topic,
                "text": result,
            }
        except Exception as exc:
            st.error(str(exc))

if st.sidebar.button("Flashcards"):
    if not topic.strip():
        st.warning("Enter a topic first")
    else:
        try:
            with st.spinner("Thinking..."):
                result = make_flashcards(topic)
            st.session_state.tool_output = {
                "type": "flashcards",
                "topic": topic,
                "cards": result.cards,
            }
        except Exception as exc:
            st.error(str(exc))

if st.sidebar.button("Summarise my notes"):
    try:
        with st.spinner("Summarising your notes..."):
            docs = load_all("data")
            result = summarise_docs(docs)
        st.session_state.tool_output = {
            "type": "summary",
            "text": result,
            "count": min(len(docs), 20),
        }
    except Exception as exc:
        st.error(str(exc))

tool_output = st.session_state.tool_output
if tool_output:
    if tool_output["type"] == "explain":
        st.subheader(f"Revision points: {tool_output['topic']}")
        st.write(tool_output["text"])
    elif tool_output["type"] == "flashcards":
        st.subheader(f"Flashcards: {tool_output['topic']}")
        for card in tool_output["cards"]:
            with st.expander(card.question):
                st.write(card.answer)
    elif tool_output["type"] == "summary":
        st.subheader("Summary of my notes")
        st.write(tool_output["text"])
        st.caption(
            f"{tool_output['count']} pages/sections summarised (at most 20)."
        )

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

prompt = st.chat_input("Ask me anything you are studying")
if prompt:
    with st.chat_message("user"):
        st.write(prompt)

    try:
        with st.spinner("Thinking..."):
            reply, history = chat(st.session_state.history, prompt)
        st.session_state.history = history
        st.session_state.messages.append({"role": "user", "content": prompt})
        st.session_state.messages.append({"role": "assistant", "content": reply})
        with st.chat_message("assistant"):
            st.write(reply)
    except Exception as exc:
        st.error(str(exc))
