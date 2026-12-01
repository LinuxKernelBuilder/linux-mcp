"""Start a read-only LinuxKernelBuilder MCP server on stdio."""
from typing import Any
from mcp.server import MCPServer
from platform_evidence import projects, recent_runs

server = MCPServer("LinuxKernelBuilder")

@server.tool()
def platform_projects(query: str = "") -> dict[str, Any]:
    """Find repositories in the Linux development platform."""
    return {"items": projects(query)}

@server.tool()
def platform_runs(repository: str, limit: int = 5) -> dict[str, Any]:
    """Read recent GitHub Actions runs, including failures and unfinished jobs."""
    return recent_runs(repository, limit)

if __name__ == "__main__":
    server.run(transport="stdio")
