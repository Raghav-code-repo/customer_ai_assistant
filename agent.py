import requests
from langchain.tools import tool

# ✅ NEW IMPORTS
from langchain_ollama import ChatOllama
from langchain.agents import create_agent

# -----------------------------
# TOOLS
# -----------------------------

@tool
def get_customer(customer_id: str) -> str:
    """Get customer details using customer_id (example: 101)"""
    try:
        res = requests.get(
            "http://localhost:8001/debug/get_customer",
            params={"customer_id": customer_id},
            timeout=5
        )
        return res.text
    except Exception as e:
        return f"Error: {str(e)}"


@tool
def list_customers() -> str:
    """List all customers"""
    try:
        res = requests.post(
            "http://localhost:8001/mcp/tools/list_customers",
            timeout=5
        )
        return res.text
    except Exception as e:
        return f"Error: {str(e)}"


tools = [get_customer, list_customers]

# -----------------------------
# LLM (FIXED)
# -----------------------------
llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

# -----------------------------
# AGENT (NEW API)
# -----------------------------
agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt="You are a helpful assistant that uses tools when needed."
)

# -----------------------------
# RUN LOOP
# -----------------------------
if __name__ == "__main__":
    print("🚀 MCP Agent Ready (FINAL VERSION)\n")

    while True:
        query = input("🧑 You: ")

        if query.lower() == "exit":
            break

        try:
            response = agent.invoke({
                "messages": [{"role": "user", "content": query}]
            })

            last_msg = response["messages"][-1]

            if hasattr(last_msg, "content"):
                print("\n🤖 Agent:", last_msg.content, "\n")
            else:
                print("\n🤖 Agent:", last_msg, "\n")

        except Exception as e:
            print("\n❌ Error:", str(e), "\n")