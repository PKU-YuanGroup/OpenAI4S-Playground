# Nuvu EMCCD camera (rax-labscript NuvuCamUtils)

`labs/shafinulh__rax-labscript` · Sensors and cameras · hardware driver, served here on its **fake backend** (no instrument needed) · risk R2 · licence MIT

Nuvu EMCCD camera (rax-labscript NuvuCamUtils), adapted from shafinulh/rax-labscript. It reads `acquiring`, `detector_temperature` and `target_detector_temperature`; sets `exposure_time`, `readout_mode`, `trigger_mode`, `shutter_mode` and 1 more; runs `capture` and `stop_acquisition`. `capture`: capture a single image from a named camera with a declared resolution and exposure and return an image artifact reference. A hardware driver: the market serves its fake backend, so no instrument is needed.

## Install in one command

Into the OpenAI4S Lab (fake backend; the lab starts and the agent can use it right away):

```bash
openai4s lab add labs/shafinulh__rax-labscript
```

First time? `git clone --recursive https://github.com/PKU-YuanGroup/OpenAI4S.git && cd OpenAI4S && ./setup.sh && source .venv/bin/activate`, then run the line above and `openai4s serve` (or use the Lab tab → Device market → Install).

As a standalone OpenMHS endpoint, from this repository:

```bash
git submodule update --init mhs
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs serve mhs/MHS/drivers/labs/shafinulh__rax-labscript --backend fake --port 7400
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs describe --endpoint http://127.0.0.1:7400
```

In any MCP host (Claude Desktop, Cursor, …):

```json
{
  "mcpServers": {
    "rax-labscript": {
      "command": "python3",
      "args": [
        "-m",
        "mhs",
        "serve",
        "labs/shafinulh__rax-labscript",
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

- **Reads:** `acquiring`, `detector_temperature`, `target_detector_temperature`
- **Sets:** `exposure_time`, `readout_mode`, `trigger_mode`, `shutter_mode`, `em_gain`

| Action | What it does |
| --- | --- |
| `capture` | Capture a single image from a named camera with a declared resolution and exposure and return an image artifact reference. |
| `stop_acquisition` | Abort acquisition with cam_stop and require the SDK acquisition query to report 0; an active or invalid state fails the stop |

## Source and status

- Upstream: [shafinulh/rax-labscript](https://github.com/shafinulh/rax-labscript) at `c31964385d2e` (MIT); fetch it with `python3 scripts/add_device.py labs/shafinulh__rax-labscript` only if you need the native backend.
- Driver and generated reference: [OpenMHS `MHS/drivers/labs/shafinulh__rax-labscript`](https://github.com/PKU-YuanGroup/OpenMHS/tree/main/MHS/drivers/labs/shafinulh__rax-labscript) · [REFERENCE.md](https://github.com/PKU-YuanGroup/OpenMHS/blob/main/MHS/drivers/labs/shafinulh__rax-labscript/REFERENCE.md)
- Website: https://mhs.openai4s.org/market/labs/shafinulh__rax-labscript/
- Validation: contract checked on the fake backend. That is not a hardware qualification; driving hardware is an explicit operator decision, and a software stop never replaces a hardware e-stop.
