import pytest
from src.utils.geo import haversine_meters, speed_mps, heading_deg, interpolate, build_route


class TestHaversine:
    def test_same_point_is_zero(self):
        p = (27.7041, 85.3145)
        assert haversine_meters(p, p) == 0.0

    def test_known_distance(self):
        # Ratna Park to approximate Koteshwor — roughly 4.5km
        ratna_park = (27.7041, 85.3145)
        koteshwor  = (27.6898, 85.3401)
        dist = haversine_meters(ratna_park, koteshwor)
        assert 4000 < dist < 5500, f"Expected ~4.5km, got {dist:.0f}m"

    def test_returns_float(self):
        p1 = (27.7041, 85.3145)
        p2 = (27.7015, 85.3198)
        assert isinstance(haversine_meters(p1, p2), float)


class TestSpeedMps:
    def test_speed_is_positive(self):
        p1 = (27.7041, 85.3145)
        p2 = (27.7015, 85.3198)
        assert speed_mps(p1, p2, interval_s=5) > 0

    def test_longer_interval_means_lower_speed(self):
        p1 = (27.7041, 85.3145)
        p2 = (27.7015, 85.3198)
        fast = speed_mps(p1, p2, interval_s=5)
        slow = speed_mps(p1, p2, interval_s=10)
        assert fast > slow

    def test_reasonable_bus_speed(self):
        # At 5s interval, bus speed should be realistic (0–20 m/s)
        p1 = (27.7041, 85.3145)
        p2 = (27.7015, 85.3198)
        s = speed_mps(p1, p2, interval_s=5)
        assert 0 < s < 20, f"Unrealistic speed: {s} m/s"


class TestHeading:
    def test_heading_is_int(self):
        p1 = (27.7041, 85.3145)
        p2 = (27.7015, 85.3198)
        assert isinstance(heading_deg(p1, p2), int)

    def test_heading_in_range(self):
        p1 = (27.7041, 85.3145)
        p2 = (27.7015, 85.3198)
        h = heading_deg(p1, p2)
        assert 0 <= h < 360

    def test_east_heading(self):
        # Moving east — lon increases, lat same
        p1 = (27.7041, 85.3000)
        p2 = (27.7041, 85.4000)
        h = heading_deg(p1, p2)
        assert 80 < h < 100, f"Expected ~90 (east), got {h}"

    def test_north_heading(self):
        # Moving north — lat increases, lon same
        p1 = (27.7000, 85.3145)
        p2 = (27.8000, 85.3145)
        h = heading_deg(p1, p2)
        assert h < 10 or h > 350, f"Expected ~0 (north), got {h}"


class TestInterpolate:
    def test_produces_correct_step_count(self):
        p1 = (27.7041, 85.3145)
        p2 = (27.7015, 85.3198)
        points = interpolate(p1, p2, steps=10)
        assert len(points) == 10

    def test_starts_at_p1(self):
        p1 = (27.7041, 85.3145)
        p2 = (27.7015, 85.3198)
        points = interpolate(p1, p2, steps=5)
        assert points[0] == p1

    def test_points_are_between_endpoints(self):
        p1 = (27.70, 85.31)
        p2 = (27.72, 85.33)
        points = interpolate(p1, p2, steps=10)
        for lat, lon in points:
            assert p1[0] <= lat <= p2[0]
            assert p1[1] <= lon <= p2[1]


class TestBuildRoute:
    def test_route_is_not_empty(self):
        waypoints = [(27.7041, 85.3145), (27.6898, 85.3401)]
        route = build_route(waypoints, steps_per_segment=5)
        assert len(route) > 0

    def test_route_length(self):
        # 2 waypoints, 5 steps each, plus loop back = 10 steps
        waypoints = [(27.7041, 85.3145), (27.6898, 85.3401)]
        route = build_route(waypoints, steps_per_segment=5)
        assert len(route) == 10  # (n_waypoints) * steps_per_segment