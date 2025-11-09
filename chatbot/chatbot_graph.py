# chatbot_graph.py
from typing import TypedDict, Annotated
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.checkpoint.memory import MemorySaver
from langchain_core.messages import BaseMessage, HumanMessage
from langchain_groq import ChatGroq

# Chat state definition
class ChatState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]

# Groq LLM
llm = ChatGroq(model="llama3-70b-8192")

# Node that sends message to LLM
def chat_node(state: ChatState):
    messages = state["messages"]
    response = llm.invoke(messages)
    return {"messages": [response]}

# Build LangGraph
checkpointer = MemorySaver()
graph = StateGraph(ChatState)
graph.add_node("chat_node", chat_node)
graph.add_edge(START, "chat_node")
graph.add_edge("chat_node", END)
chatbot = graph.compile(checkpointer=checkpointer)

# Helper function for chatbot response
def get_response(user_message: str, thread_id: str):
    config = {"configurable": {"thread_id": thread_id}}
    response = chatbot.invoke(
        {"messages": [HumanMessage(content=user_message)]},
        config=config
    )
    return response["messages"][-1].content
