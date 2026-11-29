# RIGOL DHO824 oscilloscope

`labs/aimoda__rigol-dho824-mcp` · Electronics and measurement · hardware driver, served here on its **fake backend** (no instrument needed) · risk R1 · licence MIT

RIGOL DHO824 oscilloscope, adapted from aimoda/rigol-dho824-mcp. It reads `identity`, `dvm_voltage`, `channel1_offset` and `timebase_offset`; sets `acquisition_status`, `dvm_enabled`, `dvm_mode`, `channel1_display` and 6 more; runs `single` and `read_error`. `single`: arm one acquisition (:SING); the action reports the command it sent. A hardware driver: the market serves its fake backend, so no instrument is needed.

## Install in one command

Into the OpenAI4S Lab (fake backend; the lab starts and the agent can use it right away):

```bash
openai4s lab add labs/aimoda__rigol-dho824-mcp
```

First time? `git clone --recursive https://github.com/PKU-YuanGroup/OpenAI4S.git && cd OpenAI4S && ./setup.sh && source .venv/bin/activate`, then run the line above and `openai4s serve` (or use the Lab tab → Device market → Install).

As a standalone OpenMHS endpoint, from this repository:

```bash
git submodule update --init mhs
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs serve mhs/MHS/drivers/labs/aimoda__rigol-dho824-mcp --backend fake --port 7400
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs describe --endpoint http://127.0.0.1:7400
```

In any MCP host (Claude Desktop, Cursor, …):

```json
{
  "mcpServers": {
    "rigol-dho824-mcp": {
      "command": "python3",
      "args": [
        "-m",
        "mhs",
        "serve",
        "labs/aimoda__rigol-dho824-mcp",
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

- **Reads:** `identity`, `dvm_voltage`, `channel1_offset`, `timebase_offset`
- **Sets:** `acquisition_status`, `dvm_enabled`, `dvm_mode`, `channel1_display`, `channel1_coupling`, `channel1_scale`, `channel1_probe`, `channel1_invert`, `channel1_bandwidth_limit`, `timebase_scale`

| Action | What it does |
| --- | --- |
| `single` | Arm one acquisition (:SING); the action reports the command it sent |
| `read_error` | Read and remove the oldest entry of the instrument error queue (:SYSTem:ERRor?) |

## Source and status

- Upstream: [aimoda/rigol-dho824-mcp](https://github.com/aimoda/rigol-dho824-mcp) at `2b177ae16146` (MIT); fetch it with `python3 scripts/add_device.py labs/aimoda__rigol-dho824-mcp` only if you need the native backend.
- Driver and generated reference: [OpenMHS `MHS/drivers/labs/aimoda__rigol-dho824-mcp`](https://github.com/PKU-YuanGroup/OpenMHS/tree/main/MHS/drivers/labs/aimoda__rigol-dho824-mcp) · [REFERENCE.md](https://github.com/PKU-YuanGroup/OpenMHS/blob/main/MHS/drivers/labs/aimoda__rigol-dho824-mcp/REFERENCE.md)
- Website: https://mhs.openai4s.org/market/labs/aimoda__rigol-dho824-mcp/
- Validation: contract checked on the fake backend. That is not a hardware qualification; driving hardware is an explicit operator decision, and a software stop never replaces a hardware e-stop.
