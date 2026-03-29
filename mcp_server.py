# mcp_server.py
from fastmcp import FastMCP

mcp = FastMCP("CustomerServer")

# Mock customer data
customers = {
    "101": {"customer_id": "101", "name": "Ravi Kumar", "plan": "Premium", "status": "Active"},
    "102": {"customer_id": "102", "name": "Anita Sharma", "plan": "Basic", "status": "Inactive"},
    "103": {"customer_id": "103", "name": "Priya Patel", "plan": "Premium", "status": "Active"},
    "104": {"customer_id": "104", "name": "Vikram Singh", "plan": "Basic", "status": "Active"},
}

@mcp.tool()
def get_customer(customer_id: str):
    return customers.get(customer_id, {"customer_id": customer_id, "name": "Unknown", "plan": "Unknown", "status": "Unknown"})

@mcp.tool()
def list_customers():
    return list(customers.values())

if __name__ == "__main__":
    print("Starting MCP server on http://localhost:8001 ...")
    print("Registered tools:", mcp.list_tools())  # Show tools at startup
    mcp.run(transport="http", port=8001)