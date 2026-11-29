# ENPS-DWA social navigation simulator

`robots/rgnc__enps_dwa` · Simulation · mobile robots · simulation · risk R0 · licence GPL-3.0

ENPS-DWA social navigation simulator, adapted from rgnc/enps_dwa. It reads `read_odometry` and `read_laser_scan`. A simulator: the market serves it with a stand-in that needs no simulator install.

## Install in one command

Into the OpenAI4S Lab (fake backend; the lab starts and the agent can use it right away):

```bash
openai4s lab add robots/rgnc__enps_dwa
```

First time? `git clone --recursive https://github.com/PKU-YuanGroup/OpenAI4S.git && cd OpenAI4S && ./setup.sh && source .venv/bin/activate`, then run the line above and `openai4s serve` (or use the Lab tab → Device market → Install).

As a standalone OpenMHS endpoint, from this repository:

```bash
git submodule update --init mhs
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs serve mhs/MHS/drivers/robots/rgnc__enps_dwa --backend fake --port 7400
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs describe --endpoint http://127.0.0.1:7400
```

In any MCP host (Claude Desktop, Cursor, …):

```json
{
  "mcpServers": {
    "enps_dwa": {
      "command": "python3",
      "args": [
        "-m",
        "mhs",
        "serve",
        "robots/rgnc__enps_dwa",
        "--mcp"
      ],
      "env": {
        "PYTHONPATH": "/path/to/OpenMHS/MHS/sdk/src"
      }
    }
  }
}
```

## What it exposes

- **Reads:** `read_odometry`, `read_laser_scan`
- **Sets:** —

## The real simulator

No simulator record yet: the commands above serve a pure-Python stand-in with the same interface. The upstream simulator has not been run through OpenMHS for this package.

## Source and status

- Upstream: [rgnc/enps_dwa](https://github.com/rgnc/enps_dwa) at `ce876244db34` (GPL-3.0); fetch it with `python3 scripts/add_device.py robots/rgnc__enps_dwa` only if you need the native backend.
- Driver and generated reference: [OpenMHS `MHS/drivers/robots/rgnc__enps_dwa`](https://github.com/PKU-YuanGroup/OpenMHS/tree/main/MHS/drivers/robots/rgnc__enps_dwa) · [REFERENCE.md](https://github.com/PKU-YuanGroup/OpenMHS/blob/main/MHS/drivers/robots/rgnc__enps_dwa/REFERENCE.md)
- Website: https://mhs.openai4s.org/market/robots/rgnc__enps_dwa/
- Validation: contract checked on the fake backend. That is not a hardware qualification; driving hardware is an explicit operator decision, and a software stop never replaces a hardware e-stop.
