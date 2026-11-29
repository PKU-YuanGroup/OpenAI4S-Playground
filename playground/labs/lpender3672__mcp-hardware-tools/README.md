# Joy-IT JDS6600-15 DDS signal generator

`labs/lpender3672__mcp-hardware-tools` · Electronics and measurement · hardware driver, served here on its **fake backend** (no instrument needed) · risk R1 · licence Apache-2.0

Joy-IT JDS6600-15 DDS signal generator, adapted from lpender3672/mcp-hardware-tools. It reads `identification`, `ch1_arbitrary_slot` and `ch2_arbitrary_slot`; sets `ch1_waveform`, `ch1_frequency_hz`, `ch1_amplitude_vpp`, `ch1_offset_v` and 8 more; runs `set_phase`. `set_phase`: set the phase of channel 2 relative to channel 1. A hardware driver: the market serves its fake backend, so no instrument is needed.

## Install in one command

Into the OpenAI4S Lab (fake backend; the lab starts and the agent can use it right away):

```bash
openai4s lab add labs/lpender3672__mcp-hardware-tools
```

First time? `git clone --recursive https://github.com/PKU-YuanGroup/OpenAI4S.git && cd OpenAI4S && ./setup.sh && source .venv/bin/activate`, then run the line above and `openai4s serve` (or use the Lab tab → Device market → Install).

As a standalone OpenMHS endpoint, from this repository:

```bash
git submodule update --init mhs
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs serve mhs/MHS/drivers/labs/lpender3672__mcp-hardware-tools --backend fake --port 7400
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs describe --endpoint http://127.0.0.1:7400
```

In any MCP host (Claude Desktop, Cursor, …):

```json
{
  "mcpServers": {
    "mcp-hardware-tools": {
      "command": "python3",
      "args": [
        "-m",
        "mhs",
        "serve",
        "labs/lpender3672__mcp-hardware-tools",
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

- **Reads:** `identification`, `ch1_arbitrary_slot`, `ch2_arbitrary_slot`
- **Sets:** `ch1_waveform`, `ch1_frequency_hz`, `ch1_amplitude_vpp`, `ch1_offset_v`, `ch1_duty_pct`, `ch1_enabled`, `ch2_waveform`, `ch2_frequency_hz`, `ch2_amplitude_vpp`, `ch2_offset_v`, `ch2_duty_pct`, `ch2_enabled`

| Action | What it does |
| --- | --- |
| `set_phase` | Set the phase of channel 2 relative to channel 1 |

## Source and status

- Upstream: [lpender3672/mcp-hardware-tools](https://github.com/lpender3672/mcp-hardware-tools) at `e13d9cd83962` (Apache-2.0); fetch it with `python3 scripts/add_device.py labs/lpender3672__mcp-hardware-tools` only if you need the native backend.
- Driver and generated reference: [OpenMHS `MHS/drivers/labs/lpender3672__mcp-hardware-tools`](https://github.com/PKU-YuanGroup/OpenMHS/tree/main/MHS/drivers/labs/lpender3672__mcp-hardware-tools) · [REFERENCE.md](https://github.com/PKU-YuanGroup/OpenMHS/blob/main/MHS/drivers/labs/lpender3672__mcp-hardware-tools/REFERENCE.md)
- Website: https://mhs.openai4s.org/market/labs/lpender3672__mcp-hardware-tools/
- Validation: contract checked on the fake backend. That is not a hardware qualification; driving hardware is an explicit operator decision, and a software stop never replaces a hardware e-stop.
