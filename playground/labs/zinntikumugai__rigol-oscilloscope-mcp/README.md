# RIGOL oscilloscope (rigol_oscilloscope_mcp.ScopeDriver)

`labs/zinntikumugai__rigol-oscilloscope-mcp` · Electronics and measurement · hardware driver, served here on its **fake backend** (no instrument needed) · risk R1 · licence MIT

RIGOL oscilloscope (rigol_oscilloscope_mcp.ScopeDriver), adapted from zinntikumugai/rigol-oscilloscope-mcp. It reads `identity`, `channel1_probe_ratio`, `channel1_bandwidth_limit`, `trigger_type` and 2 more; sets `channel1_display`, `channel1_coupling`, `channel1_scale_v_per_div`, `channel1_offset_v` and 2 more; runs `measure`, `configure_trigger`, `run` and `stop_acquisition`. `measure`: read one scalar automatic measurement on channel 1. A hardware driver: the market serves its fake backend, so no instrument is needed.

## Install in one command

Into the OpenAI4S Lab (fake backend; the lab starts and the agent can use it right away):

```bash
openai4s lab add labs/zinntikumugai__rigol-oscilloscope-mcp
```

First time? `git clone --recursive https://github.com/PKU-YuanGroup/OpenAI4S.git && cd OpenAI4S && ./setup.sh && source .venv/bin/activate`, then run the line above and `openai4s serve` (or use the Lab tab → Device market → Install).

As a standalone OpenMHS endpoint, from this repository:

```bash
git submodule update --init mhs
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs serve mhs/MHS/drivers/labs/zinntikumugai__rigol-oscilloscope-mcp --backend fake --port 7400
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs describe --endpoint http://127.0.0.1:7400
```

In any MCP host (Claude Desktop, Cursor, …):

```json
{
  "mcpServers": {
    "rigol-oscilloscope-mcp": {
      "command": "python3",
      "args": [
        "-m",
        "mhs",
        "serve",
        "labs/zinntikumugai__rigol-oscilloscope-mcp",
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

- **Reads:** `identity`, `channel1_probe_ratio`, `channel1_bandwidth_limit`, `trigger_type`, `trigger_sweep_mode`, `trigger_status`
- **Sets:** `channel1_display`, `channel1_coupling`, `channel1_scale_v_per_div`, `channel1_offset_v`, `timebase_scale_s_per_div`, `timebase_position_s`

| Action | What it does |
| --- | --- |
| `measure` | Read one scalar automatic measurement on channel 1 |
| `configure_trigger` | Select the edge trigger and apply supplied settings; omitted edge settings are unchanged |
| `run` | Start continuous acquisitions (:RUN) |
| `stop_acquisition` | Stop acquisitions (:STOP, the safe state); it takes no input |

## Source and status

- Upstream: [zinntikumugai/rigol-oscilloscope-mcp](https://github.com/zinntikumugai/rigol-oscilloscope-mcp) at `54a1061e2391` (MIT); fetch it with `python3 scripts/add_device.py labs/zinntikumugai__rigol-oscilloscope-mcp` only if you need the native backend.
- Driver and generated reference: [OpenMHS `MHS/drivers/labs/zinntikumugai__rigol-oscilloscope-mcp`](https://github.com/PKU-YuanGroup/OpenMHS/tree/main/MHS/drivers/labs/zinntikumugai__rigol-oscilloscope-mcp) · [REFERENCE.md](https://github.com/PKU-YuanGroup/OpenMHS/blob/main/MHS/drivers/labs/zinntikumugai__rigol-oscilloscope-mcp/REFERENCE.md)
- Website: https://mhs.openai4s.org/market/labs/zinntikumugai__rigol-oscilloscope-mcp/
- Validation: contract checked on the fake backend. That is not a hardware qualification; driving hardware is an explicit operator decision, and a software stop never replaces a hardware e-stop.
