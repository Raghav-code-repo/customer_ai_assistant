# api.py
import asyncio
import re
import json
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from fastmcp import Client
from langchain_ollama import ChatOllama

app = FastAPI(title="Customer Chat API")

# =========================
# CORS CONFIGURATION
# =========================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

MCP_URL = "http://localhost:8001/mcp"
MODEL = "llama3.2:3b"

# =========================
# REQUEST MODEL
# =========================
class ChatRequest(BaseModel):
    message: str

# =========================
# HELPERS
# =========================
def format_mcp_response(result):
    """Fallback formatter for MCP results"""
    if hasattr(result, "structuredContent") and result.structuredContent:
        return result.structuredContent
    if hasattr(result, "content") and result.content:
        texts = [item.text for item in result.content if hasattr(item, "text")]
        return "\n".join(texts)
    return str(result)

def route_query(query: str):
    """Route query to MCP tool"""
    q = query.lower()
    if "list" in q and "customer" in q:
        return "list_customers", {}
    elif "customer" in q:
        match = re.search(r"\b(\d{3})\b", q)
        if match:
            return "get_customer", {"customer_id": match.group()}
    return None, None

def mcp_response_to_english(result):
    """Convert MCP tool response to readable English"""
    data = None
    if hasattr(result, "structured_content") and result.structured_content:
        data = result.structured_content
    elif hasattr(result, "data") and result.data:
        data = result.data
    elif hasattr(result, "content") and result.content:
        try:
            data = json.loads(result.content[0].text)
        except Exception:
            return format_mcp_response(result)

    if isinstance(data, dict):
        return f"Customer {data.get('customer_id')}: {data.get('name')} is on the {data.get('plan')} plan and is currently {data.get('status')}."
    elif isinstance(data, list):
        lines = []
        for d in data:
            lines.append(f"Customer {d.get('customer_id')}: {d.get('name')} is on the {d.get('plan')} plan and is currently {d.get('status')}.")
        return "\n".join(lines)
    else:
        return str(data)

# =========================
# STREAM GENERATOR
# =========================
async def stream_response(message: str):
    try:
        tool_name, params = route_query(message)

        # Use FastMCP Client for MCP calls
        async with Client(MCP_URL) as client:
            if tool_name:
                try:
                    result = await client.call_tool(tool_name, params)
                    formatted = mcp_response_to_english(result)
                    yield f"data: {formatted}\n\n"
                    yield "data: [DONE]\n\n"
                    return
                except Exception as e:
                    yield f"data: {json.dumps({'error': 'MCP tool failed', 'details': str(e)})}\n\n"
                    yield "data: [DONE]\n\n"
                    return

        # Fallback to LLM (Ollama)
        try:
            llm = ChatOllama(model=MODEL, temperature=0)
            response = await llm.ainvoke(message)
            yield f"data: {json.dumps({'llm': response.content})}\n\n"
            yield "data: [DONE]\n\n"
        except Exception as e:
            yield f"data: {json.dumps({'error': 'LLM failed', 'details': str(e)})}\n\n"
            yield "data: [DONE]\n\n"

    except Exception as e:
        yield f"data: {json.dumps({'error': 'Stream setup failed', 'details': str(e)})}\n\n"
        yield "data: [DONE]\n\n"

# =========================
# API ENDPOINT
# =========================
@app.post("/chat")
async def chat(req: ChatRequest):
    return StreamingResponse(
        stream_response(req.message),
        media_type="text/event-stream"
    )