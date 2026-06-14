"""
Named Kathmandu bus route waypoints.
Each route is a list of (lat, lon) tuples representing major stops.
Add more routes here as needed for testing.
Coordinates are approximate — good enough for dwell detection testing.
"""

from typing import Dict, List, Tuple

Waypoint = Tuple[float, float]

ROUTES: Dict[str, List[Waypoint]] = {

    # Ratna Park → Koteshwor (rough Arniko Highway path)
    "route-rnp-ktw": [
        (27.7041, 85.3145),  # Ratna Park
        (27.7015, 85.3198),  # Bhotahity
        (27.6983, 85.3241),  # Putalisadak
        (27.6952, 85.3287),  # Tinkune
        (27.6921, 85.3334),  # Airport area
        (27.6898, 85.3401),  # Koteshwor
    ],

    # Kalanki → Chabahil (Ring Road west-north)
    "route-kal-chb": [
        (27.6940, 85.2830),  # Kalanki
        (27.7013, 85.2912),  # Balkhu
        (27.7121, 85.2976),  # Tripureswor
        (27.7172, 85.3095),  # Ratna Park
        (27.7210, 85.3280),  # Dilli Bazar
        (27.7198, 85.3420),  # Chabahil
    ],

    # Lagankhel → Maharajgunj (Ring Road south-north)
    "route-lag-mhj": [
        (27.6650, 85.3161),  # Lagankhel
        (27.6720, 85.3145),  # Satdobato
        (27.6850, 85.3145),  # Jawlakhel
        (27.6983, 85.3145),  # Tripureswor
        (27.7172, 85.3145),  # Ratna Park
        (27.7310, 85.3280),  # Maharajgunj
    ],
}

# Default route used when none specified
DEFAULT_ROUTE = "route-rnp-ktw"