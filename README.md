# yugo-simulator

Python-based GPS tracker simulator for testing the Yugo backend without physical hardware.
Publishes fake bus position and health payloads to MQTT exactly as the ESP32 firmware would.

---

## How It Fits

```
yugo-simulator (this repo, runs on laptop)
        │
        │  MQTT over internet
        ▼
Mosquitto broker (VPS)
        │
        ▼
yugo-tracking Spring service
        │
        ├── persists positions to DB
        ├── runs segment detection state machine
        └── broadcasts to WebSocket clients
```

---

## Setup

```bash
# clone
git clone https://github.com/your-org/yugo-simulator
cd yugo-simulator

# create virtual environment
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate

# install dependencies
pip install -r requirements.txt

# configure
cp .env.example .env
# edit .env with your VPS MQTT host, port, credentials
```

---

## Usage

### Simulate a single bus

```bash
python -m src.main single BUS-001
python -m src.main single BUS-001 --route route-kal-chb
```

### Simulate a fleet of 3 buses

```bash
python -m src.main fleet --count 3
python -m src.main fleet --count 3 --route route-rnp-ktw
```

### List available routes

```bash
python -m src.main routes
```

---

## Prerequisites on VPS Before Running

**1. Bus must be assigned to a route in DB:**
```sql
INSERT INTO yugo_tracking.bus_assignments (bus_id, route_id, active)
VALUES ('BUS-001', '<route-uuid-from-yugo-route>', true);
```

**2. Stop coordinates must exist in yugo-route** so segment detection
can match GPS positions against stop proximity.

Without these, yugo-tracking silently discards all incoming positions.

---

## Verifying It Works

**Watch Mosquitto receive messages:**
```bash
# on VPS
mosquitto_sub -h localhost -t "yugo/tracking/bus/+/position" -v
```

**Watch yugo-tracking logs:**
```bash
docker compose logs -f yugo-tracking
```

Look for:
```
Position saved for bus BUS-001
Bus BUS-001 entered stop Ratna Park radius
Bus BUS-001 confirmed stop (18s dwell)
Segment recorded: bus BUS-001 ... 42s
```

**Query live segment stats:**
```bash
curl "http://your.domain.com/api/v1/tracking/segment/stats\
?routeId=<uuid>&fromStopId=<uuid>&toStopId=<uuid>&lastMinutes=30"
```

---

## Running Tests

```bash
pytest tests/ -v
```

Tests cover:
- Geo utils: haversine distance, speed, heading, interpolation
- Payload builders: field names match Java DTOs exactly, valid JSON, correct values

---

## Project Structure

```
yugo-simulator/
├── src/
│   ├── config/
│   │   ├── settings.py     ← loads from .env
│   │   └── routes.py       ← Kathmandu route waypoints
│   ├── simulator/
│   │   ├── bus.py          ← single bus loop
│   │   ├── fleet.py        ← multi-bus parallel threads
│   │   ├── mqtt_client.py  ← paho-mqtt wrapper
│   │   └── payload.py      ← JSON payload builders
│   ├── utils/
│   │   ├── geo.py          ← haversine, interpolation, heading
│   │   └── time.py         ← ISO-8601 timestamp
│   └── main.py             ← CLI entry point (click)
├── tests/
│   ├── test_geo.py
│   └── test_payload.py
├── .env.example
├── .gitignore
├── requirements.txt
├── pyproject.toml
└── .github/workflows/ci.yml
```

---

## Adding a New Route

Edit `src/config/routes.py`:

```python
ROUTES["route-new-name"] = [
    (27.XXXX, 85.XXXX),  # Stop 1 name
    (27.XXXX, 85.XXXX),  # Stop 2 name
    # ...
]
```

Then use it:
```bash
python -m src.main single BUS-001 --route route-new-name
```