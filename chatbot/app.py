from flask import Flask, render_template, request, jsonify, session
from flask_cors import CORS
from langchain_groq import ChatGroq
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver
from langchain_core.messages import HumanMessage, BaseMessage
from typing import TypedDict, Annotated
from langgraph.graph.message import add_messages
from db_config import get_db_connection
from dotenv import load_dotenv  # ✅ to load .env automatically
import os
import uuid

# --- Load environment variables from .env ---
load_dotenv()

# --- Initialize Flask app ---
app = Flask(__name__)
app.secret_key = "supersecretkey"  # for user sessions
CORS(app)

# --- LangGraph state type ---
class ChatState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]

# --- Initialize Groq LLM ---
# The key is automatically taken from the .env file
llm = ChatGroq(model="llama-3.3-70b-versatile")

# --- Define node for chat ---
def chat_node(state: ChatState):
    messages = state["messages"]
    response = llm.invoke(messages)
    return {"messages": [response]}

# --- Create LangGraph ---
checkpointer = MemorySaver()
graph = StateGraph(ChatState)
graph.add_node("chat_node", chat_node)
graph.add_edge(START, "chat_node")
graph.add_edge("chat_node", END)
chatbot = graph.compile(checkpointer=checkpointer)

# --- Flask Route: Chat API ---
@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message")

    # Create a session ID if new user
    if "session_id" not in session:
        session["session_id"] = str(uuid.uuid4())
    session_id = session["session_id"]

    # LangGraph config per session
    config = {"configurable": {"thread_id": session_id}}

    # Get response from LLM via LangGraph
    response = chatbot.invoke({"messages": [HumanMessage(content=user_message)]}, config=config)
    ai_response = response["messages"][-1].content

    # Save chat to MySQL
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO chat_history (session_id, user_message, ai_response) VALUES (%s, %s, %s)",
        (session_id, user_message, ai_response)
    )
    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"response": ai_response})

# --- Flask Route: Home Page ---
@app.route("/")
def index():
    return render_template("index.html")

# --- Run the Flask server ---
if __name__ == "__main__":
    app.run(debug=True)
