"""
Preflight check for the Govern AI models and agents through an API gateway lab.

Each task in this lab can be completed on its own, but every task shares one deployment:
the Citadel hub (azd up) plus a sample spoke. Before you start a task, run this script to
confirm your tools and your azd environment are ready:

    python setup/check_env.py --task 1

It never changes anything and never makes network calls. It only reads your local azd
environment files and checks which tools are on your PATH, then tells you what (if anything)
is missing so you can fix it before running the task's notebook.

Tasks and what they need:

    Task 1  Onboard AI backends and call the Universal LLM API   hub + spoke
    Task 2  Enforce access contracts with model RBAC and quotas  hub + spoke (+ Task 1 backends)
    Task 3  Observe usage, cost, and throttling                  hub (+ traffic from Task 1/2)
    Task 4  Protect sensitive data with PII policies             hub + spoke
    Task 5  Govern agent frameworks and the Unified AI API       hub + spoke (+ Task 2 contracts)
    Task 6  Publish a hosted agent and an A2A endpoint           hub + spoke (+ Task 2 contract)
    Task 7  Publish an HR MCP server through APIM                hub + spoke (+ deploy/publish MCP)
"""

import argparse
import json
import shutil
import sys
from pathlib import Path

# Tools every task needs on the PATH.
REQUIRED_TOOLS = ["az", "azd", "python"]

# The azd environment value that proves the Citadel hub was deployed.
HUB_MARKER = "AZURE_RESOURCE_GROUP"

# Per-task reminders: things this script cannot verify without network calls, but that the
# task depends on. Printed (not gated) so you know what else to have in place.
TASK_REMINDERS = {
    1: [
        "A sample spoke must be deployed (workshop/scripts/deploy-spoke-foundry).",
    ],
    2: [
        "A sample spoke must be deployed (workshop/scripts/deploy-spoke-foundry).",
        "Run Task 1 first so the gateway serves the models your contracts will allow.",
    ],
    3: [
        "Send traffic first (Task 1 and Task 2) so there is telemetry to explore.",
    ],
    4: [
        "A sample spoke must be deployed (workshop/scripts/deploy-spoke-foundry).",
    ],
    5: [
        "A sample spoke must be deployed (workshop/scripts/deploy-spoke-foundry).",
        "Run Task 2 first to create the Sales-Assistant, HR-ChatAgent, and Support-Bot contracts.",
    ],
    6: [
        "A sample spoke must be deployed (workshop/scripts/deploy-spoke-foundry).",
        "Run Task 2 first to create the Hub-HR-ChatAgent-DEV-LLM gateway connection.",
    ],
    7: [
        "A sample spoke must be deployed (workshop/scripts/deploy-spoke-foundry).",
        "Deploy and publish the MCP server first: workshop/mcp-hr/scripts/deploy-hr-mcp",
        "then workshop/mcp-hr/scripts/publish-hr-mcp-apim.",
    ],
}


def find_repo_root(start):
    """Walk up from start looking for the repo root (an azure.yaml or a .azure folder)."""
    for parent in [start, *start.parents]:
        if (parent / "azure.yaml").exists() or (parent / ".azure").is_dir():
            return parent
    return None


def read_azd_values(repo_root):
    """Read the default azd environment's values from local files only (no network).

    Returns a (values_dict, env_name, source_path) tuple. Any of these may be None/empty
    if azd has not been initialized yet.
    """
    values = {}
    if repo_root is None:
        return values, None, None

    azure_dir = repo_root / ".azure"
    config_path = azure_dir / "config.json"
    env_name = None
    if config_path.exists():
        try:
            env_name = json.loads(config_path.read_text(encoding="utf-8")).get(
                "defaultEnvironment"
            )
        except (ValueError, OSError):
            env_name = None

    if not env_name:
        return values, None, None

    env_file = azure_dir / env_name / ".env"
    if not env_file.exists():
        return values, env_name, env_file

    for line in env_file.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, raw = line.partition("=")
        values[key.strip()] = raw.strip().strip('"')
    return values, env_name, env_file


def main():
    parser = argparse.ArgumentParser(
        description="Check that your tools and azd environment are ready for a lab task."
    )
    parser.add_argument(
        "--task",
        type=int,
        choices=sorted(TASK_REMINDERS),
        required=True,
        help="Which task you're about to start (1-7).",
    )
    args = parser.parse_args()

    print(f"Checking readiness for Task {args.task}")

    ok = True

    # 1) Tools on PATH.
    print()
    print("Tools:")
    for tool in REQUIRED_TOOLS:
        found = shutil.which(tool) is not None
        print(f"  [{'ok ' if found else 'MISSING'}] {tool}")
        ok = ok and found

    # 2) Python version (3.13+ recommended by the lab).
    py_ok = sys.version_info >= (3, 13)
    print(f"  [{'ok ' if py_ok else 'warn'}] python {sys.version_info.major}.{sys.version_info.minor} "
          f"({'meets' if py_ok else 'below'} the recommended 3.13+)")

    # 3) azd environment / Citadel hub deployment.
    repo_root = find_repo_root(Path(__file__).resolve().parent)
    values, env_name, source = read_azd_values(repo_root)
    print()
    print("Deployment (from local azd environment):")
    if not env_name:
        print("  [MISSING] No azd environment found. Run 'azd env new citadel-workshop' and 'azd up'.")
        ok = False
    else:
        print(f"  [ok ] azd environment: {env_name}")
        hub_ready = bool(values.get(HUB_MARKER))
        print(f"  [{'ok ' if hub_ready else 'MISSING'}] Citadel hub ({HUB_MARKER})")
        if not hub_ready:
            print(f"        Run 'azd up' to deploy the hub. (read: {source})")
        ok = ok and hub_ready

    # 4) Task-specific reminders (informational, not gated).
    print()
    print("Also make sure (this script can't verify these without network calls):")
    for reminder in TASK_REMINDERS[args.task]:
        print(f"  [note] {reminder}")

    print()
    if ok:
        print(f"You look ready to start Task {args.task}. Review the reminders above, then open the task's notebook.")
        return 0
    print(f"Resolve the MISSING items above before starting Task {args.task}.")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
