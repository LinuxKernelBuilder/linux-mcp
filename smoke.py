"""Check actual SDK stdio transport, allowed repositories and live run evidence."""
import asyncio
from pathlib import Path
import sys
from mcp import Client, StdioServerParameters

async def check():
    proc = StdioServerParameters(command=sys.executable, args=[str(Path(__file__).with_name("server.py"))])
    async with Client(proc, read_timeout_seconds=45) as client:
        tools = await client.list_tools()
        assert {tool.name for tool in tools.tools} == {"platform_projects", "platform_runs"}
        found = await client.call_tool("platform_projects", {"query":"linux-lfs-builder"})
        assert [x["repo"] for x in found.structured_content["items"]] == ["LinuxKernelBuilder/linux-lfs-builder"]
        result = await client.call_tool("platform_runs", {"repository":"LinuxKernelBuilder/linux-lfs-builder","limit":1})
        row = result.structured_content["runs"][0]
        assert row["html_url"].startswith("https://github.com/LinuxKernelBuilder/linux-lfs-builder/actions/runs/")
        print(row)
        invalid = await client.call_tool("platform_runs", {"repository":"unknown/project"})
        assert invalid.is_error

if __name__ == "__main__":
    asyncio.run(check())
