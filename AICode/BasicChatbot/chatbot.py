"""Simple chatbot using Groq, LangGraph, and optional Tavily search."""

import os
from typing import Annotated, TypedDict

from dotenv import load_dotenv
from langchain_core.messages import BaseMessage
from langchain_groq import ChatGroq
from langchain_tavily import TavilySearch
from langgraph.graph import END, START, StateGraph, add_messages
from langgraph.prebuilt import ToolNode, tools_condition


load_dotenv()


class ChatState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]


def create_chat_graph(use_search=True, enable_fetcher=None):
    """Create and return the chatbot graph."""
    if enable_fetcher is not None:
        use_search = enable_fetcher

    groq_key = os.getenv("GROQ_API_KEY") or os.getenv("groq")
    if not groq_key:
        raise RuntimeError("GROQ_API_KEY is missing.")

    model = ChatGroq(model="openai/gpt-oss-120b", api_key=groq_key)

    tools = []
    tavily_key = os.getenv("TAVILY_API_KEY")
    if use_search and tavily_key:
        tools.append(TavilySearch(max_results=2, api_key=tavily_key))

    if tools:
        model = model.bind_tools(tools)

    def call_model(state: ChatState):
        response = model.invoke(state["messages"])
        return {"messages": [response]}

    graph = StateGraph(ChatState)
    graph.add_node("assistant", call_model)
    graph.add_edge(START, "assistant")

    if tools:
        graph.add_node("tools", ToolNode(tools))
        graph.add_conditional_edges("assistant", tools_condition)
        graph.add_edge("tools", "assistant")
    else:
        graph.add_edge("assistant", END)

    return graph.compile()
