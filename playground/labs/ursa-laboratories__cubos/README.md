# CubOS gantry (cubos.gantry.gantry:Gantry)

`labs/ursa-laboratories__cubos` · Robot arms and grippers · hardware driver, served here on its **fake backend** (no instrument needed) · risk R2 · licence MIT

CubOS gantry (cubos.gantry.gantry:Gantry), adapted from ursa-laboratories/cubos. It reads `position`, `status` and `healthy`; runs `home_axes`, `cartesian_pose`, `stop_motion` and `resume_motion`. `home_axes`: home all axes with GRBL's standard homing command; the native home takes no speed or axis selection. A hardware driver: the market serves its fake backend, so no instrument is needed.

## Install in one command

Into the OpenAI4S Lab (fake backend; the lab starts and the agent can use it right away):

```bash
openai4s lab add labs/ursa-laboratories__cubos
```

First time? `git clone --recursive https://github.com/PKU-YuanGroup/OpenAI4S.git && cd OpenAI4S && ./setup.sh && source .venv/bin/activate`, then run the line above and `openai4s serve` (or use the Lab tab → Device market → Install).

As a standalone OpenMHS endpoint, from this repository:

```bash
git submodule update --init mhs
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs serve mhs/MHS/drivers/labs/ursa-laboratories__cubos --backend fake --port 7400
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs describe --endpoint http://127.0.0.1:7400
```

In any MCP host (Claude Desktop, Cursor, …):

```json
{
  "mcpServers": {
    "cubos": {
      "command": "python3",
      "args": [
        "-m",
        "mhs",
        "serve",
        "labs/ursa-laboratories__cubos",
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

- **Reads:** `position`, `status`, `healthy`
- **Sets:** —

| Action | What it does |
| --- | --- |
| `home_axes` | Home all axes with GRBL's standard homing command; the native home takes no speed or axis selection |
| `cartesian_pose` | Move the tool centre point to a Cartesian position and orientation in a named frame. The endpoint solves inverse kinematics; an unreachable target is rejected before motion. |
| `stop_motion` | Stop all motion with the GRBL real-time feed hold (the native Gantry.stop, the safe state); the native stop verifies that the controller reports Hold and takes no deceleration input |
| `resume_motion` | Release a feed hold with the GRBL real-time cycle-start character (the native Gantry.resume). This is the declared recovery after an operator reset, never a reset step; the held path must be checked first because a resume can continue held motion |

## Source and status

- Upstream: [ursa-laboratories/cubos](https://github.com/ursa-laboratories/cubos) at `38ccd0e71099` (MIT); fetch it with `python3 scripts/add_device.py labs/ursa-laboratories__cubos` only if you need the native backend.
- Driver and generated reference: [OpenMHS `MHS/drivers/labs/ursa-laboratories__cubos`](https://github.com/PKU-YuanGroup/OpenMHS/tree/main/MHS/drivers/labs/ursa-laboratories__cubos) · [REFERENCE.md](https://github.com/PKU-YuanGroup/OpenMHS/blob/main/MHS/drivers/labs/ursa-laboratories__cubos/REFERENCE.md)
- Website: https://mhs.openai4s.org/market/labs/ursa-laboratories__cubos/
- Validation: contract checked on the fake backend. That is not a hardware qualification; driving hardware is an explicit operator decision, and a software stop never replaces a hardware e-stop.
