# RIGOL MHO98 oscilloscope

`labs/kitour__rigol-mho98-mcp` · Electronics and measurement · hardware driver, served here on its **fake backend** (no instrument needed) · risk R1 · licence MIT

RIGOL MHO98 oscilloscope, adapted from kitour/rigol-mho98-mcp. It reads `identity`, `healthy`, `last_error`, `waveform_points` and 2 more; sets `timebase_scale_s_div`, `timebase_offset_s`, `ch1_scale_v_div`, `ch1_offset_v` and 3 more; runs `set_cursor`, `run_acquisition` and `stop_acquisition`. `set_cursor`: put the manual cursors in TIME mode and set the A/B X screen positions in seconds. A hardware driver: the market serves its fake backend, so no instrument is needed.

## Install in one command

Into the OpenAI4S Lab (fake backend; the lab starts and the agent can use it right away):

```bash
openai4s lab add labs/kitour__rigol-mho98-mcp
```

First time? `git clone --recursive https://github.com/PKU-YuanGroup/OpenAI4S.git && cd OpenAI4S && ./setup.sh && source .venv/bin/activate`, then run the line above and `openai4s serve` (or use the Lab tab → Device market → Install).

As a standalone OpenMHS endpoint, from this repository:

```bash
git submodule update --init mhs
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs serve mhs/MHS/drivers/labs/kitour__rigol-mho98-mcp --backend fake --port 7400
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs describe --endpoint http://127.0.0.1:7400
```

In any MCP host (Claude Desktop, Cursor, …):

```json
{
  "mcpServers": {
    "rigol-mho98-mcp": {
      "command": "python3",
      "args": [
        "-m",
        "mhs",
        "serve",
        "labs/kitour__rigol-mho98-mcp",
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

- **Reads:** `identity`, `healthy`, `last_error`, `waveform_points`, `acquire_waveform`, `read_cursor`
- **Sets:** `timebase_scale_s_div`, `timebase_offset_s`, `ch1_scale_v_div`, `ch1_offset_v`, `waveform_source`, `waveform_mode`, `waveform_format`

| Action | What it does |
| --- | --- |
| `set_cursor` | Put the manual cursors in TIME mode and set the A/B X screen positions in seconds |
| `run_acquisition` | Start the acquisition with :RUN (the explicit re-enable after a safety reset) |
| `stop_acquisition` | Send :STOP, reject SCPI errors and require :TRIGger:STATus? to report STOP |

## Source and status

- Upstream: [kitour/rigol-mho98-mcp](https://github.com/kitour/rigol-mho98-mcp) at `22fc52291dee` (MIT); fetch it with `python3 scripts/add_device.py labs/kitour__rigol-mho98-mcp` only if you need the native backend.
- Driver and generated reference: [OpenMHS `MHS/drivers/labs/kitour__rigol-mho98-mcp`](https://github.com/PKU-YuanGroup/OpenMHS/tree/main/MHS/drivers/labs/kitour__rigol-mho98-mcp) · [REFERENCE.md](https://github.com/PKU-YuanGroup/OpenMHS/blob/main/MHS/drivers/labs/kitour__rigol-mho98-mcp/REFERENCE.md)
- Website: https://mhs.openai4s.org/market/labs/kitour__rigol-mho98-mcp/
- Validation: contract checked on the fake backend. That is not a hardware qualification; driving hardware is an explicit operator decision, and a software stop never replaces a hardware e-stop.
