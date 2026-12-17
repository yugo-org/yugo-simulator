# yugo-simulator

Simulated GPS trackers for testing the Yugo backend without hardware.

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white)
![MQTT](https://img.shields.io/badge/MQTT-paho_2.1-660066?logo=mqtt&logoColor=white)
![Click](https://img.shields.io/badge/CLI-Click-000000)
![pytest](https://img.shields.io/badge/tests-pytest-0A9EDC?logo=pytest&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

Moves one or more virtual buses along Kathmandu waypoints and publishes the same position and health payloads as [yugo-tracker-firmware](https://github.com/yugo-org/yugo-tracker-firmware), for [yugo-tracking](https://github.com/yugo-org/yugo-tracking) to consume.

```mermaid
flowchart LR
    S[yugo-simulator] -->|MQTT position and health| B[MQTT broker]
    B --> T[yugo-tracking]
```

[Yugo overview](https://github.com/yugo-org) · [Architecture](https://github.com/yugo-org#architecture) · [Run the platform](https://github.com/yugo-org/yugo-infra)

## Features

- Single bus or a fleet spread along one route, one thread per bus.
- Interpolated movement with speed and heading.
- Named routes defined in `src/config/routes.py`.

## Getting started

Requires Python 3.11+ and an MQTT broker.

```bash
git clone https://github.com/yugo-org/yugo-simulator.git
cd yugo-simulator
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env        # then edit
```

| Variable | Default | Purpose |
|---|---|---|
| `MQTT_HOST` | `localhost` | Broker host |
| `MQTT_PORT` | `1883` | Broker port |
| `MQTT_USER`, `MQTT_PASS` | empty | Broker login |
| `PUBLISH_INTERVAL_S` | `5` | Position interval |
| `HEALTH_INTERVAL_S` | `60` | Health interval |
| `LOG_LEVEL` | `INFO` | Log level |

## Usage

```bash
python -m src.main routes                                  # list routes
python -m src.main single BUS-001 --route route-rnp-ktw
python -m src.main fleet --count 3 --route route-kal-chb
pytest tests/ -v
```

yugo-tracking needs each bus ID assigned to a route (`POST /api/v1/tracking/buses/{busId}/assign?routeId={uuid}`) for segment tracking.

Messages go to `yugo/tracking/bus/{busId}/position` and `yugo/tracking/bus/{busId}/health`.

## Project layout

```
src/config/      settings and route waypoints
src/simulator/   bus, fleet, MQTT client, payloads
src/utils/       geo and time helpers
src/main.py      CLI
tests/           pytest suite
```

## Part of Yugo

A smart public transit platform for Kathmandu. See [yugo-org](https://github.com/yugo-org).

## License

[MIT](LICENSE)
