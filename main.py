from fastmcp import Client
import asyncio

# MCP_SERVER_URL = "http://localhost:8080/mcp"
# MCP_SERVER_URL = "https://mysalary-mcp-1018210330818.us-central1.run.app/mcp"
# MCP_SERVER_URL = "https://expenselm-mcp-1018210330818.us-central1.run.app/mcp"
MCP_SERVER_URL = "https://mcp.expenselm.ai/mcp"

async def main():
    # The client will automatically handle Google OAuth
    async with Client(MCP_SERVER_URL, auth="oauth") as client:
        # First-time connection will open Google login in your browser
        print("✓ Authenticated with Google!")
        
        # Test the protected tool
        # result = await client.call_tool("get_user_info")

        # fastmcp returns a CallToolResult object; grab the structured payload
        # user_info = result.data or result.structured_content
        # if user_info is None and result.content:
        #     first = result.content[0]
        #     text_value = getattr(first, "text", None)
        #     if text_value:
        #         try:
        #             import json
        #             user_info = json.loads(text_value)
        #         except Exception:
        #             pass

        # if not user_info:
        #     print(f"Unexpected tool response: {result}")
        #     return

        # print(f"Google user: {user_info.get('email')}")
        # print(f"Name: {user_info.get('name')}")

        tools = await client.list_tools()
        # tools -> list[mcp.types.Tool]
        
        for tool in tools:
            print(f"Tool: {tool.name}")
            print(f"Description: {tool.description}")
            if tool.inputSchema:
                print(f"Parameters: {tool.inputSchema}")
            # Access tags and other metadata
            if hasattr(tool, 'meta') and tool.meta:
                fastmcp_meta = tool.meta.get('_fastmcp', {})
                print(f"Tags: {fastmcp_meta.get('tags', [])}")

        result = await client.call_tool("get_latest_expenses")

        print(result)


if __name__ == "__main__":
    asyncio.run(main())
