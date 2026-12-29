"""Streamlit chat interface for the LangGraph chatbot."""

from __future__ import annotations

import streamlit as st
from langchain_core.messages import AIMessage, HumanMessage

from chatbot import create_chat_graph


st.set_page_config(page_title="AI Chatbot", page_icon="🤖", layout="centered")
st.title("🤖 AI Chatbot")
st.caption("Powered by LangGraph, Groq, and optional Tavily web fetchers")

if "messages" not in st.session_state:
    st.session_state.messages = []

use_fetcher = st.toggle(
    "Use web fetcher",
    value=True,
    help="Fetch current information using Tavily when a TAVILY_API_KEY is configured.",
)

for message in st.session_state.messages:
    role = "user" if isinstance(message, HumanMessage) else "assistant"
    with st.chat_message(role):
        st.markdown(message.content)

prompt = st.chat_input("Ask me anything...")
if prompt:
    user_message = HumanMessage(content=prompt)
    st.session_state.messages.append(user_message)
    with st.chat_message("user"):
        st.markdown(prompt)

    try:
        graph = create_chat_graph(enable_fetcher=use_fetcher)
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = graph.invoke(
                    {"messages": st.session_state.messages}
                )
            assistant_message = response["messages"][-1]
            if not isinstance(assistant_message, AIMessage):
                raise RuntimeError("The chatbot did not return an assistant response.")

            st.markdown(assistant_message.content)
            st.session_state.messages.append(assistant_message)
    except Exception as exc:
        st.error(f"Chat request failed: {exc}")
