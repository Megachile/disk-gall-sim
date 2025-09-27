"""Command-line entry point for running the disk gall simulation prototype."""

from __future__ import annotations

from src.disk_gall_sim.models import Cell, CellState
from src.disk_gall_sim.simulation import Simulation, SimulationConfig


def demo_growth(cell: Cell, dt: float) -> Cell:
    """Trivial growth rule that scales the division threshold over time."""

    return Cell(
        identifier=cell.identifier,
        polygon=cell.polygon,
        state=cell.state,
        growth_rate=cell.growth_rate,
        division_threshold=cell.division_threshold + cell.growth_rate * dt,
    )


def demo_division(cell: Cell):
    """Placeholder division rule that keeps the original cell intact."""

    yield cell


def main() -> None:
    seed = Cell(
        identifier=0,
        polygon=[(0.0, 0.0), (1.0, 0.0), (0.5, 0.866)],
        state=CellState.PRIMARY,
    )
    config = SimulationConfig(
        time_step=1.0,
        growth_rule=demo_growth,
        division_rule=demo_division,
    )
    simulation = Simulation(cells=[seed], config=config)
    simulation.step()
    print("t=", simulation.time)
    print("cells=", len(simulation.cells))
    print("state counts=", simulation.cell_counts())


if __name__ == "__main__":
    main()
