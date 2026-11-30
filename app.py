"""Solara entrypoint for Decentralized Resource Sharing Simulation."""

import solara

from visualization.dashboard import DashboardPage


@solara.component
def Page() -> None:
    """Main Solara Page component."""
    DashboardPage()
