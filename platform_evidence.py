"""Read the pinned platform inventory and bounded public Actions records."""
import json
import os
from pathlib import Path
from urllib.request import Request, urlopen

CATALOG = json.loads((Path(__file__).parent / "catalog.json").read_text())
NAMES = {row["repo"] for row in CATALOG}

def projects(query=""):
    return [row for row in CATALOG if query.casefold() in row["repo"].casefold()
            or query.casefold() in row["summary"].casefold()]

def github(path):
    url = "https://api.github.com/" + path
    request = Request(url, headers={"Accept":"application/vnd.github+json", "User-Agent":"LinuxKernelBuilder-MCP"})
    token = os.environ.get("LKB_GITHUB_TOKEN")
    if token:
        request.add_unredirected_header("Authorization", "Bearer " + token)
    with urlopen(request, timeout=15) as response:
        return json.load(response)


def recent_runs(repository, limit=5):
    if repository not in NAMES or not 1 <= limit <= 15:
        raise ValueError("Select a catalog repository and request 1 to 15 runs")
    path = f"repos/{repository}/actions/runs?per_page={limit}"
    rows = github(path)["workflow_runs"]
    url = "https://api.github.com/" + path
    fields = ("name", "head_sha", "event", "status", "conclusion", "html_url", "updated_at")
    return {"repository":repository, "source":url, "runs":[{key:r[key] for key in fields} for r in rows]}


def run_evidence(repository, run_id):
    if repository not in NAMES or not isinstance(run_id, int) or not 0 < run_id < 10**15:
        raise ValueError("Supply a catalog repository and a positive GitHub run ID")
    path = f"repos/{repository}/actions/runs/{run_id}"
    run = github(path)
    jobs = github(path + "/jobs?per_page=100")
    artifacts = github(path + "/artifacts?per_page=100")
    return {
        "repository": repository, "run": run["html_url"], "head_sha": run["head_sha"],
        "status": run["status"], "conclusion": run["conclusion"], "attempt": run["run_attempt"],
        "jobs_total": jobs["total_count"],
        "jobs": [{"name": job["name"], "url": job["html_url"], "conclusion": job["conclusion"],
                  "status": job["status"], "failed_steps": [step["name"] for step in job.get("steps", [])
                                                              if step["conclusion"] == "failure"]}
                 for job in jobs["jobs"]],
        "artifacts_total": artifacts["total_count"],
        "artifacts": [{key: item.get(key) for key in ("name", "id", "expired", "expires_at", "digest", "size_in_bytes")}
                      for item in artifacts["artifacts"]],
    }
