# Gymnasium Super Mario Bros. (NES emulator)

`robots/kautenja__gym-super-mario-bros` · Simulation · simulation · risk R0 · licence MIT

Gymnasium Super Mario Bros. (NES emulator), adapted from kautenja/gym-super-mario-bros. It reads `observation`, `reward`, `terminated`, `truncated` and 4 more; runs `step`, `reset`, `seed` and `cap_world_render_v1`. `step`: advance the simulated world by a bounded number of fixed timesteps, optionally applying an action for each step, and return the resulting observation and terminal flags. A simulator: the market serves it with a stand-in that needs no simulator install.

## Install in one command

Into the OpenAI4S Lab (fake backend; the lab starts and the agent can use it right away):

```bash
openai4s lab add robots/kautenja__gym-super-mario-bros
```

First time? `git clone --recursive https://github.com/PKU-YuanGroup/OpenAI4S.git && cd OpenAI4S && ./setup.sh && source .venv/bin/activate`, then run the line above and `openai4s serve` (or use the Lab tab → Device market → Install).

As a standalone OpenMHS endpoint, from this repository:

```bash
git submodule update --init mhs
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs serve mhs/MHS/drivers/robots/kautenja__gym-super-mario-bros --backend fake --port 7400
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs describe --endpoint http://127.0.0.1:7400
```

In any MCP host (Claude Desktop, Cursor, …):

```json
{
  "mcpServers": {
    "gym-super-mario-bros": {
      "command": "python3",
      "args": [
        "-m",
        "mhs",
        "serve",
        "robots/kautenja__gym-super-mario-bros",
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
| `cap_world_render_v1` | Render the current simulated world through a named camera and return an image artifact reference. Rendering does not advance simulated time. |

## Run it on the real simulator

The package's gate also passed on its real upstream simulator (record of 2026-11-29: linux/arm64, Python 3.13). Build that environment once; a container runtime (docker or podman) is needed. The upstream's packages are downloaded during the build and run only inside the container, which has no network while it serves:

```bash
git submodule update --init mhs
python3 mhs/tools/fetch_clone.py mhs/MHS/drivers/robots/kautenja__gym-super-mario-bros        # the upstream at its pinned commit
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs sim build robots/kautenja__gym-super-mario-bros
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs sim serve robots/kautenja__gym-super-mario-bros --stdio   # or --mcp
```

In the OpenAI4S Lab, after the build:

```bash
openai4s lab add robots/kautenja__gym-super-mario-bros --backend sim
```

In any MCP host:

```json
{
  "mcpServers": {
    "gym-super-mario-bros-sim": {
      "command": "python3",
      "args": [
        "-m",
        "mhs",
        "sim",
        "serve",
        "robots/kautenja__gym-super-mario-bros",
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

- Upstream: [kautenja/gym-super-mario-bros](https://github.com/kautenja/gym-super-mario-bros) at `7ba17c778e1d` (MIT); fetch it with `python3 scripts/add_device.py robots/kautenja__gym-super-mario-bros` only if you need the native backend.
- Driver and generated reference: [OpenMHS `MHS/drivers/robots/kautenja__gym-super-mario-bros`](https://github.com/PKU-YuanGroup/OpenMHS/tree/main/MHS/drivers/robots/kautenja__gym-super-mario-bros) · [REFERENCE.md](https://github.com/PKU-YuanGroup/OpenMHS/blob/main/MHS/drivers/robots/kautenja__gym-super-mario-bros/REFERENCE.md)
- Website: https://mhs.openai4s.org/market/robots/kautenja__gym-super-mario-bros/
- Validation: contract checked on the fake backend and on the real upstream simulator (linux/arm64, Python 3.13, 2026-11-29). That is not a hardware qualification; driving hardware is an explicit operator decision, and a software stop never replaces a hardware e-stop.
