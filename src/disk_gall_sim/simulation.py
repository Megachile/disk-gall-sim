"""Scaffolding for the epidermal disk gall simulation engine."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable, Dict, Iterable, List, Optional

from .models import Cell, CellState

DivisionRule = Callable[[Cell], Iterable[Cell]]
GrowthRule = Callable[[Cell, float], Cell]


@dataclass
class SimulationConfig:
    """Configuration container for simulation parameters."""

    time_step: float = 1.0
    division_rule: Optional[DivisionRule] = None
    growth_rule: Optional[GrowthRule] = None
    max_cells: Optional[int] = None


@dataclass
class Simulation:
    """Stateful simulation orchestrator."""

    cells: List[Cell]
    config: SimulationConfig = field(default_factory=SimulationConfig)
    time: float = 0.0

    def step(self) -> None:
        """Advance the system by one time step."""

        self.time += self.config.time_step
        self._apply_growth()
        self._apply_divisions()

    def _apply_growth(self) -> None:
        if not self.config.growth_rule:
            return
        updated = []
        for cell in self.cells:
            grown = self.config.growth_rule(cell, self.config.time_step)
            updated.append(grown)
        self.cells = updated

    def _apply_divisions(self) -> None:
        if not self.config.division_rule:
            return
        new_cells: List[Cell] = []
        for cell in self.cells:
            offspring = list(self.config.division_rule(cell))
            if not offspring:
                new_cells.append(cell)
            else:
                new_cells.extend(offspring)
        if self.config.max_cells is not None:
            self.cells = new_cells[: self.config.max_cells]
        else:
            self.cells = new_cells

    def cell_counts(self) -> Dict[CellState, int]:
        """Return the number of cells in each state."""

        counts: Dict[CellState, int] = {state: 0 for state in CellState}
        for cell in self.cells:
            counts[cell.state] += 1
        return counts
