# molecule-v0 molecular editing environment

`labs/kagisokgwahla__capstone-molecule-environment` · Simulation · chemistry · simulation · risk R0 · licence GPL-3.0

molecule-v0 molecular editing environment, adapted from kagisokgwahla/capstone-molecule-environment. It reads `observation`, `tick` and `episode`; runs `step` and `reset_world`. `step`: advance the simulated world by a bounded number of fixed timesteps, optionally applying an action for each step, and return the resulting observation and terminal flags. A simulator: the market serves it with a stand-in that needs no simulator install.

## Install in one command

Into the OpenAI4S Lab (fake backend; the lab starts and the agent can use it right away):

```bash
openai4s lab add labs/kagisokgwahla__capstone-molecule-environment
```

First time? `git clone --recursive https://github.com/PKU-YuanGroup/OpenAI4S.git && cd OpenAI4S && ./setup.sh && source .venv/bin/activate`, then run the line above and `openai4s serve` (or use the Lab tab → Device market → Install).

As a standalone OpenMHS endpoint, from this repository:

```bash
git submodule update --init mhs
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs serve mhs/MHS/drivers/labs/kagisokgwahla__capstone-molecule-environment --backend fake --port 7400
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs describe --endpoint http://127.0.0.1:7400
```

In any MCP host (Claude Desktop, Cursor, …):

```json
{
  "mcpServers": {
    "capstone-molecule-environment": {
      "command": "python3",
      "args": [
        "-m",
        "mhs",
        "serve",
        "labs/kagisokgwahla__capstone-molecule-environment",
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

- **Reads:** `observation`, `tick`, `episode`
- **Sets:** —

| Action | What it does |
| --- | --- |
| `step` | Advance the simulated world by a bounded number of fixed timesteps, optionally applying an action for each step, and return the resulting observation and terminal flags. |
| `reset_world` | Reset the simulated world to a scenario start state and return the initial observation. When a seed is supplied the endpoint records it in the receipt; otherwise the endpoint's declared default seed applies. |

## The real simulator

No simulator record yet: the commands above serve a pure-Python stand-in with the same interface. The upstream simulator has not been run through OpenMHS for this package.

## Source and status

- Upstream: [kagisokgwahla/capstone-molecule-environment](https://github.com/kagisokgwahla/capstone-molecule-environment) at `8c1bb00fcec8` (GPL-3.0); fetch it with `python3 scripts/add_device.py labs/kagisokgwahla__capstone-molecule-environment` only if you need the native backend.
- Driver and generated reference: [OpenMHS `MHS/drivers/labs/kagisokgwahla__capstone-molecule-environment`](https://github.com/PKU-YuanGroup/OpenMHS/tree/main/MHS/drivers/labs/kagisokgwahla__capstone-molecule-environment) · [REFERENCE.md](https://github.com/PKU-YuanGroup/OpenMHS/blob/main/MHS/drivers/labs/kagisokgwahla__capstone-molecule-environment/REFERENCE.md)
- Website: https://mhs.openai4s.org/market/labs/kagisokgwahla__capstone-molecule-environment/
- Validation: contract checked on the fake backend. That is not a hardware qualification; driving hardware is an explicit operator decision, and a software stop never replaces a hardware e-stop.
