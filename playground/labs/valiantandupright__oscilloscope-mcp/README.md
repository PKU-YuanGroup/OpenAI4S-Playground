# Keysight InfiniiVision oscilloscope over SCPI (osc.scope.Scope)

`labs/valiantandupright__oscilloscope-mcp` · Electronics and measurement · hardware driver, served here on its **fake backend** (no instrument needed) · risk R1 · licence NOASSERTION

Keysight InfiniiVision oscilloscope over SCPI (osc.scope.Scope), adapted from valiantandupright/oscilloscope-mcp. It reads `identity`, `channel1_probe_ratio`, `timebase_mode`, `sample_rate_hz` and 2 more; sets `channel1_display`, `channel1_coupling`, `channel1_scale_v_per_div`, `channel1_offset_v` and 4 more; runs `identify_action`, `measure`, `capture`, `configure_channel` and 6 more. `identify_action`: read the *IDN? identity of the instrument. A hardware driver: the market serves its fake backend, so no instrument is needed.

## Install in one command

Into the OpenAI4S Lab (fake backend; the lab starts and the agent can use it right away):

```bash
openai4s lab add labs/valiantandupright__oscilloscope-mcp
```

First time? `git clone --recursive https://github.com/PKU-YuanGroup/OpenAI4S.git && cd OpenAI4S && ./setup.sh && source .venv/bin/activate`, then run the line above and `openai4s serve` (or use the Lab tab → Device market → Install).

As a standalone OpenMHS endpoint, from this repository:

```bash
git submodule update --init mhs
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs serve mhs/MHS/drivers/labs/valiantandupright__oscilloscope-mcp --backend fake --port 7400
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs describe --endpoint http://127.0.0.1:7400
```

In any MCP host (Claude Desktop, Cursor, …):

```json
{
  "mcpServers": {
    "oscilloscope-mcp": {
      "command": "python3",
      "args": [
        "-m",
        "mhs",
        "serve",
        "labs/valiantandupright__oscilloscope-mcp",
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

- **Reads:** `identity`, `channel1_probe_ratio`, `timebase_mode`, `sample_rate_hz`, `trigger_slope`, `trigger_sweep`
- **Sets:** `channel1_display`, `channel1_coupling`, `channel1_scale_v_per_div`, `channel1_offset_v`, `timebase_scale_s_per_div`, `timebase_position_s`, `trigger_source`, `trigger_level_v`

| Action | What it does |
| --- | --- |
| `identify_action` | Read the *IDN? identity of the instrument |
| `measure` | Read one scalar automatic measurement on one channel |
| `capture` | Capture one waveform and return the decimated time and voltage samples with statistics |
| `configure_channel` | Set channel display, coupling, probe, vertical scale and offset on one channel |
| `configure_timebase` | Set the timebase mode, scale and horizontal position |
| `configure_trigger` | Set the edge-trigger source, level, slope and sweep |
| `run` | Start continuous acquisitions (:RUN) |
| `single` | Arm one acquisition (:SINGle) |
| `autoscale` | Auto-configure vertical, timebase and trigger settings (:AUToscale) |
| `stop_acquisition` | Send :STOP and require an empty instrument error queue; acquisition state is not sensed |

## Source and status

- Upstream: [valiantandupright/oscilloscope-mcp](https://github.com/valiantandupright/oscilloscope-mcp) at `20c25de5a2f0` (NOASSERTION); fetch it with `python3 scripts/add_device.py labs/valiantandupright__oscilloscope-mcp` only if you need the native backend.
- Driver and generated reference: [OpenMHS `MHS/drivers/labs/valiantandupright__oscilloscope-mcp`](https://github.com/PKU-YuanGroup/OpenMHS/tree/main/MHS/drivers/labs/valiantandupright__oscilloscope-mcp) · [REFERENCE.md](https://github.com/PKU-YuanGroup/OpenMHS/blob/main/MHS/drivers/labs/valiantandupright__oscilloscope-mcp/REFERENCE.md)
- Website: https://mhs.openai4s.org/market/labs/valiantandupright__oscilloscope-mcp/
- Validation: contract checked on the fake backend. That is not a hardware qualification; driving hardware is an explicit operator decision, and a software stop never replaces a hardware e-stop.
