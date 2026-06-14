import logging
import sys

import click

from src.config.routes import ROUTES, DEFAULT_ROUTE
from src.config import settings
from src.simulator.bus import BusSimulator
from src.simulator.fleet import FleetSimulator


def setup_logging() -> None:
    logging.basicConfig(
        level=getattr(logging, settings.sim.log_level, logging.INFO),
        format="%(asctime)s [%(levelname)s] %(name)s — %(message)s",
        datefmt="%H:%M:%S",
    )


@click.group()
def cli() -> None:
    """Yugo GPS Tracker Simulator — simulates ESP32 devices for backend testing."""
    setup_logging()


@cli.command()
@click.argument("bus_id")
@click.option(
    "--route",
    default=DEFAULT_ROUTE,
    type=click.Choice(list(ROUTES.keys())),
    show_default=True,
    help="Named route to simulate",
)
def single(bus_id: str, route: str) -> None:
    """
    Simulate a single bus.

    Example:
        python -m src.main single BUS-001 --route route-rnp-ktw
    """
    click.echo(f"Starting single bus: {bus_id} on route: {route}")
    waypoints = ROUTES[route]
    sim = BusSimulator(bus_id=bus_id, waypoints=waypoints)
    sim.start()


@cli.command()
@click.option(
    "--count",
    default=3,
    show_default=True,
    help="Number of buses to simulate",
)
@click.option(
    "--route",
    default=DEFAULT_ROUTE,
    type=click.Choice(list(ROUTES.keys())),
    show_default=True,
    help="Route for all buses",
)
def fleet(count: int, route: str) -> None:
    """
    Simulate multiple buses on the same route.
    Each bus starts at a different point on the route to spread them out.

    Example:
        python -m src.main fleet --count 3 --route route-rnp-ktw
    """
    click.echo(f"Starting fleet of {count} buses on route: {route}")

    waypoints = ROUTES[route]
    fleet_config = {}

    for i in range(count):
        bus_id = f"BUS-{str(i + 1).zfill(3)}"
        # offset each bus's starting waypoint so they're spread across the route
        offset = i * (len(waypoints) // count)
        offset_waypoints = waypoints[offset:] + waypoints[:offset]
        fleet_config[bus_id] = offset_waypoints

    sim = FleetSimulator(fleet=fleet_config)
    sim.start()


@cli.command()
def routes() -> None:
    """List all available named routes."""
    click.echo("\nAvailable routes:\n")
    for name, waypoints in ROUTES.items():
        click.echo(f"  {name}")
        click.echo(f"    Stops: {len(waypoints)}")
        click.echo(f"    Start: {waypoints[0]}")
        click.echo(f"    End:   {waypoints[-1]}")
        click.echo()


if __name__ == "__main__":
    cli()