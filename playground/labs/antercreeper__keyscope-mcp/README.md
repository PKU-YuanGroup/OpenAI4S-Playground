# Keysight InfiniiVision oscilloscope (keyscope-mcp.Oscilloscope)

`labs/antercreeper__keyscope-mcp` · Electronics and measurement · hardware driver, served here on its **fake backend** (no instrument needed) · risk R1 · licence MIT

Keysight InfiniiVision oscilloscope (keyscope-mcp.Oscilloscope), adapted from antercreeper/keyscope-mcp. It reads `identity`, `trigger_source`, `trigger_slope` and `acquire_count`; sets `channel1_display`, `channel1_coupling`, `channel1_scale_v_per_div`, `channel1_offset_v` and 5 more; runs `measure`, `run`, `single`, `autoscale` and 2 more. `measure`: read one scalar automatic measurement from one channel. A hardware driver: the market serves its fake backend, so no instrument is needed.

## Install in one command

Into the OpenAI4S Lab (fake backend; the lab starts and the agent can use it right away):

```bash
openai4s lab add labs/antercreeper__keyscope-mcp
```

First time? `git clone --recursive https://github.com/PKU-YuanGroup/OpenAI4S.git && cd OpenAI4S && ./setup.sh && source .venv/bin/activate`, then run the line above and `openai4s serve` (or use the Lab tab → Device market → Install).

As a standalone OpenMHS endpoint, from this repository:

```bash
git submodule update --init mhs
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs serve mhs/MHS/drivers/labs/antercreeper__keyscope-mcp --backend fake --port 7400
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs describe --endpoint http://127.0.0.1:7400
```

In any MCP host (Claude Desktop, Cursor, …):

```json
{
  "mcpServers": {
    "keyscope-mcp": {
      "command": "python3",
      "args": [
        "-m",
        "mhs",
        "serve",
        "labs/antercreeper__keyscope-mcp",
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

- **Reads:** `identity`, `trigger_source`, `trigger_slope`, `acquire_count`
- **Sets:** `channel1_display`, `channel1_coupling`, `channel1_scale_v_per_div`, `channel1_offset_v`, `channel1_invert`, `timebase_scale_s_per_div`, `timebase_position_s`, `trigger_level_v`, `acquire_type`

| Action | What it does |
| --- | --- |
| `measure` | Read one scalar automatic measurement from one channel |
| `run` | Start continuous acquisition (:RUN) |
| `single` | Arm one acquisition (:SINGle) |
| `autoscale` | Auto-configure the vertical, timebase and trigger settings (:AUToscale) |
| `reset_to_defaults` | Reset the oscilloscope settings to their defaults (*RST) |
| `stop_acquisition` | Stop acquisition (:STOP, the safe state); it takes no input |

## Source and status

- Upstream: [antercreeper/keyscope-mcp](https://github.com/antercreeper/keyscope-mcp) at `344dc93cf9f1` (MIT); fetch it with `python3 scripts/add_device.py labs/antercreeper__keyscope-mcp` only if you need the native backend.
- Driver and generated reference: [OpenMHS `MHS/drivers/labs/antercreeper__keyscope-mcp`](https://github.com/PKU-YuanGroup/OpenMHS/tree/main/MHS/drivers/labs/antercreeper__keyscope-mcp) · [REFERENCE.md](https://github.com/PKU-YuanGroup/OpenMHS/blob/main/MHS/drivers/labs/antercreeper__keyscope-mcp/REFERENCE.md)
- Website: https://mhs.openai4s.org/market/labs/antercreeper__keyscope-mcp/
- Validation: contract checked on the fake backend. That is not a hardware qualification; driving hardware is an explicit operator decision, and a software stop never replaces a hardware e-stop.
