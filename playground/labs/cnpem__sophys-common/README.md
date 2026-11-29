# CompactERAS four-channel electrometer (read only)

`labs/cnpem__sophys-common` · Electronics and measurement · hardware driver, served here on its **fake backend** (no instrument needed) · risk R0 · licence LGPL-3.0

CompactERAS four-channel electrometer (read only), adapted from cnpem/sophys-common. It reads `version`, `supported_devices`, `voltage_ch1`, `voltage_ch2` and 8 more. A hardware driver: the market serves its fake backend, so no instrument is needed.

## Install in one command

Into the OpenAI4S Lab (fake backend; the lab starts and the agent can use it right away):

```bash
openai4s lab add labs/cnpem__sophys-common
```

First time? `git clone --recursive https://github.com/PKU-YuanGroup/OpenAI4S.git && cd OpenAI4S && ./setup.sh && source .venv/bin/activate`, then run the line above and `openai4s serve` (or use the Lab tab → Device market → Install).

As a standalone OpenMHS endpoint, from this repository:

```bash
git submodule update --init mhs
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs serve mhs/MHS/drivers/labs/cnpem__sophys-common --backend fake --port 7400
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs describe --endpoint http://127.0.0.1:7400
```

In any MCP host (Claude Desktop, Cursor, …):

```json
{
  "mcpServers": {
    "sophys-common": {
      "command": "python3",
      "args": [
        "-m",
        "mhs",
        "serve",
        "labs/cnpem__sophys-common",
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

- **Reads:** `version`, `supported_devices`, `voltage_ch1`, `voltage_ch2`, `voltage_ch3`, `voltage_ch4`, `current_ch1`, `current_ch2`, `current_ch3`, `current_ch4`, `measure_voltage`, `measure_current`
- **Sets:** —

## Source and status

- Upstream: [cnpem/sophys-common](https://github.com/cnpem/sophys-common) at `8bcf1e545117` (LGPL-3.0); fetch it with `python3 scripts/add_device.py labs/cnpem__sophys-common` only if you need the native backend.
- Driver and generated reference: [OpenMHS `MHS/drivers/labs/cnpem__sophys-common`](https://github.com/PKU-YuanGroup/OpenMHS/tree/main/MHS/drivers/labs/cnpem__sophys-common) · [REFERENCE.md](https://github.com/PKU-YuanGroup/OpenMHS/blob/main/MHS/drivers/labs/cnpem__sophys-common/REFERENCE.md)
- Website: https://mhs.openai4s.org/market/labs/cnpem__sophys-common/
- Validation: contract checked on the fake backend. That is not a hardware qualification; driving hardware is an explicit operator decision, and a software stop never replaces a hardware e-stop.
