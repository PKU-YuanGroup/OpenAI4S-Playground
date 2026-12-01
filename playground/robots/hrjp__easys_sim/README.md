# Easys simulated camera and balloon detector

`robots/hrjp__easys_sim` · Sensors and cameras · simulation · risk R0 · licence Apache-2.0

Easys simulated camera and balloon detector, adapted from hrjp/easys_sim. It runs `capture`. `capture`: capture a single image from a named camera with a declared resolution and exposure and return an image artifact reference. A simulator: the market serves it with a stand-in that needs no simulator install.

## Install in one command

Into the OpenAI4S Lab (fake backend; the lab starts and the agent can use it right away):

```bash
openai4s lab add robots/hrjp__easys_sim
```

First time? `git clone --recursive https://github.com/PKU-YuanGroup/OpenAI4S.git && cd OpenAI4S && ./setup.sh && source .venv/bin/activate`, then run the line above and `openai4s serve` (or use the Lab tab → Device market → Install).

As a standalone OpenMHS endpoint, from this repository:

```bash
git submodule update --init mhs
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs serve mhs/MHS/drivers/robots/hrjp__easys_sim --backend fake --port 7400
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs describe --endpoint http://127.0.0.1:7400
```

In any MCP host (Claude Desktop, Cursor, …):

```json
{
  "mcpServers": {
    "easys_sim": {
      "command": "python3",
      "args": [
        "-m",
        "mhs",
        "serve",
        "robots/hrjp__easys_sim",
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

- **Reads:** —
- **Sets:** —

| Action | What it does |
| --- | --- |
| `capture` | Capture a single image from a named camera with a declared resolution and exposure and return an image artifact reference. |

## Run it on the real simulator

The package's gate also passed on its real upstream simulator (record of 2026-11-30: linux/arm64, Python 3.12). Build that environment once; a container runtime (docker or podman) is needed. The upstream's packages are downloaded during the build and run only inside the container, which has no network while it serves:

```bash
git submodule update --init mhs
python3 mhs/tools/fetch_clone.py mhs/MHS/drivers/robots/hrjp__easys_sim        # the upstream at its pinned commit
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs sim build robots/hrjp__easys_sim
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs sim serve robots/hrjp__easys_sim --stdio   # or --mcp
```

In the OpenAI4S Lab, after the build:

```bash
openai4s lab add robots/hrjp__easys_sim --backend sim
```

In any MCP host:

```json
{
  "mcpServers": {
    "easys_sim-sim": {
      "command": "python3",
      "args": [
        "-m",
        "mhs",
        "sim",
        "serve",
        "robots/hrjp__easys_sim",
        "--mcp"
      ],
      "env": {
        "PYTHONPATH": "/path/to/OpenMHS/MHS/sdk/src"
      }
    }
  }
}
```

## Source and status

- Upstream: [hrjp/easys_sim](https://github.com/hrjp/easys_sim) at `65f5daeb8fb8` (Apache-2.0); fetch it with `python3 scripts/add_device.py robots/hrjp__easys_sim` only if you need the native backend.
- Driver and generated reference: [OpenMHS `MHS/drivers/robots/hrjp__easys_sim`](https://github.com/PKU-YuanGroup/OpenMHS/tree/main/MHS/drivers/robots/hrjp__easys_sim) · [REFERENCE.md](https://github.com/PKU-YuanGroup/OpenMHS/blob/main/MHS/drivers/robots/hrjp__easys_sim/REFERENCE.md)
- Website: https://mhs.openai4s.org/market/robots/hrjp__easys_sim/
- Validation: contract checked on the fake backend and on the real upstream simulator (linux/arm64, Python 3.12, 2026-11-30). That is not a hardware qualification; driving hardware is an explicit operator decision, and a software stop never replaces a hardware e-stop.
