import math
from typing import List, Tuple

Waypoint = Tuple[float, float]


def haversine_meters(p1: Waypoint, p2: Waypoint) -> float:
    """
    Straight-line distance in meters between two lat/lon points.
    Used to compute speed between GPS steps.
    """
    R = 6_371_000  # Earth radius in meters
    lat1, lon1 = math.radians(p1[0]), math.radians(p1[1])
    lat2, lon2 = math.radians(p2[0]), math.radians(p2[1])
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    a = math.sin(dlat / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2) ** 2
    return R * 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))


def speed_mps(p1: Waypoint, p2: Waypoint, interval_s: int) -> float:
    """Speed in m/s between two points given publish interval."""
    dist = haversine_meters(p1, p2)
    return round(dist / interval_s, 2)


def heading_deg(p1: Waypoint, p2: Waypoint) -> int:
    """
    Bearing in degrees from p1 to p2.
    0 = North, 90 = East, 180 = South, 270 = West.
    """
    lat1, lon1 = math.radians(p1[0]), math.radians(p1[1])
    lat2, lon2 = math.radians(p2[0]), math.radians(p2[1])
    dlon = lon2 - lon1
    x = math.sin(dlon) * math.cos(lat2)
    y = math.cos(lat1) * math.sin(lat2) - math.sin(lat1) * math.cos(lat2) * math.cos(dlon)
    bearing = math.degrees(math.atan2(x, y))
    return int((bearing + 360) % 360)


def interpolate(p1: Waypoint, p2: Waypoint, steps: int = 10) -> List[Waypoint]:
    """
    Generate intermediate lat/lon points between two waypoints.
    More steps = smoother path = more realistic GPS trace.
    """
    points = []
    for i in range(steps):
        t = i / steps
        lat = p1[0] + (p2[0] - p1[0]) * t
        lon = p1[1] + (p2[1] - p1[1]) * t
        points.append((lat, lon))
    return points


def build_route(waypoints: List[Waypoint], steps_per_segment: int = 10) -> List[Waypoint]:
    """
    Build a full looping route from named waypoints.
    Interpolates between each pair, then loops back to start.
    """
    route: List[Waypoint] = []
    for i in range(len(waypoints) - 1):
        route += interpolate(waypoints[i], waypoints[i + 1], steps_per_segment)
    # loop back to start
    route += interpolate(waypoints[-1], waypoints[0], steps_per_segment)
    return route