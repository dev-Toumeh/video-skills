#!/usr/bin/env python3
"""Set up the skills for one workspace folder: Claude Code and Codex find them only when started there.

Usage, from the workspace folder:  python3 skills/scripts/register_skills.py [--client claude|codex]
Links the skills, adds AGENTS.md, and connects Resolve Bridge if it is installed next to skills/.
Nothing that already exists is replaced, and nothing in the home folder is touched. Safe to run again."""
import argparse
import json
import os
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CLIENTS = {"claude": ".claude", "codex": ".agents"}


def link_skills(workspace, client):
    """Link every bundled skill into the client's project folder. Returns the names that were already taken."""
    folder = workspace / CLIENTS[client] / "skills"
    folder.mkdir(parents=True, exist_ok=True)
    entries = [*ROOT.glob("*/SKILL.md"), *ROOT.glob("remotion-official/*/SKILL.md")]
    sources = sorted(e.parent for e in entries if not e.parent.name.startswith(".") and e.parent.name != "naseem-local")
    taken = []
    for source in sources:
        link = folder / source.name
        if link.exists() and link.resolve() == source:
            continue
        try:
            link.symlink_to(os.path.relpath(source, folder), target_is_directory=True)
        except FileExistsError:
            taken.append(link)
    print(f"{client}: {len(sources) - len(taken)} of {len(sources)} skills linked in {folder.relative_to(workspace)}/")
    for link in taken:
        print(f"  kept your own {link.relative_to(workspace)}; rename or remove it to use the bundled skill")
    return taken


def add_instructions(workspace, jobs, clients):
    """AGENTS.md sends both agents to JOBS.md. Claude Code reads it when the folder has no CLAUDE.md of its own."""
    agents, claude = workspace / "AGENTS.md", workspace / "CLAUDE.md"
    line = f"Before any video, DaVinci Resolve, Fusion, map or Remotion task, read `{jobs}` and follow the steps for the job."
    if not agents.exists():
        agents.write_text(f"# Video workspace\n\n- {line}\n- House rules: off (the library author's own style; change to `on` to use it)\n- Add your own style rules below: fonts, colours, map source, caption style.\n", encoding="utf-8")
        print("AGENTS.md: created")
    elif jobs in agents.read_text(encoding="utf-8"):
        print("AGENTS.md: already points to the skills")
    else:
        print(f"AGENTS.md: yours was kept. Add this line to it:\n  {line}")
    if "claude" in clients and claude.exists() and not any(word in claude.read_text(encoding="utf-8") for word in ("@AGENTS.md", jobs)):
        print("CLAUDE.md: yours was kept. Add this line to it, or Claude Code will not read AGENTS.md:\n  @AGENTS.md")


def connect_bridge(workspace, client):
    """Add Resolve Bridge to the project settings of one client."""
    bridge = ROOT.parent / "resolve-bridge"
    python, server = bridge / ".venv/bin/python", bridge / "mcp/server.py"
    if not (python.exists() and server.exists()):
        print(f"{client}: Resolve Bridge is not installed next to skills/, so it was not connected")
        return
    if client == "claude":
        path = workspace / ".mcp.json"
        try:
            settings = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
            servers = settings.setdefault("mcpServers", {})
            known = "resolve-bridge" in servers
        except (ValueError, AttributeError, TypeError):
            print("claude: .mcp.json could not be read, so it was left as it is")
            return
        if not known:
            servers["resolve-bridge"] = {"type": "stdio", "command": str(python), "args": [str(server)]}
            path.write_text(json.dumps(settings, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    else:
        path = workspace / ".codex/config.toml"
        text = path.read_text(encoding="utf-8") if path.exists() else ""
        known = "resolve-bridge" in text
        if not known:
            path.parent.mkdir(exist_ok=True)
            gap = "\n" if text.endswith("\n") else "\n\n" if text else ""
            table = f"[mcp_servers.resolve-bridge]\ncommand = {json.dumps(str(python))}\nargs = [{json.dumps(str(server))}]\n"
            path.write_text(text + gap + table, encoding="utf-8")
    print(f"{client}: Resolve Bridge {'is already' if known else 'connected'} in {path.relative_to(workspace)}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--workspace", type=Path, default=Path.cwd(), help="folder to set up (default: the current one)")
    parser.add_argument("--client", choices=CLIENTS, help="set up only one of them (default: both)")
    args = parser.parse_args()
    workspace = args.workspace.resolve()
    if workspace == Path.home() or workspace.is_relative_to(ROOT):
        parser.error("run this from the folder that contains skills/, not from skills/ or your home folder")
    taken = []
    clients = [args.client] if args.client else list(CLIENTS)
    for client in clients:
        taken += link_skills(workspace, client)
        connect_bridge(workspace, client)
    add_instructions(workspace, Path(os.path.relpath(ROOT / "JOBS.md", workspace)).as_posix(), clients)
    return int(bool(taken))


if __name__ == "__main__":
    raise SystemExit(main())
