from langgraph.graph import StateGraph, MessagesState
from langchain_ollama import ChatOllama
from app.agent import tools
from app.shared.env import OLLAMA_MODEL

# Initialize local Ollama model
llm = ChatOllama(model=OLLAMA_MODEL)

def router(state: MessagesState):
    """Decide whether to use a tool or fallback to the LLM."""
    msg = state["messages"][-1].content.lower()

    if "time" in msg:
        return {"messages": [{"role": "assistant", "content": tools.get_time()}]}

    if "date" in msg:
        return {"messages": [{"role": "assistant", "content": tools.get_date()}]}

    # Fallback to LLM
    llm_response = llm.invoke(msg)
    return {"messages": [{"role": "assistant", "content": llm_response.content}]}

# Build the state graph
graph = StateGraph(MessagesState)
graph.add_node("agent", router)
graph.set_entry_point("agent")

# Compile into a runnable agent
agent = graph.compile()

if __name__ == "__main__":
    # Simple test run
    response = agent.invoke({"messages": [{"role": "user", "content": "what is the time"}]})
    print("Assistant:", response["messages"][-1].content)
