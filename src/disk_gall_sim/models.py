"""Domain entities and utilities for the disk gall epidermal simulation."""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Iterable, List, Sequence, Tuple

Vec2 = Tuple[float, float]
Polygon = Sequence[Vec2]


class CellState(str, Enum):
    """Enumeration of discrete cell phenotypes."""

    PRIMARY = "primary"
    SECONDARY = "secondary"


@dataclass
class Cell:
    """Single epidermal cell represented by a simple polygon."""

    identifier: int
    polygon: Polygon
    state: CellState = CellState.PRIMARY
    growth_rate: float = 1.0
    division_threshold: float = 1.5

    def area(self) -> float:
        """Compute the polygon area using the shoelace formula."""

        return polygon_area(self.polygon)

    def centroid(self) -> Vec2:
        """Approximate the polygon centroid."""

        return polygon_centroid(self.polygon)

    def with_polygon(self, polygon: Polygon) -> "Cell":
        """Return a new cell instance with an updated polygon."""

        return Cell(
            identifier=self.identifier,
            polygon=list(polygon),
            state=self.state,
            growth_rate=self.growth_rate,
            division_threshold=self.division_threshold,
        )


def polygon_area(vertices: Polygon) -> float:
    """Return signed area of a simple polygon."""

    area = 0.0
    points: List[Vec2] = list(vertices)
    if len(points) < 3:
        return 0.0
    for (x0, y0), (x1, y1) in _pairwise_cycle(points):
        area += x0 * y1 - x1 * y0
    return 0.5 * area


def polygon_centroid(vertices: Polygon) -> Vec2:
    """Return centroid of a simple polygon."""

    area = polygon_area(vertices)
    if area == 0:
        return 0.0, 0.0
    cx = 0.0
    cy = 0.0
    points: List[Vec2] = list(vertices)
    for (x0, y0), (x1, y1) in _pairwise_cycle(points):
        cross = x0 * y1 - x1 * y0
        cx += (x0 + x1) * cross
        cy += (y0 + y1) * cross
    factor = 1 / (6 * area)
    return cx * factor, cy * factor


def _pairwise_cycle(points: Iterable[Vec2]):
    """Yield consecutive pairs, wrapping to the first point."""

    pts = list(points)
    if not pts:
        return
    for index in range(len(pts)):
        yield pts[index], pts[(index + 1) % len(pts)]
