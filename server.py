"""Start a read-only LinuxKernelBuilder MCP server on stdio."""
from typing import Any
from mcp.server import MCPServer
from platform_evidence import projects, recent_runs, run_evidence

server = MCPServer("LinuxKernelBuilder")

@server.tool()
def platform_projects(query: str = "") -> dict[str, Any]:
    """Find repositories in the Linux development platform."""
    return {"items": projects(query)}

@server.tool()
def platform_runs(repository: str, limit: int = 5) -> dict[str, Any]:
    """Read recent GitHub Actions runs, including failures and unfinished jobs."""
    return recent_runs(repository, limit)

@server.tool()
def platform_run_evidence(repository: str, run_id: int) -> dict[str, Any]:
    """Inspect actual jobs, failed steps and retained artifact digests. At most 100 jobs and artifacts are returned."""
    return run_evidence(repository, run_id)

if __name__ == "__main__":
    server.run(transport="stdio")
