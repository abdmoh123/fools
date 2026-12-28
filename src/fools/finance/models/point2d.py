"""2D Point data structure."""

from __future__ import annotations

from dataclasses import dataclass
from typing import override

from fools.finance.models.numeric import Numeric, Numerical


@dataclass(frozen=True, slots=True)
class Point2D:
    """A 2D cartesian point.

    Attributes:
        x: The X axis value
        y: The Y axis value
    """

    x: Numeric
    y: Numeric

    def __init__(self, x: Numerical, y: Numerical) -> None:
        """Creates a new Point2D class.

        Args:
            x: The input X value
            y: The input Y value
        """
        object.__setattr__(self, "x", Numeric(x))
        object.__setattr__(self, "y", Numeric(y))

    @override
    def __str__(self) -> str:
        return f"({self.x},{self.y})"

    def scale(self, scalar: Numerical) -> Point2D:
        """Scales the point by a given scalar.

        Args:
            scalar: Value to multiply the point by

        Returns:
            A new scaled 2D point (from origin 0)
        """
        return Point2D(self.x * scalar, self.y * scalar)
