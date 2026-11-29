# Lake Shore Model 218 temperature monitor (devices.ls218.DeviceConnection)

`labs/jdmax__pt-atarg` · Thermal and process control · hardware driver, served here on its **fake backend** (no instrument needed) · risk R1 · licence NOASSERTION

Lake Shore Model 218 temperature monitor (devices.ls218.DeviceConnection), adapted from jdmax/pt-atarg. It reads `temperatures` and `read_channels`. A hardware driver: the market serves its fake backend, so no instrument is needed.

## Install in one command

Into the OpenAI4S Lab (fake backend; the lab starts and the agent can use it right away):

```bash
openai4s lab add labs/jdmax__pt-atarg
```

First time? `git clone --recursive https://github.com/PKU-YuanGroup/OpenAI4S.git && cd OpenAI4S && ./setup.sh && source .venv/bin/activate`, then run the line above and `openai4s serve` (or use the Lab tab → Device market → Install).

As a standalone OpenMHS endpoint, from this repository:

```bash
git submodule update --init mhs
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs serve mhs/MHS/drivers/labs/jdmax__pt-atarg --backend fake --port 7400
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs describe --endpoint http://127.0.0.1:7400
```

In any MCP host (Claude Desktop, Cursor, …):

```json
{
  "mcpServers": {
    "pt-atarg": {
      "command": "python3",
      "args": [
        "-m",
        "mhs",
        "serve",
        "labs/jdmax__pt-atarg",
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

- **Reads:** `temperatures`, `read_channels`
- **Sets:** —

## Source and status

- Upstream: [jdmax/pt-atarg](https://github.com/jdmax/pt-atarg) at `476a6a21a7a3` (NOASSERTION); fetch it with `python3 scripts/add_device.py labs/jdmax__pt-atarg` only if you need the native backend.
- Driver and generated reference: [OpenMHS `MHS/drivers/labs/jdmax__pt-atarg`](https://github.com/PKU-YuanGroup/OpenMHS/tree/main/MHS/drivers/labs/jdmax__pt-atarg) · [REFERENCE.md](https://github.com/PKU-YuanGroup/OpenMHS/blob/main/MHS/drivers/labs/jdmax__pt-atarg/REFERENCE.md)
- Website: https://mhs.openai4s.org/market/labs/jdmax__pt-atarg/
- Validation: contract checked on the fake backend. That is not a hardware qualification; driving hardware is an explicit operator decision, and a software stop never replaces a hardware e-stop.
