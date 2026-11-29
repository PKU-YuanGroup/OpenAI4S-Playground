# ROS 2 video streamer camera simulator

`robots/klintan__ros2_video_streamer` · Sensors and cameras · simulation · risk R0 · licence MIT

ROS 2 video streamer camera simulator, adapted from klintan/ros2_video_streamer. It runs `capture_image`. `capture_image`: capture a single image from a named camera with a declared resolution and exposure and return an image artifact reference. A simulator: the market serves it with a stand-in that needs no simulator install.

## Install in one command

Into the OpenAI4S Lab (fake backend; the lab starts and the agent can use it right away):

```bash
openai4s lab add robots/klintan__ros2_video_streamer
```

First time? `git clone --recursive https://github.com/PKU-YuanGroup/OpenAI4S.git && cd OpenAI4S && ./setup.sh && source .venv/bin/activate`, then run the line above and `openai4s serve` (or use the Lab tab → Device market → Install).

As a standalone OpenMHS endpoint, from this repository:

```bash
git submodule update --init mhs
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs serve mhs/MHS/drivers/robots/klintan__ros2_video_streamer --backend fake --port 7400
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs describe --endpoint http://127.0.0.1:7400
```

In any MCP host (Claude Desktop, Cursor, …):

```json
{
  "mcpServers": {
    "ros2_video_streamer": {
      "command": "python3",
      "args": [
        "-m",
        "mhs",
        "serve",
        "robots/klintan__ros2_video_streamer",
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

- **Reads:** —
- **Sets:** —

| Action | What it does |
| --- | --- |
| `capture_image` | Capture a single image from a named camera with a declared resolution and exposure and return an image artifact reference. |

## The real simulator

No simulator record yet: the commands above serve a pure-Python stand-in with the same interface. The upstream simulator has not been run through OpenMHS for this package.

## Source and status

- Upstream: [klintan/ros2_video_streamer](https://github.com/klintan/ros2_video_streamer) at `4fc6d858d748` (MIT); fetch it with `python3 scripts/add_device.py robots/klintan__ros2_video_streamer` only if you need the native backend.
- Driver and generated reference: [OpenMHS `MHS/drivers/robots/klintan__ros2_video_streamer`](https://github.com/PKU-YuanGroup/OpenMHS/tree/main/MHS/drivers/robots/klintan__ros2_video_streamer) · [REFERENCE.md](https://github.com/PKU-YuanGroup/OpenMHS/blob/main/MHS/drivers/robots/klintan__ros2_video_streamer/REFERENCE.md)
- Website: https://mhs.openai4s.org/market/robots/klintan__ros2_video_streamer/
- Validation: contract checked on the fake backend. That is not a hardware qualification; driving hardware is an explicit operator decision, and a software stop never replaces a hardware e-stop.
