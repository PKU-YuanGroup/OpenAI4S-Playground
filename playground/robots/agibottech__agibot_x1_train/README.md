# AgiBot X1 DH stand training environment (X1DHStandEnv)

`robots/agibottech__agibot_x1_train` · Simulation · humanoid robots · simulation · risk R0 · licence BSD-3-Clause

AgiBot X1 DH stand training environment (X1DHStandEnv), adapted from agibottech/agibot_x1_train. It reads `observation`, `tick`, `episode`, `reward` and 2 more; runs `step` and `reset_world`. `step`: advance the simulated world by a bounded number of fixed timesteps, optionally applying an action for each step, and return the resulting observation and terminal flags. A simulator: the market serves it with a stand-in that needs no simulator install.

## Install in one command

Into the OpenAI4S Lab (fake backend; the lab starts and the agent can use it right away):

```bash
openai4s lab add robots/agibottech__agibot_x1_train
```

First time? `git clone --recursive https://github.com/PKU-YuanGroup/OpenAI4S.git && cd OpenAI4S && ./setup.sh && source .venv/bin/activate`, then run the line above and `openai4s serve` (or use the Lab tab → Device market → Install).

As a standalone OpenMHS endpoint, from this repository:

```bash
git submodule update --init mhs
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs serve mhs/MHS/drivers/robots/agibottech__agibot_x1_train --backend fake --port 7400
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs describe --endpoint http://127.0.0.1:7400
```

In any MCP host (Claude Desktop, Cursor, …):

```json
{
  "mcpServers": {
    "agibot_x1_train": {
      "command": "python3",
      "args": [
        "-m",
        "mhs",
        "serve",
        "robots/agibottech__agibot_x1_train",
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

- **Reads:** `observation`, `tick`, `episode`, `reward`, `terminated`, `truncated`
- **Sets:** —

| Action | What it does |
| --- | --- |
| `step` | Advance the simulated world by a bounded number of fixed timesteps, optionally applying an action for each step, and return the resulting observation and terminal flags. |
| `reset_world` | Reset the simulated world to a scenario start state and return the initial observation. When a seed is supplied the endpoint records it in the receipt; otherwise the endpoint's declared default seed applies. |

## The real simulator

No simulator record yet: the commands above serve a pure-Python stand-in with the same interface. The upstream simulator has not been run through OpenMHS for this package.

## Source and status

- Upstream: [agibottech/agibot_x1_train](https://github.com/agibottech/agibot_x1_train) at `e6651b9ab843` (BSD-3-Clause); fetch it with `python3 scripts/add_device.py robots/agibottech__agibot_x1_train` only if you need the native backend.
- Driver and generated reference: [OpenMHS `MHS/drivers/robots/agibottech__agibot_x1_train`](https://github.com/PKU-YuanGroup/OpenMHS/tree/main/MHS/drivers/robots/agibottech__agibot_x1_train) · [REFERENCE.md](https://github.com/PKU-YuanGroup/OpenMHS/blob/main/MHS/drivers/robots/agibottech__agibot_x1_train/REFERENCE.md)
- Website: https://mhs.openai4s.org/market/robots/agibottech__agibot_x1_train/
- Validation: contract checked on the fake backend. That is not a hardware qualification; driving hardware is an explicit operator decision, and a software stop never replaces a hardware e-stop.
