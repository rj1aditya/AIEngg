"""
Real-World MCP Client Example (100% Free, Zero API Keys)
========================================================
Connects to the official `mcp-server-fetch` MCP server published
on PyPI by the Model Context Protocol project.

You write ONLY the client — you never wrote or edit the server!
Your script talks to the local server over `stdio`, and the server
fetches public web pages over `HTTPS` and converts them to Markdown.

Run (Option 1 — recommended, no manual install):
  1. Ensure `uv` is installed:  curl -LsSf https://astral.sh/uv/install.sh | sh
  2. Run:                       python3 agent-practice/real_world_fetch_mcp.py

Run (Option 2 — with pip if you prefer not to use uvx):
  1. python3 -m pip install -U mcp mcp-server-fetch
  2. Change command="uvx", args=["mcp-server-fetch"] to:
     command=sys.executable, args=["-m", "mcp_server_fetch"]
"""

import sys
import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main():
    # Point to the third-party MCP server published on PyPI
    server_params = StdioServerParameters(
        command=sys.executable, args=["-m", "mcp_server_fetch"]
    )

    # 1. Start the server as a local subprocess (stdio) & connect
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            # Phase 1: Initialize handshake
            await session.initialize()

            # Phase 2: Discover tools (tools/list)
            tools_result = await session.list_tools()
            print("Discovered tools from mcp-server-fetch:")
            for tool in tools_result.tools:
                print(f"  - {tool.name}: {tool.description[:70]}...")

            # Phase 3: Operate — call the tool (tools/call)
            print("\nCalling fetch(url='https://example.com')...")
            result = await session.call_tool(
                "fetch",
                arguments={"url": "https://example.com", "max_length": 500},
            )

            print("\nResult from server:")
            for item in result.content:
                print(item.text)


if __name__ == "__main__":
    asyncio.run(main())
