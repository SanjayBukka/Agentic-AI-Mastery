import os
import asyncio
from dotenv import load_dotenv

from langgraph.graph import StateGraph, START
from langgraph.graph import MessagesState
from langgraph.prebuilt import ToolNode, tools_condition

from langchain_ollama import ChatOllama
from langchain_mcp_adapters.client import MultiServerMCPClient


load_dotenv()


async def main():
    # Get OpenWeather key
    owm_key = os.getenv("OWM_API_KEY")
    if not owm_key:
        raise ValueError("OWM_API_KEY not found in .env or environment variables.")

    # MCP client (multiple servers)
    client = MultiServerMCPClient(
        {
            "weather": {
                "transport": "stdio",
                "command": r"C:\Users\Sanjay\Desktop\Agentic_AI\07_MCP\01_Single_MCP_Server\mcp-openweather\mcp-weather.exe",
                "args": [],
                "env": {
                "OWM_API_KEY": os.getenv("OWM_API_KEY")
            },
            },
        }
    )

    # Load MCP tools
    tools = await client.get_tools()

    # llama model 
    model = ChatOllama(
        model="llama3.2",
        base_url="http://localhost:11434",
        temperature=0
    )

    # Model node
    def call_model(state: MessagesState):
        response = model.bind_tools(tools).invoke(state["messages"])
        return {"messages": response}

    # Build LangGraph
    builder = StateGraph(MessagesState)

    builder.add_node("call_model", call_model)
    builder.add_node("tools", ToolNode(tools))

    builder.add_edge(START, "call_model")
    builder.add_conditional_edges("call_model", tools_condition)
    builder.add_edge("tools", "call_model")

    graph = builder.compile()

    print("\n--- MCP Agent with Ollama (Weather) ---")

    while True:
        user_question = input("\nAsk me anything (weather) → ")
        if user_question.strip().lower() in ["exit", "quit"]:
            print("Goodbye! ")
            break

        print("\nAgent is thinking...")
        result = await graph.ainvoke({"messages": user_question})

        print("\nAnswer ")
        print(result["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())
