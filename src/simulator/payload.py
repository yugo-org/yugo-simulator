"""
Payload builders.
Field names and schema strings must match MqttPositionPayload.java
and MqttHealthPayload.java in yugo-tracking exactly.
"""

import json
from typing import Tuple

from src.utils.geo import speed_mps, heading_deg
from src.utils.time import now_iso

Waypoint = Tuple[float, float]

FIRMWARE_VERSION = "1.0.0-sim"


def build_position(
    bus_id: str,
    current: Waypoint,
    next_pt: Waypoint,
    interval_s: int,
) -> str:
    """
    Matches MqttPositionPayload.java:
      schema, busId, ts, lat, lon, speedMps,
      headingDeg, hdop, sats, battMv
    """
    payload = {
        "schema":     "yugo.tracking.position.v1",
        "busId":      bus_id,
        "ts":         now_iso(),
        "lat":        round(current[0], 7),
        "lon":        round(current[1], 7),
        "speedMps":   speed_mps(current, next_pt, interval_s),
        "headingDeg": heading_deg(current, next_pt),
        "hdop":       1.1,
        "sats":       9,
        "battMv":     5000,   # USB/power bank powered — no real battery
    }
    return json.dumps(payload)


def build_health(bus_id: str, rssi: int = -65) -> str:
    """
    Matches MqttHealthPayload.java:
      schema, busId, ts, battMv, rssi,
      gpsLock, satellites, firmwareVersion
    """
    payload = {
        "schema":          "yugo.tracking.health.v1",
        "busId":           bus_id,
        "ts":              now_iso(),
        "battMv":          5000,
        "rssi":            rssi,
        "gpsLock":         True,
        "satellites":      9,
        "firmwareVersion": FIRMWARE_VERSION,
    }
    return json.dumps(payload)
