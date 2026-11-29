# Thorlabs DCC1545M camera (zscan-optical-system)

`labs/pythondev0__zscan-optical-system` · Sensors and cameras · hardware driver, served here on its **fake backend** (no instrument needed) · risk R0 · licence MIT

Thorlabs DCC1545M camera (zscan-optical-system), adapted from pythondev0/zscan-optical-system. It reads `configured_width` and `configured_height`; runs `capture`. `capture`: capture a single image from a named camera with a declared resolution and exposure and return an image artifact reference. A hardware driver: the market serves its fake backend, so no instrument is needed.

## Install in one command

Into the OpenAI4S Lab (fake backend; the lab starts and the agent can use it right away):

```bash
openai4s lab add labs/pythondev0__zscan-optical-system
```

First time? `git clone --recursive https://github.com/PKU-YuanGroup/OpenAI4S.git && cd OpenAI4S && ./setup.sh && source .venv/bin/activate`, then run the line above and `openai4s serve` (or use the Lab tab → Device market → Install).

As a standalone OpenMHS endpoint, from this repository:

```bash
git submodule update --init mhs
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs serve mhs/MHS/drivers/labs/pythondev0__zscan-optical-system --backend fake --port 7400
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs describe --endpoint http://127.0.0.1:7400
```

In any MCP host (Claude Desktop, Cursor, …):

```json
{
  "mcpServers": {
    "zscan-optical-system": {
      "command": "python3",
      "args": [
        "-m",
        "mhs",
        "serve",
        "labs/pythondev0__zscan-optical-system",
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

- **Reads:** `configured_width`, `configured_height`
- **Sets:** —

| Action | What it does |
| --- | --- |
| `capture` | Capture a single image from a named camera with a declared resolution and exposure and return an image artifact reference. |

## Source and status

- Upstream: [pythondev0/zscan-optical-system](https://github.com/pythondev0/zscan-optical-system) at `114c2838f5c3` (MIT); fetch it with `python3 scripts/add_device.py labs/pythondev0__zscan-optical-system` only if you need the native backend.
- Driver and generated reference: [OpenMHS `MHS/drivers/labs/pythondev0__zscan-optical-system`](https://github.com/PKU-YuanGroup/OpenMHS/tree/main/MHS/drivers/labs/pythondev0__zscan-optical-system) · [REFERENCE.md](https://github.com/PKU-YuanGroup/OpenMHS/blob/main/MHS/drivers/labs/pythondev0__zscan-optical-system/REFERENCE.md)
- Website: https://mhs.openai4s.org/market/labs/pythondev0__zscan-optical-system/
- Validation: contract checked on the fake backend. That is not a hardware qualification; driving hardware is an explicit operator decision, and a software stop never replaces a hardware e-stop.
