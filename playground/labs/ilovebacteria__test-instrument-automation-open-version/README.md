# GW Instek AFG-2225 arbitrary function generator

`labs/ilovebacteria__test-instrument-automation-open-version` · Electronics and measurement · hardware driver, served here on its **fake backend** (no instrument needed) · risk R1 · licence NOASSERTION

GW Instek AFG-2225 arbitrary function generator, adapted from ilovebacteria/test-instrument-automation-open-version. It reads `ch1_offset_v`, `ch2_offset_v` and `last_error`; sets `ch1_shape`, `ch1_freq`, `ch1_vpp`, `ch1_phase` and 12 more; runs `set_offset` and `sync_phase`. `set_offset`: set the DC offset of one channel. A hardware driver: the market serves its fake backend, so no instrument is needed.

## Install in one command

Into the OpenAI4S Lab (fake backend; the lab starts and the agent can use it right away):

```bash
openai4s lab add labs/ilovebacteria__test-instrument-automation-open-version
```

First time? `git clone --recursive https://github.com/PKU-YuanGroup/OpenAI4S.git && cd OpenAI4S && ./setup.sh && source .venv/bin/activate`, then run the line above and `openai4s serve` (or use the Lab tab → Device market → Install).

As a standalone OpenMHS endpoint, from this repository:

```bash
git submodule update --init mhs
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs serve mhs/MHS/drivers/labs/ilovebacteria__test-instrument-automation-open-version --backend fake --port 7400
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs describe --endpoint http://127.0.0.1:7400
```

In any MCP host (Claude Desktop, Cursor, …):

```json
{
  "mcpServers": {
    "test-instrument-automation-open-version": {
      "command": "python3",
      "args": [
        "-m",
        "mhs",
        "serve",
        "labs/ilovebacteria__test-instrument-automation-open-version",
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

- **Reads:** `ch1_offset_v`, `ch2_offset_v`, `last_error`
- **Sets:** `ch1_shape`, `ch1_freq`, `ch1_vpp`, `ch1_phase`, `ch1_output`, `ch1_load`, `ch1_duty`, `ch1_sym`, `ch2_shape`, `ch2_freq`, `ch2_vpp`, `ch2_phase`, `ch2_output`, `ch2_load`, `ch2_duty`, `ch2_sym`

| Action | What it does |
| --- | --- |
| `set_offset` | Set the DC offset of one channel |
| `sync_phase` | Synchronize the phase of both channels |

## Source and status

- Upstream: [ilovebacteria/test-instrument-automation-open-version](https://github.com/ilovebacteria/test-instrument-automation-open-version) at `59499fa8b568` (NOASSERTION); fetch it with `python3 scripts/add_device.py labs/ilovebacteria__test-instrument-automation-open-version` only if you need the native backend.
- Driver and generated reference: [OpenMHS `MHS/drivers/labs/ilovebacteria__test-instrument-automation-open-version`](https://github.com/PKU-YuanGroup/OpenMHS/tree/main/MHS/drivers/labs/ilovebacteria__test-instrument-automation-open-version) · [REFERENCE.md](https://github.com/PKU-YuanGroup/OpenMHS/blob/main/MHS/drivers/labs/ilovebacteria__test-instrument-automation-open-version/REFERENCE.md)
- Website: https://mhs.openai4s.org/market/labs/ilovebacteria__test-instrument-automation-open-version/
- Validation: contract checked on the fake backend. That is not a hardware qualification; driving hardware is an explicit operator decision, and a software stop never replaces a hardware e-stop.
