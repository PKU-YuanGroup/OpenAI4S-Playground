#!/usr/bin/env python3
"""Publish every OpenMHS market package: device.json, a README per device and CATALOG.md.

The source of truth is the pinned submodule's market index, ``mhs/MHS/drivers/market.json``
(``python3 -m mhs market build`` in OpenMHS). Upstream checkouts are fetched on demand.
"""
import argparse
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MARKET = ROOT / "mhs/MHS/drivers/market.json"
SITE = "https://mhs.openai4s.org"


def read(path):
    return json.loads(path.read_text())


def site_page(package):
    return f"{SITE}/market/{package}/"


def devices():
    existing = {read(path)["mhs_package"]: path.parent.relative_to(ROOT)
                for path in (ROOT / "playground").glob("**/device.json")}
    rows = []
    for entry in read(MARKET)["packages"]:
        key = entry["id"]
        served = f"mhs/MHS/drivers/{key}"
        folder = existing.get(served, Path("playground") / key)
        upstream = entry["upstream"]
        rows.append({
            "name": str(folder.relative_to("playground")), "package": key, "mhs_package": served,
            "title": entry["name"], "category": entry["category"], "topic": entry.get("topic"),
            "intro": entry["intro"], "website": site_page(key),
            "upstream": {"repo_url": upstream["repo_url"], "commit": upstream["commit"],
                         "license": upstream.get("license"), "path": str(folder / "upstream")},
            "family": entry.get("family"), "role": entry.get("role"),
            "mode": entry["mode"], "risk": entry["risk"], "backends": entry["backends"],
            "validation": {"backend": "fake", "status": entry.get("evidence", "contract_checked")},
            "validations": validations(entry),
            "install_openai4s": entry["install"]["openai4s"],
            "serve_http": f"PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs serve {served} --backend fake --port 7400",
            "serve_mcp": f"PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs serve {served} --backend fake --mcp",
            **simulator_commands(entry, served),
            "_entry": entry,
        })
    return rows


def validations(entry):
    """Every backend the package's gate passed on. `validation` (the fake backend) stays as consumers know it."""
    rows = [{"backend": "fake", "status": entry.get("evidence", "contract_checked")}]
    sim = entry.get("sim")
    if sim:
        rows.append({"backend": "sim", "status": sim.get("status", "contract_checked"),
                     "platform": sim.get("platform"), "python": sim.get("python"),
                     "checked_at": sim.get("checked_at")})
    return rows


def simulator_commands(entry, served):
    """Commands that run a package on its real upstream simulator; only for a package with a simulator record."""
    if not entry.get("sim"):
        return {}
    key = entry["id"]
    return {
        "fetch_upstream": f"python3 mhs/tools/fetch_clone.py {served}",
        "build_sim": f"PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs sim build {key}",
        "serve_sim": f"PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs sim serve {key} --stdio",
        "install_openai4s_sim": f"{entry['install']['openai4s']} --backend sim",
    }


def simulator_section(row):
    """README section for a simulation: how to run the real simulator, or that no record exists yet."""
    sim = row["_entry"].get("sim")
    if row["mode"] != "simulated":
        return []
    if not sim:
        return [
            "## The real simulator",
            "",
            "No simulator record yet: the commands above serve a pure-Python stand-in with the same interface. The "
            "upstream simulator has not been run through OpenMHS for this package.",
            "",
        ]
    short = row["package"].split("/", 1)[-1].split("__", 1)[-1]
    mcp = json.dumps({"mcpServers": {short + "-sim": {
        "command": "python3", "args": ["-m", "mhs", "sim", "serve", row["package"], "--mcp"],
        "env": {"PYTHONPATH": "/path/to/OpenMHS/MHS/sdk/src"}}}}, indent=2)
    return [
        "## Run it on the real simulator",
        "",
        f"The package's gate also passed on its real upstream simulator (record of {sim.get('checked_at')}: "
        f"{sim.get('platform')}, Python {sim.get('python')}). Build that environment once; a container runtime "
        "(docker or podman) is needed. The upstream's packages are downloaded during the build and run only inside "
        "the container, which has no network while it serves:",
        "",
        "```bash",
        "git submodule update --init mhs",
        row["fetch_upstream"] + "        # the upstream at its pinned commit",
        row["build_sim"],
        row["serve_sim"] + "   # or --mcp",
        "```",
        "",
        "In the OpenAI4S Lab, after the build:",
        "",
        "```bash",
        row["install_openai4s_sim"],
        "```",
        "",
        "In any MCP host:",
        "",
        "```json",
        mcp,
        "```",
        "",
    ]


def _names(items):
    return ", ".join(f"`{i}`" for i in items) or "—"


