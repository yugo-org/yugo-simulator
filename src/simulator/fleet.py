import logging
import threading
from typing import Dict, List, Tuple

from src.simulator.bus import BusSimulator

logger = logging.getLogger(__name__)

Waypoint = Tuple[float, float]


class FleetSimulator:
    """
    Runs multiple BusSimulators in parallel threads.
    Each bus gets its own MQTT connection and publish loop.
    """

    def __init__(self, fleet: Dict[str, List[Waypoint]]):
        """
        fleet: { "BUS-001": [waypoints], "BUS-002": [waypoints], ... }
        """
        self._simulators: List[BusSimulator] = []
        self._threads: List[threading.Thread] = []

        for bus_id, waypoints in fleet.items():
            sim = BusSimulator(bus_id=bus_id, waypoints=waypoints)
            self._simulators.append(sim)

    def start(self) -> None:
        logger.info("Starting fleet of %d buses", len(self._simulators))

        for sim in self._simulators:
            t = threading.Thread(
                target=sim.start,
                name=f"bus-{sim.bus_id}",
                daemon=True,
            )
            self._threads.append(t)
            t.start()

        # Block main thread until KeyboardInterrupt
        try:
            for t in self._threads:
                t.join()
        except KeyboardInterrupt:
            logger.info("Fleet simulator stopped")