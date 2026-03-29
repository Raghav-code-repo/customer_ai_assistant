import asyncio
import re

from mcp.client.sse import sse_client
from mcp import ClientSession

from langchain_ollama import ChatOllama  # ✅ updated import


# =========================
# CONFIG
# =========================
MCP_URL = "http://localhost:8001/sse"
MODEL = "llama3.2:3b"


# =========================
# RESPONSE FORMATTER ✅ ADD HERE
# =========================
def format_mcp_response(result):
    try:
        if hasattr(result, "structuredContent") and result.structuredContent:
            return result.structuredContent

        if hasattr(result, "content") and result.content:
            texts = []
            for item in result.content:
                if hasattr(item, "text"):
                    texts.append(item.text)
            return "\n".join(texts)

        return str(result)

    except Exception:
        return str(result)


# =========================
# ROUTER
# =========================
def route_query(query: str):
    q = query.lower()

    if "list" in q and "customer" in q:
        return "list_customers", {}

    elif "customer" in q:
        match = re.search(r"\d+", q)
        if match:
            return "get_customer", {"customer_id": match.group()}

    return None, None


# =========================
# MAIN
# =========================
async def main():
    print("🚀 MCP Agent (CLEAN OUTPUT VERSION)")

    async with sse_client(MCP_URL) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            llm = ChatOllama(model=MODEL, temperature=0)

            while True:
                user_input = input("\n🧑 You: ")

                if user_input.lower() in ["exit", "quit"]:
                    break

                tool_name, params = route_query(user_input)

                if tool_name:
                    print(f"⚡ MCP Tool Call: {tool_name}")

                    try:
                        result = await session.call_tool(tool_name, params)

                        # ✅ USE FORMATTER HERE
                        formatted = format_mcp_response(result)

                        print("🤖", formatted)

                    except Exception as e:
                        print("❌ MCP Error:", str(e))

                    continue

                # fallback LLM
                response = await llm.ainvoke(user_input)
                print("🤖", response.content)


if __name__ == "__main__":
    asyncio.run(main())