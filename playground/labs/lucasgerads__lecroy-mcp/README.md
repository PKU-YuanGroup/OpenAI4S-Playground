# LeCroy MAUI oscilloscope (LeCroyScope)

`labs/lucasgerads__lecroy-mcp` · Electronics and measurement · hardware driver, served here on its **fake backend** (no instrument needed) · risk R1 · licence AGPL-3.0

LeCroy MAUI oscilloscope (LeCroyScope), adapted from lucasgerads/lecroy-mcp. It reads `identity`, `family`, `channels`, `bandwidth_mhz` and 3 more; sets `vdiv`, `offset`, `coupling`, `attenuation` and 4 more; runs `arm`, `force_trigger`, `measure` and `calibrate`. `arm`: arm the scope for one acquisition (ARM). A hardware driver: the market serves its fake backend, so no instrument is needed.

## Install in one command

Into the OpenAI4S Lab (fake backend; the lab starts and the agent can use it right away):

```bash
openai4s lab add labs/lucasgerads__lecroy-mcp
```

First time? `git clone --recursive https://github.com/PKU-YuanGroup/OpenAI4S.git && cd OpenAI4S && ./setup.sh && source .venv/bin/activate`, then run the line above and `openai4s serve` (or use the Lab tab → Device market → Install).

As a standalone OpenMHS endpoint, from this repository:

```bash
git submodule update --init mhs
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs serve mhs/MHS/drivers/labs/lucasgerads__lecroy-mcp --backend fake --port 7400
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs describe --endpoint http://127.0.0.1:7400
```

In any MCP host (Claude Desktop, Cursor, …):

```json
{
  "mcpServers": {
    "lecroy-mcp": {
      "command": "python3",
      "args": [
        "-m",
        "mhs",
        "serve",
        "labs/lucasgerads__lecroy-mcp",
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

- **Reads:** `identity`, `family`, `channels`, `bandwidth_mhz`, `date`, `acquisition_status`, `stopped`
- **Sets:** `vdiv`, `offset`, `coupling`, `attenuation`, `tdiv`, `trigger_mode`, `trigger_source`, `trigger_level`

| Action | What it does |
| --- | --- |
| `arm` | Arm the scope for one acquisition (ARM) |
| `force_trigger` | Force one acquisition (FRTR) |
| `measure` | Read one PAVA scalar measurement from channel 1 |
| `calibrate` | Run the device's calibration procedure against a declared reference or standard and return a calibration artifact reference and validity window. |

## Source and status

- Upstream: [lucasgerads/lecroy-mcp](https://github.com/lucasgerads/lecroy-mcp) at `3c866b341605` (AGPL-3.0); fetch it with `python3 scripts/add_device.py labs/lucasgerads__lecroy-mcp` only if you need the native backend.
- Driver and generated reference: [OpenMHS `MHS/drivers/labs/lucasgerads__lecroy-mcp`](https://github.com/PKU-YuanGroup/OpenMHS/tree/main/MHS/drivers/labs/lucasgerads__lecroy-mcp) · [REFERENCE.md](https://github.com/PKU-YuanGroup/OpenMHS/blob/main/MHS/drivers/labs/lucasgerads__lecroy-mcp/REFERENCE.md)
- Website: https://mhs.openai4s.org/market/labs/lucasgerads__lecroy-mcp/
- Validation: contract checked on the fake backend. That is not a hardware qualification; driving hardware is an explicit operator decision, and a software stop never replaces a hardware e-stop.
