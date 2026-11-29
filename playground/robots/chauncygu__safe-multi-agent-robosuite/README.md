# Safe Multi-Agent Robosuite Baxter bimanual arm (MuJoCo model)

`robots/chauncygu__safe-multi-agent-robosuite` · Simulation · robot arm manipulation · simulation · risk R0 · licence MIT

Safe Multi-Agent Robosuite Baxter bimanual arm (MuJoCo model), adapted from chauncygu/safe-multi-agent-robosuite. It reads `time_ms`, `qpos`, `qvel`, `ctrl` and 4 more; runs `step` and `reset`. `step`: advance the simulated world by a bounded number of fixed timesteps, optionally applying an action for each step, and return the resulting observation and terminal flags. A simulator: the market serves it with a stand-in that needs no simulator install.

## Install in one command

Into the OpenAI4S Lab (fake backend; the lab starts and the agent can use it right away):

```bash
openai4s lab add robots/chauncygu__safe-multi-agent-robosuite
```

First time? `git clone --recursive https://github.com/PKU-YuanGroup/OpenAI4S.git && cd OpenAI4S && ./setup.sh && source .venv/bin/activate`, then run the line above and `openai4s serve` (or use the Lab tab → Device market → Install).

As a standalone OpenMHS endpoint, from this repository:

```bash
git submodule update --init mhs
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs serve mhs/MHS/drivers/robots/chauncygu__safe-multi-agent-robosuite --backend fake --port 7400
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs describe --endpoint http://127.0.0.1:7400
```

In any MCP host (Claude Desktop, Cursor, …):

```json
{
  "mcpServers": {
    "safe-multi-agent-robosuite": {
      "command": "python3",
      "args": [
        "-m",
        "mhs",
        "serve",
        "robots/chauncygu__safe-multi-agent-robosuite",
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

- **Reads:** `time_ms`, `qpos`, `qvel`, `ctrl`, `tick`, `timestep_ms`, `seed`, `native_checkpoint`
- **Sets:** —

| Action | What it does |
| --- | --- |
| `step` | Advance the simulated world by a bounded number of fixed timesteps, optionally applying an action for each step, and return the resulting observation and terminal flags. |
| `reset` | Reset the simulated world to a scenario start state and return the initial observation. When a seed is supplied the endpoint records it in the receipt; otherwise the endpoint's declared default seed applies. |

## The real simulator

No simulator record yet: the commands above serve a pure-Python stand-in with the same interface. The upstream simulator has not been run through OpenMHS for this package.

## Source and status

- Upstream: [chauncygu/safe-multi-agent-robosuite](https://github.com/chauncygu/safe-multi-agent-robosuite) at `df9ade0fa8df` (MIT); fetch it with `python3 scripts/add_device.py robots/chauncygu__safe-multi-agent-robosuite` only if you need the native backend.
- Driver and generated reference: [OpenMHS `MHS/drivers/robots/chauncygu__safe-multi-agent-robosuite`](https://github.com/PKU-YuanGroup/OpenMHS/tree/main/MHS/drivers/robots/chauncygu__safe-multi-agent-robosuite) · [REFERENCE.md](https://github.com/PKU-YuanGroup/OpenMHS/blob/main/MHS/drivers/robots/chauncygu__safe-multi-agent-robosuite/REFERENCE.md)
- Website: https://mhs.openai4s.org/market/robots/chauncygu__safe-multi-agent-robosuite/
- Validation: contract checked on the fake backend. That is not a hardware qualification; driving hardware is an explicit operator decision, and a software stop never replaces a hardware e-stop.
