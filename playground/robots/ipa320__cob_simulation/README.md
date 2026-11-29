# Care-O-bot Gazebo simulation scene

`robots/ipa320__cob_simulation` · Simulation · simulation · risk R0 · licence Apache-2.0

Care-O-bot Gazebo simulation scene, adapted from ipa320/cob_simulation. It reads `model_names` and `robot_pose`; runs `delete_model` and `publish_model_state`. `delete_model`: call the acknowledged gazebo_msgs/DeleteModel service to remove one model from the running Gazebo world; the output is the service's own success and status text. A simulator: the market serves it with a stand-in that needs no simulator install.

## Install in one command

Into the OpenAI4S Lab (fake backend; the lab starts and the agent can use it right away):

```bash
openai4s lab add robots/ipa320__cob_simulation
```

First time? `git clone --recursive https://github.com/PKU-YuanGroup/OpenAI4S.git && cd OpenAI4S && ./setup.sh && source .venv/bin/activate`, then run the line above and `openai4s serve` (or use the Lab tab → Device market → Install).

As a standalone OpenMHS endpoint, from this repository:

```bash
git submodule update --init mhs
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs serve mhs/MHS/drivers/robots/ipa320__cob_simulation --backend fake --port 7400
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs describe --endpoint http://127.0.0.1:7400
```

In any MCP host (Claude Desktop, Cursor, …):

```json
{
  "mcpServers": {
    "cob_simulation": {
      "command": "python3",
      "args": [
        "-m",
        "mhs",
        "serve",
        "robots/ipa320__cob_simulation",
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

- **Reads:** `model_names`, `robot_pose`
- **Sets:** —

| Action | What it does |
| --- | --- |
| `delete_model` | Call the acknowledged gazebo_msgs/DeleteModel service to remove one model from the running Gazebo world; the output is the service's own success and status text |
| `publish_model_state` | Publish one gazebo_msgs/ModelState on /gazebo/set_model_state with the same fields the move tool publishes; the receipt confirms rosbridge transmission only, not that Gazebo moved the model or reached the pose |

## The real simulator

No simulator record yet: the commands above serve a pure-Python stand-in with the same interface. The upstream simulator has not been run through OpenMHS for this package.

## Source and status

- Upstream: [ipa320/cob_simulation](https://github.com/ipa320/cob_simulation) at `907144342c03` (Apache-2.0); fetch it with `python3 scripts/add_device.py robots/ipa320__cob_simulation` only if you need the native backend.
- Driver and generated reference: [OpenMHS `MHS/drivers/robots/ipa320__cob_simulation`](https://github.com/PKU-YuanGroup/OpenMHS/tree/main/MHS/drivers/robots/ipa320__cob_simulation) · [REFERENCE.md](https://github.com/PKU-YuanGroup/OpenMHS/blob/main/MHS/drivers/robots/ipa320__cob_simulation/REFERENCE.md)
- Website: https://mhs.openai4s.org/market/robots/ipa320__cob_simulation/
- Validation: contract checked on the fake backend. That is not a hardware qualification; driving hardware is an explicit operator decision, and a software stop never replaces a hardware e-stop.