def device_readme(row):
    entry = row["_entry"]
    up = row["upstream"]
    short = row["package"].split("/", 1)[-1].split("__", 1)[-1]
    actions = "\n".join(f"| `{a['name']}` | {(a.get('description') or '').strip()} |" for a in entry["actions"])
    mode = ("simulation" if row["mode"] == "simulated"
            else "hardware driver, served here on its **fake backend** (no instrument needed)")
    mcp = json.dumps({"mcpServers": {short: {
        "command": "python3", "args": ["-m", "mhs", "serve", row["package"], "--mcp"],
        "env": {"PYTHONPATH": "/path/to/OpenMHS/MHS/sdk/src"}}}}, indent=2)
    lines = [
        f"# {row['title']}",
        "",
        f"`{row['package']}` · {row['category']}{' · ' + row['topic'] if row.get('topic') else ''} · {mode} · "
        f"risk {row['risk']} · licence {up['license'] or 'see upstream'}",
        "",
        entry["intro"],
        "",
        "## Install in one command",
        "",
        "Into the OpenAI4S Lab (fake backend; the lab starts and the agent can use it right away):",
        "",
        "```bash",
        row["install_openai4s"],
        "```",
        "",
        "First time? `git clone --recursive https://github.com/PKU-YuanGroup/OpenAI4S.git && cd OpenAI4S && "
        "./setup.sh && source .venv/bin/activate`, then run the line above and `openai4s serve` "
        "(or use the Lab tab → Device market → Install).",
        "",
        "As a standalone OpenMHS endpoint, from this repository:",
        "",
        "```bash",
        "git submodule update --init mhs",
        row["serve_http"],
        "PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs describe --endpoint http://127.0.0.1:7400",
        "```",
        "",
        "In any MCP host (Claude Desktop, Cursor, …):",
        "",
        "```json",
        mcp,
        "```",
        "",
        "## What it exposes",
        "",
        f"- **Reads:** {_names(entry['measures'])}",
        f"- **Sets:** {_names(entry['adjusts'])}",
        "",
    ]
    if actions:
        lines += ["| Action | What it does |", "| --- | --- |", actions, ""]
    lines += simulator_section(row)
    sim = entry.get("sim")
    checked = ("contract checked on the fake backend and on the real upstream simulator "
               f"({sim.get('platform')}, Python {sim.get('python')}, {sim.get('checked_at')})" if sim
               else "contract checked on the fake backend")
    lines += [
        "## Source and status",
        "",
        f"- Upstream: [{up['repo_url'].removeprefix('https://github.com/')}]({up['repo_url']}) at "
        f"`{(up['commit'] or '')[:12]}` ({up['license'] or 'licence: see upstream'}); fetch it with "
        f"`python3 scripts/add_device.py {row['package']}` only if you need the native backend.",
        f"- Driver and generated reference: [OpenMHS `MHS/drivers/{row['package']}`]"
        f"(https://github.com/PKU-YuanGroup/OpenMHS/tree/main/MHS/drivers/{row['package']}) · "
        f"[REFERENCE.md](https://github.com/PKU-YuanGroup/OpenMHS/blob/main/MHS/drivers/{row['package']}/REFERENCE.md)",
        f"- Website: {row['website']}",
        f"- Validation: {checked}. That is not a hardware qualification; "
        "driving hardware is an explicit operator decision, and a software stop never replaces a hardware e-stop.",
        "",
    ]
    return "\n".join(lines)


def catalog(rows):
    groups = defaultdict(list)
    for row in rows:
        groups[row["category"]].append(row)
    order = sorted(groups, key=lambda c: (-len(groups[c]), c))
    out = [
        "# Device catalog",
        "",
        f"{len(rows)} OpenMHS market devices, grouped by category. Install any of them into the OpenAI4S Lab with",
        "`openai4s lab add <id>`; every page has the standalone and MCP commands too. Search and filter on",
        f"[{SITE}/market/]({SITE}/market/). \"Checked on\" lists the backends the package's gate passed on: "
        f"{sum(1 for r in rows if len(r['validations']) > 1)} simulations also passed on their real upstream "
        "simulator and can be run there (`--backend sim`).",
        "",
        " · ".join(f"[{c} ({len(groups[c])})](#{c.lower().replace(' ', '-')})" for c in order),
        "",
    ]
    for category in order:
        out += [f"## {category}", "", "| Device | Mode | Risk | Checked on | Install |",
                "| --- | --- | --- | --- | --- |"]
        for row in sorted(groups[category], key=lambda r: r["title"].lower()):
            title = row["title"].replace("|", "\\|")
            checked = ", ".join("real simulator" if v["backend"] == "sim" else v["backend"]
                                for v in row["validations"])
            out.append(f"| [{title}](playground/{row['name']}/README.md) | {row['mode']} | {row['risk']} | "
                       f"{checked} | `openai4s lab add {row['package']}` |")
        out.append("")
    return "\n".join(out)


def outputs(rows):
    public = [{k: v for k, v in row.items() if not k.startswith("_")} for row in rows]
    result = {
        ROOT / "devices.json": json.dumps({"website": f"{SITE}/market/", "count": len(public), "devices": public},
                                          indent=2, ensure_ascii=False) + "\n",
        ROOT / "CATALOG.md": catalog(rows),
    }
    for row, doc in zip(rows, public):
        base = ROOT / "playground" / row["name"]
        result[base / "device.json"] = json.dumps(doc, indent=2, ensure_ascii=False) + "\n"
        result[base / "README.md"] = device_readme(row)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="report catalog drift without writing")
    args = parser.parse_args()
    if not MARKET.is_file():
        parser.error("mhs/MHS/drivers/market.json not found; run `git submodule update --init mhs` "
                     "(an OpenMHS with `mhs market`)")
    rows = devices()
    wanted = outputs(rows)
    different = []
    for path, text in wanted.items():
        if not path.is_file() or path.read_text() != text:
            different.append(str(path.relative_to(ROOT)))
            if not args.check:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text)
    # A package that left the market leaves its generated pair behind: device.json is written by this script only.
    for record in sorted((ROOT / "playground").glob("**/device.json")):
        if record in wanted:
            continue
        for orphan in (record, record.with_name("README.md")):
            if orphan.is_file():
                different.append(str(orphan.relative_to(ROOT)) + " (no longer in the market)")
                if not args.check:
                    orphan.unlink()
    if args.check and different:
        parser.exit(1, "catalog drift: " + ", ".join(different[:10]) + "\n")
    print(f"{len(rows)} market packages; {len(different)} {'stale' if args.check else 'updated'} files")


if __name__ == "__main__":
    main()
