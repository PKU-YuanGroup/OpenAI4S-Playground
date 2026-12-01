# Hakoniwa infra-sensor position publisher

`robots/toppers__hakoniwa-digital-twin` · Sensors and cameras · simulation · risk R0 · licence NOASSERTION

Hakoniwa infra-sensor position publisher, adapted from toppers/hakoniwa-digital-twin. It reads `read_position`. A simulator: the market serves it with a stand-in that needs no simulator install.

## Install in one command

Into the OpenAI4S Lab (fake backend; the lab starts and the agent can use it right away):

```bash
openai4s lab add robots/toppers__hakoniwa-digital-twin
```

First time? `git clone --recursive https://github.com/PKU-YuanGroup/OpenAI4S.git && cd OpenAI4S && ./setup.sh && source .venv/bin/activate`, then run the line above and `openai4s serve` (or use the Lab tab → Device market → Install).

As a standalone OpenMHS endpoint, from this repository:

```bash
git submodule update --init mhs
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs serve mhs/MHS/drivers/robots/toppers__hakoniwa-digital-twin --backend fake --port 7400
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs describe --endpoint http://127.0.0.1:7400
```

In any MCP host (Claude Desktop, Cursor, …):

```json
{
  "mcpServers": {
    "hakoniwa-digital-twin": {
      "command": "python3",
      "args": [
        "-m",
        "mhs",
        "serve",
        "robots/toppers__hakoniwa-digital-twin",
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

- **Reads:** `read_position`
- **Sets:** —

## Run it on the real simulator

The package's gate also passed on its real upstream simulator (record of 2026-12-01: linux/arm64, Python 3.10). Build that environment once; a container runtime (docker or podman) is needed. The upstream's packages are downloaded during the build and run only inside the container, which has no network while it serves:

```bash
git submodule update --init mhs
python3 mhs/tools/fetch_clone.py mhs/MHS/drivers/robots/toppers__hakoniwa-digital-twin        # the upstream at its pinned commit
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs sim build robots/toppers__hakoniwa-digital-twin
PYTHONPATH=mhs/MHS/sdk/src python3 -m mhs sim serve robots/toppers__hakoniwa-digital-twin --stdio   # or --mcp
```

In the OpenAI4S Lab, after the build:

```bash
openai4s lab add robots/toppers__hakoniwa-digital-twin --backend sim
```

In any MCP host:

```json
{
  "mcpServers": {
    "hakoniwa-digital-twin-sim": {
      "command": "python3",
      "args": [
        "-m",
        "mhs",
        "sim",
        "serve",
        "robots/toppers__hakoniwa-digital-twin",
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

- Upstream: [toppers/hakoniwa-digital-twin](https://github.com/toppers/hakoniwa-digital-twin) at `1a2c15b8aade` (NOASSERTION); fetch it with `python3 scripts/add_device.py robots/toppers__hakoniwa-digital-twin` only if you need the native backend.
- Driver and generated reference: [OpenMHS `MHS/drivers/robots/toppers__hakoniwa-digital-twin`](https://github.com/PKU-YuanGroup/OpenMHS/tree/main/MHS/drivers/robots/toppers__hakoniwa-digital-twin) · [REFERENCE.md](https://github.com/PKU-YuanGroup/OpenMHS/blob/main/MHS/drivers/robots/toppers__hakoniwa-digital-twin/REFERENCE.md)
- Website: https://mhs.openai4s.org/market/robots/toppers__hakoniwa-digital-twin/
- Validation: contract checked on the fake backend and on the real upstream simulator (linux/arm64, Python 3.10, 2026-12-01). That is not a hardware qualification; driving hardware is an explicit operator decision, and a software stop never replaces a hardware e-stop.
