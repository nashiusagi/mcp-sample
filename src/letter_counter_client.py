import asyncio
from fastmcp import Client
from fastmcp.client.transports import PythonStdioTransport

async def main():
    server_scripts = "/home/ryogo-ito/projects/mcp-sample/src/letter_counter.py"

    transport = PythonStdioTransport(script_path=server_scripts)

    async with Client(transport) as client:
        tools = await client.list_tools()
        print("Tools:", tools)

        result = await client.call_tool("letter_counter", {"word":"hello", "letter":"l"})
        print("Result:", result)

if __name__ == "__main__":
    asyncio.run(main())
