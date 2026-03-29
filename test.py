# # test.py
# import asyncio
# from fastmcp import Client

# # Correct URL includes /mcp
# client = Client("http://localhost:8001/mcp")

# async def main():
#     for attempt in range(5):
#         try:
#             async with client:
#                 customer = await client.call_tool("get_customer", {"customer_id": "102"})
#                 print("Customer 102:", customer)

#                 all_customers = await client.call_tool("list_customers", {})
#                 print("All customers:", all_customers)
#                 return
#         except Exception as e:
#             print(f"Attempt {attempt+1}: Failed to connect, retrying...", e)
#             await asyncio.sleep(1)

# asyncio.run(main())


from fastmcp import Client
import asyncio

async def test():
    client = Client("http://localhost:8001/mcp")
    async with client:
        print(await client.call_tool("list_customers"))
        print(await client.call_tool("get_customer", {"customer_id": "102"}))

asyncio.run(test())