# BESSY II vacuum sensor (bact2, read only)

`labs/tmsangohan__bact2` · Sensors and cameras · hardware driver, served here on its **fake backend** (no instrument needed) · risk R1 · licence NOASSERTION

BESSY II vacuum sensor (bact2, read only), adapted from tmsangohan/bact2. It reads `pressure`, `quality` and `read_pressure`. A hardware driver: the market serves its fake backend, so no instrument is needed.

## Install in one command

Into the OpenAI4S Lab (fake backend; the lab starts and the agent can use it right away):

```bash
openai4s lab add labs/tmsangohan__bact2
```

First time? `git clone --recursive https://github.com/PKU-YuanGroup/OpenAI4S.git && cd OpenAI4S && ./setup.sh && source .venv/bin/activate`, then run the line above and `openai4s serve` (or use the Lab tab → Device market → Install).

As a standalone OpenMHS endpoint, from this repository:

```bash
git submodule update --init mhs
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs serve mhs/MHS/drivers/labs/tmsangohan__bact2 --backend fake --port 7400
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs describe --endpoint http://127.0.0.1:7400
```

In any MCP host (Claude Desktop, Cursor, …):

```json
{
  "mcpServers": {
    "bact2": {
      "command": "python3",
      "args": [
        "-m",
        "mhs",
        "serve",
        "labs/tmsangohan__bact2",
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

- **Reads:** `pressure`, `quality`, `read_pressure`
- **Sets:** —

## Source and status

- Upstream: [tmsangohan/bact2](https://github.com/tmsangohan/bact2) at `1521bf0323aa` (NOASSERTION); fetch it with `python3 scripts/add_device.py labs/tmsangohan__bact2` only if you need the native backend.
- Driver and generated reference: [OpenMHS `MHS/drivers/labs/tmsangohan__bact2`](https://github.com/PKU-YuanGroup/OpenMHS/tree/main/MHS/drivers/labs/tmsangohan__bact2) · [REFERENCE.md](https://github.com/PKU-YuanGroup/OpenMHS/blob/main/MHS/drivers/labs/tmsangohan__bact2/REFERENCE.md)
- Website: https://mhs.openai4s.org/market/labs/tmsangohan__bact2/
- Validation: contract checked on the fake backend. That is not a hardware qualification; driving hardware is an explicit operator decision, and a software stop never replaces a hardware e-stop.
