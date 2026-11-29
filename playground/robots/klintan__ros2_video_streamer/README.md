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

## Run it on the real simulator

The package's gate also passed on its real upstream simulator (record of 2026-11-29: linux/arm64, Python 3.10). Build that environment once; a container runtime (docker or podman) is needed. The upstream's packages are downloaded during the build and run only inside the container, which has no network while it serves:

```bash
git submodule update --init mhs
python3 mhs/tools/fetch_clone.py mhs/MHS/drivers/robots/klintan__ros2_video_streamer        # the upstream at its pinned commit
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs sim build robots/klintan__ros2_video_streamer
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs sim serve robots/klintan__ros2_video_streamer --stdio   # or --mcp
```

In the OpenAI4S Lab, after the build:

```bash
openai4s lab add robots/klintan__ros2_video_streamer --backend sim
```

In any MCP host:

```json
{
  "mcpServers": {
    "ros2_video_streamer-sim": {
      "command": "python3",
      "args": [
        "-m",
        "mhs",
        "sim",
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

## Source and status

- Upstream: [klintan/ros2_video_streamer](https://github.com/klintan/ros2_video_streamer) at `4fc6d858d748` (MIT); fetch it with `python3 scripts/add_device.py robots/klintan__ros2_video_streamer` only if you need the native backend.
- Driver and generated reference: [OpenMHS `MHS/drivers/robots/klintan__ros2_video_streamer`](https://github.com/PKU-YuanGroup/OpenMHS/tree/main/MHS/drivers/robots/klintan__ros2_video_streamer) · [REFERENCE.md](https://github.com/PKU-YuanGroup/OpenMHS/blob/main/MHS/drivers/robots/klintan__ros2_video_streamer/REFERENCE.md)
- Website: https://mhs.openai4s.org/market/robots/klintan__ros2_video_streamer/
- Validation: contract checked on the fake backend and on the real upstream simulator (linux/arm64, Python 3.10, 2026-11-29). That is not a hardware qualification; driving hardware is an explicit operator decision, and a software stop never replaces a hardware e-stop.
