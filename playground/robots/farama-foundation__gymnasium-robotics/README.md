# Gymnasium-Robotics FetchSlide-v4 (Fetch mobile manipulator)

`robots/farama-foundation__gymnasium-robotics` · Simulation · robot manipulation · simulation · risk R0 · licence MIT

Gymnasium-Robotics FetchSlide-v4 (Fetch mobile manipulator), adapted from farama-foundation/gymnasium-robotics. It reads `observation`, `reward`, `terminated`, `truncated` and 4 more; runs `step`, `reset` and `seed`. `step`: advance the simulated world by a bounded number of fixed timesteps, optionally applying an action for each step, and return the resulting observation and terminal flags. A simulator: the market serves it with a stand-in that needs no simulator install.

## Install in one command

Into the OpenAI4S Lab (fake backend; the lab starts and the agent can use it right away):

```bash
openai4s lab add robots/farama-foundation__gymnasium-robotics
```

First time? `git clone --recursive https://github.com/PKU-YuanGroup/OpenAI4S.git && cd OpenAI4S && ./setup.sh && source .venv/bin/activate`, then run the line above and `openai4s serve` (or use the Lab tab → Device market → Install).

As a standalone OpenMHS endpoint, from this repository:

```bash
git submodule update --init mhs
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs serve mhs/MHS/drivers/robots/farama-foundation__gymnasium-robotics --backend fake --port 7400
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs describe --endpoint http://127.0.0.1:7400
```

In any MCP host (Claude Desktop, Cursor, …):

```json
{
  "mcpServers": {
    "gymnasium-robotics": {
      "command": "python3",
      "args": [
        "-m",
        "mhs",
        "serve",
        "robots/farama-foundation__gymnasium-robotics",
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

- **Reads:** `observation`, `reward`, `terminated`, `truncated`, `tick`, `episode`, `seed`, `info`
- **Sets:** —

| Action | What it does |
| --- | --- |
| `step` | Advance the simulated world by a bounded number of fixed timesteps, optionally applying an action for each step, and return the resulting observation and terminal flags. |
| `reset` | Reset the simulated world to a scenario start state and return the initial observation. When a seed is supplied the endpoint records it in the receipt; otherwise the endpoint's declared default seed applies. |
| `seed` | Set the seed used by the simulated world's random number generators for subsequent steps, without resetting the world. The accepted seed is echoed in the receipt. |

## Run it on the real simulator

The package's gate also passed on its real upstream simulator (record of 2026-11-17: linux/arm64, Python 3.11). Build that environment once; a container runtime (docker or podman) is needed. The upstream's packages are downloaded during the build and run only inside the container, which has no network while it serves:

```bash
git submodule update --init mhs
python3 mhs/tools/fetch_clone.py mhs/MHS/drivers/robots/farama-foundation__gymnasium-robotics        # the upstream at its pinned commit
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs sim build robots/farama-foundation__gymnasium-robotics
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs sim serve robots/farama-foundation__gymnasium-robotics --stdio   # or --mcp
```

In the OpenAI4S Lab, after the build:

```bash
openai4s lab add robots/farama-foundation__gymnasium-robotics --backend sim
```

In any MCP host:

```json
{
  "mcpServers": {
    "gymnasium-robotics-sim": {
      "command": "python3",
      "args": [
        "-m",
        "mhs",
        "sim",
        "serve",
        "robots/farama-foundation__gymnasium-robotics",
        "--mcp"
      ],
      "env": {
        "PYTHONPATH": "/path/to/OpenMHS/MHS/sdk/src"
      }
    }
  }
}
```

## Source and status

- Upstream: [farama-foundation/gymnasium-robotics](https://github.com/farama-foundation/gymnasium-robotics) at `b8da02a89191` (MIT); fetch it with `python3 scripts/add_device.py robots/farama-foundation__gymnasium-robotics` only if you need the native backend.
- Driver and generated reference: [OpenMHS `MHS/drivers/robots/farama-foundation__gymnasium-robotics`](https://github.com/PKU-YuanGroup/OpenMHS/tree/main/MHS/drivers/robots/farama-foundation__gymnasium-robotics) · [REFERENCE.md](https://github.com/PKU-YuanGroup/OpenMHS/blob/main/MHS/drivers/robots/farama-foundation__gymnasium-robotics/REFERENCE.md)
- Website: https://mhs.openai4s.org/market/robots/farama-foundation__gymnasium-robotics/
- Validation: contract checked on the fake backend and on the real upstream simulator (linux/arm64, Python 3.11, 2026-11-17). That is not a hardware qualification; driving hardware is an explicit operator decision, and a software stop never replaces a hardware e-stop.
