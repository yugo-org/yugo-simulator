import logging
import time
from typing import List, Tuple

from src.config import settings
from src.simulator.mqtt_client import MqttClient
from src.simulator.payload import build_position, build_health
from src.utils.geo import build_route

logger = logging.getLogger(__name__)

Waypoint = Tuple[float, float]


class BusSimulator:
    """
    Simulates a single GPS tracker device.
    Loops through route waypoints indefinitely,
    publishing position every interval_s seconds
    and health every health_interval_s seconds.
    """

    def __init__(
        self,
        bus_id: str,
        waypoints: List[Waypoint],
        steps_per_segment: int = 10,
    ):
        self.bus_id          = bus_id
        self.route           = build_route(waypoints, steps_per_segment)
        self.interval_s      = settings.sim.publish_interval_s
        self.health_interval = settings.sim.health_interval_s

        client_id    = f"yugo-sim-{bus_id}"
        self._mqtt   = MqttClient(client_id)
        self._pos_topic    = f"yugo/tracking/bus/{bus_id}/position"
        self._health_topic = f"yugo/tracking/bus/{bus_id}/health"

        self._step           = 0
        self._health_counter = 0

        logger.info(
            "BusSimulator[%s] ready — route has %d steps, interval=%ds",
            bus_id, len(self.route), self.interval_s,
        )

    def start(self) -> None:
        """Blocking loop — run each bus in its own thread."""
        self._mqtt.connect()
        time.sleep(1)  # let connection settle

        logger.info("BusSimulator[%s] starting loop", self.bus_id)

        try:
            while True:
                self._tick()
                time.sleep(self.interval_s)
        except KeyboardInterrupt:
            logger.info("BusSimulator[%s] stopped", self.bus_id)
        finally:
            self._mqtt.disconnect()

    def _tick(self) -> None:
        current = self.route[self._step]
        next_pt = self.route[(self._step + 1) % len(self.route)]

        # ── publish position ──
        pos_payload = build_position(self.bus_id, current, next_pt, self.interval_s)
        self._mqtt.publish(self._pos_topic, pos_payload)
        logger.info(
            "[%s] POS step=%d lat=%.5f lon=%.5f",
            self.bus_id, self._step, current[0], current[1],
        )

        # ── publish health every health_interval_s ──
        self._health_counter += self.interval_s
        if self._health_counter >= self.health_interval:
            self._health_counter = 0
            health_payload = build_health(self.bus_id)
            self._mqtt.publish(self._health_topic, health_payload)
            logger.info("[%s] HEALTH published", self.bus_id)

        self._step = (self._step + 1) % len(self.route)