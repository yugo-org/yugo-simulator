"""
Run the simulator against a REAL yugo route (waypoints pulled from the production DB).
Bypasses the hardcoded ROUTES choices. busId + route are set via env so the same image
can drive any assigned bus.

  SIM_BUS_ID   busId in the payload — must match a bus assigned to a route in yugo-tracking
  (MQTT_* come from src/config/settings.py)
"""
import os
from src.simulator.bus import BusSimulator

# R01 "Lagankhel - Budhanilkantha (outbound)" — real path, downsampled to ~30 waypoints.
R01_WAYPOINTS = [
    (27.668040, 85.321750), (27.669350, 85.322000), (27.670680, 85.320330),
    (27.671870, 85.317410), (27.672480, 85.314310), (27.673080, 85.313590),
    (27.674630, 85.314640), (27.676680, 85.316070), (27.678070, 85.316340),
    (27.680050, 85.317140), (27.682720, 85.318400), (27.684310, 85.318650),
    (27.685980, 85.317780), (27.687850, 85.316360), (27.690050, 85.317270),
    (27.690830, 85.316930), (27.693940, 85.314020), (27.699690, 85.313410),
    (27.704160, 85.313740), (27.710080, 85.314750), (27.718400, 85.317380),
    (27.723210, 85.321440), (27.728960, 85.324900), (27.732680, 85.328440),
    (27.737700, 85.334600), (27.741540, 85.338560), (27.745710, 85.342460),
    (27.748940, 85.345430), (27.756290, 85.349050), (27.761060, 85.351980),
]

if __name__ == "__main__":
    import logging
    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s", datefmt="%H:%M:%S")
    bus_id = os.getenv("SIM_BUS_ID", "SIM-R01")
    print(f"Simulating bus {bus_id} along R01 ({len(R01_WAYPOINTS)} real waypoints)")
    BusSimulator(bus_id=bus_id, waypoints=R01_WAYPOINTS).start()
