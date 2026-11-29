# Keysight/Agilent MSOX2024A oscilloscope (scope-mcp.Scope)

`labs/netlist-studio__scope-mcp` · Electronics and measurement · hardware driver, served here on its **fake backend** (no instrument needed) · risk R1 · licence MIT

Keysight/Agilent MSOX2024A oscilloscope (scope-mcp.Scope), adapted from netlist-studio/scope-mcp. It reads `identity`, `operation_condition`, `timebase_mode`, `trigger_mode` and 1 more; sets `channel1_scale_v_per_div`, `channel1_offset_v`, `channel1_coupling`, `channel1_enabled` and 6 more; runs `measure`, `run`, `single` and `stop_acquisition`. `measure`: run one scalar automatic measurement on one analog channel. A hardware driver: the market serves its fake backend, so no instrument is needed.

## Install in one command

Into the OpenAI4S Lab (fake backend; the lab starts and the agent can use it right away):

```bash
openai4s lab add labs/netlist-studio__scope-mcp
```

First time? `git clone --recursive https://github.com/PKU-YuanGroup/OpenAI4S.git && cd OpenAI4S && ./setup.sh && source .venv/bin/activate`, then run the line above and `openai4s serve` (or use the Lab tab → Device market → Install).

As a standalone OpenMHS endpoint, from this repository:

```bash
git submodule update --init mhs
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs serve mhs/MHS/drivers/labs/netlist-studio__scope-mcp --backend fake --port 7400
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs describe --endpoint http://127.0.0.1:7400
```

In any MCP host (Claude Desktop, Cursor, …):

```json
{
  "mcpServers": {
    "scope-mcp": {
      "command": "python3",
      "args": [
        "-m",
        "mhs",
        "serve",
        "labs/netlist-studio__scope-mcp",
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

- **Reads:** `identity`, `operation_condition`, `timebase_mode`, `trigger_mode`, `trigger_sweep`
- **Sets:** `channel1_scale_v_per_div`, `channel1_offset_v`, `channel1_coupling`, `channel1_enabled`, `channel1_bwlimit`, `timebase_scale_s_per_div`, `timebase_delay_s`, `trigger_source_channel`, `trigger_level_v`, `trigger_slope`

| Action | What it does |
| --- | --- |
| `measure` | Run one scalar automatic measurement on one analog channel |
| `run` | Start continuous acquisition (:RUN) |
| `single` | Arm one acquisition (:SINGle) |
| `stop_acquisition` | Stop acquisition (:STOP) |

## Source and status

- Upstream: [netlist-studio/scope-mcp](https://github.com/netlist-studio/scope-mcp) at `877a4f6324a5` (MIT); fetch it with `python3 scripts/add_device.py labs/netlist-studio__scope-mcp` only if you need the native backend.
- Driver and generated reference: [OpenMHS `MHS/drivers/labs/netlist-studio__scope-mcp`](https://github.com/PKU-YuanGroup/OpenMHS/tree/main/MHS/drivers/labs/netlist-studio__scope-mcp) · [REFERENCE.md](https://github.com/PKU-YuanGroup/OpenMHS/blob/main/MHS/drivers/labs/netlist-studio__scope-mcp/REFERENCE.md)
- Website: https://mhs.openai4s.org/market/labs/netlist-studio__scope-mcp/
- Validation: contract checked on the fake backend. That is not a hardware qualification; driving hardware is an explicit operator decision, and a software stop never replaces a hardware e-stop.
