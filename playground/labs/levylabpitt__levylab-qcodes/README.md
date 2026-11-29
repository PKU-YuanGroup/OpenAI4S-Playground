# LevyLab Multichannel Lock-in (MCLockin)

`labs/levylabpitt__levylab-qcodes` · Sensors and cameras · hardware driver, served here on its **fake backend** (no instrument needed) · risk R0 · licence NOASSERTION

LevyLab Multichannel Lock-in (MCLockin), adapted from levylabpitt/levylab-qcodes. It reads `identity`, `status` and `read_fields`. A hardware driver: the market serves its fake backend, so no instrument is needed.

## Install in one command

Into the OpenAI4S Lab (fake backend; the lab starts and the agent can use it right away):

```bash
openai4s lab add labs/levylabpitt__levylab-qcodes
```

First time? `git clone --recursive https://github.com/PKU-YuanGroup/OpenAI4S.git && cd OpenAI4S && ./setup.sh && source .venv/bin/activate`, then run the line above and `openai4s serve` (or use the Lab tab → Device market → Install).

As a standalone OpenMHS endpoint, from this repository:

```bash
git submodule update --init mhs
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs serve mhs/MHS/drivers/labs/levylabpitt__levylab-qcodes --backend fake --port 7400
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs describe --endpoint http://127.0.0.1:7400
```

In any MCP host (Claude Desktop, Cursor, …):

```json
{
  "mcpServers": {
    "levylab-qcodes": {
      "command": "python3",
      "args": [
        "-m",
        "mhs",
        "serve",
        "labs/levylabpitt__levylab-qcodes",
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

- **Reads:** `identity`, `status`, `read_fields`
- **Sets:** —

## Source and status

- Upstream: [levylabpitt/levylab-qcodes](https://github.com/levylabpitt/levylab-qcodes) at `d001dc1a34e9` (NOASSERTION); fetch it with `python3 scripts/add_device.py labs/levylabpitt__levylab-qcodes` only if you need the native backend.
- Driver and generated reference: [OpenMHS `MHS/drivers/labs/levylabpitt__levylab-qcodes`](https://github.com/PKU-YuanGroup/OpenMHS/tree/main/MHS/drivers/labs/levylabpitt__levylab-qcodes) · [REFERENCE.md](https://github.com/PKU-YuanGroup/OpenMHS/blob/main/MHS/drivers/labs/levylabpitt__levylab-qcodes/REFERENCE.md)
- Website: https://mhs.openai4s.org/market/labs/levylabpitt__levylab-qcodes/
- Validation: contract checked on the fake backend. That is not a hardware qualification; driving hardware is an explicit operator decision, and a software stop never replaces a hardware e-stop.
