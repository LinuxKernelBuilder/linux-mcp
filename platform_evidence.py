"""Read the pinned platform inventory and bounded public Actions records."""
import json
from pathlib import Path
from urllib.request import Request, urlopen

CATALOG = json.loads((Path(__file__).parent / "catalog.json").read_text())
NAMES = {row["repo"] for row in CATALOG}

def projects(query=""):
    return [row for row in CATALOG if query.casefold() in row["repo"].casefold()
            or query.casefold() in row["summary"].casefold()]

def recent_runs(repository, limit=5):
    if repository not in NAMES or not 1 <= limit <= 15:
        raise ValueError("Select a catalog repository and request 1 to 15 runs")
    url = f"https://api.github.com/repos/{repository}/actions/runs?per_page={limit}"
    request = Request(url, headers={"Accept":"application/vnd.github+json", "User-Agent":"LinuxKernelBuilder-MCP"})
    with urlopen(request, timeout=15) as response:
        rows = json.load(response)["workflow_runs"]
    fields = ("name", "head_sha", "event", "status", "conclusion", "html_url", "updated_at")
    return {"repository":repository, "source":url, "runs":[{key:r[key] for key in fields} for r in rows]}
